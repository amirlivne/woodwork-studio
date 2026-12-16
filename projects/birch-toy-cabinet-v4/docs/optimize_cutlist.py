#!/usr/bin/env python3
"""
Parametric Birch Plywood Cabinet v4 Cutlist Optimizer, Guillotine Nester, and SVG Generator.

Locked Cabinet Specification (v4 — 500 mm Rails, Full 2000 x 1000 x 524 mm on 4 x 16 mm + 1 x 4 mm):
  - Overall outer dimensions : 2000 mm H x 1000 mm W x 524 mm carcass D (542 mm incl. fronts + bumpers)
  - Carcass material         : 16 mm birch plywood in 2440 x 1220 mm sheets (face grain along 2440 mm)
  - Back panel material      : 4 mm birch plywood (1 separate 2440 x 1220 mm sheet; 2-piece split B1a 711x996 + B1b 1185x996 at C3 top y=813)
  - Cut kerf allowance       : 6 mm on EVERY cut (3 mm saw blade + 3 mm safety allowance), both lumberyard rough cuts and home cuts
  - Factory edge trim        : 5 mm on all 4 outer edges (usable sheet area = 2430 x 1210 mm; lumberyard rough edges are reference edges)

Outputs generated when run directly:
  - Verified 4-sheet (16 mm) + 1-sheet (4 mm) guillotine nesting report & sensitivity study
  - cabinet-elevation.svg    (Front Elevation, Internal Cutaway, Side Section)
  - sheet-layouts.svg        (All 4 x 16 mm sheets + 1 x 4 mm back sheet = 5 sheets total)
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
    """Parametric v4 cabinet specification (all dimensions in mm)."""
    height: int = 2000             # Full 2 m total height including 100 mm plinth
    width: int = 1000              # Full 1 m outer width
    side_depth: int = 520          # Carcass side panel depth (= unobstructed D_int for 500 mm rails!)
    thickness: int = 16            # Structural plywood thickness
    back_thickness: int = 4        # Separate 4 mm surface-mounted back panel
    bumper_gap: int = 2            # Soft-close bumper gap behind overlay fronts

    plinth_height: int = 100       # Separate recessed plinth base height
    plinth_recess: int = 50        # Front toe-kick recess from carcass front edge (plinth D = 470 mm)

    # Vertical structure (same ergonomic proportions as v2!)
    lower_clear_h: int = 681       # Clear internal height in lower 2-tier drawer zone (y=116..797)
    penthouse_clear_h: int = 320   # Clear internal height in full-width top bay (y=1664..1984)

    # Shelves & nailers (v4: 4 removable shelves S1, 2 per upper bay on anti-tip locking pins)
    adj_shelf_depth: int = 465     # z=20..485 from carcass front -> 20 mm front & 19 mm clear of N2
    adj_shelves_per_bay: int = 2   # 2 per upper bay = 4 removable shelves total (locked for 4 sheets!)
    adj_shelf_ys: Tuple[int, int] = (1091, 1379)  # Default heights on the 963+32k drilled shelf-pin grid (278/272/253 mm cubbies)
    top_nailer_h: int = 80         # N1 height (y=1904..1984)
    mid_nailer_h: int = 70         # N2 height (y=813..883)

    # Reveals / overlays
    outer_reveal: int = 2          # Left, right, top outer reveal
    center_gap: int = 4            # Vertical gap between left & right doors/drawer fronts
    drawer_v_gap: int = 3          # Vertical gap between Tier 1 & Tier 2 drawer fronts
    zone_gap: int = 4              # Vertical gap between Tier 2 drawer front & upper doors

    # Drawer geometry (v4: 4 split drawers for existing 500 mm x 13 mm rails, ALL 16 mm)
    drawer_front_heights: Tuple[int, int] = (370, 330)  # Bottom DF1 (100..470), Upper Kid DF2 (473..803)
    drawer_box_heights: Tuple[int, int] = (280, 250)    # Bottom DS1/DB1 (136..416), Upper Kid DS2/DB2 (493..743)
    drawer_box_length: int = 490   # Fits 500 mm rails w/ 30+ mm rear margin (confirm rear screw hole <=475 mm!)
    drawer_side_deduction: int = 27  # 2 x 13 mm rails + 1.0 mm nominal running clearance -> 449 mm outer / 417 mm inner (CUT LAST!)

    # Hinges (3x 35 mm 110 deg soft-close per 1191 x 496 mm door; anti-clash mid hinge below C4)
    hinge_ys: Tuple[int, int, int] = (907, 1580, 1898)

    # Actual sheet stock & saw parameters (2440 x 1220 mm, 6 mm kerf budget on ALL cuts + 5 mm outer factory trim!)
    sheet_length: int = 2440       # X axis (plywood face grain direction)
    sheet_width: int = 1220        # Y axis (cross-grain direction)
    kerf: int = 6                  # 6 mm per cut (3 mm blade + 3 mm safety allowance) on ALL cuts (lumberyard + home)
    edge_trim: int = 5             # 5 mm factory trim on all 4 outer sides (usable = 2430 x 1210 mm!)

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
    """Single wooden panel specification matching 01-design-and-ergonomics.md (v4)."""
    code: str
    name: str
    length: int
    width: int
    qty: int
    thickness: int = 16
    grain_locked: bool = True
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
class RoughCut:
    step: int
    axis: str      # "x" (vertical crosscut at x=pos_mm, y=from_mm..to_mm) or "y" (horizontal rip at y=pos_mm, x=from_mm..to_mm)
    pos_mm: int
    from_mm: int
    to_mm: int
    label: str


@dataclass
class TransportChunk:
    id: str
    size_cm: str
    fit: str       # "flat" or "passenger"
    contents: str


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
    rough_cuts: List[RoughCut] = field(default_factory=list)
    transport_summary: str = ""
    transport_chunks: List[TransportChunk] = field(default_factory=list)

    def used_area_mm2(self) -> int:
        return sum(p.w * p.h for p in self.placements)

    def utilization_gross(self) -> float:
        return self.used_area_mm2() / (self.sheet_length * self.sheet_width)

    def utilization_usable(self) -> float:
        uL = self.sheet_length - 2 * self.edge_trim
        uW = self.sheet_width - 2 * self.edge_trim
        return self.used_area_mm2() / (uL * uW)


# =============================================================================
# 2. Exact Locked v4 Part List Generator (46 x 16 mm + 2 x 4 mm = 48 Parts)
# =============================================================================

def generate_locked_parts(p: CabinetParams) -> Tuple[List[Part], List[Part]]:
    """
    Generate exact v4 wooden part lists synchronized with 01-design-and-ergonomics.md.
    Returns (parts_16mm, parts_4mm).
    """
    t = p.thickness
    W_int = p.internal_width      # 968
    bay_w = p.bay_width           # 476
    shelf_w = bay_w - 3           # 473 (nominal bay - 3 mm; buy pins first & CUT LAST to measured bay!)
    fw = p.front_width            # 496
    dh = p.door_height            # 1191
    drw_in_w = p.drawer_inner_width   # 417 (nominal; CUT LAST: W_bay_min - 26.5 - 2*t_measured!)
    drw_in_l = p.drawer_inner_length  # 458
    plinth_brace_l = (p.side_depth - p.plinth_recess) - 2 * t  # 470 - 32 = 438

    df1_h, df2_h = p.drawer_front_heights
    ds1_h, ds2_h = p.drawer_box_heights

    parts_16mm: List[Part] = [
        Part("C1", "Outer Side Panel", p.carcass_height, p.side_depth, 2, 16, True, "carcass",
             edge_band_long=1, notes="Vertical grain; 520 mm depth (both fit side-by-side on Sheet 1 w/ 5 mm trim!)"),
        Part("C2", "Top / Bottom Panel", W_int, p.side_depth, 2, 16, True, "carcass",
             edge_band_long=1, notes="Horizontal grain; fixed top/bottom diaphragms"),
        Part("C3", "Fixed Mid Shelf", W_int, p.side_depth, 1, 16, True, "carcass",
             edge_band_long=1, notes="Fixed shelf separating kid drawers & upper doors (y=797..813)"),
        Part("C4", "Fixed Top Shelf", W_int, p.side_depth, 1, 16, True, "carcass",
             edge_band_long=1, notes="Fixed shelf center-supported by D2; forms 968×320 mm full-width penthouse"),
        Part("D1", "Lower Center Divider", p.lower_clear_h, p.side_depth, 1, 16, True, "divider",
             edge_band_long=1, notes="Splits lower zone into two 476 mm drawer bays (y=116..797)"),
        Part("D2", "Upper Center Divider", p.upper_div_height, p.side_depth, 1, 16, True, "divider",
             edge_band_long=1, notes="Splits upper shelving zone (y=813..1648); supports C4 & prevents shelf sag"),

        Part("S1", "Removable Shelf", shelf_w, p.adj_shelf_depth, 2 * p.adj_shelves_per_bay, 16, True, "shelf",
             edge_band_long=1, notes="CUT LAST after carcass assembly (nominal bay-3 = 473 mm; buy Ø5 mm locking pins first & match spec!)"),

        Part("N1", "Top Wall Nailer", W_int, p.top_nailer_h, 1, 16, True, "nailer",
             notes="Flush rear under top panel (y=1904..1984); carries anti-tip wall anchors within ~100 mm of sides"),
        Part("N2", "Mid Wall Nailer", bay_w, p.mid_nailer_h, 2, 16, True, "nailer",
             notes="Flush rear above C3 in each upper bay (y=813..883); also carries lower edge of B1b upper back!"),

        Part("P1", "Plinth Front / Back Rail", p.width, p.plinth_height, 2, 16, True, "plinth",
             notes="100 mm tall plinth; front recessed 50 mm under carcass"),
        Part("P2", "Plinth Side / Center Brace", plinth_brace_l, p.plinth_height, 3, 16, False, "plinth",
             notes="Flush with C1 outer sides & centered under D1 (470 - 32 = 438 mm)"),

        Part("DR1", "Upper Door (Full Overlay)", dh, fw, 2, 16, True, "door",
             edge_band_long=2, edge_band_short=2, notes="1191×496 mm matched vertical grain pair; 3 hinges/door + mandatory magnetic child locks"),
        Part("DF1", f"Bottom Drawer Front ({df1_h} mm)", fw, df1_h, 2, 16, True, "drawer_front",
             edge_band_long=2, edge_band_short=2, notes="Horizontal grain matched across L/R pair (y=100..470); attach w/ Ø4×25 mm screws"),
        Part("DF2", f"Upper Drawer Front ({df2_h} mm)", fw, df2_h, 2, 16, True, "drawer_front",
             edge_band_long=2, edge_band_short=2, notes="Horizontal grain matched across L/R pair (y=473..803); attach w/ Ø4×25 mm screws"),

        Part("DS1", f"Bottom Drawer Side ({ds1_h} mm)", p.drawer_box_length, ds1_h, 4, 16, True, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="490 mm box length for 500 mm rails (use rail hole <=475 mm from front!)"),
        Part("DB1", f"Bottom Drawer End ({ds1_h} mm)", drw_in_w, ds1_h, 4, 16, False, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="CUT LAST after carcass assembly: W_bay_min - 26.5 - 2*t_measured (~417 mm nominal)"),
        Part("DS2", f"Upper Drawer Side ({ds2_h} mm)", p.drawer_box_length, ds2_h, 4, 16, True, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="490 mm box length for 500 mm rails (use rail hole <=475 mm from front!)"),
        Part("DB2", f"Upper Drawer End ({ds2_h} mm)", drw_in_w, ds2_h, 4, 16, False, "drawer_box",
             edge_band_long=1, edge_band_optional=True, notes="CUT LAST after carcass assembly: W_bay_min - 26.5 - 2*t_measured (~417 mm nominal)"),
        Part("DM1", "Drawer Bottom (16 mm Inset)", drw_in_l, drw_in_w, 4, 16, False, "drawer_box",
             notes="CUT LAST to match measured DB width (~417 mm) & DS - 2*t_measured (~458 mm); glued + screwed flush inset"),
    ]

    y_c3_top = p.plinth_height + t + p.lower_clear_h + t       # 813 mm (fixed mid-shelf C3 top face!)
    b1a_h = y_c3_top - (p.plinth_height + 2)                   # 711 mm (y=102..813; cut to measured C3 top - 102!)
    b1b_h = (p.height - 2) - y_c3_top                          # 1185 mm (y=813..1998; fastens into N2 at y~845 & D2!)
    parts_4mm: List[Part] = [
        Part("B1a", "Lower Back Panel (4 mm)", b1a_h, p.width - 4, 1, 4, True, "back",
             notes="Lower half of 2-pc 4 mm back (y=102..813, cut to measured C3 top - 102); screws cleanly into C3 center y~805"),
        Part("B1b", "Upper Back Panel (4 mm)", b1b_h, p.width - 4, 1, 4, True, "back",
             notes="Upper half of 2-pc 4 mm back (y=813..1998); meets B1a at C3 top face & screws into N2 (y~845) + D2"),
    ]

    return parts_16mm, parts_4mm


# =============================================================================
# 3. Strict Guillotine Uniform-520mm-Rip 4-Sheet Planner (v4)
# =============================================================================

def build_uniform_rip_plan(
    p: CabinetParams,
    parts_16mm: List[Part],
    parts_4mm: List[Part],
) -> Tuple[List[SheetLayout], SheetLayout]:
    """
    Build the exact, Kia Sportage 2021 rough-cut-ready v4 4-sheet (16 mm) + 1-sheet (4 mm) guillotine plan
    on actual 2440 x 1220 mm sheets with strict 5 mm kerf + 5 mm outer factory-edge trim (usable 2430 x 1210 mm).
    Every sheet breaks down at the lumberyard with ONLY 2–3 straight cuts (14 cuts total across all 5 sheets!):
      - Uniform 530 mm rough rip on ALL 4 x 16 mm sheets (+5..10 mm home trim margin over 520 mm carcass depth,
        OR ask the lumberyard panel saw for an exact 520 mm finish rip!)
      - Every resulting chunk fits inside a 2021 Kia Sportage (15 flat chunks <= 154.5 x 100.5 cm + only 3 narrow
        193 x 53/15 cm passenger-side strips = 4.8 cm thick).
      - 4 mm back is split horizontally behind fixed mid-shelf C3 centerline (y=805 mm) into B1a (703x996) + B1b (1193x996).
    """
    K = p.kerf
    T = p.edge_trim
    L = p.sheet_length
    W = p.sheet_width
    uL = L - 2 * T   # 2430
    uW = W - 2 * T   # 1210

    pmap: Dict[str, Part] = {pt.code: pt for pt in parts_16mm}
    counts: Dict[str, int] = {}

    def make_sheet(idx: int, title: str, thickness: int = 16) -> SheetLayout:
        return SheetLayout(
            sheet_idx=idx, sheet_length=L, sheet_width=W,
            thickness=thickness, kerf=K, edge_trim=T, title=title,
        )

    def place_abs(sheet: SheetLayout, code: str, x: int, y: int, rot: bool = False, src: Optional[Dict[str, Part]] = None) -> PlacedPart:
        table = src if src is not None else pmap
        pt = table[code]
        counts[code] = counts.get(code, 0) + 1
        uid = code if pt.qty == 1 else f"{code}-{counts[code]}"
        pw, ph = (pt.width, pt.length) if rot else (pt.length, pt.width)
        pp = PlacedPart(sheet.sheet_idx, x, y, pw, ph, rot, uid, pt)
        sheet.placements.append(pp)
        return pp

    def add_cut_abs(sheet: SheetLayout, orient: str, pos: int, s0: int, s1: int, stage: int, label: str = ""):
        sheet.cuts.append(CutLine(orient, pos, s0, s1, stage, label))

    def add_offcut_abs(sheet: SheetLayout, x: int, y: int, rw: int, rh: int):
        if rw >= 35 and rh >= 35:
            sheet.offcuts.append(Offcut(x, y, rw, rh))

    D = p.side_depth       # 520
    # Rough rip at 530 mm (gives +5 mm home trim over 520 mm after 5 mm factory bottom trim, AND keeps Strip B = 685 mm!)
    # When dm_w > 418 (e.g. concealed undermount sensitivity test with T=0), use tighter 520 rip so Strip B fits 250+5+434=689!
    c1_l = pmap["C1"].length  # 1900
    c2_l = pmap["C2"].length  # 968
    s1_l, s1_w = pmap["S1"].length, pmap["S1"].width  # 474 x 465
    dm_l, dm_w = pmap["DM1"].length, pmap["DM1"].width  # 458 x 418
    dr_l, dr_w = pmap["DR1"].length, pmap["DR1"].width  # 1191 x 496
    ds1_l, ds1_h = pmap["DS1"].length, pmap["DS1"].width  # 490 x 280
    ds2_l, ds2_h = pmap["DS2"].length, pmap["DS2"].width  # 490 x 250
    db1_l, db1_h = pmap["DB1"].length, pmap["DB1"].width  # 418 x 280
    db2_l, db2_h = pmap["DB2"].length, pmap["DB2"].width  # 418 x 250
    df1_l, df1_h = pmap["DF1"].length, pmap["DF1"].width  # 496 x 370
    df2_l, df2_h = pmap["DF2"].length, pmap["DF2"].width  # 496 x 330
    p1_l, p1_h = pmap["P1"].length, pmap["P1"].width      # 1000 x 100
    p2_l, p2_h = pmap["P2"].length, pmap["P2"].width      # 438 x 100
    n1_l, n1_h = pmap["N1"].length, pmap["N1"].width      # 968 x 80
    n2_l, n2_h = pmap["N2"].length, pmap["N2"].width      # 476 x 70
    d1_l = pmap["D1"].length  # 681
    d2_l = pmap["D2"].length  # 835

    rip_y_123 = 535 if (W - T - (535 + K) >= ds1_h + K + df1_h and W - T - (535 + K + 535 + K) >= p2_h) else (T + D)
    rip_y_4 = 530 if (W - T - (530 + K) >= ds2_h + K + dm_w) else (T + D)
    y_b0_23 = rip_y_123 + K   # 541 (Strip B = 679 mm on Sheets 2 & 3!)
    y_b0_4 = rip_y_4 + K      # 536 (Strip B = 684 mm on Sheet 4!)

    # -------------------------------------------------------------------------
    # SHEET 1 (16 mm): 3 Rough Cuts — Outer Sides C1-1/2, Shelves S1-1/2, Nailers N1/N2, Plinth Brace P2-1
    #   Cut 1 (X): x = 1930 (full height 0..1220) -> Right 504x1220 (FLAT!) + Left 1930x1220
    #   Cut 2 (Y): y = 535  (x = 0..1930)         -> 1A (1930x535, C1-1)
    #   Cut 3 (Y): y = 1076 (x = 0..1930)         -> 1B (1930x535, C1-2) + 1C (1930x138, N1+N2-1+P2-1)
    # -------------------------------------------------------------------------
    s1 = make_sheet(0, "Sheet 1 (16 mm) — Outer Sides (C1), Shelves (S1), Wall Nailers (N1/N2), Brace (P2)")
    x1_cut = 1930
    y1_cut2 = rip_y_123                    # 535
    y1_cut3 = rip_y_123 + K + rip_y_123    # 1076 (two equal 53.5 cm strips at 6 mm kerf!)
    s1.rough_cuts = [
        RoughCut(1, "x", x1_cut,  0, W,      f"Cut 1 · {x1_cut/10:.1f} cm"),
        RoughCut(2, "y", y1_cut2, 0, x1_cut, f"Cut 2 · {y1_cut2/10:.1f} cm"),
        RoughCut(3, "y", y1_cut3, 0, x1_cut, f"Cut 3 · {y1_cut3/10:.1f} cm"),
    ]
    s1.transport_summary = "3 narrow strips (193×53.5/13.8 cm, 4.8 cm stack) on passenger side; 1D (122×50.4 cm) flat in trunk."
    s1.transport_chunks = [
        TransportChunk("1A", f"{x1_cut/10:.1f} × {y1_cut2/10:.1f} cm", "passenger", "Outer Side Left (C1-1)"),
        TransportChunk("1B", f"{x1_cut/10:.1f} × {y1_cut2/10:.1f} cm", "passenger", "Outer Side Right (C1-2)"),
        TransportChunk("1C", f"{x1_cut/10:.1f} × {(W - y1_cut3 - K)/10:.1f} cm", "passenger", "Top/Mid Wall Nailers (N1, N2-1) & Plinth Brace (P2-1)"),
        TransportChunk("1D", f"{W/10:.1f} × {(L - x1_cut - K)/10:.1f} cm", "flat", "Removable Shelves (S1-1, S1-2 — CUT LAST!) & Mid Nailer (N2-2)"),
    ]
    # Primary guillotine rough-cut kerf bands
    add_cut_abs(s1, "V", x1_cut,  0, W,      1, f"Rough Cut 1 @ {x1_cut} mm")
    add_cut_abs(s1, "H", y1_cut2, 0, x1_cut, 2, f"Rough Cut 2 @ {y1_cut2} mm")
    add_cut_abs(s1, "H", y1_cut3, 0, x1_cut, 2, f"Rough Cut 3 @ {y1_cut3} mm")
    # Chunk 1A (C1-1): x=T..T+1900, y=T..T+520
    place_abs(s1, "C1", T, T)
    add_cut_abs(s1, "V", T + c1_l, T, y1_cut2, 3)
    # Chunk 1B (C1-2): x=T..T+1900, y=y1_cut2+K..+520
    place_abs(s1, "C1", T, y1_cut2 + K)
    add_cut_abs(s1, "V", T + c1_l, y1_cut2 + K, y1_cut3, 3)
    # Chunk 1C (N1, N2-1, P2-1): y = y1_cut3 + K = 1082
    y1c = y1_cut3 + K
    place_abs(s1, "N1", T, y1c)
    add_cut_abs(s1, "V", T + n1_l, y1c, W - T, 3)
    add_cut_abs(s1, "H", y1c + n1_h, T, T + n1_l, 4)
    x_n21 = T + n1_l + K
    place_abs(s1, "N2", x_n21, y1c)
    add_cut_abs(s1, "V", x_n21 + n2_l, y1c, W - T, 3)
    add_cut_abs(s1, "H", y1c + n2_h, x_n21, x_n21 + n2_l, 4)
    x_p21 = x_n21 + n2_l + K
    place_abs(s1, "P2", x_p21, y1c)
    add_cut_abs(s1, "V", x_p21 + p2_l, y1c, W - T, 3)
    add_cut_abs(s1, "H", y1c + p2_h, x_p21, x_p21 + p2_l, 4)
    add_offcut_abs(s1, T, y1c + n1_h + K, n1_l, (W - T) - (y1c + n1_h + K))
    add_offcut_abs(s1, x_n21, y1c + n2_h + K, n2_l, (W - T) - (y1c + n2_h + K))
    # Chunk 1D (S1-1, S1-2, N2-2): x = x1_cut + K = 1936
    x1d = x1_cut + K
    place_abs(s1, "S1", x1d, T)
    add_cut_abs(s1, "H", T + s1_w, x1d, L - T, 3)
    place_abs(s1, "S1", x1d, T + s1_w + K)
    y_s12_end = T + 2 * s1_w + K
    add_cut_abs(s1, "H", y_s12_end, x1d, L - T, 3)
    y_n22 = y_s12_end + K
    place_abs(s1, "N2", x1d, y_n22)
    add_cut_abs(s1, "H", y_n22 + n2_h, x1d, L - T, 3)
    add_offcut_abs(s1, x1d, y_n22 + n2_h + K, (L - T) - x1d, (W - T) - (y_n22 + n2_h + K))
    s1.shop_steps = [
        f"**Lumberyard Rough Cuts (3 cuts @ 6 mm budget):** Cut 1 full crosscut at **`{x1_cut/10:.1f} cm`** → Chunk `1D` (`122.0 × 50.4 cm`, flat). Cut 2 & Cut 3 rip the `193.0 cm` block at **`{y1_cut2/10:.1f} cm`** and **`{y1_cut3/10:.1f} cm`** → `1A`, `1B` (`193.0 × 53.5 cm`), `1C` (`193.0 × 13.8 cm`).",
        f"**Home Finish — Chunks `1A` & `1B` (`193.0 × 53.5 cm`):** Use the clean lumberyard rip edge as reference, trim `5 mm` factory edge, and finish-cut **C1-1 & C1-2** (`{c1_l} × {D} mm`, `+25 mm L / +10..15 mm W` spare!).",
        f"**Home Finish — Chunk `1C` (`193.0 × 13.8 cm`):** Crosscut & rip **N1** (`{n1_l}×{n1_h}`), **N2-1** (`{n2_l}×{n2_h}`), and **P2-1** (`{p2_l}×{p2_h}`).",
        f"**Home Finish — Chunk `1D` (`50.4 × 122.0 cm`):** Cut **N2-2** (`{n2_l}×{n2_h}`) now; **hold `S1-1` & `S1-2` to CUT LAST** after carcass assembly (`W_bay_min − 3 ≈ {s1_l} × {s1_w} mm`, matching your bought shelf pins!).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 2 (16 mm): 3 Rough Cuts — Top/Bot C2-1/2, Shelf S1-3, 4x DS1, Matched DF1/DF2, DB1-1/2
    #   Cut 1 (Y): y = 535  (full length 0..2440) -> Strip A (2440x535) + Strip B (2440x679)
    #   Cut 2 (X): x = 978  (y = 0..535)          -> 2A (978x535, +5L/+10W) + 2B (1456x535, +4L/+10W)
    #   Cut 3 (X): x = 1006 (y = 541..1220)       -> 2C (1006x679, +3L/+18W) + 2D (1428x679, +2L/+18W)
    # -------------------------------------------------------------------------
    s2 = make_sheet(1, "Sheet 2 (16 mm) — Top/Bot (C2), Shelf (S1), Drawer Sides (DS1) & Fronts (DF)")
    x2a_cut = 978 if (T + c2_l <= 978 and (L - T) - (978 + K) >= c2_l + K + s1_l) else (T + c2_l + 2)
    x2b_cut = 1006 if (T + 2 * df1_l + K <= 1006 and (L - T) - (1006 + K) >= 2 * df2_l + db1_l + 2 * K) else (T + 2 * df1_l + K)
    s2.rough_cuts = [
        RoughCut(1, "y", rip_y_123, 0, L,         f"Cut 1 · {rip_y_123/10:.1f} cm"),
        RoughCut(2, "x", x2a_cut,   0, rip_y_123, f"Cut 2 · {x2a_cut/10:.1f} cm"),
        RoughCut(3, "x", x2b_cut,   y_b0_23, W,   f"Cut 3 · {x2b_cut/10:.1f} cm"),
    ]
    s2.transport_summary = "All 4 chunks <= 145.6 × 67.9 cm — 100% FLAT in Sportage trunk (all margins >= 2 mm @ 6 mm/cut)."
    s2.transport_chunks = [
        TransportChunk("2A", f"{x2a_cut/10:.1f} × {rip_y_123/10:.1f} cm", "flat", "Bottom Carcass Panel (C2-1)"),
        TransportChunk("2B", f"{(L - x2a_cut - K)/10:.1f} × {rip_y_123/10:.1f} cm", "flat", "Top Carcass Panel (C2-2) & Shelf (S1-3 — CUT LAST!)"),
        TransportChunk("2C", f"{x2b_cut/10:.1f} × {(W - y_b0_23)/10:.1f} cm", "flat", "Bot Drawer Sides (DS1-1/2) & Matched Fronts (DF1-1/2)"),
        TransportChunk("2D", f"{(L - x2b_cut - K)/10:.1f} × {(W - y_b0_23)/10:.1f} cm", "flat", "Bot Sides (DS1-3/4), Fronts (DF2-1/2) & Ends (DB1-1/2 — CUT LAST!)"),
    ]
    add_cut_abs(s2, "H", rip_y_123, 0, L,         1, f"Rough Cut 1 @ {rip_y_123} mm")
    add_cut_abs(s2, "V", x2a_cut,   0, rip_y_123, 2, f"Rough Cut 2 @ {x2a_cut} mm")
    add_cut_abs(s2, "V", x2b_cut,   y_b0_23, W,   2, f"Rough Cut 3 @ {x2b_cut} mm")
    # Chunk 2A: C2-1
    place_abs(s2, "C2", T, T)
    # Chunk 2B: C2-2 + S1-3
    x2b = x2a_cut + K
    place_abs(s2, "C2", x2b, T)
    add_cut_abs(s2, "V", x2b + c2_l, T, rip_y_123, 3)
    x_s13 = x2b + c2_l + K
    place_abs(s2, "S1", x_s13, T)
    add_cut_abs(s2, "H", T + s1_w, x_s13, L - T, 4)
    add_offcut_abs(s2, x_s13, T + s1_w + K, (L - T) - x_s13, rip_y_123 - (T + s1_w + K))
    # Chunk 2C (x = T..x2b_cut, y = y_b0_23..W-T): DS1-1/2 + DF1-1/2 (grain-matched!)
    y_df2 = y_b0_23 + ds1_h + K  # 827
    add_cut_abs(s2, "H", y_b0_23 + ds1_h, T, x2b_cut, 3, f"Sub-rip DS1 @ {ds1_h} mm")
    place_abs(s2, "DS1", T, y_b0_23)
    add_cut_abs(s2, "V", T + ds1_l, y_b0_23, y_b0_23 + ds1_h, 4)
    place_abs(s2, "DS1", T + ds1_l + K, y_b0_23)
    add_cut_abs(s2, "V", T + 2 * ds1_l + K, y_b0_23, y_b0_23 + ds1_h, 4)
    add_cut_abs(s2, "H", y_df2 + df1_h, T, x2b_cut, 3)
    place_abs(s2, "DF1", T, y_df2)
    add_cut_abs(s2, "V", T + df1_l, y_df2, y_df2 + df1_h, 4)
    place_abs(s2, "DF1", T + df1_l + K, y_df2)
    # Chunk 2D (x = x2b_cut+K..L-T, y = y_b0_23..W-T): DS1-3/4 + DB1-1, DF2-1/2 (grain-matched!) + DB1-2
    x2d = x2b_cut + K
    add_cut_abs(s2, "H", y_b0_23 + ds1_h, x2d, L - T, 3, f"Sub-rip DS1 @ {ds1_h} mm")
    place_abs(s2, "DS1", x2d, y_b0_23)
    add_cut_abs(s2, "V", x2d + ds1_l, y_b0_23, y_b0_23 + ds1_h, 4)
    place_abs(s2, "DS1", x2d + ds1_l + K, y_b0_23)
    add_cut_abs(s2, "V", x2d + 2 * ds1_l + K, y_b0_23, y_b0_23 + ds1_h, 4)
    x_db11 = x2d + 2 * (ds1_l + K)
    place_abs(s2, "DB1", x_db11, y_b0_23)
    add_cut_abs(s2, "H", y_df2 + df2_h, x2d, L - T, 3)
    place_abs(s2, "DF2", x2d, y_df2)
    add_cut_abs(s2, "V", x2d + df2_l, y_df2, y_df2 + df2_h, 4)
    place_abs(s2, "DF2", x2d + df2_l + K, y_df2)
    add_cut_abs(s2, "V", x2d + 2 * df2_l + K, y_df2, y_df2 + df2_h, 4)
    x_db12 = x2d + 2 * (df2_l + K)
    place_abs(s2, "DB1", x_db12, y_df2)
    add_cut_abs(s2, "H", y_df2 + db1_h, x_db12, L - T, 4)
    add_offcut_abs(s2, x_db12, y_df2 + db1_h + K, (L - T) - x_db12, (W - T) - (y_df2 + db1_h + K))
    add_offcut_abs(s2, x2d, y_df2 + df2_h + K, 2 * df2_l + K, (W - T) - (y_df2 + df2_h + K))
    s2.shop_steps = [
        f"**Lumberyard Rough Cuts (3 cuts @ 6 mm budget):** Cut 1 full rip at **`{rip_y_123/10:.1f} cm`**. Cut 2 crosscut Strip A at **`{x2a_cut/10:.1f} cm`** → `2A`, `2B`. Cut 3 crosscut Strip B at **`{x2b_cut/10:.1f} cm`** → `2C`, `2D` (use lumberyard rough edges as reference edges!).",
        f"**Home Finish — Chunks `2A` & `2B` (`53.5 cm` wide):** Trim to `{D} mm` wide and crosscut **C2-1 & C2-2** (`{c2_l} mm`); hold **S1-3** (`~{s1_l} × {s1_w} mm`) to **CUT LAST** after carcass assembly!",
        f"**Home Finish — Chunk `2C` (`{x2b_cut/10:.1f} × 67.9 cm`):** Sub-rip `{ds1_h} mm` (**DS1-1 & DS1-2**) and `{df1_h} mm` (**DF1-1 & DF1-2** grain-matched horizontal pair; `+3 mm` L margin @ 6 mm/cut — keep Cut 3 edge as reference!).",
        f"**Home Finish — Chunk `2D` (`{(L - x2b_cut - K)/10:.1f} × 67.9 cm`):** Sub-rip `{ds1_h} mm` (**DS1-3, DS1-4**) and `{df2_h} mm` (**DF2-1 & DF2-2** grain-matched pair); hold **DB1-1 & DB1-2** (`~{db1_l}×{db1_h}`) to **CUT LAST** to measured bay width!",
    ]

    # -------------------------------------------------------------------------
    # SHEET 3 (16 mm): 3 Rough Cuts — Fixed C3/C4, Shelf S1-4, Matched Doors DR1-1/2, Plinth Rails P1-1/2
    #   Cut 1 (Y): y = 535  (full length 0..2440) -> Strip A (2440x535) + Strip B (2440x679)
    #   Cut 2 (X): x = 978  (y = 0..535)          -> 3A (978x535, +5L/+10W) + 3B (1456x535, +4L/+10W)
    #   Cut 3 (X): x = 1217 (y = 541..1220)       -> 3C (1217x679, +21L/+72W) + 3D (1217x679, +21L/+72W)
    # -------------------------------------------------------------------------
    s3 = make_sheet(2, "Sheet 3 (16 mm) — Fixed Shelves (C3/C4), Shelf (S1), Doors (DR1) & Plinth Rails (P1)")
    x3a_cut = x2a_cut        # 978
    x3b_cut = (L - K) // 2   # 1217 -> 1217 left, 1217 right!
    s3.rough_cuts = [
        RoughCut(1, "y", rip_y_123, 0, L,         f"Cut 1 · {rip_y_123/10:.1f} cm"),
        RoughCut(2, "x", x3a_cut,   0, rip_y_123, f"Cut 2 · {x3a_cut/10:.1f} cm"),
        RoughCut(3, "x", x3b_cut,   y_b0_23, W,   f"Cut 3 · {x3b_cut/10:.1f} cm"),
    ]
    s3.transport_summary = "All 4 chunks <= 145.6 × 67.9 cm — 100% FLAT in Sportage trunk (+21 mm door margin!)."
    s3.transport_chunks = [
        TransportChunk("3A", f"{x3a_cut/10:.1f} × {rip_y_123/10:.1f} cm", "flat", "Fixed Mid Shelf (C3)"),
        TransportChunk("3B", f"{(L - x3a_cut - K)/10:.1f} × {rip_y_123/10:.1f} cm", "flat", "Fixed Top Shelf (C4) & Shelf (S1-4 — CUT LAST!)"),
        TransportChunk("3C", f"{x3b_cut/10:.1f} × {(W - y_b0_23)/10:.1f} cm", "flat", "Upper Door Left (DR1-1) & Plinth Rail (P1-1)"),
        TransportChunk("3D", f"{(L - x3b_cut - K)/10:.1f} × {(W - y_b0_23)/10:.1f} cm", "flat", "Upper Door Right (DR1-2) & Plinth Rail (P1-2)"),
    ]
    add_cut_abs(s3, "H", rip_y_123, 0, L,         1, f"Rough Cut 1 @ {rip_y_123} mm")
    add_cut_abs(s3, "V", x3a_cut,   0, rip_y_123, 2, f"Rough Cut 2 @ {x3a_cut} mm")
    add_cut_abs(s3, "V", x3b_cut,   y_b0_23, W,   2, f"Rough Cut 3 @ {x3b_cut} mm")
    # Chunk 3A: C3
    place_abs(s3, "C3", T, T)
    # Chunk 3B: C4 + S1-4
    x3b = x3a_cut + K
    place_abs(s3, "C4", x3b, T)
    add_cut_abs(s3, "V", x3b + c2_l, T, rip_y_123, 3)
    x_s14 = x3b + c2_l + K
    place_abs(s3, "S1", x_s14, T)
    add_cut_abs(s3, "H", T + s1_w, x_s14, L - T, 4)
    add_offcut_abs(s3, x_s14, T + s1_w + K, (L - T) - x_s14, rip_y_123 - (T + s1_w + K))
    # Chunk 3C (x = T..1217, y = y_b0_23..W-T): DR1-1 + P1-1
    y_p1 = y_b0_23 + dr_w + K  # 1043
    add_cut_abs(s3, "H", y_b0_23 + dr_w, T, x3b_cut, 3, f"Sub-rip DR1 @ {dr_w} mm")
    place_abs(s3, "DR1", T, y_b0_23)
    add_cut_abs(s3, "V", T + dr_l, y_b0_23, y_b0_23 + dr_w, 4)
    place_abs(s3, "P1", T, y_p1)
    add_cut_abs(s3, "V", T + p1_l, y_p1, W - T, 4)
    add_cut_abs(s3, "H", y_p1 + p1_h, T, T + p1_l, 4)
    add_offcut_abs(s3, T + p1_l + K, y_p1, x3b_cut - (T + p1_l + K), (W - T) - y_p1)
    add_offcut_abs(s3, T, y_p1 + p1_h + K, p1_l, (W - T) - (y_p1 + p1_h + K))
    # Chunk 3D (x = 1223..L-T, y = y_b0_23..W-T): DR1-2 + P1-2
    x3d = x3b_cut + K
    add_cut_abs(s3, "H", y_b0_23 + dr_w, x3d, L - T, 3, f"Sub-rip DR1 @ {dr_w} mm")
    place_abs(s3, "DR1", x3d, y_b0_23)
    add_cut_abs(s3, "V", x3d + dr_l, y_b0_23, y_b0_23 + dr_w, 4)
    place_abs(s3, "P1", x3d, y_p1)
    add_cut_abs(s3, "V", x3d + p1_l, y_p1, W - T, 4)
    add_cut_abs(s3, "H", y_p1 + p1_h, x3d, x3d + p1_l, 4)
    add_offcut_abs(s3, x3d + p1_l + K, y_p1, (L - T) - (x3d + p1_l + K), (W - T) - y_p1)
    add_offcut_abs(s3, x3d, y_p1 + p1_h + K, p1_l, (W - T) - (y_p1 + p1_h + K))
    s3.shop_steps = [
        f"**Lumberyard Rough Cuts (3 cuts @ 6 mm budget):** Cut 1 full rip at **`{rip_y_123/10:.1f} cm`**. Cut 2 crosscut Strip A at **`{x3a_cut/10:.1f} cm`** → `3A`, `3B`. Cut 3 crosscut Strip B right in half at **`{x3b_cut/10:.1f} cm`** → `3C`, `3D` (vertical grain stays matched across the center seam!).",
        f"**Home Finish — Chunks `3A` & `3B` (`53.5 cm` wide):** Trim to `{D} mm` wide and crosscut **C3 & C4** (`{c2_l} mm`); hold **S1-4** (`~{s1_l} × {s1_w} mm`) to **CUT LAST** after carcass assembly!",
        f"**Home Finish — Chunks `3C` & `3D` (`121.7 × 67.9 cm` each):** Sub-rip `{dr_w} mm` → **DR1-1 & DR1-2** (`{dr_l} × {dr_w} mm`, `+21 mm` L margin!) and rip `{p1_h} mm` from the top strip → **P1-1 & P1-2** (`{p1_l} × {p1_h} mm`).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 4 (16 mm): 3 Rough Cuts — Dividers D1/D2, DB2-1..4, P2-2/3, 4x DS2, 4x DM1, DB1-3/4
    #   Cut 1 (Y): y = 530  (full length 0..2440) -> Strip A (2440x530, +5W) + Strip B (2440x684, +6W)
    #   Cut 2 (X): x = 1545 (y = 0..530)          -> 4A (1545x530, +18L/+5W) + 4B (889x530, +23L/+19W)
    #   Cut 3 (X): x = 931  (y = 536..1220)       -> 4C (931x684, +4L/+6W) + 4D (1503x684, +4L/+6W)
    # -------------------------------------------------------------------------
    s4 = make_sheet(3, "Sheet 4 (16 mm) — Dividers (D1/D2), Drawer Sides (DS2), Bottoms (DM1) & Ends")
    x4a_cut = 1545 if (1545 + K + max(2 * db2_l + K, db2_l + K + p2_l) <= L - T) else (T + d1_l + K + d2_l + K)
    x4b_cut = 931 if (T + ds2_l + K + db2_l <= 931 and T + 2 * dm_l + K <= 931) else (T + max(ds2_l + K + db2_l, 2 * dm_l + K))
    s4.rough_cuts = [
        RoughCut(1, "y", rip_y_4, 0, L,       f"Cut 1 · {rip_y_4/10:.1f} cm"),
        RoughCut(2, "x", x4a_cut, 0, rip_y_4, f"Cut 2 · {x4a_cut/10:.1f} cm"),
        RoughCut(3, "x", x4b_cut, y_b0_4, W,  f"Cut 3 · {x4b_cut/10:.1f} cm"),
    ]
    s4.transport_summary = "All 4 chunks <= 154.5 × 68.4 cm — 100% FLAT in Sportage trunk (all margins >= 4 mm @ 6 mm/cut)."
    s4.transport_chunks = [
        TransportChunk("4A", f"{x4a_cut/10:.1f} × {rip_y_4/10:.1f} cm", "flat", "Lower & Upper Center Dividers (D1, D2)"),
        TransportChunk("4B", f"{(L - x4a_cut - K)/10:.1f} × {rip_y_4/10:.1f} cm", "flat", "Plinth Braces (P2-2/3) & Upper Ends (DB2-1..3 — CUT LAST!)"),
        TransportChunk("4C", f"{x4b_cut/10:.1f} × {(W - y_b0_4)/10:.1f} cm", "flat", "Upper Side (DS2-1), End (DB2-4) & Bottoms (DM1-1/2 — CUT LAST!)"),
        TransportChunk("4D", f"{(L - x4b_cut - K)/10:.1f} × {(W - y_b0_4)/10:.1f} cm", "flat", "Upper Sides (DS2-2..4), Bottoms (DM1-3/4) & Bot Ends (DB1-3/4 — CUT LAST!)"),
    ]
    add_cut_abs(s4, "H", rip_y_4, 0, L,       1, f"Rough Cut 1 @ {rip_y_4} mm")
    add_cut_abs(s4, "V", x4a_cut, 0, rip_y_4, 2, f"Rough Cut 2 @ {x4a_cut} mm")
    add_cut_abs(s4, "V", x4b_cut, y_b0_4, W,  2, f"Rough Cut 3 @ {x4b_cut} mm")
    # Chunk 4A: D1 + D2
    place_abs(s4, "D1", T, T)
    add_cut_abs(s4, "V", T + d1_l, T, rip_y_4, 3)
    place_abs(s4, "D2", T + d1_l + K, T)
    # Chunk 4B: DB2-1, DB2-2, DB2-3, P2-2, P2-3
    x4b = x4a_cut + K
    add_cut_abs(s4, "H", T + db2_h, x4b, L - T, 3)
    place_abs(s4, "DB2", x4b, T)
    add_cut_abs(s4, "V", x4b + db2_l, T, T + db2_h, 4)
    place_abs(s4, "DB2", x4b + db2_l + K, T)
    add_cut_abs(s4, "V", x4b + 2 * db2_l + K, T, T + db2_h, 4)
    yt4 = T + db2_h + K
    place_abs(s4, "DB2", x4b, yt4)
    add_cut_abs(s4, "V", x4b + db2_l, yt4, rip_y_4, 4)
    px4 = x4b + db2_l + K
    place_abs(s4, "P2", px4, yt4)
    add_cut_abs(s4, "H", yt4 + p2_h, px4, L - T, 4)
    place_abs(s4, "P2", px4, yt4 + p2_h + K)
    add_cut_abs(s4, "H", yt4 + 2 * p2_h + K, px4, L - T, 4)
    add_offcut_abs(s4, px4, yt4 + 2 * p2_h + 2 * K, (L - T) - px4, rip_y_4 - (yt4 + 2 * p2_h + 2 * K))
    # Chunk 4C (x = T..x4b_cut, y = y_b0_4..W-T): DS2-1 + DB2-4 (left of upper sub-strip), DM1-1 + DM1-2
    y_dm4 = y_b0_4 + ds2_h + K  # 792
    add_cut_abs(s4, "H", y_b0_4 + ds2_h, T, x4b_cut, 3, f"Sub-rip DS2 @ {ds2_h} mm")
    place_abs(s4, "DS2", T, y_b0_4)
    add_cut_abs(s4, "V", T + ds2_l, y_b0_4, y_b0_4 + ds2_h, 4)
    place_abs(s4, "DB2", T + ds2_l + K, y_b0_4)
    place_abs(s4, "DM1", T, y_dm4)
    add_cut_abs(s4, "V", T + dm_l, y_dm4, y_dm4 + dm_w, 4)
    place_abs(s4, "DM1", T + dm_l + K, y_dm4)
    # Chunk 4D (x = x4b_cut+K..L-T, y = y_b0_4..W-T): DS2-2/3/4, DM1-3/4 + DB1-3/4 (rotated)
    x4d = x4b_cut + K
    add_cut_abs(s4, "H", y_b0_4 + ds2_h, x4d, L - T, 3, f"Sub-rip DS2 @ {ds2_h} mm")
    for i in range(3):
        place_abs(s4, "DS2", x4d + i * (ds2_l + K), y_b0_4)
        if i < 2:
            add_cut_abs(s4, "V", x4d + i * (ds2_l + K) + ds2_l, y_b0_4, y_b0_4 + ds2_h, 4)
    place_abs(s4, "DM1", x4d, y_dm4)
    add_cut_abs(s4, "V", x4d + dm_l, y_dm4, y_dm4 + dm_w, 4)
    place_abs(s4, "DM1", x4d + dm_l + K, y_dm4)
    x_db13 = x4d + 2 * (dm_l + K)
    add_cut_abs(s4, "V", x_db13 - K, y_dm4, y_dm4 + dm_w, 4)
    place_abs(s4, "DB1", x_db13, y_dm4, rot=True)
    add_cut_abs(s4, "V", x_db13 + db1_h, y_dm4, y_dm4 + dm_w, 4)
    place_abs(s4, "DB1", x_db13 + db1_h + K, y_dm4, rot=True)
    s4.shop_steps = [
        f"**Lumberyard Rough Cuts (3 cuts @ 6 mm budget):** Cut 1 full rip at **`{rip_y_4/10:.1f} cm`**. Cut 2 crosscut Strip A at **`{x4a_cut/10:.1f} cm`** → `4A`, `4B`. Cut 3 crosscut Strip B at **`{x4b_cut/10:.1f} cm`** → `4C`, `4D` (balanced `+4 mm` L margin on BOTH 4C & 4D!).",
        f"**Home Finish — Chunk `4A` (`{x4a_cut/10:.1f} × 53.0 cm`):** Trim to `{D} mm` wide and crosscut **D1** (`{d1_l}`) & **D2** (`{d2_l}`, `+18 mm` spare!).",
        f"**Home Finish — Chunk `4B` (`{(L - x4a_cut - K)/10:.1f} × 53.0 cm`):** Cut **P2-2 & P2-3** (`{p2_l}×{p2_h}`) now; **hold `DB2-1..3` (`~{db2_l}×{db2_h}`) to CUT LAST** after carcass assembly!",
        f"**Home Finish — Chunks `4C` & `4D` (`68.4 cm` wide):** Sub-rip `{ds2_h} mm` (**4× DS2** `{ds2_l}×{ds2_h}`); **hold `DB2-4`, `DB1-3/4`, and all `4× DM1` to CUT LAST** to measured bay width (`W_bay_min − 26.5 − 2×t_measured`)!",
    ]

    # -------------------------------------------------------------------------
    # SHEET 5 (4 mm Birch Plywood): 2 Rough Cuts — 2-Piece Split Back B1b (1185x996) + B1a (711x996)
    #   Meets cleanly at fixed mid-shelf C3 top face (y=813 mm): B1a screws into C3 center (y~805), B1b into N2 (y~845) + D2!
    #   Cut 1 (Y): y = 1010 (full length 0..2440) -> 2440x1010 strip (+9 mm W margin over 996 mm!)
    #   Cut 2 (X): x = 1210 (y = 0..1010)         -> 5A (1210x1010, B1b +20L/+9W) + 5B (1224x1010, B1a +508L/+9W)
    # -------------------------------------------------------------------------
    s5 = make_sheet(4, "Sheet 5 (4 mm Plywood) — 2-Piece Split Back Panel (B1b Upper + B1a Lower)", thickness=4)
    bmap = {pt.code: pt for pt in parts_4mm}
    b1a = bmap["B1a"]  # 711 x 996
    b1b = bmap["B1b"]  # 1185 x 996
    y5_cut = 1010      # 996 + 5 trim + 9 margin (<= 1020 mm Sportage flat trunk width!)
    x5_cut = 1210      # 1185 + 5 trim + 20 margin (both halves <= 122.4 x 101.0 cm!)
    s5.rough_cuts = [
        RoughCut(1, "y", y5_cut, 0, L,      f"Cut 1 · {y5_cut/10:.1f} cm"),
        RoughCut(2, "x", x5_cut, 0, y5_cut, f"Cut 2 · {x5_cut/10:.1f} cm"),
    ]
    s5.transport_summary = "Both 4 mm back halves <= 122.4 × 101.0 cm — 100% FLAT in Sportage trunk (seam at C3 top y=813!)."
    s5.transport_chunks = [
        TransportChunk("5A", f"{x5_cut/10:.1f} × {y5_cut/10:.1f} cm", "flat", f"Upper Back Panel (B1b · {b1b.length}×{b1b.width} mm, screws into N2 & D2)"),
        TransportChunk("5B", f"{(L - x5_cut - K)/10:.1f} × {y5_cut/10:.1f} cm", "flat", f"Lower Back Panel (B1a · {b1a.length}×{b1a.width} mm, cut to C3 top − 102)"),
    ]
    add_cut_abs(s5, "H", y5_cut, 0, L,      1, f"Rough Cut 1 @ {y5_cut} mm")
    add_cut_abs(s5, "V", x5_cut, 0, y5_cut, 2, f"Rough Cut 2 @ {x5_cut} mm")
    place_abs(s5, "B1b", T, T, rot=False, src=bmap)
    place_abs(s5, "B1a", x5_cut + K, T, rot=False, src=bmap)
    add_cut_abs(s5, "V", x5_cut + K + b1a.length, T, y5_cut, 3)
    add_offcut_abs(s5, T, y5_cut + K, uL, (W - T) - (y5_cut + K))
    add_offcut_abs(s5, x5_cut + K + b1a.length + K, T, (L - T) - (x5_cut + K + b1a.length + K), y5_cut - T)
    s5.shop_steps = [
        f"**Lumberyard Rough Cuts (2 cuts @ 6 mm budget):** Cut 1 full rip at **`{y5_cut/10:.1f} cm`** (`+9 mm` W margin; discard/snap the `20.4 cm` scrap strip). Cut 2 crosscut at **`{x5_cut/10:.1f} cm`** → `5A` (`121.0 × 101.0 cm`) & `5B` (`122.4 × 101.0 cm`, both 100% flat in trunk!).",
        f"**Home Finish — Chunk `5A`:** Trim to **B1b Upper Back** (`{b1b.length} × {b1b.width} × 4 mm`, covers `y = 813..1998 mm`; screws into `N2` at `y ≈ 845 mm` + `D2` + perimeter!).",
        f"**Home Finish — Chunk `5B`:** Measure actual `C3` top height minus `102 mm` (`~{b1a.length} mm` nominal) and cut **B1a Lower Back** (`{b1a.length} × {b1a.width} × 4 mm`, screws into `C3` center `y ≈ 805 mm` — zero edge splitting!).",
    ]

    return [s1, s2, s3, s4], s5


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
    sheet_L: int = 2440,
    sheet_W: int = 1220,
    kerf: int = 5,
    edge_trim: int = 5,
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
            if r.depth == 0 and pw > 1220:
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

    best_sheets, best_sc = None, None
    for o in orders:
        for rule in ("rip_first", "shorter_leftover"):
            sh = run_once(o, rule)
            sc = (len(sh), -sh[-1].used_area_mm2() if len(sh) > 1 else 0)
            if best_sc is None or sc < best_sc:
                best_sc, best_sheets = sc, sh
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
    sheet_L: int = 2440,
    sheet_W: int = 1220,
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
                raise AssertionError(f"Sheet {sh.sheet_idx+1} {pp.uid}: violates trim")
            if pp.x + pp.w > sheet_L - edge_trim or pp.y + pp.h > sheet_W - edge_trim:
                raise AssertionError(f"Sheet {sh.sheet_idx+1} {pp.uid}: out of bounds ({pp.x+pp.w}, {pp.y+pp.h})")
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

        for rc in sh.rough_cuts:
            for pp in sh.placements:
                if rc.axis == "y":
                    if (pp.x < rc.to_mm) and (pp.x + pp.w > rc.from_mm) and (pp.y < rc.pos_mm + kerf) and (pp.y + pp.h > rc.pos_mm):
                        raise AssertionError(f"Sheet {sh.sheet_idx+1}: RoughCut #{rc.step} (y={rc.pos_mm}) slices {pp.uid}!")
                else:
                    if (pp.x < rc.pos_mm + kerf) and (pp.x + pp.w > rc.pos_mm) and (pp.y < rc.to_mm) and (pp.y + pp.h > rc.from_mm):
                        raise AssertionError(f"Sheet {sh.sheet_idx+1}: RoughCut #{rc.step} (x={rc.pos_mm}) slices {pp.uid}!")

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
# 6. SVG Generator 1: cabinet-elevation.svg (v4 — 2000 x 1000 x 524/542 mm)
# =============================================================================

def generate_cabinet_elevation_svg(p: CabinetParams, out_path: str) -> None:
    S = 0.25
    W_svg, H_svg = 1280, 780
    floor_y = 655.0

    def sy(mm_from_floor: float) -> float:
        return floor_y - mm_from_floor * S

    x_front = 130.0
    x_cut = 525.0
    x_side = 955.0

    parts: List[str] = []
    parts.append(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_svg} {H_svg}" width="{W_svg}" height="{H_svg}">
  <defs>
    <style>
      .bg {{ fill: #FAFAF8; }}
      .title {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 19px; font-weight: 700; fill: #1F2937; }}
      .subtitle {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 11.5px; fill: #4B5563; }}
      .vtitle {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 13.5px; font-weight: 700; fill: #111827; }}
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
  <text x="36" y="36" class="title">Birch Toy Cabinet v4 — Technical Elevation &amp; Section (500 mm Rails · 4-Sheet Full 200×100 cm)</text>
  <text x="36" y="55" class="subtitle">Locked v4: 2000 mm H × 1000 mm W × 524 mm Carcass D (542 mm Overall) | 4×16 mm + 1×4 mm (2440×1220, 5 mm trim) | 4 Split Drawers (500 mm Rails) | 4 Removable Shelves (S1) + Fixed Top Shelf (C4)</text>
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

    for idx, cx in enumerate(col_xs):
        parts.append(f'  <rect x="{cx:.1f}" y="{sy(1998):.1f}" width="{fw_front_px:.1f}" height="{1191*S:.1f}" class="door"/>')
        gx = cx + fw_front_px / 2
        parts.append(f'  <line x1="{gx:.1f}" y1="{sy(1680):.1f}" x2="{gx:.1f}" y2="{sy(1580):.1f}" stroke="#B48A5A" stroke-width="1"/>')
        parts.append(f'  <text x="{gx:.1f}" y="{sy(1485):.1f}" text-anchor="middle" class="lbl-bold">Upper Door ({idx+1})</text>')
        parts.append(f'  <text x="{gx:.1f}" y="{sy(1425):.1f}" text-anchor="middle" class="lbl-sm">DR1-{idx+1} · 1191×496</text>')
        parts.append(f'  <text x="{gx:.1f}" y="{sy(1370):.1f}" text-anchor="middle" class="lbl-sm">(Vert. Grain)</text>')
        hx = (cx + fw_front_px - 10) if idx == 0 else (cx + 7)
        parts.append(f'  <rect x="{hx:.1f}" y="{sy(1378):.1f}" width="3.5" height="{128*S:.1f}" rx="1.5" fill="#7C5A34"/>')
        hinge_x = (cx + 4) if idx == 0 else (cx + fw_front_px - 8)
        for hy_mm in p.hinge_ys:
            parts.append(f'  <rect x="{hinge_x:.1f}" y="{sy(hy_mm) - 3:.1f}" width="4" height="6" fill="none" stroke="#6B7280" stroke-width="0.9"/>')

    for code, y0, h_mm, label_hdr, desc in [
        ("DF2", 473, 330, "Top Drawer Front", "330 H · Games"),
        ("DF1", 100, 370, "Bot Drawer Front", "370 H · Blocks"),
    ]:
        for idx, cx in enumerate(col_xs):
            parts.append(f'  <rect x="{cx:.1f}" y="{sy(y0 + h_mm):.1f}" width="{fw_front_px:.1f}" height="{h_mm*S:.1f}" class="drawer-front"/>')
            px = cx + fw_front_px / 2 - 14
            py = sy(y0 + h_mm - 30) - 2.25
            parts.append(f'  <rect x="{px:.1f}" y="{py:.1f}" width="28" height="4.5" rx="2.2" fill="#92400E"/>')
            parts.append(f'  <text x="{cx + fw_front_px/2:.1f}" y="{sy(y0 + h_mm/2 + 18):.1f}" text-anchor="middle" class="lbl-bold">{label_hdr}</text>')
            parts.append(f'  <text x="{cx + fw_front_px/2:.1f}" y="{sy(y0 + h_mm/2 - 36):.1f}" text-anchor="middle" class="lbl-sm">{code}-{idx+1} · {desc}</text>')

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

    parts.append(f'  <rect x="{x_cut:.1f}" y="{sy(100):.1f}" width="{fw_px:.1f}" height="{100*S:.1f}" class="plinth"/>')
    for px_mm in (0, 492, 984):
        parts.append(f'  <rect x="{x_cut + px_mm*S:.1f}" y="{sy(100):.1f}" width="{16*S:.1f}" height="{100*S:.1f}" class="ply-cut"/>')

    parts.append(f'  <rect x="{x_cut:.1f}" y="{sy(2000):.1f}" width="{16*S:.1f}" height="{1900*S:.1f}" class="ply-cut"/>')
    parts.append(f'  <rect x="{x_cut + 984*S:.1f}" y="{sy(2000):.1f}" width="{16*S:.1f}" height="{1900*S:.1f}" class="ply-cut"/>')
    for y0 in (100, 797, 1648, 1984):
        parts.append(f'  <rect x="{x_cut + 16*S:.1f}" y="{sy(y0 + 16):.1f}" width="{968*S:.1f}" height="{16*S:.1f}" class="ply-cut"/>')

    parts.append(f'  <rect x="{x_cut + 492*S:.1f}" y="{sy(797):.1f}" width="{16*S:.1f}" height="{681*S:.1f}" class="ply-cut"/>')
    parts.append(f'  <rect x="{x_cut + 492*S:.1f}" y="{sy(1648):.1f}" width="{16*S:.1f}" height="{835*S:.1f}" class="ply-cut"/>')

    parts.append(f'  <rect x="{x_cut + 16*S:.1f}" y="{sy(1984):.1f}" width="{968*S:.1f}" height="{80*S:.1f}" class="nailer" fill-opacity="0.55"/>')
    parts.append(f'  <text x="{x_cut + 500*S:.1f}" y="{sy(1934):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#991B1B;font-weight:700;">Top Wall Nailer (N1 · 968×80)</text>')
    for bx_mm in (16, 508):
        parts.append(f'  <rect x="{x_cut + bx_mm*S:.1f}" y="{sy(883):.1f}" width="{476*S:.1f}" height="{70*S:.1f}" class="nailer" fill-opacity="0.55"/>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 238)*S:.1f}" y="{sy(840):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#991B1B;font-weight:700;">Wall Nailer (N2)</text>')

    parts.append(f'  <text x="{x_cut + 500*S:.1f}" y="{sy(1775):.1f}" text-anchor="middle" class="lbl-bold">FIXED TOP SHELF (C4) · 968×320</text>')
    parts.append(f'  <text x="{x_cut + 500*S:.1f}" y="{sy(1715):.1f}" text-anchor="middle" class="lbl-sm">Full-width penthouse bay for oversized boxes</text>')

    # 4 Removable shelves S1 at y=1091 & y=1379 (on 32 mm grid!)
    for bx_mm in (17.5, 509.5):
        for sh_y in p.adj_shelf_ys:
            parts.append(f'  <rect x="{x_cut + bx_mm*S:.1f}" y="{sy(sh_y + 16):.1f}" width="{473*S:.1f}" height="{16*S:.1f}" class="shelf-adj"/>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 236.5)*S:.1f}" y="{sy(1525):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#166534;font-weight:700;">Removable Shelves</text>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 236.5)*S:.1f}" y="{sy(1245):.1f}" text-anchor="middle" class="lbl-sm">2× S1 (473×465)</text>')
        parts.append(f'  <text x="{x_cut + (bx_mm + 236.5)*S:.1f}" y="{sy(980):.1f}" text-anchor="middle" class="lbl-sm">(Ø5 anti-tip pins)</text>')

    for bx_mm in (16, 508):
        for y0, bh, blbl1, blbl2 in [
            (136, 280, "Bot Drawer Box", "449×280 (DS1/DB1)"),
            (493, 250, "Top Drawer Box", "449×250 (DS2/DB2)"),
        ]:
            parts.append(f'  <rect x="{x_cut + (bx_mm + 13.5)*S:.1f}" y="{sy(y0 + bh):.1f}" width="{449*S:.1f}" height="{bh*S:.1f}" class="drawer-box"/>')
            parts.append(f'  <rect x="{x_cut + (bx_mm + 2)*S:.1f}" y="{sy(y0 + bh/2 + 22):.1f}" width="{10*S:.1f}" height="{44*S:.1f}" class="slide"/>')
            parts.append(f'  <rect x="{x_cut + (bx_mm + 464)*S:.1f}" y="{sy(y0 + bh/2 + 22):.1f}" width="{10*S:.1f}" height="{44*S:.1f}" class="slide"/>')
            parts.append(f'  <text x="{x_cut + (bx_mm + 238)*S:.1f}" y="{sy(y0 + bh/2 + 12):.1f}" text-anchor="middle" class="lbl-sm" style="font-weight:700;">{blbl1}</text>')
            parts.append(f'  <text x="{x_cut + (bx_mm + 238)*S:.1f}" y="{sy(y0 + bh/2 - 36):.1f}" text-anchor="middle" class="lbl-sm">{blbl2}</text>')

    dim_v(x_cut + fw_px + 28, 116, 797, "681 (Lower)", offset_x=11, ext_to_x=x_cut + fw_px)
    dim_v(x_cut + fw_px + 28, 813, 1648, "835 (Remov. Shelves)", offset_x=11, ext_to_x=x_cut + fw_px)
    dim_v(x_cut + fw_px + 28, 1664, 1984, "320 (Top)", offset_x=11, ext_to_x=x_cut + fw_px)
    dim_h(x_cut + 16*S, x_cut + 492*S, sy(2000) - 22, "476 bay", text_dy=-6, ext_to_y=sy(2000))
    dim_h(x_cut + 508*S, x_cut + 984*S, sy(2000) - 22, "476 bay", text_dy=-6, ext_to_y=sy(2000))
    parts.append(f'  <text x="{x_cut + fw_px/2:.1f}" y="{floor_y + 28:.1f}" text-anchor="middle" class="lbl-sm">16 + 476 + 16 (Dividers D1/D2) + 476 + 16 = 1000 mm</text>')
    parts.append(f'  <text x="{x_cut + fw_px/2:.1f}" y="{floor_y + 44:.1f}" text-anchor="middle" class="lbl-sm">4 Split 16 mm Drawers | 449×490 Box (CUT LAST) on 500 mm Rails</text>')

    # VIEW 3: SIDE SECTION (524 mm carcass / 542 mm overall!)
    wall_x = x_side + p.overall_depth * S
    carc_front_x = x_side + (p.thickness + p.bumper_gap) * S
    carc_rear_x = carc_front_x + p.side_depth * S
    parts.append(f'  <text x="{x_side + p.overall_depth*S/2:.1f}" y="84" text-anchor="middle" class="vtitle">3. SIDE SECTION (500 mm Rails)</text>')
    parts.append(f'  <rect x="{wall_x:.1f}" y="{sy(2100):.1f}" width="24" height="{2100*S:.1f}" fill="url(#wallHatch)" stroke="#6B7280" stroke-width="1"/>')
    parts.append(f'  <text x="{wall_x + 36:.1f}" y="{sy(1450):.1f}" transform="rotate(-90 {wall_x + 36:.1f} {sy(1450):.1f})" text-anchor="middle" class="lbl-bold" style="fill:#4B5563;">STRUCTURAL WALL</text>')

    parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(2000):.1f}" width="{p.side_depth*S:.1f}" height="{1900*S:.1f}" fill="#F8F5EE" stroke="#7C5A34" stroke-width="1.2"/>')
    parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(1984):.1f}" width="{p.side_depth*S:.1f}" height="{(1984-813)*S:.1f}" class="adult-zone"/>')
    parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(797):.1f}" width="{p.side_depth*S:.1f}" height="{681*S:.1f}" class="kid-zone"/>')
    # 2-piece horizontal split 4 mm back panel (B1a lower y=102..813 + B1b upper y=813..1998, seam at C3 top face y=813!)
    parts.append(f'  <rect x="{carc_rear_x:.1f}" y="{sy(1998):.1f}" width="{4*S:.1f}" height="{1185*S:.1f}" class="back4"/>')
    parts.append(f'  <rect x="{carc_rear_x:.1f}" y="{sy(813):.1f}" width="{4*S:.1f}" height="{711*S:.1f}" class="back4"/>')
    parts.append(f'  <line x1="{carc_rear_x - 3:.1f}" y1="{sy(813):.1f}" x2="{carc_rear_x + 4*S + 5:.1f}" y2="{sy(813):.1f}" stroke="#D97706" stroke-width="1.6"/>')

    plinth_x = carc_front_x + p.plinth_recess * S
    parts.append(f'  <rect x="{plinth_x:.1f}" y="{sy(100):.1f}" width="{470*S:.1f}" height="{100*S:.1f}" class="plinth"/>')
    parts.append(f'  <text x="{plinth_x + 235*S:.1f}" y="{sy(42):.1f}" text-anchor="middle" class="lbl-sm">Plinth 470 D</text>')

    for y0 in (100, 797, 1648, 1984):
        parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(y0 + 16):.1f}" width="{p.side_depth*S:.1f}" height="{16*S:.1f}" class="ply-cut"/>')
    for sh_y in p.adj_shelf_ys:
        parts.append(f'  <rect x="{carc_front_x + 20*S:.1f}" y="{sy(sh_y + 16):.1f}" width="{465*S:.1f}" height="{16*S:.1f}" class="shelf-adj"/>')
    parts.append(f'  <text x="{carc_front_x + 250*S:.1f}" y="{sy(1515):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#166534;font-weight:700;">Removable Shelves (S1)</text>')

    nailer_x = carc_rear_x - 16 * S
    parts.append(f'  <rect x="{nailer_x:.1f}" y="{sy(1984):.1f}" width="{16*S:.1f}" height="{80*S:.1f}" class="nailer"/>')
    parts.append(f'  <rect x="{nailer_x:.1f}" y="{sy(883):.1f}" width="{16*S:.1f}" height="{70*S:.1f}" class="nailer"/>')
    for ay_mm, albl in [(1944, "Top Nailer (N1)"), (848, "Mid Nailer (N2)")]:
        parts.append(f'  <line x1="{nailer_x - 4:.1f}" y1="{sy(ay_mm):.1f}" x2="{wall_x + 18:.1f}" y2="{sy(ay_mm):.1f}" stroke="#B91C1C" stroke-width="2" marker-end="url(#arr-red)"/>')
        parts.append(f'  <text x="{carc_front_x + 225*S:.1f}" y="{sy(ay_mm) + 3:.1f}" text-anchor="middle" class="lbl-sm" style="fill:#B91C1C;font-weight:700;">{albl}</text>')

    parts.append(f'  <rect x="{x_side:.1f}" y="{sy(1998):.1f}" width="{16*S:.1f}" height="{1191*S:.1f}" class="door"/>')
    for y0, h_mm in [(100, 370), (473, 330)]:
        parts.append(f'  <rect x="{x_side:.1f}" y="{sy(y0 + h_mm):.1f}" width="{16*S:.1f}" height="{h_mm*S:.1f}" class="drawer-front"/>')

    for y0, bh in [(136, 280), (493, 250)]:
        parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(y0 + bh):.1f}" width="{490*S:.1f}" height="{bh*S:.1f}" class="drawer-box"/>')
        parts.append(f'  <rect x="{carc_front_x + 16*S:.1f}" y="{sy(y0 + 16):.1f}" width="{458*S:.1f}" height="{16*S:.1f}" fill="#D4A574" stroke="#92400E" stroke-width="0.7"/>')
        parts.append(f'  <rect x="{carc_front_x:.1f}" y="{sy(y0 + bh/2 + 22):.1f}" width="{500*S:.1f}" height="{44*S:.1f}" class="slide" fill-opacity="0.75"/>')
    parts.append(f'  <text x="{carc_front_x + 245*S:.1f}" y="{sy(614):.1f}" text-anchor="middle" class="lbl-sm" style="fill:#FFFFFF;font-weight:700;">500 Slide / 490 Box</text>')
    parts.append(f'  <rect x="{carc_front_x + 490*S:.1f}" y="{sy(793):.1f}" width="{30*S:.1f}" height="{673*S:.1f}" fill="#10B981" fill-opacity="0.22"/>')
    parts.append(f'  <text x="{carc_front_x + 505*S:.1f}" y="{sy(360):.1f}" transform="rotate(-90 {carc_front_x + 505*S:.1f} {sy(360):.1f})" text-anchor="middle" class="lbl-sm" style="fill:#047857;font-weight:700;">30–32 mm</text>')

    dim_h(x_side, wall_x, sy(2000) - 42, "542 mm OVERALL (excl. pulls)", text_dy=-5, ext_to_y=sy(2000))
    dim_h(carc_front_x, wall_x, sy(2000) - 20, "524 (520+4 back)", text_dy=-5, ext_to_y=sy(2000))
    dim_h(carc_front_x, carc_front_x + 490*S, floor_y + 24, "490 Box (500 Rail)", text_dy=12, ext_to_y=floor_y)
    dim_h(carc_front_x, plinth_x, floor_y + 46, "50", text_dy=12, ext_to_y=floor_y)
    parts.append(f'  <text x="{x_side + p.overall_depth*S/2:.1f}" y="{floor_y + 72:.1f}" text-anchor="middle" class="lbl-sm">4 mm Back Split @ C3 Top y=813 (B1a 711 + B1b 1185)</text>')

    ly = 744
    legend = [
        ("#FEF3C7", "#B45309", "Kid Zone (y=100–803 mm, 4 split drawers)"),
        ("#DBEAFE", "#1D4ED8", "Adult Zone (y=807–1998 mm, Doors / Top Shelf C4)"),
        ("#CFE3C8", "#2E6B3E", "4× Removable Shelves (S1)"),
        ("#FCA5A5", "#B91C1C", "16 mm Wall Nailers (N1/N2)"),
        ("#9CA3AF", "#4B5563", "4 mm Back (B1a/B1b)"),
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
# 7. SVG Generator 2: sheet-layouts.svg (v4 — 4×16 mm + 1×4 mm on 2440×1220 mm)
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


SHORT_PART_LABELS: Dict[str, str] = {
    "C1":  "Outer Side",
    "C2":  "Top/Bot Panel",
    "C3":  "Fixed Mid Shelf",
    "C4":  "Fixed Top Shelf",
    "D1":  "Lower Divider",
    "D2":  "Upper Divider",
    "S1":  "Removable Shelf",
    "N1":  "Top Wall Nailer",
    "N2":  "Wall Nailer",
    "P1":  "Plinth Rail",
    "P2":  "Plinth Brace",
    "DR1": "Upper Door",
    "DF1": "Bot Drawer Front",
    "DF2": "Top Drawer Front",
    "DS1": "Bot Drawer Side",
    "DB1": "Bot Drawer End",
    "DS2": "Top Drawer Side",
    "DB2": "Top Drawer End",
    "DM1": "Drawer Bottom",
    "B1a": "Lower Back (4 mm)",
    "B1b": "Upper Back (4 mm)",
}


def fit_font_size(text: str, max_px: float, max_fs: float, min_fs: float = 6.2) -> float:
    est_width_per_px = max(len(text), 1) * 0.56
    return max(min_fs, min(max_fs, max_px / est_width_per_px))


def generate_sheet_layouts_svg(
    sheets_16mm: List[SheetLayout],
    sheet_4mm: SheetLayout,
    out_path: str,
) -> None:
    S = 0.265
    sw_px = 2440 * S
    sh_px = 1220 * S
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
      .sub {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 11.8px; fill: #4B5563; }}
      .sh-title {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 12.2px; font-weight: 700; fill: #111827; }}
      .sh-meta {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 10.2px; fill: #374151; }}
      .p-code {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-weight: 700; fill: #111827; }}
      .p-dim {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; fill: #374151; }}
      .off-lbl {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 8.4px; fill: #6B7280; }}
      .sheet-bg {{ fill: #F3F4F6; stroke: #374151; stroke-width: 1.5; }}
      .trim-zone {{ fill: none; stroke: #9CA3AF; stroke-width: 0.8; stroke-dasharray: 3,2; }}
      .kerf-band {{ fill: #EF4444; fill-opacity: 0.45; }}
      .rough-line {{ stroke: #D97706; stroke-width: 2.3; stroke-dasharray: 6,3; fill: none; }}
      .rough-pill {{ fill: #FEF3C7; stroke: #B45309; stroke-width: 1.0; }}
      .rough-txt {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 7.4px; font-weight: 700; fill: #92400E; }}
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
  <text x="{pad_x:.0f}" y="36" class="title">Cabinet v4 Sheet Nesting Layouts — 4× 16 mm Birch Ply + 1× 4 mm Back (2440 × 1220 mm)</text>
  <text x="{pad_x:.0f}" y="56" class="sub">6 mm Cut Budget (3 mm blade + 3 mm safety) | 5 mm Outer Trim | Dashed Amber = 14 Lumberyard Rough Cuts (Kia Sportage 2021) | 46×16 mm + 2×4 mm = 48 Parts</text>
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
        out.append(f'  <text x="{ox + 78:.1f}" y="{oy - 6:.1f}" class="off-lbl">Face Grain (2440 mm →)</text>')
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
            elif rw >= 46 and rh >= 26:
                out.append(f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 - 2:.1f}" text-anchor="middle" class="off-lbl" style="font-size:7.3px;">Offcut</text>')
                out.append(f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 + 7:.1f}" text-anchor="middle" class="off-lbl" style="font-size:7.3px;">{oc.w}×{oc.h}</text>')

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
            human_lbl = SHORT_PART_LABELS.get(pp.part.code, pp.part.name)

            if rh < 24:
                # Narrow strip (e.g. N1 80 mm, N2 70 mm): crisp single line strictly fitted inside rect
                single_txt = f"{human_lbl} ({pp.uid}) · {dim_txt}"
                fs = fit_font_size(single_txt, rw - 6.0, 8.4, 6.2)
                out.append(f'  <text x="{cx:.1f}" y="{cy + fs * 0.35:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs:.2f}px;">{html.escape(single_txt)}</text>')
            elif rh < 38:
                # Medium strip (e.g. Plinth P1 100 mm, P2 100 mm)
                if rw >= 190:
                    single_txt = f"{human_lbl} ({pp.uid}) · {dim_txt}"
                    fs = fit_font_size(single_txt, rw - 8.0, 9.0, 6.8)
                    out.append(f'  <text x="{cx:.1f}" y="{cy + fs * 0.35:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs:.2f}px;">{html.escape(single_txt)}</text>')
                else:
                    sub_txt = f"{code_txt} · {dim_txt}"
                    fs_name = fit_font_size(human_lbl, rw - 6.0, 8.0, 6.2)
                    fs_sub = fit_font_size(sub_txt, rw - 6.0, 6.9, 6.0)
                    out.append(f'  <text x="{cx:.1f}" y="{cy - 1.5:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs_name:.2f}px;">{html.escape(human_lbl)}</text>')
                    out.append(f'  <text x="{cx:.1f}" y="{cy + fs_sub + 1.2:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_sub:.2f}px;">{html.escape(sub_txt)}</text>')
            elif rw < 90 and rh >= 75:
                # Tall narrow rotated piece (e.g. DB1-3/4 rotated 280x418 -> 74x111 px): clean 3-line stack
                words = human_lbl.split()
                if len(words) >= 3:
                    line1 = " ".join(words[:2])
                    line2 = " ".join(words[2:])
                else:
                    line1, line2 = human_lbl, ""
                fs_name = fit_font_size(max([line1, line2], key=len), rw - 8.0, 8.6, 6.5)
                fs_sub = fit_font_size(code_txt, rw - 8.0, 7.2, 6.2)
                fs_dim = fit_font_size(dim_txt, rw - 8.0, 7.2, 6.2)
                if line2:
                    out.append(f'  <text x="{cx:.1f}" y="{cy - 13.5:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs_name:.2f}px;">{html.escape(line1)}</text>')
                    out.append(f'  <text x="{cx:.1f}" y="{cy - 3.0:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs_name:.2f}px;">{html.escape(line2)}</text>')
                    out.append(f'  <text x="{cx:.1f}" y="{cy + 7.5:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_sub:.2f}px;">{html.escape(code_txt)}</text>')
                    out.append(f'  <text x="{cx:.1f}" y="{cy + 17.5:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_dim:.2f}px;">{dim_txt}</text>')
                else:
                    out.append(f'  <text x="{cx:.1f}" y="{cy - 7.0:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs_name:.2f}px;">{html.escape(line1)}</text>')
                    out.append(f'  <text x="{cx:.1f}" y="{cy + 4.0:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_sub:.2f}px;">{html.escape(code_txt)}</text>')
                    out.append(f'  <text x="{cx:.1f}" y="{cy + 14.0:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_dim:.2f}px;">{dim_txt}</text>')
            else:
                # Standard / large panel: bold human name + muted code & dims + optional grain arrow
                sub_txt = f"{code_txt} · {dim_txt}"
                max_name_fs = 11.2 if (rw >= 180 and rh >= 95) else (9.6 if (rw >= 115 and rh >= 58) else 8.4)
                max_sub_fs = 9.0 if (rw >= 180 and rh >= 95) else (7.8 if (rw >= 115 and rh >= 58) else 7.0)
                fs_name = fit_font_size(human_lbl, rw - 8.0, max_name_fs, 6.4)
                fs_sub = fit_font_size(sub_txt, rw - 8.0, max_sub_fs, 6.2)
                y_shift = -3.0 if (pp.part.grain_locked and rw >= 115 and rh >= 68) else 0.0
                out.append(f'  <text x="{cx:.1f}" y="{cy - 2.0 + y_shift:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs_name:.2f}px;">{html.escape(human_lbl)}</text>')
                out.append(f'  <text x="{cx:.1f}" y="{cy + fs_sub + 2.2 + y_shift:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_sub:.2f}px;">{html.escape(sub_txt)}</text>')
                if pp.part.grain_locked and rw >= 115 and rh >= 68:
                    out.append(
                        f'  <line x1="{cx - 18:.1f}" y1="{cy + fs_sub + 10.0 + y_shift:.1f}" '
                        f'x2="{cx + 18:.1f}" y2="{cy + fs_sub + 10.0 + y_shift:.1f}" '
                        f'stroke="{stroke}" stroke-opacity="0.55" stroke-width="0.9" marker-end="url(#grainArr)"/>'
                    )

        # Render bold dashed amber lumberyard rough-cut lines (2-3 straight cuts/sheet for Kia Sportage 2021!)
        for rc in sh.rough_cuts:
            lbl = rc.label
            pw_pill = len(lbl) * 4.6 + 10.0
            ph_pill = 12.0
            if rc.axis == "y":
                y_svg = oy + sh_px - (rc.pos_mm + sh.kerf / 2.0) * S
                x0_svg = ox + rc.from_mm * S
                x1_svg = ox + rc.to_mm * S
                out.append(f'  <line x1="{x0_svg:.1f}" y1="{y_svg:.1f}" x2="{x1_svg:.1f}" y2="{y_svg:.1f}" stroke="#FFFFFF" stroke-width="3.6" stroke-opacity="0.85"/>')
                out.append(f'  <line x1="{x0_svg:.1f}" y1="{y_svg:.1f}" x2="{x1_svg:.1f}" y2="{y_svg:.1f}" class="rough-line"/>')
                # Place pill cleanly near left end of horizontal cut line (clear of piece center labels!)
                px_pill = x0_svg + 6.0
                py_pill = y_svg - ph_pill / 2.0
                out.append(f'  <rect x="{px_pill:.1f}" y="{py_pill:.1f}" width="{pw_pill:.1f}" height="{ph_pill:.1f}" rx="3" class="rough-pill"/>')
                out.append(f'  <text x="{px_pill + pw_pill/2:.1f}" y="{y_svg + 2.6:.1f}" text-anchor="middle" class="rough-txt">{html.escape(lbl)}</text>')
            else:
                x_svg = ox + (rc.pos_mm + sh.kerf / 2.0) * S
                y_bot = oy + sh_px - rc.from_mm * S
                y_top = oy + sh_px - rc.to_mm * S
                out.append(f'  <line x1="{x_svg:.1f}" y1="{y_top:.1f}" x2="{x_svg:.1f}" y2="{y_bot:.1f}" stroke="#FFFFFF" stroke-width="3.6" stroke-opacity="0.85"/>')
                out.append(f'  <line x1="{x_svg:.1f}" y1="{y_top:.1f}" x2="{x_svg:.1f}" y2="{y_bot:.1f}" class="rough-line"/>')
                # Place pill cleanly near top (for upper/full cuts) or bottom (for lower cuts) — 100% clear of part centers!
                if rc.from_mm == 0 and rc.to_mm < sh.sheet_width:
                    py_c = y_bot - 9.0
                else:
                    py_c = y_top + 9.0
                px_pill = max(ox + 4.0, min(ox + sw_px - pw_pill - 4.0, x_svg - pw_pill / 2.0))
                out.append(f'  <rect x="{px_pill:.1f}" y="{py_c - ph_pill/2:.1f}" width="{pw_pill:.1f}" height="{ph_pill:.1f}" rx="3" class="rough-pill"/>')
                out.append(f'  <text x="{px_pill + pw_pill/2:.1f}" y="{py_c + 2.6:.1f}" text-anchor="middle" class="rough-txt">{html.escape(lbl)}</text>')

        out.append(f'  <text x="{ox:.1f}" y="{oy + sh_px + 13:.1f}" class="off-lbl">0</text>')
        out.append(f'  <text x="{ox + sw_px/2:.1f}" y="{oy + sh_px + 13:.1f}" text-anchor="middle" class="off-lbl">2440 mm (X / Grain Axis)</text>')
        out.append(f'  <text x="{ox + sw_px:.1f}" y="{oy + sh_px + 13:.1f}" text-anchor="end" class="off-lbl">2440</text>')
        out.append(f'  <text x="{ox - 6:.1f}" y="{oy + sh_px:.1f}" text-anchor="end" class="off-lbl">0</text>')
        primary_rip_mm = next((rc.pos_mm for rc in sh.rough_cuts if rc.axis == "y"), 530 if sh.thickness == 16 else 1010)
        tick_y = oy + sh_px - primary_rip_mm * S + 3
        out.append(f'  <text x="{ox - 6:.1f}" y="{tick_y:.1f}" text-anchor="end" class="off-lbl" style="fill:#B45309;font-weight:700;">{primary_rip_mm}</text>')
        out.append(f'  <text x="{ox - 6:.1f}" y="{oy + 8:.1f}" text-anchor="end" class="off-lbl">1220</text>')

    ly = H_svg - 24
    lx = pad_x
    legend_items = [
        ("carcass", "Carcass"),
        ("divider", "Dividers"),
        ("shelf", "Shelves S1"),
        ("door", "Doors"),
        ("drawer_front", "Drw Fronts"),
        ("drawer_box", "Drw Boxes"),
        ("plinth", "Plinth"),
        ("nailer", "Nailers"),
        ("back", "4 mm Back (B1a/B1b)"),
    ]
    for cat, lbl in legend_items:
        fill, stroke = CATEGORY_COLORS[cat]
        out.append(f'  <rect x="{lx:.1f}" y="{ly - 10:.1f}" width="13" height="11" rx="2" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
        out.append(f'  <text x="{lx + 17:.1f}" y="{ly - 1:.1f}" class="sh-meta" style="font-size:10px;">{html.escape(lbl)}</text>')
        lx += 17 + len(lbl) * 5.6 + 15
    # Lumberyard rough-cut legend swatch
    out.append(f'  <line x1="{lx:.1f}" y1="{ly - 4.5:.1f}" x2="{lx + 20:.1f}" y2="{ly - 4.5:.1f}" class="rough-line"/>')
    out.append(f'  <text x="{lx + 25:.1f}" y="{ly - 1:.1f}" class="sh-meta" style="font-size:10px;fill:#92400E;font-weight:700;">Lumberyard Rough Cut (14 total)</text>')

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
        p16, p4 = generate_locked_parts(params)
        if try_uniform:
            try:
                sh, _ = build_uniform_rip_plan(params, p16, p4)
                st = verify_sheets(sh, p16, kerf=params.kerf, edge_trim=params.edge_trim, sheet_L=params.sheet_length, sheet_W=params.sheet_width)
                rows.append({"case": label, **st})
                return
            except AssertionError:
                pass
        sh = pack_guillotine_general(p16, sheet_L=params.sheet_length, sheet_W=params.sheet_width, kerf=params.kerf, edge_trim=params.edge_trim, restarts=150)
        st = verify_sheets(sh, p16, kerf=params.kerf, edge_trim=params.edge_trim, sheet_L=params.sheet_length, sheet_W=params.sheet_width)
        rows.append({"case": label, **st})

    eval_case("LOCKED v4: 2000×1000×524, 500 rails, 4 S1, 6mm cut+5mm trim", base, try_uniform=True)
    eval_case("Same @ 5 mm kerf, 5 mm trim", dataclasses.replace(base, kerf=5), try_uniform=True)
    eval_case("Same @ 4 mm kerf (3 mm blade + 1 mm safety), 5 mm trim", dataclasses.replace(base, kerf=4), try_uniform=True)
    eval_case("Same @ 6 mm cut, 0 mm trim (square factory edges)", dataclasses.replace(base, edge_trim=0), try_uniform=True)
    eval_case("Concealed undermount 500 mm (434 mm inner W), 5mm kerf, 0 trim", dataclasses.replace(base, drawer_side_deduction=10, kerf=5, edge_trim=0), try_uniform=True)
    eval_case("6 removable S1 shelves (instead of 4), 6mm cut+5mm trim", dataclasses.replace(base, adj_shelves_per_bay=3))
    return rows


def main() -> None:
    out_dir = os.path.dirname(os.path.abspath(__file__))
    p = CabinetParams()
    parts_16mm, parts_4mm = generate_locked_parts(p)

    sheets_16mm, sheet_4mm = build_uniform_rip_plan(p, parts_16mm, parts_4mm)
    stats_16 = verify_sheets(sheets_16mm, parts_16mm, kerf=p.kerf, edge_trim=p.edge_trim, sheet_L=p.sheet_length, sheet_W=p.sheet_width)
    stats_4 = verify_sheets([sheet_4mm], parts_4mm, kerf=p.kerf, edge_trim=p.edge_trim, sheet_L=p.sheet_length, sheet_W=p.sheet_width)
    eb = compute_edge_banding(parts_16mm)

    print("=== VERIFIED LOCKED v4 CUTLIST (2000 × 1000 × 524 mm, 500 mm RAILS, 4×16 mm + 1×4 mm @ 2440×1220, 6 mm CUT + 5 mm TRIM) ===")
    print(f"16 mm Birch Ply : {stats_16['sheets']} sheets | {stats_16['total_parts']} parts | "
          f"Part area {stats_16['part_area_m2']:.3f} / {stats_16['gross_area_m2']:.3f} m² "
          f"({stats_16['util_gross_pct']:.1f}% gross, {stats_16['util_usable_pct']:.1f}% usable) | "
          f"Min gap verified = {stats_16['min_gap_mm']} mm")
    for sh in sheets_16mm:
        mx = max(pp.x + pp.w for pp in sh.placements)
        my = max(pp.y + pp.h for pp in sh.placements)
        print(f"  Sheet {sh.sheet_idx+1}: {len(sh.placements):2d} pcs | gross {sh.utilization_gross()*100:5.1f}% | "
              f"usable {sh.utilization_usable()*100:5.1f}% | bounds X≤{mx}/{p.sheet_length - p.edge_trim}, Y≤{my}/{p.sheet_width - p.edge_trim}")
    print(f"4 mm Birch Ply  : {stats_4['sheets']} sheet  | {stats_4['total_parts']} parts | "
          f"Part area {stats_4['part_area_m2']:.3f} / {stats_4['gross_area_m2']:.3f} m² ({stats_4['util_gross_pct']:.1f}% gross)")
    print(f"Edge Banding    : {eb['required_m']:.2f} m exposed + {eb['optional_drawer_tops_m']:.2f} m optional drawer tops "
          f"= {eb['total_m']:.2f} m total (optional — birch ply edges can be left exposed)")

    print("\n=== SENSITIVITY ANALYSIS (v4 on 2440 × 1220 mm) ===")
    for row in run_sensitivity_table(p):
        print(f"  {row['case']:62s} -> {row['sheets']} sh (16 mm) | {row['util_gross_pct']:5.1f}% gross")

    elev_path = os.path.join(out_dir, "cabinet-elevation.svg")
    sheets_path = os.path.join(out_dir, "sheet-layouts.svg")
    generate_cabinet_elevation_svg(p, elev_path)
    generate_sheet_layouts_svg(sheets_16mm, sheet_4mm, sheets_path)
    print(f"\nGenerated verified v4 SVGs:\n  - {elev_path}\n  - {sheets_path}")


if __name__ == "__main__":
    main()
