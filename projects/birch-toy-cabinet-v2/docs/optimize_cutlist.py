#!/usr/bin/env python3
"""
Parametric Birch Plywood Cabinet v2 Cutlist Optimizer, Guillotine Nester, and SVG Generator.

Locked Cabinet Specification (v2 — 4 Split Drawers + 6 Removable Shelves + Fixed Penthouse):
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
    """Parametric v2 cabinet specification (all dimensions in mm)."""
    height: int = 2000             # Total height including plinth
    width: int = 1000              # Total outer width
    side_depth: int = 620          # Carcass side panel depth (= unobstructed D_int)
    thickness: int = 16            # Structural plywood thickness
    back_thickness: int = 4        # Separate 4 mm surface-mounted back panel
    bumper_gap: int = 2            # Soft-close bumper gap behind overlay fronts

    plinth_height: int = 100       # Separate recessed plinth base height
    plinth_recess: int = 50        # Front toe-kick recess from carcass front edge

    # Vertical structure (v2: lower bay y=116..797 [681], C3 y=797..813, D2 y=813..1648 [835], C4 y=1648..1664, penthouse 320)
    lower_clear_h: int = 681       # Clear internal height in lower 2-tier drawer zone (y=116..797)
    penthouse_clear_h: int = 320   # Clear internal height in full-width top bay (y=1664..1984)

    # Shelves & nailers (v2: 6 removable shelves S1, 3 per upper bay on anti-tip locking pins)
    adj_shelf_depth: int = 565     # Clears front hinge arms & 16 mm rear nailers
    adj_shelves_per_bay: int = 3   # 3 per upper bay = 6 removable shelves total
    adj_shelf_ys: Tuple[int, int, int] = (1010, 1223, 1436)  # Default equal cubbies (197/197/197/196 mm)
    top_nailer_h: int = 80         # N1 height (y=1904..1984)
    mid_nailer_h: int = 70         # N2 height (y=813..883)

    # Reveals / overlays
    outer_reveal: int = 2          # Left, right, top outer reveal
    center_gap: int = 4            # Vertical gap between left & right doors/drawer fronts
    drawer_v_gap: int = 3          # Vertical gap between Tier 1 & Tier 2 drawer fronts
    zone_gap: int = 4              # Vertical gap between Tier 2 drawer front & upper doors

    # Drawer geometry (v2: 4 split drawers: 2 cols x 2 tiers)
    drawer_front_heights: Tuple[int, int] = (370, 330)  # Bottom DF1 (100..470), Upper Kid DF2 (473..803)
    drawer_box_heights: Tuple[int, int] = (280, 250)    # Bottom DS1/DB1 (136..416), Upper Kid DS2/DB2 (493..743)
    drawer_box_length: int = 590   # Fits 600 mm side-mount (30 mm spare) & undermount (exact NL-10)
    drawer_side_deduction: int = 26  # 2 x 12.7 mm rounded up to 26 mm total for bind-free DIY fit

    # Hinges (3x 35 mm 110 deg soft-close per 1191 mm door; anti-clash middle hinge below C4)
    hinge_ys: Tuple[int, int, int] = (907, 1580, 1898)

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
        return (self.carcass_height - 2 * self.thickness) - self.lower_clear_h - 2 * self.thickness - self.penthouse_clear_h

    @property
    def front_width(self) -> int:
        return (self.width - 2 * self.outer_reveal - self.center_gap) // 2

    @property
    def door_height(self) -> int:
        drawers_total_h = sum(self.drawer_front_heights) + (len(self.drawer_front_heights) - 1) * self.drawer_v_gap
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
    """Single wooden panel specification matching 01-design-and-ergonomics.md (v2)."""
    code: str
    name: str
    length: int                # Nominal grain-axis dimension (mm)
    width: int                 # Nominal cross-grain dimension (mm)
    qty: int
    thickness: int = 16
    grain_locked: bool = True  # True: length MUST run along 2400 mm sheet axis
    category: str = "carcass"
    edge_band_long: int = 0
    edge_band_short: int = 0
    edge_band_optional: bool = False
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
    w: int
    h: int
    rotated: bool
    uid: str
    part: Part


@dataclass
class CutLine:
    orientation: str  # "H" (rip along X, constant Y) or "V" (crosscut along Y, constant X)
    pos: int
    span_start: int
    span_end: int
    stage: int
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
# 2. Exact Locked v2 Part List Generator (48 x 16 mm + 1 x 4 mm = 49 Parts)
# =============================================================================

def generate_locked_parts(p: CabinetParams) -> Tuple[List[Part], List[Part]]:
    """
    Generate exact v2 wooden part lists synchronized with 01-design-and-ergonomics.md.
    Returns (parts_16mm, parts_4mm).
    """
    t = p.thickness
    W_int = p.internal_width      # 968
    bay_w = p.bay_width           # 476
    shelf_w = bay_w - 2           # 474
    fw = p.front_width            # 496
    dh = p.door_height            # 1191
    drw_in_w = p.drawer_inner_width   # 418
    drw_in_l = p.drawer_inner_length  # 558
    plinth_brace_l = (p.side_depth - p.plinth_recess) - 2 * t  # 538

    df1_h, df2_h = p.drawer_front_heights
    ds1_h, ds2_h = p.drawer_box_heights

    parts_16mm: List[Part] = [
        # Carcass structural panels (fixed)
        Part("C1", "Outer Side Panels (L/R)", p.carcass_height, p.side_depth, 2, 16, True, "carcass",
             edge_band_long=1, notes="Vertical grain; full carcass depth (620 mm)"),
        Part("C2", "Top & Bottom Carcass Panels", W_int, p.side_depth, 2, 16, True, "carcass",
             edge_band_long=1, notes="Horizontal grain; fixed structural top/bottom diaphragms"),
        Part("C3", "Fixed Mid-Shelf (Zone Divider)", W_int, p.side_depth, 1, 16, True, "carcass",
             edge_band_long=1, notes="Fixed shelf separating kid drawers & upper doors (y=797..813)"),
        Part("C4", "Fixed Upper-Top Shelf (Penthouse)", W_int, p.side_depth, 1, 16, True, "carcass",
             edge_band_long=1, notes="Fixed shelf center-supported by D2; forms 968×320 mm full-width top bay"),
        Part("D1", "Lower Center Vertical Divider", p.lower_clear_h, p.side_depth, 1, 16, True, "divider",
             edge_band_long=1, notes="Splits lower zone into two 476 mm drawer bays (y=116..797)"),
        Part("D2", "Upper Center Vertical Divider", p.upper_div_height, p.side_depth, 1, 16, True, "divider",
             edge_band_long=1, notes="Splits upper shelving zone (y=813..1648); supports C4 & prevents shelf sag"),

        # 6 Removable upper shelves (3 per bay on Ø5 mm anti-tip locking pins)
        Part("S1", "Removable Upper Shelves", shelf_w, p.adj_shelf_depth, 2 * p.adj_shelves_per_bay, 16, True, "shelf",
             edge_band_long=1, notes="Grain along 474 mm load span; 3 removable shelves per upper bay on anti-tip pins"),

        # Wall-anchoring nailers
        Part("N1", "Top Wall-Anchoring Nailer", W_int, p.top_nailer_h, 1, 16, True, "nailer",
             notes="Flush rear under top panel (y=1904..1984); carries anti-tip wall anchors"),
        Part("N2", "Mid Wall-Anchoring Nailers", bay_w, p.mid_nailer_h, 2, 16, True, "nailer",
             notes="Flush rear above C3 in each upper bay (y=813..883)"),

        # Plinth base
        Part("P1", "Plinth Front & Back Rails", p.width, p.plinth_height, 2, 16, True, "plinth",
             notes="100 mm tall plinth; front recessed 50 mm under carcass"),
        Part("P2", "Plinth Side & Center Stretchers", plinth_brace_l, p.plinth_height, 3, 16, False, "plinth",
             notes="Structural base stretchers flush with C1 outer sides & centered under D1"),

        # Visible fronts (2 upper doors + 4 drawer fronts)
        Part("DR1", "Upper Doors (Full Overlay)", dh, fw, 2, 16, True, "door",
             edge_band_long=2, edge_band_short=2, notes="1191×496 mm vertical grain matched pair cut from one strip; 3 hinges/door"),
        Part("DF1", f"Bottom Drawer Fronts ({df1_h} mm)", fw, df1_h, 2, 16, True, "drawer_front",
             edge_band_long=2, edge_band_short=2, notes="Horizontal grain matched across L/R pair (y=100..470)"),
        Part("DF2", f"Upper Kid Drawer Fronts ({df2_h} mm)", fw, df2_h, 2, 16, True, "drawer_front",
             edge_band_long=2, edge_band_short=2, notes="Horizontal grain matched across L/R pair (y=473..803)"),

        # 4 Split drawer boxes (2 cols x 2 tiers, all 16 mm)
        Part("DS1", f"Bottom Drawer Sides ({ds1_h} mm)", p.drawer_box_length, ds1_h, 4, 16, True, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="All 4 cut from one 280 mm strip"),
        Part("DB1", f"Bottom Drawer Sub-Front/Back ({ds1_h} mm)", drw_in_w, ds1_h, 4, 16, False, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="Fits between DS1 sides (450 - 32 = 418 mm)"),
        Part("DS2", f"Upper Kid Drawer Sides ({ds2_h} mm)", p.drawer_box_length, ds2_h, 4, 16, True, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="All 4 cut from one 250 mm strip"),
        Part("DB2", f"Upper Kid Drawer Sub-Front/Back ({ds2_h} mm)", drw_in_w, ds2_h, 4, 16, False, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="Fits between DS2 sides (450 - 32 = 418 mm)"),
        Part("DM1", "Drawer Bottoms (16 mm Inset)", drw_in_l, drw_in_w, 4, 16, False, "drawer_box",
             notes="Structural 16 mm ply inset inside drawer box; zero sag under wooden blocks/games"),
    ]

    parts_4mm: List[Part] = [
        Part("B1", "Back Panel (4 mm Surface-Mounted)", p.carcass_height - 4, p.width - 4, 1, 4, True, "back",
             notes="Separate 4 mm birch ply sheet; glued + fastened to carcass rear")
    ]

    return parts_16mm, parts_4mm


# =============================================================================
# 3. Strict Guillotine Uniform-620mm-Rip 5-Sheet Planner (v2)
# =============================================================================

def build_uniform_rip_plan(
    p: CabinetParams,
    parts_16mm: List[Part],
    parts_4mm: List[Part],
) -> Tuple[List[SheetLayout], SheetLayout]:
    """
    Build the exact, shop-optimized v2 5-sheet uniform-620mm-rip guillotine plan
    (48 x 16 mm parts across Sheets 1-5 + 1 x 4 mm back B1 on Sheet 6).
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
    stripB_h = uW - stripB_y  # 565 (at trim=5, kerf=5)

    c1_l = pmap["C1"].length  # 1900
    c2_l = pmap["C2"].length  # 968
    s1_l, s1_w = pmap["S1"].length, pmap["S1"].width  # 474 x 565
    dm_w, dm_l = pmap["DM1"].width, pmap["DM1"].length  # 418 (X when rot) x 558 (Y when rot)
    dr_l, dr_w = pmap["DR1"].length, pmap["DR1"].width  # 1191 x 496
    ds1_l, ds1_h = pmap["DS1"].length, pmap["DS1"].width  # 590 x 280
    ds2_l, ds2_h = pmap["DS2"].length, pmap["DS2"].width  # 590 x 250
    db1_l, db1_h = pmap["DB1"].length, pmap["DB1"].width  # 418 x 280
    db2_l, db2_h = pmap["DB2"].length, pmap["DB2"].width  # 418 x 250
    df1_l, df1_h = pmap["DF1"].length, pmap["DF1"].width  # 496 x 370
    df2_l, df2_h = pmap["DF2"].length, pmap["DF2"].width  # 496 x 330

    # -------------------------------------------------------------------------
    # SHEET 1: Side Panel C1-1, Removable Shelf S1-1, Matched Doors DR1-1 & DR1-2
    # -------------------------------------------------------------------------
    s1 = make_sheet(0, "Sheet 1 (16 mm) — Side C1-1, Matched Doors DR1-1/2, Shelf S1-1")
    add_cut(s1, "H", D, 0, uL, 1, f"Primary Rip @ {D} mm")
    # Strip A: C1-1 + S1-1
    place(s1, "C1", 0, 0)
    add_cut(s1, "V", c1_l, 0, D, 2, f"Crosscut C1-1 @ {c1_l}")
    sx = c1_l + K
    place(s1, "S1", sx, 0)
    if sx + s1_l < uL:
        add_cut(s1, "V", sx + s1_l, 0, D, 3)
    if s1_w < D:
        add_cut(s1, "H", s1_w, sx, sx + s1_l, 4)
        add_offcut(s1, sx, s1_w + K, s1_l, D - s1_w - K)
    # Strip B: DR1-1 (1191x496) + DR1-2 (1191x496) = 2387 <= 2390!
    add_cut(s1, "H", stripB_y + dr_w, 0, uL, 2, f"Sub-rip doors @ {dr_w} mm")
    place(s1, "DR1", 0, stripB_y)
    add_cut(s1, "V", dr_l, stripB_y, stripB_y + dr_w, 3, f"Crosscut DR1-1 @ {dr_l}")
    place(s1, "DR1", dr_l + K, stripB_y)
    dr2_end = 2 * dr_l + K
    if dr2_end < uL:
        add_cut(s1, "V", dr2_end, stripB_y, stripB_y + dr_w, 3)
    add_offcut(s1, 0, stripB_y + dr_w + K, uL, uW - (stripB_y + dr_w + K))
    s1.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Primary Rip**: Rip full length at **{D} mm** → Strip A ({D} mm) & Strip B ({stripB_h} mm).",
        f"**Strip A ({D} mm)**: Crosscut **C1-1** at `{c1_l} mm`; trim end offcut to **S1-1** (`{s1_l} × {s1_w} mm`, grain along {s1_l}).",
        f"**Strip B ({stripB_h} mm)**: Sub-rip full length to `{dr_w} mm` wide, then crosscut **DR1-1 & DR1-2** at `{dr_l} mm` each (continuous vertical grain matched pair; `{uL - dr2_end} mm` spare inside `{uL} mm`!).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 2: Side Panel C1-2, Removable Shelves S1-2..6, DB1-1 & DB1-2
    # -------------------------------------------------------------------------
    s2 = make_sheet(1, "Sheet 2 (16 mm) — Side C1-2, Removable Shelves S1-2..6, DB1-1/2")
    add_cut(s2, "H", D, 0, uL, 1, f"Primary Rip @ {D} mm")
    place(s2, "C1", 0, 0)
    add_cut(s2, "V", c1_l, 0, D, 2, f"Crosscut C1-2 @ {c1_l}")
    place(s2, "S1", sx, 0)
    if sx + s1_l < uL:
        add_cut(s2, "V", sx + s1_l, 0, D, 3)
    if s1_w < D:
        add_cut(s2, "H", s1_w, sx, sx + s1_l, 4)
        add_offcut(s2, sx, s1_w + K, s1_l, D - s1_w - K)
    # Strip B: 4x S1 (474x565) + right block 474x565 -> DB1-1 & DB1-2 (418x280 each, 280+5+280=565!)
    x = 0
    for i in range(4):
        place(s2, "S1", x, stripB_y)
        add_cut(s2, "V", x + s1_l, stripB_y, uW, 2, f"Crosscut S1-{i+3} @ {s1_l}")
        x += s1_l + K
    # Right block: x..uL (474 x 565)
    add_cut(s2, "H", stripB_y + db1_h, x, uL, 3, f"Sub-rip DB1 @ {db1_h} mm")
    place(s2, "DB1", x, stripB_y)
    place(s2, "DB1", x, stripB_y + db1_h + K)
    if x + db1_l < uL:
        add_cut(s2, "V", x + db1_l, stripB_y, uW, 4)
        add_offcut(s2, x + db1_l + K, stripB_y, uL - (x + db1_l + K), stripB_h)
    s2.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Primary Rip**: Rip full length at **{D} mm** → Strip A ({D} mm) & Strip B ({stripB_h} mm).",
        f"**Strip A ({D} mm)**: Crosscut **C1-2** at `{c1_l} mm`; trim end offcut to **S1-2** (`{s1_l} × {s1_w} mm`).",
        f"**Strip B ({stripB_h} mm)**: Crosscut four consecutive `{s1_l} mm` panels directly at full strip width → **S1-3, S1-4, S1-5, S1-6** (`{s1_l} × {s1_w} mm`, zero width trim!); sub-rip remaining `{uL - x} × {stripB_h} mm` end block in half at `{db1_h} mm` and trim to `{db1_l} mm` → **DB1-1 & DB1-2**.",
    ]

    # -------------------------------------------------------------------------
    # SHEET 3: Top/Bottom C2-1/2, DM1-1, 4x DS1 (280), DB1-3/4, DB2-1..3
    # -------------------------------------------------------------------------
    s3 = make_sheet(2, "Sheet 3 (16 mm) — Top/Bottom C2, DM1-1, Tier 1 Sides DS1, DB1/DB2")
    add_cut(s3, "H", D, 0, uL, 1, f"Primary Rip @ {D} mm")
    place(s3, "C2", 0, 0)
    add_cut(s3, "V", c2_l, 0, D, 2, f"Crosscut C2-1 @ {c2_l}")
    place(s3, "C2", c2_l + K, 0)
    c2_end = 2 * c2_l + K
    add_cut(s3, "V", c2_end, 0, D, 2, f"Crosscut C2-2 @ {c2_l}")
    dm_x = c2_end + K
    place(s3, "DM1", dm_x, 0, rot=True)
    if dm_x + dm_w < uL:
        add_cut(s3, "V", dm_x + dm_w, 0, D, 3)
    add_cut(s3, "H", dm_l, dm_x, dm_x + dm_w, 4)
    add_offcut(s3, dm_x, dm_l + K, dm_w, D - dm_l - K)
    # Strip B: Sub-rip 1 (280) = 4x DS1 (590x280); Sub-rip 2 (280) = DB1-3, DB1-4, DB2-1, DB2-2, DB2-3
    add_cut(s3, "H", stripB_y + ds1_h, 0, uL, 2, f"Sub-rip DS1 @ {ds1_h} mm")
    for i in range(4):
        place(s3, "DS1", i * (ds1_l + K), stripB_y)
        add_cut(s3, "V", i * (ds1_l + K) + ds1_l, stripB_y, stripB_y + ds1_h, 3)
    y_db = stripB_y + ds1_h + K  # 910 (height 280 to uW=1190)
    x = 0
    for code in ("DB1", "DB1", "DB2", "DB2", "DB2"):
        place(s3, code, x, y_db)
        add_cut(s3, "V", x + db1_l, y_db, uW, 3)
        x += db1_l + K
    # Trim top 30 mm off the 3x DB2 block (x = 2*(418+5) .. 5*418+4*5)
    db2_start = 2 * (db1_l + K)
    db2_end = 5 * db1_l + 4 * K
    add_cut(s3, "H", y_db + db2_h, db2_start, db2_end, 4, f"Trim DB2 to {db2_h} mm")
    add_offcut(s3, db2_end + K, y_db, uL - (db2_end + K), uW - y_db)
    s3.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Primary Rip**: Rip full length at **{D} mm** → Strip A ({D} mm) & Strip B ({stripB_h} mm).",
        f"**Strip A ({D} mm)**: Crosscut **C2-1 & C2-2** (`{c2_l} mm` each); trim right block to **DM1-1** (`{dm_w} × {dm_l} mm`).",
        f"**Strip B ({stripB_h} mm)**: Sub-rip in half at `{ds1_h} mm`: lower strip → **4× DS1** (`{ds1_l} × {ds1_h} mm`); upper strip → **DB1-3, DB1-4** (`{db1_l} × {db1_h} mm`) + **DB2-1, DB2-2, DB2-3** (`{db2_l} × {db2_h} mm`, trimmed by 30 mm).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 4: Fixed Shelves C3/C4, DM1-2, Fronts DF1/DF2, Plinth P1, Nailers N1/N2
    # -------------------------------------------------------------------------
    s4 = make_sheet(3, "Sheet 4 (16 mm) — Fixed C3/C4, DM1-2, Fronts DF1/DF2, Plinth P1, Nailers")
    add_cut(s4, "H", D, 0, uL, 1, f"Primary Rip @ {D} mm")
    place(s4, "C3", 0, 0)
    add_cut(s4, "V", c2_l, 0, D, 2, f"Crosscut C3 @ {c2_l}")
    place(s4, "C4", c2_l + K, 0)
    add_cut(s4, "V", c2_end, 0, D, 2, f"Crosscut C4 @ {c2_l}")
    place(s4, "DM1", dm_x, 0, rot=True)
    if dm_x + dm_w < uL:
        add_cut(s4, "V", dm_x + dm_w, 0, D, 3)
    add_cut(s4, "H", dm_l, dm_x, dm_x + dm_w, 4)
    add_offcut(s4, dm_x, dm_l + K, dm_w, D - dm_l - K)
    # Strip B: Sub-rip 1 (370): DF1-1, DF1-2, DF2-1, DF2-2; Sub-rip 2 (100): P1-1, P1-2; Sub-rip 3 (85): N1, N2-1, N2-2
    add_cut(s4, "H", stripB_y + df1_h, 0, uL, 2, f"Sub-rip DF1/DF2 @ {df1_h} mm")
    place(s4, "DF1", 0, stripB_y)
    add_cut(s4, "V", df1_l, stripB_y, stripB_y + df1_h, 3)
    place(s4, "DF1", df1_l + K, stripB_y)
    x_df2 = 2 * (df1_l + K)
    add_cut(s4, "V", x_df2 - K, stripB_y, stripB_y + df1_h, 3)
    place(s4, "DF2", x_df2, stripB_y)
    add_cut(s4, "V", x_df2 + df2_l, stripB_y, stripB_y + df1_h, 3)
    place(s4, "DF2", x_df2 + df2_l + K, stripB_y)
    df2_end = x_df2 + 2 * df2_l + K
    add_cut(s4, "V", df2_end, stripB_y, stripB_y + df1_h, 3)
    add_cut(s4, "H", stripB_y + df2_h, x_df2, df2_end, 4, f"Trim DF2 to {df2_h} mm")
    add_offcut(s4, df2_end + K, stripB_y, uL - (df2_end + K), df1_h)
    # Sub-rip 2: P1 (100)
    y_p1 = stripB_y + df1_h + K  # 1000
    p1_l, p1_h = pmap["P1"].length, pmap["P1"].width
    add_cut(s4, "H", y_p1 + p1_h, 0, uL, 2, f"Sub-rip P1 @ {p1_h} mm")
    place(s4, "P1", 0, y_p1)
    add_cut(s4, "V", p1_l, y_p1, y_p1 + p1_h, 3)
    place(s4, "P1", p1_l + K, y_p1)
    p1_end = 2 * p1_l + K
    add_cut(s4, "V", p1_end, y_p1, y_p1 + p1_h, 3)
    add_offcut(s4, p1_end + K, y_p1, uL - (p1_end + K), p1_h)
    # Sub-rip 3: Nailers (y_n = 1105..1190, 85 mm tall)
    y_n = y_p1 + p1_h + K
    n1_l, n1_h = pmap["N1"].length, pmap["N1"].width
    n2_l, n2_h = pmap["N2"].length, pmap["N2"].width
    place(s4, "N1", 0, y_n)
    add_cut(s4, "V", n1_l, y_n, uW, 3)
    x_n2 = n1_l + K
    place(s4, "N2", x_n2, y_n)
    add_cut(s4, "V", x_n2 + n2_l, y_n, uW, 3)
    place(s4, "N2", x_n2 + n2_l + K, y_n)
    n2_end = x_n2 + 2 * n2_l + K
    add_cut(s4, "V", n2_end, y_n, uW, 3)
    add_cut(s4, "H", y_n + n2_h, x_n2, n2_end, 4)
    add_offcut(s4, n2_end + K, y_n, uL - (n2_end + K), uW - y_n)
    s4.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Primary Rip**: Rip full length at **{D} mm** → Strip A ({D} mm) & Strip B ({stripB_h} mm).",
        f"**Strip A ({D} mm)**: Crosscut **C3 & C4** (`{c2_l} mm` each); trim right block to **DM1-2** (`{dm_w} × {dm_l} mm`).",
        f"**Strip B ({stripB_h} mm)**: Three full-length sub-rips: `{df1_h} mm` (**DF1-1, DF1-2** grain-matched + **DF2-1, DF2-2** trimmed to `{df2_h} mm`), `{p1_h} mm` (**P1-1, P1-2** at `{p1_l} mm`), and `{uW - y_n} mm` (**N1** `{n1_l}×{n1_h}` + **N2-1, N2-2** `{n2_l}×{n2_h}`).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 5: Dividers D1/D2, DM1-3/4, 4x DS2 (250), DB2-4, Plinth Stretchers P2 x3
    # -------------------------------------------------------------------------
    s5 = make_sheet(4, "Sheet 5 (16 mm) — Dividers D1/D2, DM1-3/4, Tier 2 Sides DS2, Plinth P2")
    add_cut(s5, "H", D, 0, uL, 1, f"Primary Rip @ {D} mm")
    d1_l = pmap["D1"].length  # 681
    d2_l = pmap["D2"].length  # 835
    place(s5, "D1", 0, 0)
    add_cut(s5, "V", d1_l, 0, D, 2, f"Crosscut D1 @ {d1_l}")
    place(s5, "D2", d1_l + K, 0)
    d2_end = d1_l + K + d2_l
    add_cut(s5, "V", d2_end, 0, D, 2, f"Crosscut D2 @ {d2_l}")
    # DM1-3 & DM1-4 rotated (418 x 558 each)
    dm3_x = d2_end + K
    place(s5, "DM1", dm3_x, 0, rot=True)
    add_cut(s5, "V", dm3_x + dm_w, 0, D, 3)
    dm4_x = dm3_x + dm_w + K
    place(s5, "DM1", dm4_x, 0, rot=True)
    dm4_end = dm4_x + dm_w
    if dm4_end < uL:
        add_cut(s5, "V", dm4_end, 0, D, 3)
    add_cut(s5, "H", dm_l, dm3_x, dm4_end, 4)
    add_offcut(s5, dm3_x, dm_l + K, dm4_end - dm3_x, D - dm_l - K)
    # Strip B: Sub-rip 1 (250): 4x DS2; Sub-rip 2 (250): DB2-4 + 3x P2 (unrotated 538x100!)
    add_cut(s5, "H", stripB_y + ds2_h, 0, uL, 2, f"Sub-rip DS2 @ {ds2_h} mm")
    for i in range(4):
        place(s5, "DS2", i * (ds2_l + K), stripB_y)
        add_cut(s5, "V", i * (ds2_l + K) + ds2_l, stripB_y, stripB_y + ds2_h, 3)
    y_r2 = stripB_y + ds2_h + K  # 880 (310 mm remaining to uW=1190!)
    place(s5, "DB2", 0, y_r2)
    add_cut(s5, "V", db2_l, y_r2, uW, 3)
    add_cut(s5, "H", y_r2 + db2_h, 0, db2_l, 4)
    add_offcut(s5, 0, y_r2 + db2_h + K, db2_l, uW - (y_r2 + db2_h + K))
    # Right block of top sub-strip: x = db2_l + K .. uL (1967 x 310 mm!) -> P2 x3 along bottom 100 mm
    p2_l, p2_h = pmap["P2"].length, pmap["P2"].width  # 538 x 100
    px0 = db2_l + K
    add_cut(s5, "H", y_r2 + p2_h, px0, uL, 3, f"Sub-rip P2 @ {p2_h} mm")
    for i in range(3):
        px = px0 + i * (p2_l + K)
        place(s5, "P2", px, y_r2)
        add_cut(s5, "V", px + p2_l, y_r2, y_r2 + p2_h, 4)
    p2_end = px0 + 3 * p2_l + 2 * K
    add_offcut(s5, p2_end + K, y_r2, uL - (p2_end + K), p2_h)
    add_offcut(s5, px0, y_r2 + p2_h + K, uL - px0, uW - (y_r2 + p2_h + K))
    s5.shop_steps = [
        f"Optional 5 mm factory-edge trim on all 4 edges (usable {uL} × {uW} mm).",
        f"**Primary Rip**: Rip full length at **{D} mm** → Strip A ({D} mm) & Strip B ({stripB_h} mm).",
        f"**Strip A ({D} mm)**: Crosscut **D1** (`{d1_l} mm`) & **D2** (`{d2_l} mm`); crosscut two `{dm_w} mm` panels trimmed to `{dm_l} mm` → **DM1-3 & DM1-4**.",
        f"**Strip B ({stripB_h} mm)**: Sub-rip `{ds2_h} mm` → **4× DS2** (`{ds2_l} × {ds2_h} mm`). From remaining `{uW - y_r2} mm` strip, crosscut **DB2-4** (`{db2_l} × {db2_h} mm`), then rip `{p2_h} mm` off the `{uL - px0} mm` block for **P2-1, P2-2, P2-3** (`{p2_l} × {p2_h} mm`, leaves large `{uL - px0} × {uW - (y_r2 + p2_h + K)} mm` spare offcut!).",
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

    return [s1, s2, s3, s4, s5], s6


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
    restarts: int = 150,
    seed: int = 42,
) -> List[SheetLayout]:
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
                raise ValueError(f"Part {inst.uid} exceeds usable sheet")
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
# 5. Independent Geometric, Kerf, Grain & Cutline Verifier
# =============================================================================

def verify_sheets(
    sheets: List[SheetLayout],
    expected_parts: List[Part],
    kerf: int = 5,
    edge_trim: int = 5,
    sheet_L: int = 2400,
    sheet_W: int = 1200,
) -> Dict[str, object]:
    expected = {pt.code: pt.qty for pt in expected_parts}
    found = {pt.code: 0 for pt in expected_parts}
    min_gap_observed = 10**9
    total_placed = 0

    for sh in sheets:
        for pp in sh.placements:
            total_placed += 1
            found[pp.part.code] = found.get(pp.part.code, 0) + 1
            if pp.x < edge_trim or pp.y < edge_trim:
                raise AssertionError(f"Sheet {sh.sheet_idx+1} {pp.uid}: violates trim ({pp.x}, {pp.y} < {edge_trim})")
            if pp.x + pp.w > sheet_L - edge_trim or pp.y + pp.h > sheet_W - edge_trim:
                raise AssertionError(f"Sheet {sh.sheet_idx+1} {pp.uid}: out of bounds")
            if pp.part.grain_locked and pp.rotated:
                raise AssertionError(f"Sheet {sh.sheet_idx+1} {pp.uid}: grain-locked part rotated!")
            exp_dim = (pp.part.width, pp.part.length) if pp.rotated else (pp.part.length, pp.part.width)
            if (pp.w, pp.h) != exp_dim:
                raise AssertionError(f"Sheet {sh.sheet_idx+1} {pp.uid}: dim mismatch")

        n = len(sh.placements)
        for i in range(n):
            a = sh.placements[i]
            for j in range(i + 1, n):
                b = sh.placements[j]
                gx = max(b.x - (a.x + a.w), a.x - (b.x + b.w))
                gy = max(b.y - (a.y + a.h), a.y - (b.y + b.h))
                sep = max(gx, gy)
                if sep < kerf:
                    raise AssertionError(f"KERF VIOLATION Sheet {sh.sheet_idx+1}: {a.uid} & {b.uid} gap={sep} < {kerf}")
                if sep < min_gap_observed:
                    min_gap_observed = sep

        for c in sh.cuts:
            for pp in sh.placements:
                if c.orientation == "H":
                    if (pp.x < c.span_end) and (pp.x + pp.w > c.span_start) and (pp.y < c.pos + kerf) and (pp.y + pp.h > c.pos):
                        raise AssertionError(f"Sheet {sh.sheet_idx+1}: H-cut at y={c.pos} slices {pp.uid}!")
                else:
                    if (pp.x < c.pos + kerf) and (pp.x + pp.w > c.pos) and (pp.y < c.span_end) and (pp.y + pp.h > c.span_start):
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
    req_mm = sum(pt.edge_band_mm() for pt in parts_16mm if not pt.edge_band_optional)
    opt_mm = sum(pt.edge_band_mm() for pt in parts_16mm if pt.edge_band_optional)
    return {
        "required_m": req_mm / 1000.0,
        "optional_drawer_tops_m": opt_mm / 1000.0,
        "total_m": (req_mm + opt_mm) / 1000.0,
        "recommended_order_m": ((req_mm + opt_mm) / 1000.0) * 1.15,
    }


# =============================================================================
# 6. SVG Generator 1: cabinet-elevation.svg (v2)
# =============================================================================

def generate_cabinet_elevation_svg(p: CabinetParams, out_path: str) -> None:
    S = 0.25
    W_svg, H_svg = 1280, 780
    floor_y = 655.0

    def sy(mm_from_floor: float) -> float:
        return floor_y - mm_from_floor * S

    x_front = 130.0
    x_cut = 525.0
    x_side = 945.0

    parts: List[str] = []
    parts.append(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_svg} {H_svg}" width="{W_svg}" height="{H_svg}">
  <defs>
    <style>
      .bg {{ fill: #FAFAF8; }}
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 19.5px; font-weight: 700; fill: #1F2937; }}
      .subtitle {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 11.8px; fill: #4B5563; }}
      .vtitle {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 13.5px; font-weight: 700; fill: #111827; }}
      .lbl {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10.5px; fill: #1F2937; }}
      .lbl-bold {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10.5px; font-weight: 700; fill: #111827; }}
      .lbl-sm {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 9.2px; fill: #374151; }}
      .dim-txt {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10px; font-weight: 600; fill: #1D4ED8; }}
      .dim-line {{ stroke: #1D4ED8; stroke-width: 1; fill: none; }}
      .ext-line {{ stroke: #93C5FD; stroke-width: 0.8; stroke-dasharray: 2,2; fill: none; }}
      .ply-cut {{ fill: #DFC092; stroke: #6B4A26; stroke-width: 1.1; }}
      .door {{ fill: #F4E7CE; stroke: #6B4A26; stroke-width: 1.2; }}
      .drawer-front {{ fill: #FCE9C8; stroke: #92400E; stroke-width: 1.2; }}
      .drawer-box {{ fill: #FEF3C7; fill-opacity: 0.72; stroke: #B45309; stroke-width: 1; stroke-dasharray: 3,2; }}
      .plinth {{ fill: #C9A97E; stroke: #6B4A26; stroke-width: 1.1; }}
      .nailer {{ fill: #FCA5A5; stroke: #B91C1C; stroke-width: 1.1; }}
      .back4 {{ fill: #9CA3AF; stroke: #4B5563; stroke-width: 0.9; }}
      .shelf-adj {{ fill: #CFE3C8; stroke: #2E6B3E; stroke-width: 1; stroke-dasharray: 4,2; }}
      .kid-zone {{ fill: #FEF3C7; fill-opacity: 0.35; }}
      .adult-zone {{ fill: #DBEAFE; fill-opacity: 0.30; }}
      .slide {{ fill: #4B5563; stroke: #1F2937; stroke-width: 0.8; }}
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
  <text x="36" y="36" class="title">Birch Toy Cabinet v2 — Technical Elevation &amp; Section (4 Drawers + 6 Removable Shelves)</text>
  <text x="36" y="55" class="subtitle">Locked v2: 2000 mm H × 1000 mm W × 624 mm Carcass D (642 mm Overall) | 4 Split 16 mm Drawers (600 mm Rails) | Fixed C4 Penthouse | 6 Removable S1 Shelves | 4 mm Back</text>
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

    parts.append(f'  <line x1="55" y1="{floor_y}" x2="1225" y2="{floor_y}" class="floor"/>')
    parts.append(f'  <text x="60" y="{floor_y + 15}" class="lbl-sm">FLOOR (y = 0 mm)</text>')

    # VIEW 1: FRONT ELEVATION
    fw_px = p.width * S
    parts.append(f'  <text x="{x_front + fw_px/2:.1f}" y="84" text-anchor="middle" class="vtitle">1. FRONT ELEVATION (Full Overlay)</text>')
    parts.append(f'  <rect x="{x_front - 14:.1f}" y="{sy(2000):.1f}" width="{fw_px + 28:.1f}" height="{(2000-807)*S:.1f}" rx="4" class="adult-zone"/>')
    parts.append(f'  <rect x="{x_front - 14:.1f}" y="{sy(807):.1f}" width="{fw_px + 28:.1f}" height="{(807-100)*S:.1f}" rx="4" class="kid-zone"/>')
    parts.append(f'  <rect x="{x_front:.1f}" y="{sy(2000):.1f}" width="{fw_px:.1f}" height="{1900*S:.1f}" fill="#5C4024" stroke="#452F1A" stroke-width="1"/>')
    parts.append(f'  <rect x="{x_front:.1f}" y="{sy(100):.1f}" width="{fw_px:.1f}" height="{100*S:.1f}" class="plinth"/>')
    parts.append(f'  <text x="{x_front + fw_px/2:.1f}" y="{sy(42):.1f}" text-anchor="middle" class="lbl-sm">PLINTH (100 mm H, 50 mm recessed)</text>')

    col_xs = [x_front + 2 * S, x_front + (2 + 496 + 4) * S]
    fw_front_px = 496 * S

    # Upper doors DR1 (y = 807..1998, H = 1191 mm)
    for idx, cx in enumerate(col_xs):
        parts.append(f'  <rect x="{cx:.1f}" y="{sy(1998):.1f}" width="{fw_front_px:.1f}" height="{1191*S:.1f}" class="door"/>')
        gx = cx + fw_front_px / 2
        parts.append(f'  <line x1="{gx:.1f}" y1="{sy(1680):.1f}" x2="{gx:.1f}" y2="{sy(1580):.1f}" stroke="#B48A5A" stroke-width="1"/>')
        parts.append(f'  <text x="{gx:.1f}" y="{sy(1480):.1f}" text-anchor="middle" class="lbl-bold">DR1-{idx+1}</text>')
        parts.append(f'  <text x="{gx:.1f}" y="{sy(1420):.1f}" text-anchor="middle" class="lbl-sm">1191 × 496</text>')
        parts.append(f'  <text x="{gx:.1f}" y="{sy(1365):.1f}" text-anchor="middle" class="lbl-sm">(Vert. Grain)</text>')
        # Adult bar pulls at y=1250..1378 (out of 3yo reach)
        hx = (cx + fw_front_px - 10) if idx == 0 else (cx + 7)
        parts.append(f'  <rect x="{hx:.1f}" y="{sy(1378):.1f}" width="3.5" height="{128*S:.1f}" rx="1.5" fill="#7C5A34"/>')
        # 3 Hinge cup locations on outer edge
        hinge_x = (cx + 4) if idx == 0 else (cx + fw_front_px - 8)
        for hy_mm in p.hinge_ys:
            parts.append(f'  <rect x="{hinge_x:.1f}" y="{sy(hy_mm) - 3:.1f}" width="4" height="6" fill="none" stroke="#6B7280" stroke-width="0.9"/>')

    # 2 Drawer tiers: DF2 (473..803, H=330), DF1 (100..470, H=370)
    tiers = [
        ("DF2", 473, 330, "Games / Puzzles"),
        ("DF1", 100, 370, "Blocks / Bulky"),
    ]
    for code, y0, h_mm, desc in tiers:
        for idx, cx in enumerate(col_xs):
            parts.append(f'  <rect x="{cx:.1f}" y="{sy(y0 + h_mm):.1f}" width="{fw_front_px:.1f}" height="{h_mm*S:.1f}" class="drawer-front"/>')
            px = cx + fw_front_px / 2 - 14
            py = sy(y0 + h_mm - 65)
            parts.append(f'  <rect x="{px:.1f}" y="{py:.1f}" width="28" height="4.5" rx="2.2" fill="#92400E"/>')
            parts.append(f'  <text x="{cx + fw_front_px/2:.1f}" y="{sy(y0 + h_mm/2 + 12):.1f}" text-anchor="middle" class="lbl-bold">{code}-{idx+1} ({h_mm})</text>')
            parts.append(f'  <text x="{cx + fw_front_px/2:.1f}" y="{sy(y0 + h_mm/2 - 42):.1f}" text-anchor="middle" class="lbl-sm">{desc}</text>')

    # 3yo height reference line (~980 mm)
    parts.append(f'  <line x1="{x_front - 22:.1f}" y1="{sy(980):.1f}" x2="{x_front + fw_px + 22:.1f}" y2="{sy(980):.1f}" stroke="#D97706" stroke-width="1.2" stroke-dasharray="5,3"/>')
    parts.append(f'  <text x="{x_front + fw_px + 25:.1f}" y="{sy(980) + 3:.1f}" class="lbl-sm" style="fill:#B45309;font-weight:700;">3yo Height (~98 cm)</text>')

    dim_v(x_front - 58, 0, 2000, "2000 mm (200 cm) TOTAL", offset_x=-8, ext_to_x=x_front)
    dim_v(x_front - 28, 0, 100, "100", offset_x=-8, ext_to_x=x_front)
    dim_v(x_front - 28, 100, 803, "703 (Kid Zone)", offset_x=-8, ext_to_x=x_front)
    dim_v(x_front - 28, 807, 1998, "1191 (Doors)", offset_x=-8, ext_to_x=x_front)
    dim_h(x_front, x_front + fw_px, sy(2000) - 22, "1000 mm (100 cm) OUTER WIDTH", text_dy=-6, ext_to_y=sy(2000))
    dim_h(col_xs[0], col_xs[0] + fw_front_px, floor_y + 28, "496 mm", text_dy=12, ext_to_y=floor_y)
    dim_h(col_xs[1], col_xs[1] + fw_front_px, floor_y + 28, "496 mm", text_dy=12, ext_to_y=floor_y)
    parts.append(f'  <text x="{x_front + fw_px/2:.1f}" y="{floor_y + 52:.1f}" text-anchor="middle" class="lbl-sm">Reveals: 2 mm outer/top | 4 mm center &amp; zone | 3 mm drawer gap</text>')

    # VIEW 2: FRONT INTERNAL CUTAWAY
    parts.append(f'  <text x="{x_cut + fw_px/2:.1f}" y="84" text-anchor="middle" class="vtitle">2. INTERNAL LAYOUT (Fronts Removed)</text>')
    parts.append(f'  <rect x="{x_cut:.1f}" y="{sy(2000):.1f}" width="{fw_px:.1f}" height="{1900*S:.1f}" fill="#F8F5EE" stroke="#6B4A26" stroke-width="1"/>')
    parts.append(f'  <rect x="{x_cut + 16*S:.1f}" y="{sy(1984):.1f}" width="{968*S:.1f}" height="{(1984-813)*S:.1f}" class="adult-zone"/>')
    parts.append(f'  <rect x="{x_cut + 16*S:.1f}" y="{sy(797):.1f}" width="{968*S:.1f}" height="{681*S:.1f}" class="kid-zone"/>')

    # Plinth (P2 flush with C1 at x=0..16, 492..508, 984..1000)
    parts.append(f'  <rect x="{x_cut:.1f}" y="{sy(100):.1f}" width="{fw_px:.1f}" height="{100*S:.1f}" class="plinth"/>')
    parts.append(f'  <rect x="{x_cut:.1f}" y="{sy(100):.1f}" width="{16*S:.1f}" height="{100*S:.1f}" class="ply-cut"/>')
    parts.append(f'  <rect x="{x_cut + 492*S:.1f}" y="{sy(100):.1f}" width="{16*S:.1f}" height="{100*S:.1f}" class="ply-cut"/>')
    parts.append(f'  <rect x="{x_cut + 984*S:.1f}" y="{sy(100):.1f}" width="{16*S:.1f}" height="{100*S:.1f}" class="ply-cut"/>')

    # Outer sides C1 & fixed horizontals C2 (100, 1984), C3 (797), C4 (1648)
    parts.append(f'  <rect x="{x_cut:.1f}" y="{sy(2000):.1f}" width="{16*S:.1f}" height="{1900*S:.1f}" class="ply-cut"/>')
    parts.append(f'  <rect x="{x_cut + 984*S:.1f}" y="{sy(2000):.1f}" width="{16*S:.1f}" height="{1900*S:.1f}" class="ply-cut"/>')
    for y0 in (100, 797, 1648, 1984):
        parts.append(f'  <rect x="{x_cut + 16*S:.1f}" y="{sy(y0 + 16):.1f}" width="{968*S:.1f}" height="{16*S:.1f}" class="ply-cut"/>')

    # Center dividers D1 (116..797, H=681) & D2 (813..1648, H=835)
    parts.append(f'  <rect x="{x_cut + 492*S:.1f}" y="{sy(797):.1f}" width="{16*S:.1f}" height="{681*S:.1f}" class="ply-cut"/>')
    parts.append(f'  <rect x="{x_cut + 492*S:.1f}" y="{sy(1648):.1f}" width="{16*S:.1f}" height="{835*S:.1f}" class="ply-cut"/>')

    # Wall nailers N1 (1904..1984) & N2 (813..883)
    parts.append(f'  <rect x="{x_cut + 16*S:.1f}" y="{sy(1984):.1f}" width="{968*S:.1f}" height="{80*S:.1f}" class="nailer" fill-opacity="0.55"/>')
    parts.append(f'  <text x="{x_cut + 500*S:.1f}" y="{sy(1934):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#991B1B;font-weight:700;">N1 Wall Nailer (968×80)</text>')
    for bx_mm in (16, 508):
        parts.append(f'  <rect x="{x_cut + bx_mm*S:.1f}" y="{sy(883):.1f}" width="{476*S:.1f}" height="{70*S:.1f}" class="nailer" fill-opacity="0.55"/>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 238)*S:.1f}" y="{sy(840):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#991B1B;font-weight:700;">N2 (476×70)</text>')

    parts.append(f'  <text x="{x_cut + 500*S:.1f}" y="{sy(1775):.1f}" text-anchor="middle" class="lbl-bold">FIXED C4 PENTHOUSE (968 × 320 mm)</text>')
    parts.append(f'  <text x="{x_cut + 500*S:.1f}" y="{sy(1715):.1f}" text-anchor="middle" class="lbl-sm">Full-width bay for oversized boxes</text>')

    # 6 Removable shelves S1 (3 per upper bay at y = 1010, 1223, 1436)
    for bx_mm in (17, 509):
        for sh_y in p.adj_shelf_ys:
            parts.append(f'  <rect x="{x_cut + bx_mm*S:.1f}" y="{sy(sh_y + 16):.1f}" width="{474*S:.1f}" height="{16*S:.1f}" class="shelf-adj"/>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 237)*S:.1f}" y="{sy(1545):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#166534;font-weight:700;">3× Removable S1</text>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 237)*S:.1f}" y="{sy(1325):.1f}" text-anchor="middle" class="lbl-sm">474 × 565 mm</text>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 237)*S:.1f}" y="{sy(1115):.1f}" text-anchor="middle" class="lbl-sm">(anti-tip Ø5 pins)</text>')

    # 4 Split drawer boxes (y=136..416 [280 H] and y=493..743 [250 H])
    box_tiers = [(136, 280, "Box 450×280"), (493, 250, "Box 450×250")]
    for bx_mm in (16, 508):
        for y0, bh, blbl in box_tiers:
            parts.append(f'  <rect x="{x_cut + (bx_mm + 13)*S:.1f}" y="{sy(y0 + bh):.1f}" width="{450*S:.1f}" height="{bh*S:.1f}" class="drawer-box"/>')
            parts.append(f'  <rect x="{x_cut + (bx_mm + 2)*S:.1f}" y="{sy(y0 + bh/2 + 22):.1f}" width="{10*S:.1f}" height="{44*S:.1f}" class="slide"/>')
            parts.append(f'  <rect x="{x_cut + (bx_mm + 464)*S:.1f}" y="{sy(y0 + bh/2 + 22):.1f}" width="{10*S:.1f}" height="{44*S:.1f}" class="slide"/>')
            parts.append(f'  <text x="{x_cut + (bx_mm + 238)*S:.1f}" y="{sy(y0 + bh/2 - 14):.1f}" text-anchor="middle" class="lbl-sm">{blbl}</text>')

    dim_v(x_cut + fw_px + 28, 116, 797, "681 (Lower)", offset_x=11, ext_to_x=x_cut + fw_px)
    dim_v(x_cut + fw_px + 28, 813, 1648, "835 (6 Remov. S1)", offset_x=11, ext_to_x=x_cut + fw_px)
    dim_v(x_cut + fw_px + 28, 1664, 1984, "320 (Top)", offset_x=11, ext_to_x=x_cut + fw_px)
    dim_h(x_cut + 16*S, x_cut + 492*S, sy(2000) - 22, "476 bay", text_dy=-6, ext_to_y=sy(2000))
    dim_h(x_cut + 508*S, x_cut + 984*S, sy(2000) - 22, "476 bay", text_dy=-6, ext_to_y=sy(2000))
    parts.append(f'  <text x="{x_cut + fw_px/2:.1f}" y="{floor_y + 28:.1f}" text-anchor="middle" class="lbl-sm">16 + 476 + 16 (D1/D2) + 476 + 16 = 1000 mm</text>')
    parts.append(f'  <text x="{x_cut + fw_px/2:.1f}" y="{floor_y + 44:.1f}" text-anchor="middle" class="lbl-sm">4 Split 16 mm Drawers | 13 mm/side slide clearance → 450 mm outer box</text>')

    # VIEW 3: SIDE SECTION
    wall_x = x_side + p.overall_depth * S
    carc_front_x = x_side + (p.thickness + p.bumper_gap) * S
    carc_rear_x = carc_front_x + p.side_depth * S
    parts.append(f'  <text x="{x_side + p.overall_depth*S/2:.1f}" y="84" text-anchor="middle" class="vtitle">3. SIDE SECTION (Depth &amp; Rails)</text>')
    parts.append(f'  <rect x="{wall_x:.1f}" y="{sy(2100):.1f}" width="24" height="{2100*S:.1f}" fill="url(#wallHatch)" stroke="#6B7280" stroke-width="1"/>')
    parts.append(f'  <text x="{wall_x + 36:.1f}" y="{sy(1450):.1f}" transform="rotate(-90 {wall_x + 36:.1f} {sy(1450):.1f})" text-anchor="middle" class="lbl-bold" style="fill:#4B5563;">STRUCTURAL WALL</text>')

    parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(2000):.1f}" width="{p.side_depth*S:.1f}" height="{1900*S:.1f}" fill="#F8F5EE" stroke="#7C5A34" stroke-width="1.2"/>')
    parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(1984):.1f}" width="{p.side_depth*S:.1f}" height="{(1984-813)*S:.1f}" class="adult-zone"/>')
    parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(797):.1f}" width="{p.side_depth*S:.1f}" height="{681*S:.1f}" class="kid-zone"/>')
    parts.append(f'  <rect x="{carc_rear_x:.1f}" y="{sy(1998):.1f}" width="{4*S:.1f}" height="{1896*S:.1f}" class="back4"/>')

    plinth_x = carc_front_x + p.plinth_recess * S
    parts.append(f'  <rect x="{plinth_x:.1f}" y="{sy(100):.1f}" width="{570*S:.1f}" height="{100*S:.1f}" class="plinth"/>')
    parts.append(f'  <text x="{plinth_x + 285*S:.1f}" y="{sy(42):.1f}" text-anchor="middle" class="lbl-sm">Plinth 570 D</text>')

    for y0 in (100, 797, 1648, 1984):
        parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(y0 + 16):.1f}" width="{p.side_depth*S:.1f}" height="{16*S:.1f}" class="ply-cut"/>')
    for sh_y in p.adj_shelf_ys:
        parts.append(f'  <rect x="{carc_front_x + 20*S:.1f}" y="{sy(sh_y + 16):.1f}" width="{565*S:.1f}" height="{16*S:.1f}" class="shelf-adj"/>')
    parts.append(f'  <text x="{carc_front_x + 300*S:.1f}" y="{sy(1525):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#166534;font-weight:700;">6× Removable S1 (565 D)</text>')

    nailer_x = carc_rear_x - 16 * S
    parts.append(f'  <rect x="{nailer_x:.1f}" y="{sy(1984):.1f}" width="{16*S:.1f}" height="{80*S:.1f}" class="nailer"/>')
    parts.append(f'  <rect x="{nailer_x:.1f}" y="{sy(883):.1f}" width="{16*S:.1f}" height="{70*S:.1f}" class="nailer"/>')
    for ay_mm, albl in [(1944, "Anti-Tip Anchor (N1)"), (848, "Anti-Tip Anchor (N2)")]:
        parts.append(f'  <line x1="{nailer_x - 4:.1f}" y1="{sy(ay_mm):.1f}" x2="{wall_x + 18:.1f}" y2="{sy(ay_mm):.1f}" stroke="#B91C1C" stroke-width="2" marker-end="url(#arr-red)"/>')
        parts.append(f'  <text x="{carc_front_x + 280*S:.1f}" y="{sy(ay_mm) + 3:.1f}" text-anchor="middle" class="lbl-sm" style="fill:#B91C1C;font-weight:700;">{albl}</text>')

    # Overlay doors & drawer fronts
    parts.append(f'  <rect x="{x_side:.1f}" y="{sy(1998):.1f}" width="{16*S:.1f}" height="{1191*S:.1f}" class="door"/>')
    for y0, h_mm in [(100, 370), (473, 330)]:
        parts.append(f'  <rect x="{x_side:.1f}" y="{sy(y0 + h_mm):.1f}" width="{16*S:.1f}" height="{h_mm*S:.1f}" class="drawer-front"/>')

    # 2 Drawer tiers (boxes 590 D + 600 mm rails)
    for y0, bh in [(136, 280), (493, 250)]:
        parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(y0 + bh):.1f}" width="{590*S:.1f}" height="{bh*S:.1f}" class="drawer-box"/>')
        parts.append(f'  <rect x="{carc_front_x + 16*S:.1f}" y="{sy(y0 + 16):.1f}" width="{558*S:.1f}" height="{16*S:.1f}" fill="#D4A574" stroke="#92400E" stroke-width="0.7"/>')
        parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(y0 + bh/2 + 22):.1f}" width="{600*S:.1f}" height="{44*S:.1f}" class="slide" fill-opacity="0.75"/>')
    parts.append(f'  <text x="{carc_front_x + 295*S:.1f}" y="{sy(614):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#FFFFFF;font-weight:700;">600 mm Slide / 590 Box</text>')
    parts.append(f'  <rect x="{carc_front_x + 590*S:.1f}" y="{sy(793):.1f}" width="{30*S:.1f}" height="{673*S:.1f}" fill="#10B981" fill-opacity="0.22"/>')
    parts.append(f'  <text x="{carc_front_x + 605*S:.1f}" y="{sy(360):.1f}" transform="rotate(-90 {carc_front_x + 605*S:.1f} {sy(360):.1f})" text-anchor="middle" class="lbl-sm" style="fill:#047857;font-weight:700;">30 mm rear gap</text>')

    dim_h(x_side, wall_x, sy(2000) - 42, "642 mm OVERALL", text_dy=-5, ext_to_y=sy(2000))
    dim_h(carc_front_x, wall_x, sy(2000) - 20, "624 (620+4 back)", text_dy=-5, ext_to_y=sy(2000))
    dim_h(carc_front_x, carc_front_x + 590*S, floor_y + 24, "590 Box (600 Rail)", text_dy=12, ext_to_y=floor_y)
    dim_h(carc_front_x, plinth_x, floor_y + 46, "50", text_dy=12, ext_to_y=floor_y)
    parts.append(f'  <text x="{x_side + p.overall_depth*S/2:.1f}" y="{floor_y + 72:.1f}" text-anchor="middle" class="lbl-sm">4 mm Back B1 (1896×996) surface-mounted on rear</text>')

    ly = 744
    legend = [
        ("#FEF3C7", "#B45309", "Kid Zone (y=100–803 mm, 4 split drawers)"),
        ("#DBEAFE", "#1D4ED8", "Adult Zone (y=807–2000 mm, doors/C4)"),
        ("#CFE3C8", "#2E6B3E", "6× Removable Shelves S1"),
        ("#FCA5A5", "#B91C1C", "16 mm Wall Nailers (N1/N2)"),
        ("#9CA3AF", "#4B5563", "4 mm Back (B1)"),
    ]
    lx = 36.0
    for fill, stroke, txt in legend:
        parts.append(f'  <rect x="{lx:.1f}" y="{ly - 10:.1f}" width="13" height="11" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
        parts.append(f'  <text x="{lx + 17:.1f}" y="{ly - 1:.1f}" class="lbl-sm">{html.escape(txt)}</text>')
        lx += 17 + len(txt) * 5.0 + 18

    parts.append("</svg>\n")
    svg_text = "\n".join(parts)
    ET.fromstring(svg_text)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg_text)


# =============================================================================
# 7. SVG Generator 2: sheet-layouts.svg (v2)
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
    S = 0.27
    sw_px = 2400 * S
    sh_px = 1200 * S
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
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 20.5px; font-weight: 700; fill: #111827; }}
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
  <text x="{pad_x:.0f}" y="36" class="title">Cabinet v2 Sheet Nesting Layouts — 5× 16 mm Birch Ply + 1× 4 mm Back (2400 × 1200 mm)</text>
  <text x="{pad_x:.0f}" y="56" class="sub">Strict 5 mm Saw Kerf (red bands) | 5 mm Factory Edge Trim Perimeter (usable 2390 × 1190 mm) | All 5 Structural Sheets Start with Identical 620 mm Primary Rip | 48×16 mm + 1×4 mm = 49 Parts</text>
''')

    for idx, sh in enumerate(all_sheets):
        col = idx % 2
        row = idx // 2
        ox = pad_x + col * (sw_px + col_gap)
        oy = top_y + row * (sh_px + row_gap)

        ug = sh.utilization_gross() * 100.0
        uu = sh.utilization_usable() * 100.0
        out.append(f'  <text x="{ox:.1f}" y="{oy - 22:.1f}" class="sh-title">{html.escape(sh.title)}</text>')
        out.append(
            f'  <text x="{ox + sw_px:.1f}" y="{oy - 6:.1f}" text-anchor="end" class="sh-meta">'
            f'{len(sh.placements)} pcs | {ug:.1f}% gross ({uu:.1f}% usable)</text>'
        )
        out.append(
            f'  <line x1="{ox:.1f}" y1="{oy - 9:.1f}" x2="{ox + 72:.1f}" y2="{oy - 9:.1f}" '
            f'stroke="#6B7280" stroke-width="1.1" marker-end="url(#grainArr)"/>'
        )
        out.append(f'  <text x="{ox + 78:.1f}" y="{oy - 6:.1f}" class="off-lbl">Face Grain (2400 mm →)</text>')
        out.append(f'  <rect x="{ox:.1f}" y="{oy:.1f}" width="{sw_px:.1f}" height="{sh_px:.1f}" class="sheet-bg"/>')

        if sh.edge_trim > 0:
            tpx = sh.edge_trim * S
            out.append(
                f'  <rect x="{ox + tpx:.1f}" y="{oy + tpx:.1f}" '
                f'width="{sw_px - 2*tpx:.1f}" height="{sh_px - 2*tpx:.1f}" class="trim-zone"/>'
            )

        def rect_svg(x_mm: int, y_mm: int, w_mm: int, h_mm: int) -> Tuple[float, float, float, float]:
            rx = ox + x_mm * S
            rw = w_mm * S
            rh = h_mm * S
            ry = oy + sh_px - (y_mm + h_mm) * S
            return rx, ry, rw, rh

        for oc in sh.offcuts:
            rx, ry, rw, rh = rect_svg(oc.x, oc.y, oc.w, oc.h)
            out.append(f'  <rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" class="offcut"/>')
            if rw >= 76 and rh >= 18:
                out.append(
                    f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 + 3:.1f}" text-anchor="middle" class="off-lbl">'
                    f'Offcut {oc.w}×{oc.h}</text>'
                )
            elif rw >= 48 and rh >= 26:
                out.append(f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 - 2:.1f}" text-anchor="middle" class="off-lbl" style="font-size:7.4px;">Offcut</text>')
                out.append(f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 + 7:.1f}" text-anchor="middle" class="off-lbl" style="font-size:7.4px;">{oc.w}×{oc.h}</text>')

        for c in sh.cuts:
            if c.orientation == "H":
                rx, ry, rw, rh = rect_svg(c.span_start, c.pos, c.span_end - c.span_start, sh.kerf)
            else:
                rx, ry, rw, rh = rect_svg(c.pos, c.span_start, sh.kerf, c.span_end - c.span_start)
            out.append(f'  <rect x="{rx:.1f}" y="{ry:.1f}" width="{max(rw, 1.1):.1f}" height="{max(rh, 1.1):.1f}" class="kerf-band"/>')

        for pp in sh.placements:
            rx, ry, rw, rh = rect_svg(pp.x, pp.y, pp.w, pp.h)
            fill, stroke = CATEGORY_COLORS.get(pp.part.category, ("#E5E7EB", "#374151"))
            out.append(f'  <rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
            cx = rx + rw / 2.0
            cy = ry + rh / 2.0
            rot_tag = " (R)" if pp.rotated else ""
            dim_txt = f"{pp.w}×{pp.h}"
            code_txt = f"{pp.uid}{rot_tag}"

            if rh < 24:
                fs = 8.2 if rw >= 110 else 7.2
                out.append(f'  <text x="{cx:.1f}" y="{cy + 3:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs}px;">{html.escape(code_txt)} ({dim_txt})</text>')
            else:
                fs_code = 10.5 if (rw >= 95 and rh >= 50) else (8.8 if rw >= 58 else 7.6)
                fs_dim = 9.0 if (rw >= 95 and rh >= 50) else (7.6 if rw >= 58 else 6.8)
                out.append(f'  <text x="{cx:.1f}" y="{cy - 1.5:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs_code}px;">{html.escape(code_txt)}</text>')
                out.append(f'  <text x="{cx:.1f}" y="{cy + fs_dim + 1.5:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_dim}px;">{dim_txt}</text>')
                if pp.part.grain_locked and rw >= 115 and rh >= 65:
                    out.append(
                        f'  <line x1="{cx - 18:.1f}" y1="{cy + fs_dim + 9:.1f}" '
                        f'x2="{cx + 18:.1f}" y2="{cy + fs_dim + 9:.1f}" '
                        f'stroke="{stroke}" stroke-opacity="0.55" stroke-width="0.9" marker-end="url(#grainArr)"/>'
                    )

        out.append(f'  <text x="{ox:.1f}" y="{oy + sh_px + 13:.1f}" class="off-lbl">0</text>')
        out.append(f'  <text x="{ox + sw_px/2:.1f}" y="{oy + sh_px + 13:.1f}" text-anchor="middle" class="off-lbl">2400 mm (X / Grain Axis)</text>')
        out.append(f'  <text x="{ox + sw_px:.1f}" y="{oy + sh_px + 13:.1f}" text-anchor="end" class="off-lbl">2400</text>')
        out.append(f'  <text x="{ox - 6:.1f}" y="{oy + sh_px:.1f}" text-anchor="end" class="off-lbl">0</text>')
        primary_rip_mm = 620 if sh.thickness == 16 else 996
        tick_y = oy + sh_px - (sh.edge_trim + primary_rip_mm) * S + 3
        out.append(f'  <text x="{ox - 6:.1f}" y="{tick_y:.1f}" text-anchor="end" class="off-lbl" style="fill:#B91C1C;font-weight:700;">{primary_rip_mm}</text>')
        out.append(f'  <text x="{ox - 6:.1f}" y="{oy + 8:.1f}" text-anchor="end" class="off-lbl">1200</text>')

    ly = H_svg - 24
    lx = pad_x
    legend_items = [
        ("carcass", "Carcass (C1–C4)"),
        ("divider", "Dividers (D1–D2)"),
        ("shelf", "6× Removable S1"),
        ("door", "Doors (DR1)"),
        ("drawer_front", "Drawer Fronts (DF1–DF2)"),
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
    ET.fromstring(svg_text)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(svg_text)


# =============================================================================
# 8. Main Entrypoint
# =============================================================================

def run_sensitivity_table(base: CabinetParams) -> List[Dict[str, object]]:
    rows: List[Dict[str, object]] = []

    def eval_case(label: str, params: CabinetParams, try_uniform: bool = False):
        p16, _ = generate_locked_parts(params)
        if try_uniform:
            try:
                sh, _ = build_uniform_rip_plan(params, p16, [Part("B1", "Back", params.carcass_height - 4, params.width - 4, 1, 4)])
                st = verify_sheets(sh, p16, kerf=params.kerf, edge_trim=params.edge_trim)
                rows.append({"case": label, **st})
                return
            except AssertionError:
                pass
        sh = pack_guillotine_general(p16, kerf=params.kerf, edge_trim=params.edge_trim, restarts=150)
        st = verify_sheets(sh, p16, kerf=params.kerf, edge_trim=params.edge_trim)
        rows.append({"case": label, **st})

    eval_case("LOCKED v2: 2000×1000×624, 4 drw, 6 S1, 5mm kerf, 5mm trim", base, try_uniform=True)
    eval_case("Same @ 3 mm kerf, 5 mm trim", dataclasses.replace(base, kerf=3), try_uniform=True)
    eval_case("Same @ 5 mm kerf, 0 mm trim (factory edges square)", dataclasses.replace(base, edge_trim=0), try_uniform=True)
    eval_case("Concealed undermount 434 mm inner W, 5 mm kerf, 5 mm trim", dataclasses.replace(base, drawer_side_deduction=10))
    eval_case("Drawer box 600 mm (instead of 590 mm), 5 mm kerf, 0 trim", dataclasses.replace(base, drawer_box_length=600, edge_trim=0))
    eval_case("Side depth 630 mm (D_out 634), 590 box, 5 mm kerf, 0 trim", dataclasses.replace(base, side_depth=630, edge_trim=0))
    return rows


def main() -> None:
    out_dir = os.path.dirname(os.path.abspath(__file__))
    p = CabinetParams()
    parts_16mm, parts_4mm = generate_locked_parts(p)

    sheets_16mm, sheet_4mm = build_uniform_rip_plan(p, parts_16mm, parts_4mm)
    stats_16 = verify_sheets(sheets_16mm, parts_16mm, kerf=p.kerf, edge_trim=p.edge_trim)
    stats_4 = verify_sheets([sheet_4mm], parts_4mm, kerf=p.kerf, edge_trim=p.edge_trim)
    eb = compute_edge_banding(parts_16mm)

    print("=== VERIFIED LOCKED v2 CUTLIST (2000 × 1000 × 624 mm, 4 DRAWERS, 6 REMOVABLE S1, 5 mm KERF + 5 mm TRIM) ===")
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

    print("\n=== SENSITIVITY ANALYSIS (v2) ===")
    for row in run_sensitivity_table(p):
        print(f"  {row['case']:62s} -> {row['sheets']} sh (16 mm) | {row['util_gross_pct']:5.1f}% gross")

    elev_path = os.path.join(out_dir, "cabinet-elevation.svg")
    sheets_path = os.path.join(out_dir, "sheet-layouts.svg")
    generate_cabinet_elevation_svg(p, elev_path)
    generate_sheet_layouts_svg(sheets_16mm, sheet_4mm, sheets_path)
    print(f"\nGenerated verified v2 SVGs:\n  - {elev_path}\n  - {sheets_path}")


if __name__ == "__main__":
    main()
