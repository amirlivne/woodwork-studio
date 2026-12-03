#!/usr/bin/env python3
"""
Parametric Birch Plywood Cabinet Cutlist Optimizer, Guillotine Nester, and SVG Generator.

Locked Cabinet Specification (v2 - Option A):
  - Overall outer dimensions : 2000 mm H x 1000 mm W x 624 mm carcass D (642 mm incl. fronts + bumpers)
  - Carcass material         : 16 mm birch plywood in 2400 x 1200 mm sheets (face grain along 2400 mm)
  - Back panel material      : 4 mm birch plywood (1 separate 2400 x 1200 mm sheet; B1 = 1896 x 996 mm)
  - Saw kerf                 : 5 mm worst-case strictly enforced between every pair of adjacent cuts
  - Factory edge trim        : 5 mm on all 4 edges (usable sheet area = 2390 x 1190 mm; 10 mm total margin)

Outputs generated when run directly:
  - Verified 5-sheet (16 mm) + 1-sheet (4 mm) guillotine nesting report & sensitivity study
  - cabinet-elevation.svg    (Front Elevation, Internal Cutaway, Side Section)
  - sheet-layouts.svg        (All 5 x 16 mm sheets + 1 x 4 mm back sheet)
"""

from __future__ import annotations

import dataclasses
from dataclasses import dataclass, field
import html
import os
import random
from typing import Dict, List, Optional, Tuple
import xml.etree.ElementTree as ET


# =============================================================================
# 1. Data Models
# =============================================================================

@dataclass
class CabinetParams:
    """Parametric cabinet specification (all dimensions in mm)."""
    height: int = 2000             # Total height including plinth
    width: int = 1000              # Total outer width
    side_depth: int = 620          # Carcass side panel depth (= unobstructed D_int)
    thickness: int = 16            # Structural plywood thickness
    back_thickness: int = 4        # Separate 4 mm surface-mounted back panel
    bumper_gap: int = 2            # Soft-close bumper gap behind overlay fronts

    plinth_height: int = 100       # Separate recessed plinth base height
    plinth_recess: int = 50        # Front toe-kick recess from carcass front edge

    # Vertical structure
    lower_clear_h: int = 804       # Clear internal height in lower drawer zone (y=116..920)
    penthouse_clear_h: int = 320   # Clear internal height in full-width top bay (y=1664..1984)

    # Shelves & nailers
    adj_shelf_depth: int = 565     # Clears front hinge arms & 16 mm rear nailers
    adj_shelves_per_bay: int = 2   # 2 per upper bay = 4 total
    top_nailer_h: int = 80         # N1 height
    mid_nailer_h: int = 70         # N2 height

    # Reveals / overlays
    outer_reveal: int = 2          # Left, right, top outer reveal
    center_gap: int = 4            # Vertical gap between left & right doors/drawer fronts
    drawer_v_gap: int = 3          # Vertical gap between drawer fronts
    zone_gap: int = 4              # Vertical gap between top drawer front & upper doors

    # Drawer geometry (6 split drawers: 2 cols x 3 tiers)
    drawer_front_heights: Tuple[int, int, int] = (320, 270, 230)  # Bottom, Middle, Top
    drawer_box_heights: Tuple[int, int, int] = (240, 220, 180)    # Bottom, Middle, Top
    drawer_box_length: int = 590   # Fits 600 mm side-mount (30 mm spare) & undermount (exact NL-10)
    drawer_side_deduction: int = 26  # 2 x 12.7 mm rounded up to 26 mm total for bind-free DIY fit

    # Sheet & saw parameters
    sheet_length: int = 2400       # X axis (plywood face grain direction)
    sheet_width: int = 1200        # Y axis (cross-grain direction)
    kerf: int = 5                  # Strict worst-case saw kerf
    edge_trim: int = 5             # 5 mm factory trim per edge (usable = 2390 x 1190 mm)

    @property
    def carcass_depth(self) -> int:
        return self.side_depth + self.back_thickness

    @property
    def overall_depth(self) -> int:
        return self.carcass_depth + self.bumper_gap + self.thickness

    @property
    def internal_width(self) -> int:
        return self.width - 2 * self.thickness

    @property
    def bay_width(self) -> int:
        return (self.internal_width - self.thickness) // 2

    @property
    def carcass_height(self) -> int:
        return self.height - self.plinth_height

    @property
    def upper_div_height(self) -> int:
        # Carcass internal height = carcass_height - 2*t
        # Subtract lower_clear_h, fixed mid-shelf (t), fixed upper shelf (t), penthouse_clear_h
        return (self.carcass_height - 2 * self.thickness) - self.lower_clear_h - 2 * self.thickness - self.penthouse_clear_h

    @property
    def front_width(self) -> int:
        return (self.width - 2 * self.outer_reveal - self.center_gap) // 2

    @property
    def door_height(self) -> int:
        drawers_total_h = sum(self.drawer_front_heights) + 2 * self.drawer_v_gap
        return self.carcass_height - drawers_total_h - self.zone_gap - self.outer_reveal

    @property
    def drawer_box_outer_width(self) -> int:
        return self.bay_width - self.drawer_side_deduction

    @property
    def drawer_inner_width(self) -> int:
        return self.drawer_box_outer_width - 2 * self.thickness

    @property
    def drawer_inner_length(self) -> int:
        return self.drawer_box_length - 2 * self.thickness


@dataclass
class Part:
    """Single wooden panel specification matching 01-design-and-ergonomics.md."""
    code: str
    name: str
    length: int                # Nominal grain-axis dimension (mm)
    width: int                 # Nominal cross-grain dimension (mm)
    qty: int
    thickness: int = 16
    grain_locked: bool = True  # True: length MUST run along 2400 mm sheet axis
    category: str = "carcass"
    edge_band_long: int = 0    # Number of `length` edges visibly exposed (0, 1, or 2)
    edge_band_short: int = 0   # Number of `width` edges visibly exposed (0, 1, or 2)
    edge_band_optional: bool = False  # True for interior drawer box top edges
    notes: str = ""

    def area_mm2(self) -> int:
        return self.length * self.width * self.qty

    def edge_band_mm(self) -> int:
        return (self.edge_band_long * self.length + self.edge_band_short * self.width) * self.qty


@dataclass
class PartInstance:
    uid: str
    part: Part
    copy_idx: int


@dataclass
class PlacedPart:
    sheet_idx: int
    x: int
    y: int
    w: int            # Extent along X (2400 mm)
    h: int            # Extent along Y (1200 mm)
    rotated: bool     # False: w=length, h=width; True: w=width, h=length
    uid: str
    part: Part


@dataclass
class CutLine:
    orientation: str  # "H" (rip along X, constant Y) or "V" (crosscut along Y, constant X)
    pos: int          # Start coordinate of kerf band [pos, pos + kerf]
    span_start: int
    span_end: int
    stage: int        # 1=primary rip, 2=crosscut, 3=sub-rip, 4=final trim
    label: str = ""


@dataclass
class Offcut:
    x: int
    y: int
    w: int
    h: int


@dataclass
class SheetLayout:
    sheet_idx: int
    sheet_length: int
    sheet_width: int
    thickness: int
    kerf: int
    edge_trim: int
    title: str = ""
    placements: List[PlacedPart] = field(default_factory=list)
    cuts: List[CutLine] = field(default_factory=list)
    offcuts: List[Offcut] = field(default_factory=list)
    shop_steps: List[str] = field(default_factory=list)

    def used_area_mm2(self) -> int:
        return sum(p.w * p.h for p in self.placements)

    def utilization_gross(self) -> float:
        return self.used_area_mm2() / (self.sheet_length * self.sheet_width)

    def utilization_usable(self) -> float:
        uL = self.sheet_length - 2 * self.edge_trim
        uW = self.sheet_width - 2 * self.edge_trim
        return self.used_area_mm2() / (uL * uW)


# =============================================================================
# 2. Exact Locked Part List Generator (58 x 16 mm + 1 x 4 mm = 59 Parts)
# =============================================================================

def generate_locked_parts(p: CabinetParams) -> Tuple[List[Part], List[Part]]:
    """
    Generate exact wooden part lists synchronized with 01-design-and-ergonomics.md.
    Returns (parts_16mm, parts_4mm).
    """
    t = p.thickness
    W_int = p.internal_width      # 968
    bay_w = p.bay_width           # 476
    shelf_w = bay_w - 2           # 474
    fw = p.front_width            # 496
    dh = p.door_height            # 1068
    drw_in_w = p.drawer_inner_width   # 418
    drw_in_l = p.drawer_inner_length  # 558
    plinth_brace_l = (p.side_depth - p.plinth_recess) - 2 * t  # 570 - 32 = 538

    df1_h, df2_h, df3_h = p.drawer_front_heights
    ds1_h, ds2_h, ds3_h = p.drawer_box_heights

    parts_16mm: List[Part] = [
        # Carcass structural panels
        Part("C1", "Outer Side Panels (L/R)", p.carcass_height, p.side_depth, 2, 16, True, "carcass",
             edge_band_long=1, notes="Vertical grain; full carcass depth (620 mm)"),
        Part("C2", "Top & Bottom Carcass Panels", W_int, p.side_depth, 2, 16, True, "carcass",
             edge_band_long=1, notes="Horizontal grain; front edge exposed behind overlay"),
        Part("C3", "Fixed Mid-Shelf (Zone Divider)", W_int, p.side_depth, 1, 16, True, "carcass",
             edge_band_long=1, notes="Separates kid drawers from upper doors (y=920..936)"),
        Part("C4", "Fixed Upper-Top Shelf (Penthouse)", W_int, p.side_depth, 1, 16, True, "carcass",
             edge_band_long=1, notes="Center-supported by D2; forms 320 mm full-width top bay"),
        Part("D1", "Lower Center Vertical Divider", p.lower_clear_h, p.side_depth, 1, 16, True, "divider",
             edge_band_long=1, notes="Splits lower zone into two 476 mm drawer bays"),
        Part("D2", "Upper Center Vertical Divider", p.upper_div_height, p.side_depth, 1, 16, True, "divider",
             edge_band_long=1, notes="Splits upper main bay; eliminates shelf sag"),

        # Adjustable shelves
        Part("S1", "Upper Adjustable Shelves", shelf_w, p.adj_shelf_depth, 2 * p.adj_shelves_per_bay, 16, True, "shelf",
             edge_band_long=1, notes="Grain along 474 mm load span; 2 per upper bay on 5 mm pins"),

        # Wall-anchoring nailers
        Part("N1", "Top Wall-Anchoring Nailer", W_int, p.top_nailer_h, 1, 16, True, "nailer",
             notes="Flush rear under top panel (y=1904..1984); carries anti-tip wall anchors"),
        Part("N2", "Mid Wall-Anchoring Nailers", bay_w, p.mid_nailer_h, 2, 16, True, "nailer",
             notes="Flush rear above C3 in each upper bay (y=936..1006)"),

        # Plinth base
        Part("P1", "Plinth Front & Back Rails", p.width, p.plinth_height, 2, 16, True, "plinth",
             edge_band_long=0, notes="100 mm tall plinth; front recessed 50 mm under carcass"),
        Part("P2", "Plinth Side & Center Stretchers", plinth_brace_l, p.plinth_height, 3, 16, False, "plinth",
             notes="Hidden structural base stretchers; flush with outer sides/back"),

        # Visible fronts (doors + drawer fronts)
        Part("DR1", "Upper Doors (Full Overlay)", dh, fw, 2, 16, True, "door",
             edge_band_long=2, edge_band_short=2, notes="Vertical grain matched across pair; 3x 35mm hinges/door"),
        Part("DF1", f"Bottom Drawer Fronts ({df1_h} mm)", fw, df1_h, 2, 16, True, "drawer_front",
             edge_band_long=2, edge_band_short=2, notes="Horizontal grain; continuous across L/R pair"),
        Part("DF2", f"Middle Drawer Fronts ({df2_h} mm)", fw, df2_h, 2, 16, True, "drawer_front",
             edge_band_long=2, edge_band_short=2, notes="Horizontal grain; continuous across L/R pair"),
        Part("DF3", f"Top Drawer Fronts ({df3_h} mm)", fw, df3_h, 2, 16, True, "drawer_front",
             edge_band_long=2, edge_band_short=2, notes="Horizontal grain; continuous across L/R pair"),

        # Drawer boxes (6 split drawers)
        Part("DS1", f"Bottom Drawer Sides ({ds1_h} mm)", p.drawer_box_length, ds1_h, 4, 16, True, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="4 per strip along 2400 mm"),
        Part("DB1", f"Bottom Drawer Front/Back ({ds1_h} mm)", drw_in_w, ds1_h, 4, 16, False, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="Fits between drawer sides"),
        Part("DS2", f"Middle Drawer Sides ({ds2_h} mm)", p.drawer_box_length, ds2_h, 4, 16, True, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="4 per strip along 2400 mm"),
        Part("DB2", f"Middle Drawer Front/Back ({ds2_h} mm)", drw_in_w, ds2_h, 4, 16, False, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="Fits between drawer sides"),
        Part("DS3", f"Top Drawer Sides ({ds3_h} mm)", p.drawer_box_length, ds3_h, 4, 16, True, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="4 per strip along 2400 mm"),
        Part("DB3", f"Top Drawer Front/Back ({ds3_h} mm)", drw_in_w, ds3_h, 4, 16, False, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="Fits between drawer sides"),
        Part("DM1", "Drawer Bottoms (16 mm Inset)", drw_in_l, drw_in_w, 6, 16, False, "drawer_box",
             notes="Structural 16 mm ply inset inside drawer box; zero sag under toys"),
    ]

    # 4 mm separate back panel (inset 2 mm from outer carcass perimeter)
    parts_4mm: List[Part] = [
        Part("B1", "Back Panel (4 mm Surface-Mounted)", p.carcass_height - 4, p.width - 4, 1, 4, True, "back",
             notes="Separate 4 mm birch ply sheet; glued + stapled/screwed to carcass rear")
    ]

    return parts_16mm, parts_4mm


# =============================================================================
# 3. Strict Guillotine Tree & Uniform-Rip 5-Sheet Planner
# =============================================================================

def build_uniform_rip_plan(
    p: CabinetParams,
    parts_16mm: List[Part],
    parts_4mm: List[Part],
) -> Tuple[List[SheetLayout], SheetLayout]:
    """
    Build the exact, shop-optimized 5-sheet uniform-620mm-rip guillotine plan
    for the locked v2 specification (plus Sheet 6 for the 4 mm back panel).
    Every coordinate is derived parametrically from `p` and `p.kerf` / `p.edge_trim`
    and recorded with explicit guillotine cut lines.
    """
    K = p.kerf
    T = p.edge_trim
    L = p.sheet_length
    W = p.sheet_width
    uL = L - 2 * T
    uW = W - 2 * T

    pmap: Dict[str, Part] = {pt.code: pt for pt in parts_16mm}
    counts: Dict[str, int] = {}

    def make_sheet(idx: int, title: str, thickness: int = 16) -> SheetLayout:
        return SheetLayout(
            sheet_idx=idx, sheet_length=L, sheet_width=W,
            thickness=thickness, kerf=K, edge_trim=T, title=title,
        )

    def place(sheet: SheetLayout, code: str, rx: int, ry: int, rot: bool = False, src: Optional[Dict[str, Part]] = None) -> PlacedPart:
        table = src if src is not None else pmap
        pt = table[code]
        counts[code] = counts.get(code, 0) + 1
        uid = code if pt.qty == 1 else f"{code}-{counts[code]}"
        pw, ph = (pt.width, pt.length) if rot else (pt.length, pt.width)
        pp = PlacedPart(sheet.sheet_idx, T + rx, T + ry, pw, ph, rot, uid, pt)
        sheet.placements.append(pp)
        return pp

    def add_cut(sheet: SheetLayout, orient: str, rpos: int, r0: int, r1: int, stage: int, label: str = ""):
        sheet.cuts.append(CutLine(orient, T + rpos, T + r0, T + r1, stage, label))

    def add_offcut(sheet: SheetLayout, rx: int, ry: int, rw: int, rh: int):
        if rw >= 35 and rh >= 35:
            sheet.offcuts.append(Offcut(T + rx, T + ry, rw, rh))

    D = p.side_depth       # 620
    stripB_y = D + K       # 625
    stripB_h = uW - stripB_y  # 565 (at trim=5, kerf=5) or 575 (at trim=0, kerf=5)

    # -------------------------------------------------------------------------
    # SHEET 1: Side Panel C1-1, Shelf S1-1, Upper Doors DR1-1 & DR1-2, DB2-1
    # -------------------------------------------------------------------------
    s1 = make_sheet(0, "Sheet 1 (16 mm) — Side C1-1, Upper Doors DR1, Shelf S1-1")
    add_cut(s1, "H", D, 0, uL, 1, f"Primary Rip @ {D} mm")
    # Strip A (y=0..620): C1-1 + S1-1
    c1_l = pmap["C1"].length
    s1_l, s1_w = pmap["S1"].length, pmap["S1"].width
    place(s1, "C1", 0, 0)
    add_cut(s1, "V", c1_l, 0, D, 2, f"Crosscut C1-1 @ {c1_l}")
    sx = c1_l + K
    place(s1, "S1", sx, 0)
    if sx + s1_l < uL:
        add_cut(s1, "V", sx + s1_l, 0, D, 3, f"Trim S1-1 L @ {s1_l}")
    if s1_w < D:
        add_cut(s1, "H", s1_w, sx, sx + s1_l, 4, f"Trim S1-1 W @ {s1_w}")
        add_offcut(s1, sx, s1_w + K, s1_l, D - s1_w - K)
    # Strip B (y=625..uW): DR1-1, DR1-2, DB2-1 (rotated)
    dr_l, dr_w = pmap["DR1"].length, pmap["DR1"].width
    place(s1, "DR1", 0, stripB_y)
    add_cut(s1, "V", dr_l, stripB_y, uW, 2, f"Crosscut DR1-1 @ {dr_l}")
    place(s1, "DR1", dr_l + K, stripB_y)
    dr2_end = 2 * dr_l + K
    add_cut(s1, "V", dr2_end, stripB_y, uW, 2, f"Crosscut DR1-2 @ {dr_l}")
    add_cut(s1, "H", stripB_y + dr_w, 0, dr2_end, 3, f"Sub-rip doors to {dr_w} mm")
    add_offcut(s1, 0, stripB_y + dr_w + K, dr2_end, uW - (stripB_y + dr_w + K))
    # Right block of Strip B: DB2-1 rotated (220 x 418)
    rx = dr2_end + K
    db2_h, db2_l = pmap["DB2"].width, pmap["DB2"].length
    place(s1, "DB2", rx, stripB_y, rot=True)
    if rx + db2_h < uL:
        add_cut(s1, "V", rx + db2_h, stripB_y, uW, 3, f"Trim DB2-1 @ {db2_h}")
    add_cut(s1, "H", stripB_y + db2_l, rx, rx + db2_h, 4, f"Trim DB2-1 @ {db2_l}")
    add_offcut(s1, rx, stripB_y + db2_l + K, db2_h, uW - (stripB_y + db2_l + K))
    s1.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Primary Rip**: Rip full length at **{D} mm** → Strip A ({D} mm) & Strip B ({stripB_h} mm).",
        f"**Strip A ({D} mm)**: Crosscut **C1-1** at `{c1_l} mm`; trim end offcut to **S1-1** (`{s1_l} × {s1_w} mm`, grain along {s1_l}).",
        f"**Strip B ({stripB_h} mm)**: Crosscut two `{dr_l} mm` blocks (or one `{dr2_end} mm` pair), rip to `{dr_w} mm` wide → **DR1-1 & DR1-2** (vertical grain matched!); trim right block (`{uL - rx} × {stripB_h} mm`) to **DB2-1** (`{db2_l} × {db2_h} mm`).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 2: Side Panel C1-2, Shelf S1-2, 5x Drawer Bottoms DM1, DB1-1
    # -------------------------------------------------------------------------
    s2 = make_sheet(1, "Sheet 2 (16 mm) — Side C1-2, Shelf S1-2, 5× Drawer Bottoms DM1")
    add_cut(s2, "H", D, 0, uL, 1, f"Primary Rip @ {D} mm")
    # Strip A: C1-2 + S1-2
    place(s2, "C1", 0, 0)
    add_cut(s2, "V", c1_l, 0, D, 2, f"Crosscut C1-2 @ {c1_l}")
    place(s2, "S1", sx, 0)
    if sx + s1_l < uL:
        add_cut(s2, "V", sx + s1_l, 0, D, 3, f"Trim S1-2 L @ {s1_l}")
    if s1_w < D:
        add_cut(s2, "H", s1_w, sx, sx + s1_l, 4, f"Trim S1-2 W @ {s1_w}")
        add_offcut(s2, sx, s1_w + K, s1_l, D - s1_w - K)
    # Strip B: 5x DM1 (rotated 418 x 558) + DB1-1 (rotated 240 x 418)
    dm_w = pmap["DM1"].width   # 418 along X
    dm_l = pmap["DM1"].length  # 558 along Y
    x = 0
    for i in range(5):
        place(s2, "DM1", x, stripB_y, rot=True)
        add_cut(s2, "V", x + dm_w, stripB_y, uW, 2, f"Crosscut DM1-{i+1} @ {dm_w}")
        x += dm_w + K
    # Sub-rip the 5x DM1 block at dm_l if < stripB_h
    dm_block_w = 5 * dm_w + 4 * K
    if dm_l < stripB_h:
        add_cut(s2, "H", stripB_y + dm_l, 0, dm_block_w, 3, f"Trim DM1 to {dm_l} mm")
    # DB1-1 rotated (240 x 418)
    db1_h, db1_l = pmap["DB1"].width, pmap["DB1"].length
    place(s2, "DB1", x, stripB_y, rot=True)
    if x + db1_h < uL:
        add_cut(s2, "V", x + db1_h, stripB_y, uW, 3, f"Trim DB1-1 @ {db1_h}")
    add_cut(s2, "H", stripB_y + db1_l, x, x + db1_h, 4, f"Trim DB1-1 @ {db1_l}")
    add_offcut(s2, x, stripB_y + db1_l + K, db1_h, uW - (stripB_y + db1_l + K))
    s2.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Primary Rip**: Rip full length at **{D} mm** → Strip A ({D} mm) & Strip B ({stripB_h} mm).",
        f"**Strip A ({D} mm)**: Crosscut **C1-2** at `{c1_l} mm`; trim end offcut to **S1-2** (`{s1_l} × {s1_w} mm`).",
        f"**Strip B ({stripB_h} mm)**: Crosscut five `{dm_w} mm` pieces, trim to `{dm_l} mm` → **DM1-1 through DM1-5**; trim remaining `{uL - x} × {stripB_h} mm` end block to **DB1-1** (`{db1_l} × {db1_h} mm`).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 3: Top/Bottom C2-1/C2-2, DM1-6, S1-3/S1-4, DF1-1/DF1-2, DB1 x3, DB2-2
    # -------------------------------------------------------------------------
    s3 = make_sheet(2, "Sheet 3 (16 mm) — Top/Bottom C2, Shelves S1-3/4, Bottom Fronts DF1")
    add_cut(s3, "H", D, 0, uL, 1, f"Primary Rip @ {D} mm")
    c2_l = pmap["C2"].length  # 968
    place(s3, "C2", 0, 0)
    add_cut(s3, "V", c2_l, 0, D, 2, f"Crosscut C2-1 @ {c2_l}")
    place(s3, "C2", c2_l + K, 0)
    c2_end = 2 * c2_l + K
    add_cut(s3, "V", c2_end, 0, D, 2, f"Crosscut C2-2 @ {c2_l}")
    # DM1-6 rotated (418 x 558) at right of Strip A
    dm6_x = c2_end + K
    place(s3, "DM1", dm6_x, 0, rot=True)
    if dm6_x + dm_w < uL:
        add_cut(s3, "V", dm6_x + dm_w, 0, D, 3, f"Trim DM1-6 @ {dm_w}")
    add_cut(s3, "H", dm_l, dm6_x, dm6_x + dm_w, 4, f"Trim DM1-6 @ {dm_l}")
    add_offcut(s3, dm6_x, dm_l + K, dm_w, D - dm_l - K)
    # Strip B: S1-3, S1-4, then right block sub-ripped into DF1 (320) + DB1/DB2 (240)
    place(s3, "S1", 0, stripB_y)
    add_cut(s3, "V", s1_l, stripB_y, uW, 2, f"Crosscut S1-3 @ {s1_l}")
    place(s3, "S1", s1_l + K, stripB_y)
    s1_end = 2 * s1_l + K
    add_cut(s3, "V", s1_end, stripB_y, uW, 2, f"Crosscut S1-4 @ {s1_l}")
    if s1_w < stripB_h:
        add_cut(s3, "H", stripB_y + s1_w, 0, s1_end, 3)
    # Right block of Strip B: x = s1_end + K .. uL
    bx = s1_end + K
    df1_l, df1_h = pmap["DF1"].length, pmap["DF1"].width  # 496 x 320
    add_cut(s3, "H", stripB_y + df1_h, bx, uL, 3, f"Sub-rip DF1 @ {df1_h} mm")
    place(s3, "DF1", bx, stripB_y)
    add_cut(s3, "V", bx + df1_l, stripB_y, stripB_y + df1_h, 4)
    place(s3, "DF1", bx + df1_l + K, stripB_y)
    df1_end = bx + 2 * df1_l + K
    add_cut(s3, "V", df1_end, stripB_y, stripB_y + df1_h, 4)
    # DB1-2 right of DF1-2 (418 x 240 inside 430 x 320)
    place(s3, "DB1", df1_end + K, stripB_y)
    add_cut(s3, "H", stripB_y + db1_h, df1_end + K, uL, 4)
    add_offcut(s3, df1_end + K, stripB_y + db1_h + K, uL - (df1_end + K), df1_h - db1_h - K)
    # Top sub-strip of right block: y = stripB_y + df1_h + K (height = 240..250)
    ty = stripB_y + df1_h + K
    place(s3, "DB1", bx, ty)
    add_cut(s3, "V", bx + db1_l, ty, uW, 4)
    place(s3, "DB1", bx + db1_l + K, ty)
    add_cut(s3, "V", bx + 2 * db1_l + K, ty, uW, 4)
    db2_x = bx + 2 * (db1_l + K)
    place(s3, "DB2", db2_x, ty)
    if db2_x + db2_l < uL:
        add_cut(s3, "V", db2_x + db2_l, ty, uW, 4)
        add_offcut(s3, db2_x + db2_l + K, ty, uL - (db2_x + db2_l + K), uW - ty)
    s3.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Primary Rip**: Rip full length at **{D} mm** → Strip A ({D} mm) & Strip B ({stripB_h} mm).",
        f"**Strip A ({D} mm)**: Crosscut **C2-1** (`{c2_l} mm`) & **C2-2** (`{c2_l} mm`); trim right block to **DM1-6** (`{dm_w} × {dm_l} mm`).",
        f"**Strip B ({stripB_h} mm)**: Crosscut **S1-3** & **S1-4** (`{s1_l} × {s1_w} mm`); sub-rip remaining `{uL - bx} mm` block into `{df1_h} mm` (**DF1-1, DF1-2** grain-matched + **DB1-2**) and `{uW - ty} mm` (**DB1-3, DB1-4, DB2-2**).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 4: Fixed Shelves C3 & C4, DB2-3, DB3-1/2, 4x DS3 (180), DF2/DF3, P1 x2
    # -------------------------------------------------------------------------
    s4 = make_sheet(3, "Sheet 4 (16 mm) — Fixed Shelves C3/C4, Mid/Top Fronts DF2/DF3, DS3, Plinth P1")
    add_cut(s4, "H", D, 0, uL, 1, f"Primary Rip @ {D} mm")
    place(s4, "C3", 0, 0)
    add_cut(s4, "V", c2_l, 0, D, 2, f"Crosscut C3 @ {c2_l}")
    place(s4, "C4", c2_l + K, 0)
    add_cut(s4, "V", c2_end, 0, D, 2, f"Crosscut C4 @ {c2_l}")
    # Right block of Strip A: DB2-3 (418x220), DB3-1 (418x180), DB3-2 (418x180)
    rx4 = c2_end + K
    db3_l, db3_h = pmap["DB3"].length, pmap["DB3"].width  # 418 x 180
    place(s4, "DB2", rx4, 0)
    add_cut(s4, "H", db2_h, rx4, uL, 3)
    place(s4, "DB3", rx4, db2_h + K)
    add_cut(s4, "H", db2_h + K + db3_h, rx4, uL, 3)
    place(s4, "DB3", rx4, db2_h + 2 * K + db3_h)
    if rx4 + db2_l < uL:
        add_cut(s4, "V", rx4 + db2_l, 0, D, 4)
    # Strip B (y=625..uW):
    # Sub-rip 1: DS3 (180 mm) -> 4x DS3 (590 x 180)
    ds3_l, ds3_h = pmap["DS3"].length, pmap["DS3"].width
    add_cut(s4, "H", stripB_y + ds3_h, 0, uL, 2, f"Sub-rip DS3 @ {ds3_h} mm")
    for i in range(4):
        place(s4, "DS3", i * (ds3_l + K), stripB_y)
        if i < 3 or (i + 1) * ds3_l + i * K < uL:
            add_cut(s4, "V", i * (ds3_l + K) + ds3_l, stripB_y, stripB_y + ds3_h, 3)
    # Sub-rip 2: DF2/DF3 strip (270 mm) -> DF2-1, DF2-2, DF3-1, DF3-2
    y_df = stripB_y + ds3_h + K
    df2_l, df2_h = pmap["DF2"].length, pmap["DF2"].width  # 496 x 270
    df3_l, df3_h = pmap["DF3"].length, pmap["DF3"].width  # 496 x 230
    add_cut(s4, "H", y_df + df2_h, 0, uL, 2, f"Sub-rip DF2/DF3 @ {df2_h} mm")
    place(s4, "DF2", 0, y_df)
    add_cut(s4, "V", df2_l, y_df, y_df + df2_h, 3)
    place(s4, "DF2", df2_l + K, y_df)
    x_df3 = 2 * (df2_l + K)
    add_cut(s4, "V", x_df3 - K, y_df, y_df + df2_h, 3)
    place(s4, "DF3", x_df3, y_df)
    add_cut(s4, "V", x_df3 + df3_l, y_df, y_df + df2_h, 3)
    place(s4, "DF3", x_df3 + df3_l + K, y_df)
    df3_end = x_df3 + 2 * df3_l + K
    add_cut(s4, "V", df3_end, y_df, y_df + df2_h, 3)
    add_cut(s4, "H", y_df + df3_h, x_df3, df3_end, 4, f"Trim DF3 to {df3_h} mm")
    add_offcut(s4, df3_end + K, y_df, uL - (df3_end + K), df2_h)
    # Sub-rip 3: P1 (100 mm) -> P1-1, P1-2 (1000 x 100)
    y_p1 = y_df + df2_h + K
    p1_l, p1_h = pmap["P1"].length, pmap["P1"].width  # 1000 x 100
    place(s4, "P1", 0, y_p1)
    add_cut(s4, "V", p1_l, y_p1, uW, 3)
    place(s4, "P1", p1_l + K, y_p1)
    p1_end = 2 * p1_l + K
    add_cut(s4, "V", p1_end, y_p1, uW, 3)
    add_offcut(s4, p1_end + K, y_p1, uL - (p1_end + K), uW - y_p1)
    s4.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Primary Rip**: Rip full length at **{D} mm** → Strip A ({D} mm) & Strip B ({stripB_h} mm).",
        f"**Strip A ({D} mm)**: Crosscut **C3** & **C4** (`{c2_l} mm` each); sub-rip remaining `{uL - rx4} mm` end block into **DB2-3** (`220`), **DB3-1** (`180`), and **DB3-2** (`180`), trimmed to `{db2_l} mm`.",
        f"**Strip B ({stripB_h} mm)**: Sub-rip into three full-length strips: `{ds3_h} mm` (**4× DS3** at `{ds3_l} mm`), `{df2_h} mm` (**DF2-1, DF2-2** grain-matched + **DF3-1, DF3-2** trimmed to `{df3_h} mm`), and `{uW - y_p1} mm` trimmed to `{p1_h} mm` (**P1-1, P1-2** at `{p1_l} mm`).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 5: Dividers D1 & D2, DB2-4, DB3-3/4, P2 x3, 4x DS1, 4x DS2, N1, N2 x2
    # -------------------------------------------------------------------------
    s5 = make_sheet(4, "Sheet 5 (16 mm) — Dividers D1/D2, DS1/DS2 Sides, Nailers N1/N2, Plinth P2")
    add_cut(s5, "H", D, 0, uL, 1, f"Primary Rip @ {D} mm")
    d1_l = pmap["D1"].length  # 804
    d2_l = pmap["D2"].length  # 712
    place(s5, "D1", 0, 0)
    add_cut(s5, "V", d1_l, 0, D, 2, f"Crosscut D1 @ {d1_l}")
    place(s5, "D2", d1_l + K, 0)
    d2_end = d1_l + K + d2_l
    add_cut(s5, "V", d2_end, 0, D, 2, f"Crosscut D2 @ {d2_l}")
    # Right block of Strip A: x = d2_end + K .. uL
    rx5 = d2_end + K
    # Col 1 (width 418): DB2-4, DB3-3, DB3-4
    place(s5, "DB2", rx5, 0)
    add_cut(s5, "V", rx5 + db2_l, 0, D, 3)
    add_cut(s5, "H", db2_h, rx5, rx5 + db2_l, 4)
    place(s5, "DB3", rx5, db2_h + K)
    add_cut(s5, "H", db2_h + K + db3_h, rx5, rx5 + db2_l, 4)
    place(s5, "DB3", rx5, db2_h + 2 * K + db3_h)
    # Col 2: 3x P2 rotated (100 x 538)
    col2 = rx5 + db2_l + K
    p2_h, p2_l = pmap["P2"].width, pmap["P2"].length  # 100 along X, 538 along Y
    for i in range(3):
        px = col2 + i * (p2_h + K)
        place(s5, "P2", px, 0, rot=True)
        add_cut(s5, "V", px + p2_h, 0, D, 4)
    p2_end = col2 + 3 * p2_h + 2 * K
    add_cut(s5, "H", p2_l, col2, p2_end, 4)
    add_offcut(s5, p2_end + K, 0, uL - (p2_end + K), D)
    add_offcut(s5, col2, p2_l + K, p2_end - col2, D - p2_l - K)
    # Strip B (y=625..uW):
    # Sub-rip 1: DS1 (240 mm) -> 4x DS1 (590 x 240)
    ds1_l, ds1_h = pmap["DS1"].length, pmap["DS1"].width
    add_cut(s5, "H", stripB_y + ds1_h, 0, uL, 2, f"Sub-rip DS1 @ {ds1_h} mm")
    for i in range(4):
        place(s5, "DS1", i * (ds1_l + K), stripB_y)
        if i < 3 or (i + 1) * ds1_l + i * K < uL:
            add_cut(s5, "V", i * (ds1_l + K) + ds1_l, stripB_y, stripB_y + ds1_h, 3)
    # Sub-rip 2: DS2 (220 mm) -> 4x DS2 (590 x 220)
    y_ds2 = stripB_y + ds1_h + K
    ds2_l, ds2_h = pmap["DS2"].length, pmap["DS2"].width
    add_cut(s5, "H", y_ds2 + ds2_h, 0, uL, 2, f"Sub-rip DS2 @ {ds2_h} mm")
    for i in range(4):
        place(s5, "DS2", i * (ds2_l + K), y_ds2)
        if i < 3 or (i + 1) * ds2_l + i * K < uL:
            add_cut(s5, "V", i * (ds2_l + K) + ds2_l, y_ds2, y_ds2 + ds2_h, 3)
    # Sub-rip 3: Nailers strip (y_n .. uW, height 95 mm) -> N1 (968x80), N2-1 (476x70), N2-2 (476x70)
    y_n = y_ds2 + ds2_h + K
    n1_l, n1_h = pmap["N1"].length, pmap["N1"].width
    n2_l, n2_h = pmap["N2"].length, pmap["N2"].width
    place(s5, "N1", 0, y_n)
    add_cut(s5, "V", n1_l, y_n, uW, 3)
    if y_n + n1_h < uW:
        add_cut(s5, "H", y_n + n1_h, 0, n1_l, 4)
    x_n2 = n1_l + K
    place(s5, "N2", x_n2, y_n)
    add_cut(s5, "V", x_n2 + n2_l, y_n, uW, 3)
    place(s5, "N2", x_n2 + n2_l + K, y_n)
    n2_end = x_n2 + 2 * n2_l + K
    add_cut(s5, "V", n2_end, y_n, uW, 3)
    add_cut(s5, "H", y_n + n2_h, x_n2, n2_end, 4)
    add_offcut(s5, n2_end + K, y_n, uL - (n2_end + K), uW - y_n)
    s5.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Primary Rip**: Rip full length at **{D} mm** → Strip A ({D} mm) & Strip B ({stripB_h} mm).",
        f"**Strip A ({D} mm)**: Crosscut **D1** (`{d1_l} mm`) & **D2** (`{d2_l} mm`); crosscut `{db2_l} mm` from remaining `{uL - rx5} mm` block and sub-rip into **DB2-4** (`220`), **DB3-3** (`180`), **DB3-4** (`180`); rip remaining `{uL - col2} × {D} mm` piece into three `{p2_h} mm` strips trimmed to `{p2_l} mm` → **P2-1, P2-2, P2-3**.",
        f"**Strip B ({stripB_h} mm)**: Sub-rip into `{ds1_h} mm` (**4× DS1** at `{ds1_l} mm`), `{ds2_h} mm` (**4× DS2** at `{ds2_l} mm`), and remaining `{uW - y_n} mm` strip → **N1** (`{n1_l} × {n1_h} mm`) + **N2-1, N2-2** (`{n2_l} × {n2_h} mm`).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 6 (4 mm Birch Plywood): Back Panel B1 (1896 x 996 mm)
    # -------------------------------------------------------------------------
    s6 = make_sheet(5, "Sheet 6 (4 mm Plywood) — Surface-Mounted Back Panel B1", thickness=4)
    bmap = {pt.code: pt for pt in parts_4mm}
    b1 = bmap["B1"]
    place(s6, "B1", 0, 0, rot=False, src=bmap)
    add_cut(s6, "H", b1.width, 0, uL, 1, f"Rip B1 width @ {b1.width} mm")
    add_cut(s6, "V", b1.length, 0, b1.width, 2, f"Crosscut B1 length @ {b1.length} mm")
    add_offcut(s6, 0, b1.width + K, uL, uW - (b1.width + K))
    add_offcut(s6, b1.length + K, 0, uL - (b1.length + K), b1.width)
    s6.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Rip**: Rip full length at **{b1.width} mm** (leaves a clean `{uL} × {uW - b1.width - K} mm` offcut strip).",
        f"**Crosscut**: Crosscut at **{b1.length} mm** → **B1** (`{b1.length} × {b1.width} × 4 mm`), leaving a `{uL - b1.length - K} × {b1.width} mm` spare panel.",
    ]

    sheets_16mm = [s1, s2, s3, s4, s5]
    return sheets_16mm, s6


# =============================================================================
# 4. General Parametric 2D Guillotine Packer (for Sensitivity Analysis)
# =============================================================================

@dataclass
class FreeRect:
    x: int
    y: int
    w: int
    h: int
    depth: int = 0


def pack_guillotine_general(
    parts: List[Part],
    sheet_L: int = 2400,
    sheet_W: int = 1200,
    kerf: int = 5,
    edge_trim: int = 0,
    restarts: int = 120,
    seed: int = 42,
) -> List[SheetLayout]:
    """General multi-restart 2D guillotine cutting-stock optimizer for sensitivity testing."""
    instances = [
        PartInstance(f"{pt.code}" if pt.qty == 1 else f"{pt.code}-{i}", pt, i)
        for pt in parts for i in range(1, pt.qty + 1)
    ]
    uL = sheet_L - 2 * edge_trim
    uW = sheet_W - 2 * edge_trim

    def run_once(order: List[PartInstance], rule: str) -> List[SheetLayout]:
        sheets: List[SheetLayout] = []
        srects: List[List[FreeRect]] = []
        for inst in order:
            L, W = inst.part.length, inst.part.width
            orients = [(L, W, False)] if (inst.part.grain_locked or L == W) else [(L, W, False), (W, L, True)]
            orients = [o for o in orients if o[0] <= uL and o[1] <= uW]
            if not orients:
                raise ValueError(f"Part {inst.uid} exceeds sheet usable area")
            best = None
            for si, rects in enumerate(srects):
                for ri, r in enumerate(rects):
                    for pw, ph, rot in orients:
                        if pw <= r.w and ph <= r.h:
                            rw, rh = r.w - pw, r.h - ph
                            sc = (si, 0 if rh == 0 else 1, min(rw, rh), max(rw, rh))
                            if best is None or sc < best[0]:
                                best = (sc, si, ri, pw, ph, rot)
            if best is None:
                si = len(sheets)
                sheets.append(SheetLayout(si, sheet_L, sheet_W, 16, kerf, edge_trim))
                srects.append([FreeRect(edge_trim, edge_trim, uL, uW, 0)])
                ri = 0
                pw, ph, rot = max(orients, key=lambda o: (o[0], -o[1]))
            else:
                _, si, ri, pw, ph, rot = best
            r = srects[si].pop(ri)
            sheets[si].placements.append(PlacedPart(si, r.x, r.y, pw, ph, rot, inst.uid, inst.part))
            rem_x = r.w - pw - kerf
            rem_y = r.h - ph - kerf
            cut_h = True if rule == "rip_first" else (rem_x <= rem_y)
            if r.depth == 0 and pw > 1200:
                cut_h = True
            if cut_h:
                if rem_y > 0:
                    srects[si].append(FreeRect(r.x, r.y + ph + kerf, r.w, rem_y, r.depth + 1))
                if rem_x > 0:
                    srects[si].append(FreeRect(r.x + pw + kerf, r.y, rem_x, ph, r.depth + 2))
            else:
                if rem_x > 0:
                    srects[si].append(FreeRect(r.x + pw + kerf, r.y, rem_x, r.h, r.depth + 1))
                if rem_y > 0:
                    srects[si].append(FreeRect(r.x, r.y + ph + kerf, pw, rem_y, r.depth + 2))
        return sheets

    rng = random.Random(seed)
    orders = [
        sorted(instances, key=lambda x: (max(x.part.length, x.part.width), x.part.length * x.part.width), reverse=True),
        sorted(instances, key=lambda x: (x.part.width, x.part.length), reverse=True),
        sorted(instances, key=lambda x: x.part.length * x.part.width, reverse=True),
    ]
    for _ in range(restarts):
        orders.append(sorted(instances, key=lambda x: x.part.length * x.part.width * rng.uniform(0.65, 1.35), reverse=True))

    best_sheets = None
    best_sc = None
    for o in orders:
        for rule in ("rip_first", "shorter_leftover"):
            sh = run_once(o, rule)
            sc = (len(sh), -sh[-1].used_area_mm2() if len(sh) > 1 else 0)
            if best_sc is None or sc < best_sc:
                best_sc = sc
                best_sheets = sh
    assert best_sheets is not None
    return best_sheets


# =============================================================================
# 5. Independent Geometric, Kerf, Grain & Guillotine Verifier
# =============================================================================

def verify_sheets(
    sheets: List[SheetLayout],
    expected_parts: List[Part],
    kerf: int = 5,
    edge_trim: int = 5,
    sheet_L: int = 2400,
    sheet_W: int = 1200,
) -> Dict[str, object]:
    """
    Independently verify:
      1. Exact part completeness (no missing/extra parts, exact dimensions).
      2. Strict sheet bounds including factory edge_trim on all 4 sides.
      3. Strict grain-lock compliance.
      4. Zero overlap AND >= kerf gap between every pair of placed parts.
      5. No recorded guillotine cut line crosses through any placed part.
    """
    expected = {pt.code: pt.qty for pt in expected_parts}
    found = {pt.code: 0 for pt in expected_parts}
    min_gap_observed = 10**9
    total_placed = 0

    for sh in sheets:
        for pp in sh.placements:
            total_placed += 1
            found[pp.part.code] = found.get(pp.part.code, 0) + 1

            # Bounds check
            if pp.x < edge_trim or pp.y < edge_trim:
                raise AssertionError(f"Sheet {sh.sheet_idx+1} {pp.uid}: violates trim ({pp.x}, {pp.y} < {edge_trim})")
            if pp.x + pp.w > sheet_L - edge_trim or pp.y + pp.h > sheet_W - edge_trim:
                raise AssertionError(
                    f"Sheet {sh.sheet_idx+1} {pp.uid}: out of bounds "
                    f"({pp.x + pp.w} > {sheet_L - edge_trim} or {pp.y + pp.h} > {sheet_W - edge_trim})"
                )

            # Grain lock check
            if pp.part.grain_locked and pp.rotated:
                raise AssertionError(f"Sheet {sh.sheet_idx+1} {pp.uid}: grain-locked part rotated!")
            exp_dim = (pp.part.width, pp.part.length) if pp.rotated else (pp.part.length, pp.part.width)
            if (pp.w, pp.h) != exp_dim:
                raise AssertionError(f"Sheet {sh.sheet_idx+1} {pp.uid}: dim mismatch {(pp.w, pp.h)} vs {exp_dim}")

        # Pairwise separation >= kerf
        n = len(sh.placements)
        for i in range(n):
            a = sh.placements[i]
            for j in range(i + 1, n):
                b = sh.placements[j]
                gx = max(b.x - (a.x + a.w), a.x - (b.x + b.w))
                gy = max(b.y - (a.y + a.h), a.y - (b.y + b.h))
                sep = max(gx, gy)
                if sep < kerf:
                    raise AssertionError(
                        f"KERF VIOLATION Sheet {sh.sheet_idx+1}: {a.uid} & {b.uid} gap={sep} mm < {kerf} mm"
                    )
                if sep < min_gap_observed:
                    min_gap_observed = sep

        # Cutline clearance check: no cut kerf band intersects any placed part interior
        for c in sh.cuts:
            for pp in sh.placements:
                if c.orientation == "H":
                    # Cut occupies x in [span_start, span_end], y in [pos, pos + kerf]
                    overlap_x = (pp.x < c.span_end) and (pp.x + pp.w > c.span_start)
                    overlap_y = (pp.y < c.pos + kerf) and (pp.y + pp.h > c.pos)
                    if overlap_x and overlap_y:
                        raise AssertionError(f"Sheet {sh.sheet_idx+1}: H-cut at y={c.pos} slices {pp.uid}!")
                else:
                    overlap_x = (pp.x < c.pos + kerf) and (pp.x + pp.w > c.pos)
                    overlap_y = (pp.y < c.span_end) and (pp.y + pp.h > c.span_start)
                    if overlap_x and overlap_y:
                        raise AssertionError(f"Sheet {sh.sheet_idx+1}: V-cut at x={c.pos} slices {pp.uid}!")

    if found != expected:
        raise AssertionError(f"Part count mismatch! Expected {expected}, found {found}")

    part_area = sum(pt.area_mm2() for pt in expected_parts)
    gross_area = len(sheets) * sheet_L * sheet_W
    usable_area = len(sheets) * (sheet_L - 2 * edge_trim) * (sheet_W - 2 * edge_trim)

    return {
        "sheets": len(sheets),
        "total_parts": total_placed,
        "part_area_m2": part_area / 1e6,
        "gross_area_m2": gross_area / 1e6,
        "usable_area_m2": usable_area / 1e6,
        "util_gross_pct": 100.0 * part_area / gross_area,
        "util_usable_pct": 100.0 * part_area / usable_area,
        "waste_gross_pct": 100.0 * (1.0 - part_area / gross_area),
        "min_gap_mm": min_gap_observed if total_placed > 1 else None,
        "verified": True,
    }


def compute_edge_banding(parts_16mm: List[Part]) -> Dict[str, float]:
    """Compute exposed edge-banding linear meters (required vs optional drawer-box tops)."""
    req_mm = sum(pt.edge_band_mm() for pt in parts_16mm if not pt.edge_band_optional)
    opt_mm = sum(pt.edge_band_mm() for pt in parts_16mm if pt.edge_band_optional)
    return {
        "required_m": req_mm / 1000.0,
        "optional_drawer_tops_m": opt_mm / 1000.0,
        "total_m": (req_mm + opt_mm) / 1000.0,
        "recommended_order_m": ((req_mm + opt_mm) / 1000.0) * 1.15,
    }


# =============================================================================
# 6. SVG Generator 1: cabinet-elevation.svg
# =============================================================================

def generate_cabinet_elevation_svg(p: CabinetParams, out_path: str) -> None:
    """
    Generate a clean, well-labeled technical drawing with 3 aligned orthographic views:
      1. Front Elevation (closed doors/drawers, reveals, handles, 3yo reach line)
      2. Front Internal Cutaway (bays, fixed/adjustable shelves, nailers, drawer boxes)
      3. Side Section View (624 mm carcass + fronts, 600 mm slide + 30 mm gap, plinth, wall anchors)
    Scale: 1 mm = 0.25 px (so 2000 mm H = 500 px, 1000 mm W = 250 px, 642 mm D = 160.5 px).
    """
    S = 0.25  # px per mm
    W_svg, H_svg = 1280, 780
    floor_y = 655.0  # y coordinate of floor (0 mm), leaving clean headroom above sy(2000)=155

    def sy(mm_from_floor: float) -> float:
        return floor_y - mm_from_floor * S

    # Horizontal origins for the 3 views
    x_front = 130.0
    x_cut = 525.0
    x_side = 945.0  # Front face of overlay doors at x_side, wall at x_side + overall_depth*S

    parts: List[str] = []
    parts.append(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_svg} {H_svg}" width="{W_svg}" height="{H_svg}">
  <defs>
    <style>
      .bg {{ fill: #FAFAF8; }}
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 20px; font-weight: 700; fill: #1F2937; }}
      .subtitle {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 12px; fill: #4B5563; }}
      .vtitle {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 13.5px; font-weight: 700; fill: #111827; }}
      .lbl {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10.5px; fill: #1F2937; }}
      .lbl-bold {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10.5px; font-weight: 700; fill: #111827; }}
      .lbl-sm {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 9.2px; fill: #374151; }}
      .dim-txt {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10px; font-weight: 600; fill: #1D4ED8; }}
      .dim-line {{ stroke: #1D4ED8; stroke-width: 1; fill: none; }}
      .ext-line {{ stroke: #93C5FD; stroke-width: 0.8; stroke-dasharray: 2,2; fill: none; }}
      .ply {{ fill: #EED9B7; stroke: #7C5A34; stroke-width: 1.1; }}
      .ply-cut {{ fill: #DFC092; stroke: #6B4A26; stroke-width: 1.1; }}
      .door {{ fill: #F4E7CE; stroke: #6B4A26; stroke-width: 1.2; }}
      .drawer-front {{ fill: #FCE9C8; stroke: #92400E; stroke-width: 1.2; }}
      .drawer-box {{ fill: #FEF3C7; fill-opacity: 0.72; stroke: #B45309; stroke-width: 1; stroke-dasharray: 3,2; }}
      .plinth {{ fill: #C9A97E; stroke: #6B4A26; stroke-width: 1.1; }}
      .nailer {{ fill: #FCA5A5; stroke: #B91C1C; stroke-width: 1.1; }}
      .back4 {{ fill: #9CA3AF; stroke: #4B5563; stroke-width: 0.9; }}
      .shelf-adj {{ fill: #E5CFA8; stroke: #7C5A34; stroke-width: 1; stroke-dasharray: 4,2; }}
      .kid-zone {{ fill: #FEF3C7; fill-opacity: 0.35; }}
      .adult-zone {{ fill: #DBEAFE; fill-opacity: 0.30; }}
      .slide {{ fill: #4B5563; stroke: #1F2937; stroke-width: 0.8; }}
      .wall {{ fill: #E5E7EB; stroke: #6B7280; stroke-width: 1; }}
      .floor {{ stroke: #374151; stroke-width: 2; }}
    </style>
    <marker id="arr-s" viewBox="0 0 8 8" refX="0" refY="4" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M8,1 L0,4 L8,7 Z" fill="#1D4ED8"/>
    </marker>
    <marker id="arr-e" viewBox="0 0 8 8" refX="8" refY="4" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,1 L8,4 L0,7 Z" fill="#1D4ED8"/>
    </marker>
    <marker id="arr-red" viewBox="0 0 8 8" refX="8" refY="4" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,1 L8,4 L0,7 Z" fill="#B91C1C"/>
    </marker>
    <pattern id="wallHatch" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="8" stroke="#9CA3AF" stroke-width="1"/>
    </pattern>
  </defs>

  <rect x="0" y="0" width="{W_svg}" height="{H_svg}" class="bg"/>
  <text x="36" y="38" class="title">16 mm Birch Plywood Kid-Friendly Storage Cabinet — Technical Elevation &amp; Section</text>
  <text x="36" y="57" class="subtitle">Locked Dimensions: 2000 mm H × 1000 mm W × 624 mm Carcass D (642 mm Overall incl. 16 mm Overlay Fronts + 2 mm Bumpers) | 4 mm Surface-Mounted Back | 600 mm Drawer Rails</text>
''')

    def dim_v(x: float, y_mm1: float, y_mm2: float, text: str, offset_x: float = 0, ext_to_x: Optional[float] = None):
        y1, y2 = sy(y_mm1), sy(y_mm2)
        if ext_to_x is not None:
            parts.append(f'  <line x1="{ext_to_x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y1:.1f}" class="ext-line"/>')
            parts.append(f'  <line x1="{ext_to_x:.1f}" y1="{y2:.1f}" x2="{x:.1f}" y2="{y2:.1f}" class="ext-line"/>')
        parts.append(f'  <line x1="{x:.1f}" y1="{y1:.1f}" x2="{x:.1f}" y2="{y2:.1f}" class="dim-line" marker-start="url(#arr-s)" marker-end="url(#arr-e)"/>')
        ym = (y1 + y2) / 2.0
        parts.append(f'  <text x="{x + offset_x:.1f}" y="{ym + 3.5:.1f}" text-anchor="middle" transform="rotate(-90 {x + offset_x:.1f} {ym:.1f})" class="dim-txt">{html.escape(text)}</text>')

    def dim_h(x1: float, x2: float, y: float, text: str, text_dy: float = -5, ext_to_y: Optional[float] = None):
        if ext_to_y is not None:
            parts.append(f'  <line x1="{x1:.1f}" y1="{ext_to_y:.1f}" x2="{x1:.1f}" y2="{y:.1f}" class="ext-line"/>')
            parts.append(f'  <line x1="{x2:.1f}" y1="{ext_to_y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" class="ext-line"/>')
        parts.append(f'  <line x1="{x1:.1f}" y1="{y:.1f}" x2="{x2:.1f}" y2="{y:.1f}" class="dim-line" marker-start="url(#arr-s)" marker-end="url(#arr-e)"/>')
        parts.append(f'  <text x="{(x1+x2)/2:.1f}" y="{y + text_dy:.1f}" text-anchor="middle" class="dim-txt">{html.escape(text)}</text>')

    # Floor line across all 3 views
    parts.append(f'  <line x1="55" y1="{floor_y}" x2="1225" y2="{floor_y}" class="floor"/>')
    parts.append(f'  <text x="60" y="{floor_y + 15}" class="lbl-sm">FLOOR (y = 0 mm)</text>')

    # =========================================================================
    # VIEW 1: FRONT ELEVATION (Closed Fronts)
    # =========================================================================
    fw_px = p.width * S
    parts.append(f'  <text x="{x_front + fw_px/2:.1f}" y="84" text-anchor="middle" class="vtitle">1. FRONT ELEVATION (Full Overlay)</text>')

    # Zone background bands slightly wider behind view 1
    parts.append(f'  <rect x="{x_front - 14:.1f}" y="{sy(2000):.1f}" width="{fw_px + 28:.1f}" height="{(2000-930)*S:.1f}" rx="4" class="adult-zone"/>')
    parts.append(f'  <rect x="{x_front - 14:.1f}" y="{sy(930):.1f}" width="{fw_px + 28:.1f}" height="{(930-100)*S:.1f}" rx="4" class="kid-zone"/>')

    # Carcass outline (shows 2 mm reveals around edges)
    parts.append(f'  <rect x="{x_front:.1f}" y="{sy(2000):.1f}" width="{fw_px:.1f}" height="{1900*S:.1f}" fill="#5C4024" stroke="#452F1A" stroke-width="1"/>')
    # Recessed plinth (y=0..100)
    parts.append(f'  <rect x="{x_front:.1f}" y="{sy(100):.1f}" width="{fw_px:.1f}" height="{100*S:.1f}" class="plinth"/>')
    parts.append(f'  <text x="{x_front + fw_px/2:.1f}" y="{sy(42):.1f}" text-anchor="middle" class="lbl-sm">PLINTH (100 mm H, 50 mm recessed)</text>')

    # Left and right overlay fronts: x_L = 2..498, x_R = 502..998
    col_xs = [x_front + 2 * S, x_front + (2 + 496 + 4) * S]
    fw_front_px = 496 * S

    # Upper doors DR1 (y = 930..1998, H = 1068)
    for idx, cx in enumerate(col_xs):
        parts.append(f'  <rect x="{cx:.1f}" y="{sy(1998):.1f}" width="{fw_front_px:.1f}" height="{1068*S:.1f}" class="door"/>')
        # Vertical grain indicator arrow
        gx = cx + fw_front_px / 2
        parts.append(f'  <line x1="{gx:.1f}" y1="{sy(1680):.1f}" x2="{gx:.1f}" y2="{sy(1580):.1f}" stroke="#B48A5A" stroke-width="1"/>')
        parts.append(f'  <text x="{gx:.1f}" y="{sy(1510):.1f}" text-anchor="middle" class="lbl-bold">DR1-{idx+1}</text>')
        parts.append(f'  <text x="{gx:.1f}" y="{sy(1450):.1f}" text-anchor="middle" class="lbl-sm">1068 × 496</text>')
        parts.append(f'  <text x="{gx:.1f}" y="{sy(1395):.1f}" text-anchor="middle" class="lbl-sm">(Vert. Grain)</text>')
        # Door handles at y = 1250..1378 mm (128 mm vertical bar pull, out of 3yo reach per 02-hardware)
        hx = (cx + fw_front_px - 10) if idx == 0 else (cx + 7)
        parts.append(f'  <rect x="{hx:.1f}" y="{sy(1378):.1f}" width="3.5" height="{128*S:.1f}" rx="1.5" fill="#7C5A34"/>')
        # Dashed hinge indicators on outer edges (y=1030, 1580, 1898)
        hinge_x = (cx + 4) if idx == 0 else (cx + fw_front_px - 8)
        for hy_mm in (1030, 1580, 1898):
            parts.append(f'  <rect x="{hinge_x:.1f}" y="{sy(hy_mm) - 3:.1f}" width="4" height="6" fill="none" stroke="#6B7280" stroke-width="0.9"/>')

    # Drawer fronts DF1 (100..420), DF2 (423..693), DF3 (696..926)
    tiers = [
        ("DF3", 696, 230, "Puzzles / Cards"),
        ("DF2", 423, 270, "Board Games"),
        ("DF1", 100, 320, "Blocks / Bulky"),
    ]
    for code, y0, h_mm, desc in tiers:
        for idx, cx in enumerate(col_xs):
            parts.append(f'  <rect x="{cx:.1f}" y="{sy(y0 + h_mm):.1f}" width="{fw_front_px:.1f}" height="{h_mm*S:.1f}" class="drawer-front"/>')
            # Rounded wooden pull near top center of each drawer
            px = cx + fw_front_px / 2 - 14
            py = sy(y0 + h_mm - 38)
            parts.append(f'  <rect x="{px:.1f}" y="{py:.1f}" width="28" height="4.5" rx="2.2" fill="#92400E"/>')
            parts.append(f'  <text x="{cx + fw_front_px/2:.1f}" y="{sy(y0 + h_mm/2 + 8):.1f}" text-anchor="middle" class="lbl-bold">{code}-{idx+1} ({h_mm})</text>')
            parts.append(f'  <text x="{cx + fw_front_px/2:.1f}" y="{sy(y0 + h_mm/2 - 42):.1f}" text-anchor="middle" class="lbl-sm">{desc}</text>')

    # 3-year-old eye/height reference line (~980 mm)
    parts.append(f'  <line x1="{x_front - 22:.1f}" y1="{sy(980):.1f}" x2="{x_front + fw_px + 22:.1f}" y2="{sy(980):.1f}" stroke="#D97706" stroke-width="1.2" stroke-dasharray="5,3"/>')
    parts.append(f'  <text x="{x_front + fw_px + 25:.1f}" y="{sy(980) + 3:.1f}" class="lbl-sm" style="fill:#B45309;font-weight:700;">3yo Height (~98 cm)</text>')

    # Front Elevation Dimensions
    dim_v(x_front - 58, 0, 2000, "2000 mm (200 cm) TOTAL", offset_x=-8, ext_to_x=x_front)
    dim_v(x_front - 28, 0, 100, "100", offset_x=-8, ext_to_x=x_front)
    dim_v(x_front - 28, 100, 926, "826 (Kid Zone)", offset_x=-8, ext_to_x=x_front)
    dim_v(x_front - 28, 930, 1998, "1068 (Doors)", offset_x=-8, ext_to_x=x_front)
    dim_h(x_front, x_front + fw_px, sy(2000) - 22, "1000 mm (100 cm) OUTER WIDTH", text_dy=-6, ext_to_y=sy(2000))
    dim_h(col_xs[0], col_xs[0] + fw_front_px, floor_y + 28, "496 mm", text_dy=12, ext_to_y=floor_y)
    dim_h(col_xs[1], col_xs[1] + fw_front_px, floor_y + 28, "496 mm", text_dy=12, ext_to_y=floor_y)
    parts.append(f'  <text x="{x_front + fw_px/2:.1f}" y="{floor_y + 52:.1f}" text-anchor="middle" class="lbl-sm">Reveals: 2 mm outer/top | 4 mm center &amp; zone | 3 mm drawer gaps</text>')

    # =========================================================================
    # VIEW 2: FRONT INTERNAL CUTAWAY (Doors & Drawer Fronts Removed)
    # =========================================================================
    parts.append(f'  <text x="{x_cut + fw_px/2:.1f}" y="84" text-anchor="middle" class="vtitle">2. INTERNAL LAYOUT (Fronts Removed)</text>')
    # Interior background (4 mm back visible)
    parts.append(f'  <rect x="{x_cut:.1f}" y="{sy(2000):.1f}" width="{fw_px:.1f}" height="{1900*S:.1f}" fill="#F8F5EE" stroke="#6B4A26" stroke-width="1"/>')
    # Zone shading inside cutaway
    parts.append(f'  <rect x="{x_cut + 16*S:.1f}" y="{sy(1984):.1f}" width="{968*S:.1f}" height="{(1984-936)*S:.1f}" class="adult-zone"/>')
    parts.append(f'  <rect x="{x_cut + 16*S:.1f}" y="{sy(920):.1f}" width="{968*S:.1f}" height="{804*S:.1f}" class="kid-zone"/>')

    # Plinth (P2 side stretchers flush with C1 outer sides at x=0..16 & 984..1000, center under D1 at 492..508)
    parts.append(f'  <rect x="{x_cut:.1f}" y="{sy(100):.1f}" width="{fw_px:.1f}" height="{100*S:.1f}" class="plinth"/>')
    parts.append(f'  <rect x="{x_cut:.1f}" y="{sy(100):.1f}" width="{16*S:.1f}" height="{100*S:.1f}" class="ply-cut"/>')
    parts.append(f'  <rect x="{x_cut + 492*S:.1f}" y="{sy(100):.1f}" width="{16*S:.1f}" height="{100*S:.1f}" class="ply-cut"/>')
    parts.append(f'  <rect x="{x_cut + 984*S:.1f}" y="{sy(100):.1f}" width="{16*S:.1f}" height="{100*S:.1f}" class="ply-cut"/>')

    # Outer sides C1 (x=0..16, 984..1000; y=100..2000)
    parts.append(f'  <rect x="{x_cut:.1f}" y="{sy(2000):.1f}" width="{16*S:.1f}" height="{1900*S:.1f}" class="ply-cut"/>')
    parts.append(f'  <rect x="{x_cut + 984*S:.1f}" y="{sy(2000):.1f}" width="{16*S:.1f}" height="{1900*S:.1f}" class="ply-cut"/>')

    # Fixed horizontals: Bottom C2 (100..116), Mid C3 (920..936), Upper C4 (1648..1664), Top C2 (1984..2000)
    for y0, lbl in [(100, "C2"), (920, "C3"), (1648, "C4"), (1984, "C2")]:
        parts.append(f'  <rect x="{x_cut + 16*S:.1f}" y="{sy(y0 + 16):.1f}" width="{968*S:.1f}" height="{16*S:.1f}" class="ply-cut"/>')

    # Center dividers D1 (116..920) & D2 (936..1648) at x = 492..508
    parts.append(f'  <rect x="{x_cut + 492*S:.1f}" y="{sy(920):.1f}" width="{16*S:.1f}" height="{804*S:.1f}" class="ply-cut"/>')
    parts.append(f'  <rect x="{x_cut + 492*S:.1f}" y="{sy(1648):.1f}" width="{16*S:.1f}" height="{712*S:.1f}" class="ply-cut"/>')

    # Rear Wall-Anchoring Nailers (N1: y=1904..1984; N2: y=936..1006 in each bay)
    parts.append(f'  <rect x="{x_cut + 16*S:.1f}" y="{sy(1984):.1f}" width="{968*S:.1f}" height="{80*S:.1f}" class="nailer" fill-opacity="0.55"/>')
    parts.append(f'  <text x="{x_cut + 500*S:.1f}" y="{sy(1934):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#991B1B;font-weight:700;">N1 Wall Nailer (968×80)</text>')
    for bx_mm in (16, 508):
        parts.append(f'  <rect x="{x_cut + bx_mm*S:.1f}" y="{sy(1006):.1f}" width="{476*S:.1f}" height="{70*S:.1f}" class="nailer" fill-opacity="0.55"/>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 238)*S:.1f}" y="{sy(963):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#991B1B;font-weight:700;">N2 (476×70)</text>')

    # Top penthouse bay label
    parts.append(f'  <text x="{x_cut + 500*S:.1f}" y="{sy(1775):.1f}" text-anchor="middle" class="lbl-bold">PENTHOUSE BAY (968 × 320 mm)</text>')
    parts.append(f'  <text x="{x_cut + 500*S:.1f}" y="{sy(1715):.1f}" text-anchor="middle" class="lbl-sm">Full-width storage for oversized boxes</text>')

    # 4 Adjustable shelves S1 (2 per upper bay at approx y=1170 and y=1408)
    for bx_mm in (17, 509):
        for sh_y in (1170, 1408):
            parts.append(f'  <rect x="{x_cut + bx_mm*S:.1f}" y="{sy(sh_y + 16):.1f}" width="{474*S:.1f}" height="{16*S:.1f}" class="shelf-adj"/>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 237)*S:.1f}" y="{sy(1525):.1f}" text-anchor="middle" class="lbl-sm">S1 Adj. Shelves</text>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 237)*S:.1f}" y="{sy(1285):.1f}" text-anchor="middle" class="lbl-sm">474 × 565 mm</text>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 237)*S:.1f}" y="{sy(1080):.1f}" text-anchor="middle" class="lbl-sm">(32 mm pin holes)</text>')

    # 6 Drawer boxes inside lower zone (450 W x 240/220/180 H, 13 mm side clearance)
    box_tiers = [(136, 240, "Box 450×240"), (443, 220, "Box 450×220"), (716, 180, "Box 450×180")]
    for bx_mm in (16, 508):
        for y0, bh, blbl in box_tiers:
            parts.append(f'  <rect x="{x_cut + (bx_mm + 13)*S:.1f}" y="{sy(y0 + bh):.1f}" width="{450*S:.1f}" height="{bh*S:.1f}" class="drawer-box"/>')
            # Side-mount slide dots
            parts.append(f'  <rect x="{x_cut + (bx_mm + 2)*S:.1f}" y="{sy(y0 + bh/2 + 22):.1f}" width="{10*S:.1f}" height="{44*S:.1f}" class="slide"/>')
            parts.append(f'  <rect x="{x_cut + (bx_mm + 464)*S:.1f}" y="{sy(y0 + bh/2 + 22):.1f}" width="{10*S:.1f}" height="{44*S:.1f}" class="slide"/>')
            parts.append(f'  <text x="{x_cut + (bx_mm + 238)*S:.1f}" y="{sy(y0 + bh/2 - 14):.1f}" text-anchor="middle" class="lbl-sm">{blbl}</text>')

    # Cutaway Dimensions
    dim_v(x_cut + fw_px + 28, 116, 920, "804 (Lower)", offset_x=11, ext_to_x=x_cut + fw_px)
    dim_v(x_cut + fw_px + 28, 936, 1648, "712 (Upper)", offset_x=11, ext_to_x=x_cut + fw_px)
    dim_v(x_cut + fw_px + 28, 1664, 1984, "320 (Top)", offset_x=11, ext_to_x=x_cut + fw_px)
    dim_h(x_cut + 16*S, x_cut + 492*S, sy(2000) - 22, "476 bay", text_dy=-6, ext_to_y=sy(2000))
    dim_h(x_cut + 508*S, x_cut + 984*S, sy(2000) - 22, "476 bay", text_dy=-6, ext_to_y=sy(2000))
    parts.append(f'  <text x="{x_cut + fw_px/2:.1f}" y="{floor_y + 28:.1f}" text-anchor="middle" class="lbl-sm">16 + 476 + 16 (D1/D2) + 476 + 16 = 1000 mm</text>')
    parts.append(f'  <text x="{x_cut + fw_px/2:.1f}" y="{floor_y + 44:.1f}" text-anchor="middle" class="lbl-sm">Drawer clearance: 13 mm/side (26 mm total) → 450 mm outer box</text>')

    # =========================================================================
    # VIEW 3: SIDE SECTION VIEW (Front at Left, Wall at Right)
    # =========================================================================
    # z=0 at front face of overlay doors; z=18 at carcass front; z=638 at carcass rear; z=642 at back face / wall
    wall_x = x_side + p.overall_depth * S
    carc_front_x = x_side + (p.thickness + p.bumper_gap) * S  # z = 18
    carc_rear_x = carc_front_x + p.side_depth * S             # z = 638
    parts.append(f'  <text x="{x_side + p.overall_depth*S/2:.1f}" y="84" text-anchor="middle" class="vtitle">3. SIDE SECTION (Depth &amp; Rails)</text>')

    # Wall behind cabinet
    parts.append(f'  <rect x="{wall_x:.1f}" y="{sy(2100):.1f}" width="24" height="{2100*S:.1f}" fill="url(#wallHatch)" stroke="#6B7280" stroke-width="1"/>')
    parts.append(f'  <text x="{wall_x + 36:.1f}" y="{sy(1450):.1f}" transform="rotate(-90 {wall_x + 36:.1f} {sy(1450):.1f})" text-anchor="middle" class="lbl-bold" style="fill:#4B5563;">STRUCTURAL WALL</text>')

    # Carcass side background (y=100..2000, depth=620)
    parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(2000):.1f}" width="{p.side_depth*S:.1f}" height="{1900*S:.1f}" fill="#F8F5EE" stroke="#7C5A34" stroke-width="1.2"/>')
    parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(1984):.1f}" width="{p.side_depth*S:.1f}" height="{(1984-936)*S:.1f}" class="adult-zone"/>')
    parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(920):.1f}" width="{p.side_depth*S:.1f}" height="{804*S:.1f}" class="kid-zone"/>')

    # 4 mm Surface-mounted back panel B1 (z=638..642, y=102..1998)
    parts.append(f'  <rect x="{carc_rear_x:.1f}" y="{sy(1998):.1f}" width="{4*S:.1f}" height="{1896*S:.1f}" class="back4"/>')

    # Recessed plinth (z=68..638, width=570, y=0..100)
    plinth_x = carc_front_x + p.plinth_recess * S
    parts.append(f'  <rect x="{plinth_x:.1f}" y="{sy(100):.1f}" width="{570*S:.1f}" height="{100*S:.1f}" class="plinth"/>')
    parts.append(f'  <text x="{plinth_x + 285*S:.1f}" y="{sy(42):.1f}" text-anchor="middle" class="lbl-sm">Plinth 570 D</text>')

    # Fixed shelves C2, C3, C4 (full 620 mm depth)
    for y0 in (100, 920, 1648, 1984):
        parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(y0 + 16):.1f}" width="{p.side_depth*S:.1f}" height="{16*S:.1f}" class="ply-cut"/>')

    # Adjustable shelves S1 (565 mm deep, z_local = 20..585 inside carcass)
    for sh_y in (1170, 1408):
        parts.append(f'  <rect x="{carc_front_x + 20*S:.1f}" y="{sy(sh_y + 16):.1f}" width="{565*S:.1f}" height="{16*S:.1f}" class="shelf-adj"/>')
    parts.append(f'  <text x="{carc_front_x + 300*S:.1f}" y="{sy(1485):.1f}" text-anchor="middle" class="lbl-sm">S1 Shelves (565 D)</text>')

    # Rear Wall-Anchoring Nailers N1 & N2 (16 mm thick at rear inside carcass: z_local = 604..620)
    nailer_x = carc_rear_x - 16 * S
    parts.append(f'  <rect x="{nailer_x:.1f}" y="{sy(1984):.1f}" width="{16*S:.1f}" height="{80*S:.1f}" class="nailer"/>')
    parts.append(f'  <rect x="{nailer_x:.1f}" y="{sy(1006):.1f}" width="{16*S:.1f}" height="{70*S:.1f}" class="nailer"/>')
    # Anti-tip wall anchor bolts driving through N1 & N2 + 4mm back into wall
    for ay_mm, albl in [(1944, "Anti-Tip Anchor (N1)"), (971, "Anti-Tip Anchor (N2)")]:
        parts.append(f'  <line x1="{nailer_x - 4:.1f}" y1="{sy(ay_mm):.1f}" x2="{wall_x + 18:.1f}" y2="{sy(ay_mm):.1f}" stroke="#B91C1C" stroke-width="2" marker-end="url(#arr-red)"/>')
        parts.append(f'  <text x="{carc_front_x + 280*S:.1f}" y="{sy(ay_mm) + 3:.1f}" text-anchor="middle" class="lbl-sm" style="fill:#B91C1C;font-weight:700;">{albl}</text>')

    # Overlay door DR1 & drawer fronts DF1/DF2/DF3 (16 mm thick at x_side)
    parts.append(f'  <rect x="{x_side:.1f}" y="{sy(1998):.1f}" width="{16*S:.1f}" height="{1068*S:.1f}" class="door"/>')
    for y0, h_mm in [(100, 320), (423, 270), (696, 230)]:
        parts.append(f'  <rect x="{x_side:.1f}" y="{sy(y0 + h_mm):.1f}" width="{16*S:.1f}" height="{h_mm*S:.1f}" class="drawer-front"/>')

    # Drawer boxes (590 mm deep from carcass front, leaving 30 mm rear gap) + 600 mm slide bar
    for y0, bh in [(136, 240), (443, 220), (716, 180)]:
        parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(y0 + bh):.1f}" width="{590*S:.1f}" height="{bh*S:.1f}" class="drawer-box"/>')
        # 16 mm inset drawer bottom shown inside box
        parts.append(f'  <rect x="{carc_front_x + 16*S:.1f}" y="{sy(y0 + 16):.1f}" width="{558*S:.1f}" height="{16*S:.1f}" fill="#D4A574" stroke="#92400E" stroke-width="0.7"/>')
        # 600 mm drawer rail bar
        parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(y0 + bh/2 + 22):.1f}" width="{600*S:.1f}" height="{44*S:.1f}" class="slide" fill-opacity="0.75"/>')
    parts.append(f'  <text x="{carc_front_x + 295*S:.1f}" y="{sy(545):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#FFFFFF;font-weight:700;">600 mm Slide / 590 Box</text>')
    # 30 mm rear clearance highlight
    parts.append(f'  <rect x="{carc_front_x + 590*S:.1f}" y="{sy(916):.1f}" width="{30*S:.1f}" height="{796*S:.1f}" fill="#10B981" fill-opacity="0.22"/>')
    parts.append(f'  <text x="{carc_front_x + 605*S:.1f}" y="{sy(300):.1f}" transform="rotate(-90 {carc_front_x + 605*S:.1f} {sy(300):.1f})" text-anchor="middle" class="lbl-sm" style="fill:#047857;font-weight:700;">30 mm rear gap</text>')

    # Side Section Dimensions
    dim_h(x_side, wall_x, sy(2000) - 42, "642 mm OVERALL", text_dy=-5, ext_to_y=sy(2000))
    dim_h(carc_front_x, wall_x, sy(2000) - 20, "624 (620+4 back)", text_dy=-5, ext_to_y=sy(2000))
    dim_h(carc_front_x, carc_front_x + 590*S, floor_y + 24, "590 Box (600 Rail)", text_dy=12, ext_to_y=floor_y)
    dim_h(carc_front_x, plinth_x, floor_y + 46, "50", text_dy=12, ext_to_y=floor_y)
    parts.append(f'  <text x="{x_side + p.overall_depth*S/2:.1f}" y="{floor_y + 72:.1f}" text-anchor="middle" class="lbl-sm">4 mm Back B1 (1896×996) surface-mounted on rear</text>')

    # Legend bar at bottom (centered cleanly within 1280 px)
    ly = 744
    legend = [
        ("#FEF3C7", "#B45309", "Kid Zone (y=100–930 mm, 6 drawers)"),
        ("#DBEAFE", "#1D4ED8", "Adult Zone (y=930–2000 mm, doors/shelves)"),
        ("#DFC092", "#6B4A26", "16 mm Birch Ply Carcass"),
        ("#FCA5A5", "#B91C1C", "16 mm Wall Nailers (N1/N2)"),
        ("#9CA3AF", "#4B5563", "4 mm Back Panel (B1)"),
    ]
    lx = 36.0
    for fill, stroke, txt in legend:
        parts.append(f'  <rect x="{lx:.1f}" y="{ly - 10:.1f}" width="13" height="11" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
        parts.append(f'  <text x="{lx + 17:.1f}" y="{ly - 1:.1f}" class="lbl-sm">{html.escape(txt)}</text>')
        lx += 17 + len(txt) * 5.0 + 18

    parts.append("</svg>\n")
    svg_text = "\n".join(parts)
    ET.fromstring(svg_text)  # Validate XML well-formedness
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg_text)


# =============================================================================
# 7. SVG Generator 2: sheet-layouts.svg
# =============================================================================

CATEGORY_COLORS: Dict[str, Tuple[str, str]] = {
    "carcass":      ("#E7D2B0", "#6B4A26"),
    "divider":      ("#DFC196", "#5C3D1E"),
    "shelf":        ("#D9E8D4", "#2E6B3E"),
    "door":         ("#D6E4F7", "#1D4ED8"),
    "drawer_front": ("#FDE4C4", "#B45309"),
    "drawer_box":   ("#F9F1DC", "#8C6239"),
    "plinth":       ("#E2D6E9", "#6B21A8"),
    "nailer":       ("#FECACA", "#B91C1C"),
    "back":         ("#E5E7EB", "#374151"),
}


def generate_sheet_layouts_svg(
    sheets_16mm: List[SheetLayout],
    sheet_4mm: SheetLayout,
    out_path: str,
) -> None:
    """
    Generate a crisp 2-column visual nesting diagram of ALL 5 x 16 mm sheets + 1 x 4 mm back sheet.
    Scale: 1 mm = 0.27 px -> 2400 mm = 648 px, 1200 mm = 324 px.
    """
    S = 0.27
    sw_px = 2400 * S   # 648 px
    sh_px = 1200 * S   # 324 px
    pad_x = 46.0
    col_gap = 48.0
    row_gap = 68.0
    top_y = 96.0

    all_sheets = list(sheets_16mm) + [sheet_4mm]
    rows = (len(all_sheets) + 1) // 2
    W_svg = int(pad_x * 2 + sw_px * 2 + col_gap)
    H_svg = int(top_y + rows * (sh_px + row_gap) + 66)

    out: List[str] = []
    out.append(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_svg} {H_svg}" width="{W_svg}" height="{H_svg}">
  <defs>
    <style>
      .bg {{ fill: #FAFAF8; }}
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 21px; font-weight: 700; fill: #111827; }}
      .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 12px; fill: #4B5563; }}
      .sh-title {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 12.5px; font-weight: 700; fill: #111827; }}
      .sh-meta {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10.5px; fill: #374151; }}
      .p-code {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-weight: 700; fill: #111827; }}
      .p-dim {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #374151; }}
      .off-lbl {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 8.5px; fill: #6B7280; }}
      .sheet-bg {{ fill: #F3F4F6; stroke: #374151; stroke-width: 1.5; }}
      .trim-zone {{ fill: none; stroke: #9CA3AF; stroke-width: 0.8; stroke-dasharray: 3,2; }}
      .kerf-band {{ fill: #EF4444; fill-opacity: 0.45; }}
      .offcut {{ fill: url(#offHatch); stroke: #9CA3AF; stroke-width: 0.7; stroke-dasharray: 2,2; }}
    </style>
    <pattern id="offHatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <line x1="0" y1="0" x2="0" y2="6" stroke="#D1D5DB" stroke-width="1"/>
    </pattern>
    <marker id="grainArr" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="5" markerHeight="5" orient="auto">
      <path d="M0,1 L8,4 L0,7 Z" fill="#6B7280"/>
    </marker>
  </defs>

  <rect x="0" y="0" width="{W_svg}" height="{H_svg}" class="bg"/>
  <text x="{pad_x:.0f}" y="36" class="title">Plywood Sheet Nesting Layouts — 5× 16 mm Birch Ply + 1× 4 mm Back Sheet (2400 × 1200 mm)</text>
  <text x="{pad_x:.0f}" y="56" class="sub">Strict 5 mm Saw Kerf (red bands) | 5 mm Factory Edge Trim Perimeter (usable 2390 × 1190 mm) | All 5 Structural Sheets Start with Identical 620 mm Primary Rip | Grain Axis → Horizontal (2400 mm)</text>
''')

    for idx, sh in enumerate(all_sheets):
        col = idx % 2
        row = idx // 2
        ox = pad_x + col * (sw_px + col_gap)
        oy = top_y + row * (sh_px + row_gap)

        # Header above sheet (title on top line, grain arrow + stats on lower line -> zero overlap!)
        ug = sh.utilization_gross() * 100.0
        uu = sh.utilization_usable() * 100.0
        out.append(f'  <text x="{ox:.1f}" y="{oy - 22:.1f}" class="sh-title">{html.escape(sh.title)}</text>')
        out.append(
            f'  <text x="{ox + sw_px:.1f}" y="{oy - 6:.1f}" text-anchor="end" class="sh-meta">'
            f'{len(sh.placements)} pcs | {ug:.1f}% gross ({uu:.1f}% usable)</text>'
        )
        # Grain arrow legend along top edge
        out.append(
            f'  <line x1="{ox:.1f}" y1="{oy - 9:.1f}" x2="{ox + 72:.1f}" y2="{oy - 9:.1f}" '
            f'stroke="#6B7280" stroke-width="1.1" marker-end="url(#grainArr)"/>'
        )
        out.append(f'  <text x="{ox + 78:.1f}" y="{oy - 6:.1f}" class="off-lbl">Face Grain (2400 mm →)</text>')

        # Sheet outer rectangle (2400 x 1200 mm)
        out.append(f'  <rect x="{ox:.1f}" y="{oy:.1f}" width="{sw_px:.1f}" height="{sh_px:.1f}" class="sheet-bg"/>')

        # Usable area dashed border (5 mm trim)
        if sh.edge_trim > 0:
            tpx = sh.edge_trim * S
            out.append(
                f'  <rect x="{ox + tpx:.1f}" y="{oy + tpx:.1f}" '
                f'width="{sw_px - 2*tpx:.1f}" height="{sh_px - 2*tpx:.1f}" class="trim-zone"/>'
            )

        # Coordinate transform: y=0 at BOTTOM of sheet in woodworking coords -> SVG y = oy + sh_px - y*S
        def rect_svg(x_mm: int, y_mm: int, w_mm: int, h_mm: int) -> Tuple[float, float, float, float]:
            rx = ox + x_mm * S
            rw = w_mm * S
            rh = h_mm * S
            ry = oy + sh_px - (y_mm + h_mm) * S
            return rx, ry, rw, rh

        # Draw offcuts first
        for oc in sh.offcuts:
            rx, ry, rw, rh = rect_svg(oc.x, oc.y, oc.w, oc.h)
            out.append(f'  <rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" class="offcut"/>')
            if rw >= 76 and rh >= 18:
                out.append(
                    f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 + 3:.1f}" text-anchor="middle" class="off-lbl">'
                    f'Offcut {oc.w}×{oc.h}</text>'
                )
            elif rw >= 48 and rh >= 26:
                out.append(
                    f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 - 2:.1f}" text-anchor="middle" class="off-lbl" style="font-size:7.4px;">Offcut</text>'
                )
                out.append(
                    f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 + 7:.1f}" text-anchor="middle" class="off-lbl" style="font-size:7.4px;">{oc.w}×{oc.h}</text>'
                )

        # Draw kerf bands for cuts
        for c in sh.cuts:
            if c.orientation == "H":
                rx, ry, rw, rh = rect_svg(c.span_start, c.pos, c.span_end - c.span_start, sh.kerf)
            else:
                rx, ry, rw, rh = rect_svg(c.pos, c.span_start, sh.kerf, c.span_end - c.span_start)
            out.append(f'  <rect x="{rx:.1f}" y="{ry:.1f}" width="{max(rw, 1.1):.1f}" height="{max(rh, 1.1):.1f}" class="kerf-band"/>')

        # Draw placed parts
        for pp in sh.placements:
            rx, ry, rw, rh = rect_svg(pp.x, pp.y, pp.w, pp.h)
            fill, stroke = CATEGORY_COLORS.get(pp.part.category, ("#E5E7EB", "#374151"))
            out.append(
                f'  <rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="1"/>'
            )

            # Adaptive label sizing so text NEVER overflows or collides
            cx = rx + rw / 2.0
            cy = ry + rh / 2.0
            rot_tag = " (R)" if pp.rotated else ""
            dim_txt = f"{pp.w}×{pp.h}"
            code_txt = f"{pp.uid}{rot_tag}"

            if rw < 34 and rh >= 55:
                # Tall narrow piece (e.g. P2 rotated 100x538): rotate label -90 deg
                out.append(
                    f'  <text x="{cx - 1:.1f}" y="{cy + 3:.1f}" text-anchor="middle" '
                    f'transform="rotate(-90 {cx:.1f} {cy:.1f})" class="p-code" style="font-size:8.5px;">'
                    f'{html.escape(code_txt)} {dim_txt}</text>'
                )
            elif rh < 24:
                # Short horizontal strip (e.g. N1, N2, P1): single line
                fs = 8.2 if rw >= 110 else 7.2
                out.append(
                    f'  <text x="{cx:.1f}" y="{cy + 3:.1f}" text-anchor="middle" '
                    f'class="p-code" style="font-size:{fs}px;">{html.escape(code_txt)} ({dim_txt})</text>'
                )
            else:
                fs_code = 10.5 if (rw >= 95 and rh >= 50) else (8.8 if rw >= 58 else 7.6)
                fs_dim = 9.0 if (rw >= 95 and rh >= 50) else (7.6 if rw >= 58 else 6.8)
                out.append(
                    f'  <text x="{cx:.1f}" y="{cy - 1.5:.1f}" text-anchor="middle" '
                    f'class="p-code" style="font-size:{fs_code}px;">{html.escape(code_txt)}</text>'
                )
                out.append(
                    f'  <text x="{cx:.1f}" y="{cy + fs_dim + 1.5:.1f}" text-anchor="middle" '
                    f'class="p-dim" style="font-size:{fs_dim}px;">{dim_txt}</text>'
                )
                # Subtle grain arrow on large grain-locked panels
                if pp.part.grain_locked and rw >= 115 and rh >= 65:
                    out.append(
                        f'  <line x1="{cx - 18:.1f}" y1="{cy + fs_dim + 9:.1f}" '
                        f'x2="{cx + 18:.1f}" y2="{cy + fs_dim + 9:.1f}" '
                        f'stroke="{stroke}" stroke-opacity="0.55" stroke-width="0.9" marker-end="url(#grainArr)"/>'
                    )

        # Axis ticks at bottom & left of sheet
        out.append(f'  <text x="{ox:.1f}" y="{oy + sh_px + 13:.1f}" class="off-lbl">0</text>')
        out.append(f'  <text x="{ox + sw_px/2:.1f}" y="{oy + sh_px + 13:.1f}" text-anchor="middle" class="off-lbl">2400 mm (X / Grain Axis)</text>')
        out.append(f'  <text x="{ox + sw_px:.1f}" y="{oy + sh_px + 13:.1f}" text-anchor="end" class="off-lbl">2400</text>')
        out.append(f'  <text x="{ox - 6:.1f}" y="{oy + sh_px:.1f}" text-anchor="end" class="off-lbl">0</text>')
        # Primary rip tick on Y axis (620 mm for 16 mm structural sheets; 996 mm for 4 mm back sheet)
        primary_rip_mm = 620 if sh.thickness == 16 else 996
        tick_y = oy + sh_px - (sh.edge_trim + primary_rip_mm) * S + 3
        out.append(f'  <text x="{ox - 6:.1f}" y="{tick_y:.1f}" text-anchor="end" class="off-lbl" style="fill:#B91C1C;font-weight:700;">{primary_rip_mm}</text>')
        out.append(f'  <text x="{ox - 6:.1f}" y="{oy + 8:.1f}" text-anchor="end" class="off-lbl">1200</text>')

    # Legend at bottom
    ly = H_svg - 24
    lx = pad_x
    legend_items = [
        ("carcass", "Carcass (C1–C4)"),
        ("divider", "Dividers (D1–D2)"),
        ("shelf", "Adj. Shelves (S1)"),
        ("door", "Doors (DR1)"),
        ("drawer_front", "Drawer Fronts (DF1–DF3)"),
        ("drawer_box", "Drawer Boxes & Bottoms"),
        ("plinth", "Plinth (P1–P2)"),
        ("nailer", "Wall Nailers (N1–N2)"),
        ("back", "4 mm Back (B1)"),
    ]
    for cat, lbl in legend_items:
        fill, stroke = CATEGORY_COLORS[cat]
        out.append(f'  <rect x="{lx:.1f}" y="{ly - 10:.1f}" width="13" height="11" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
        out.append(f'  <text x="{lx + 17:.1f}" y="{ly - 1:.1f}" class="sh-meta" style="font-size:10px;">{html.escape(lbl)}</text>')
        lx += 17 + len(lbl) * 5.6 + 18

    out.append("</svg>\n")
    svg_text = "\n".join(out)
    ET.fromstring(svg_text)  # Validate XML well-formedness
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg_text)


# =============================================================================
# 8. Main Entrypoint: Verify Locked Plan, Run Sensitivity, Generate SVGs
# =============================================================================

def run_sensitivity_table(base: CabinetParams) -> List[Dict[str, object]]:
    """Run controlled sensitivity analysis around the locked 2000x1000x624 mm design."""
    rows: List[Dict[str, object]] = []

    def eval_case(label: str, params: CabinetParams, try_uniform: bool = False):
        p16, _ = generate_locked_parts(params)
        if try_uniform:
            try:
                sh, _ = build_uniform_rip_plan(params, p16, [Part("B1", "Back", params.carcass_height-4, params.width-4, 1, 4)])
                st = verify_sheets(sh, p16, kerf=params.kerf, edge_trim=params.edge_trim)
                rows.append({"case": label, **st})
                return
            except AssertionError:
                pass
        sh = pack_guillotine_general(p16, kerf=params.kerf, edge_trim=params.edge_trim, restarts=150)
        st = verify_sheets(sh, p16, kerf=params.kerf, edge_trim=params.edge_trim)
        rows.append({"case": label, **st})

    eval_case("LOCKED v2: 2000×1000×624, 590 box, 5 mm kerf, 5 mm trim", base, try_uniform=True)
    eval_case("Same @ 3 mm kerf, 5 mm trim", dataclasses.replace(base, kerf=3), try_uniform=True)
    eval_case("Same @ 5 mm kerf, 0 mm trim (factory edges square)", dataclasses.replace(base, edge_trim=0), try_uniform=True)
    eval_case("Drawer box 600 mm (instead of 590 mm), 5 mm kerf, 0 trim", dataclasses.replace(base, drawer_box_length=600, edge_trim=0))
    eval_case("W = 980 mm, 600 mm drawer box, 5 mm kerf, 0 trim", dataclasses.replace(base, width=980, drawer_box_length=600, edge_trim=0))
    eval_case("W = 1020 mm, 590 mm box, 5 mm kerf, 5 mm trim", dataclasses.replace(base, width=1020), try_uniform=True)
    eval_case("H = 2020 mm, 590 mm box, 5 mm kerf, 5 mm trim", dataclasses.replace(base, height=2020), try_uniform=True)
    eval_case("Side depth = 630 mm (D_out 634), 590 mm box, 5 mm kerf, 0 trim", dataclasses.replace(base, side_depth=630, edge_trim=0))
    return rows


def main() -> None:
    out_dir = os.path.dirname(os.path.abspath(__file__))
    p = CabinetParams()
    parts_16mm, parts_4mm = generate_locked_parts(p)

    sheets_16mm, sheet_4mm = build_uniform_rip_plan(p, parts_16mm, parts_4mm)
    stats_16 = verify_sheets(sheets_16mm, parts_16mm, kerf=p.kerf, edge_trim=p.edge_trim)
    stats_4 = verify_sheets([sheet_4mm], parts_4mm, kerf=p.kerf, edge_trim=p.edge_trim)
    eb = compute_edge_banding(parts_16mm)

    print("=== VERIFIED LOCKED CUTLIST (2000 × 1000 × 624 mm, 5 mm KERF, 5 mm EDGE TRIM) ===")
    print(f"16 mm Birch Ply : {stats_16['sheets']} sheets | {stats_16['total_parts']} parts | "
          f"Part area {stats_16['part_area_m2']:.3f} / {stats_16['gross_area_m2']:.2f} m² "
          f"({stats_16['util_gross_pct']:.1f}% gross, {stats_16['util_usable_pct']:.1f}% usable) | "
          f"Min gap verified = {stats_16['min_gap_mm']} mm")
    for sh in sheets_16mm:
        mx = max(pp.x + pp.w for pp in sh.placements)
        my = max(pp.y + pp.h for pp in sh.placements)
        print(f"  Sheet {sh.sheet_idx+1}: {len(sh.placements):2d} pcs | gross {sh.utilization_gross()*100:5.1f}% | "
              f"usable {sh.utilization_usable()*100:5.1f}% | bounds X≤{mx}/{p.sheet_length - p.edge_trim}, Y≤{my}/{p.sheet_width - p.edge_trim}")
    print(f"4 mm Birch Ply  : {stats_4['sheets']} sheet  | {stats_4['total_parts']} part  | "
          f"Part area {stats_4['part_area_m2']:.3f} / {stats_4['gross_area_m2']:.2f} m² ({stats_4['util_gross_pct']:.1f}% gross)")
    print(f"Edge Banding    : {eb['required_m']:.2f} m exposed + {eb['optional_drawer_tops_m']:.2f} m optional drawer tops "
          f"= {eb['total_m']:.2f} m total (order ~{eb['recommended_order_m']:.1f} m)")

    print("\n=== SENSITIVITY ANALYSIS ===")
    for row in run_sensitivity_table(p):
        print(f"  {row['case']:62s} -> {row['sheets']} sh (16 mm) | {row['util_gross_pct']:5.1f}% gross")

    elev_path = os.path.join(out_dir, "cabinet-elevation.svg")
    sheets_path = os.path.join(out_dir, "sheet-layouts.svg")
    generate_cabinet_elevation_svg(p, elev_path)
    generate_sheet_layouts_svg(sheets_16mm, sheet_4mm, sheets_path)
    print(f"\nGenerated verified SVGs:\n  - {elev_path}\n  - {sheets_path}")


if __name__ == "__main__":
    main()
