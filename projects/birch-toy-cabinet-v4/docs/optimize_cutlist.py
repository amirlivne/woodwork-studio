#!/usr/bin/env python3
"""
Parametric Birch Plywood Cabinet v4 Cutlist Optimizer, Guillotine Nester, and SVG Generator.

Locked Cabinet Specification (v4 — 500 mm Rails, Full 2000 x 1000 x 524 mm on 4 x 16 mm + 1 x 4 mm):
  - Overall outer dimensions : 2000 mm H x 1000 mm W x 524 mm carcass D (542 mm incl. fronts + bumpers)
  - Carcass material         : 16 mm birch plywood in 2440 x 1220 mm sheets (face grain along 2440 mm)
  - Back panel material      : 4 mm birch plywood (1 separate 2440 x 1220 mm sheet; 2-piece split B1a 711x996 + B1b 1185x996 at C3 top y=813)
  - Cut kerf allowance       : 6 mm on EVERY cut (3 mm saw blade + 3 mm safety allowance), both Egoz Wood panel-saw cuts and home cuts
  - Factory edge trim        : 0 mm (Egoz Wood panel saw cuts directly off square 2440 x 1220 edges; every sheet still retains +15..538 mm X and +6..224 mm Y spare so even a free 3–5 mm squaring shave on x=0/y=0 fits!)
  - Egoz Wood Panel-Saw Plan : 32 cuts on 16 mm (8 cuts/sheet x 4 sheets) + 2 cuts on 4 mm back = 34 cuts total; 17/46 (18/48 incl. B1b) parts arrive 100% FINISHED off the delivery truck; ZERO long home rips (max home cut 53.4 cm on S1-2, <=49.2 cm elsewhere)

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

    # Actual sheet stock & saw parameters (2440 x 1220 mm, 6 mm kerf budget on ALL cuts; Egoz Wood cuts directly off square factory edges!)
    sheet_length: int = 2440       # X axis (plywood face grain direction)
    sheet_width: int = 1220        # Y axis (cross-grain direction)
    kerf: int = 6                  # 6 mm per cut (3 mm blade + 3 mm safety allowance) on ALL cuts (Egoz Wood + home)
    edge_trim: int = 0             # 0 mm (Egoz Wood direct fence cuts from x=0/y=0; every sheet has >=6 mm spare Y & >=15 mm spare X!)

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
    fit: str       # "finished", "strip", "flat", or "passenger"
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
    lumberyard_title: str = ""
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
             edge_band_long=1, notes="Vertical grain; 520 mm depth (both arrive 100% FINISHED off Sheet 1 via kerf-independent 52.0 cm direct rips!)"),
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
# 3. Strict Guillotine Egoz Wood 32-Cut (+2 Back) Panel-Saw Planner (v4)
# =============================================================================

def build_uniform_rip_plan(
    p: CabinetParams,
    parts_16mm: List[Part],
    parts_4mm: List[Part],
) -> Tuple[List[SheetLayout], SheetLayout]:
    """
    Build the exact, Egoz Wood 32-cut (+2 on 4 mm back = 34 cuts total) panel-saw finish-cut v4 layout
    on actual 2440 x 1220 mm sheets with strict 6 mm kerf budget on ALL cuts (Egoz Wood + home) and
    0 mm outer trim (Egoz Wood cuts directly off square factory edges; every sheet STILL leaves
    +15..538 mm X and +6..224 mm Y spare so even a free 3-5 mm squaring shave on x=0/y=0 fits!).

    Highlights:
      - 8 panel-saw cuts per 16 mm sheet (32 cuts total) + 2 optional cuts on 4 mm Sheet 5 = 34 cuts total.
      - 17 / 46 16 mm parts (18 / 48 incl. B1b) arrive 100% FINISHED off the Egoz Wood delivery truck:
        all 8 carcass/divider panels (C1x2, C2x2, C3, C4, D1, D2), both matched doors (DR1x2),
        both bottom drawer fronts (DF1x2), P1-1/2, P2-2/3, N1, and B1b!
      - Sheet 1 uses TWO direct 52.0 cm rips (100% kerf-independent!) with P2-1 moved to Sheet 3's
        2440 x 106 mm top strip.
      - ZERO long home rips: the single longest home cut is 53.4 cm (S1-2); every other strip is <= 49.2 cm!
    """
    K = p.kerf
    T = p.edge_trim
    L = p.sheet_length
    W = p.sheet_width
    uL = L - 2 * T

    pmap: Dict[str, Part] = {pt.code: pt for pt in parts_16mm}
    counts: Dict[str, int] = {}

    def make_sheet(idx: int, title: str, lumberyard_title: str, thickness: int = 16) -> SheetLayout:
        return SheetLayout(
            sheet_idx=idx, sheet_length=L, sheet_width=W,
            thickness=thickness, kerf=K, edge_trim=T,
            title=title, lumberyard_title=lumberyard_title,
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
    c1_l = pmap["C1"].length  # 1900
    c2_l = pmap["C2"].length  # 968
    s1_l, s1_w = pmap["S1"].length, pmap["S1"].width  # 473 x 465
    dm_l, dm_w = pmap["DM1"].length, pmap["DM1"].width  # 458 x 417
    dr_l, dr_w = pmap["DR1"].length, pmap["DR1"].width  # 1191 x 496
    ds1_l, ds1_h = pmap["DS1"].length, pmap["DS1"].width  # 490 x 280
    ds2_l, ds2_h = pmap["DS2"].length, pmap["DS2"].width  # 490 x 250
    db1_l, db1_h = pmap["DB1"].length, pmap["DB1"].width  # 417 x 280
    db2_l, db2_h = pmap["DB2"].length, pmap["DB2"].width  # 417 x 250
    df1_l, df1_h = pmap["DF1"].length, pmap["DF1"].width  # 496 x 370
    df2_l, df2_h = pmap["DF2"].length, pmap["DF2"].width  # 496 x 330
    p1_l, p1_h = pmap["P1"].length, pmap["P1"].width      # 1000 x 100
    p2_l, p2_h = pmap["P2"].length, pmap["P2"].width      # 438 x 100
    n1_l, n1_h = pmap["N1"].length, pmap["N1"].width      # 968 x 80
    n2_l, n2_h = pmap["N2"].length, pmap["N2"].width      # 476 x 70
    d1_l = pmap["D1"].length  # 681
    d2_l = pmap["D2"].length  # 835

    # -------------------------------------------------------------------------
    # SHEET 1 (16 mm): 8 Egoz Wood Cuts (100% Kerf-Independent!)
    #   Finished off truck: C1-1, C1-2 (1900x520), P1-1, P1-2 (1000x100) [4 pcs]
    #   Short home cuts:    S1-1 (53.4x46.5 -> 1 crosscut), S1-2 (53.4x52.0 -> 53.4 cm rip + crosscut)
    # -------------------------------------------------------------------------
    s1 = make_sheet(
        0,
        "Sheet 1 (16 mm) — Outer Sides (C1), Plinth Rails (P1) & Shelves (S1-1/2)",
        "Egoz Wood Panel-Saw Cuts (8 Cuts)",
    )
    y1_1 = T + D                    # 520
    y1_2 = y1_1 + K + D             # 1046
    y1_3 = y1_2 + K + p1_h          # 1152
    x1_c1 = T + c1_l                # 1900
    x1_p1a = T + p1_l               # 1000
    x1_p1b = x1_p1a + K + p1_l      # 2006
    y1_s1 = T + s1_w                # 465
    s1.rough_cuts = [
        RoughCut(1, "y", y1_1,   0, L,         f"Cut 1 · {D/10:.1f} cm"),
        RoughCut(2, "y", y1_2,   0, L,         f"Cut 2 · {D/10:.1f} cm"),
        RoughCut(3, "x", x1_c1,  0, y1_1,      f"Cut 3 · {c1_l/10:.1f} cm"),
        RoughCut(4, "x", x1_c1,  y1_1 + K, y1_2, f"Cut 4 · {c1_l/10:.1f} cm"),
        RoughCut(5, "y", y1_3,   0, L,         f"Cut 5 · {p1_h/10:.1f} cm"),
        RoughCut(6, "x", x1_p1a, y1_2 + K, y1_3, f"Cut 6 · {p1_l/10:.1f} cm"),
        RoughCut(7, "x", x1_p1b, y1_2 + K, y1_3, f"Cut 7 · {p1_l/10:.1f} cm"),
        RoughCut(8, "y", y1_s1,  x1_c1 + K, L, f"Cut 8 · {s1_w/10:.1f} cm"),
    ]
    s1.transport_summary = "4/6 parts 100% FINISHED off truck (C1-1/2, P1-1/2); 100% kerf-independent direct 52.0 cm rips; max home cut 53.4 cm."
    s1.transport_chunks = [
        TransportChunk("1A", f"{c1_l/10:.1f} × {D/10:.1f} cm", "finished", "Outer Side Left (C1-1) — ready for assembly"),
        TransportChunk("1B", f"{c1_l/10:.1f} × {D/10:.1f} cm", "finished", "Outer Side Right (C1-2) — ready for assembly"),
        TransportChunk("1C", f"{p1_l/10:.1f} × {p1_h/10:.1f} cm (×2)", "finished", "Plinth Front & Back Rails (P1-1, P1-2) + 42.8×10 cm hinge test scrap"),
        TransportChunk("1D", f"{(L - x1_c1 - K)/10:.1f} × {s1_w/10:.1f} cm", "strip", "Removable Shelf (S1-1 — CUT LAST: 1 short crosscut)"),
        TransportChunk("1E", f"{(L - x1_c1 - K)/10:.1f} × {D/10:.1f} cm", "strip", "Removable Shelf (S1-2 — CUT LAST: 1 short 53.4 cm rip + crosscut)"),
    ]
    for rc in s1.rough_cuts:
        add_cut_abs(s1, "H" if rc.axis == "y" else "V", rc.pos_mm, rc.from_mm, rc.to_mm, 1, rc.label)
    place_abs(s1, "C1", T, T)
    place_abs(s1, "S1", x1_c1 + K, T)
    add_cut_abs(s1, "V", x1_c1 + K + s1_l, T, y1_s1, 3)
    add_offcut_abs(s1, x1_c1 + K + s1_l + K, T, (L - T) - (x1_c1 + K + s1_l + K), s1_w)
    add_offcut_abs(s1, x1_c1 + K, y1_s1 + K, (L - T) - (x1_c1 + K), y1_1 - (y1_s1 + K))
    place_abs(s1, "C1", T, y1_1 + K)
    place_abs(s1, "S1", x1_c1 + K, y1_1 + K)
    add_cut_abs(s1, "H", y1_1 + K + s1_w, x1_c1 + K, L - T, 3)
    add_cut_abs(s1, "V", x1_c1 + K + s1_l, y1_1 + K, y1_1 + K + s1_w, 4)
    add_offcut_abs(s1, x1_c1 + K + s1_l + K, y1_1 + K, (L - T) - (x1_c1 + K + s1_l + K), s1_w)
    add_offcut_abs(s1, x1_c1 + K, y1_1 + K + s1_w + K, (L - T) - (x1_c1 + K), y1_2 - (y1_1 + K + s1_w + K))
    place_abs(s1, "P1", T, y1_2 + K)
    place_abs(s1, "P1", x1_p1a + K, y1_2 + K)
    add_offcut_abs(s1, x1_p1b + K, y1_2 + K, (L - T) - (x1_p1b + K), p1_h)
    add_offcut_abs(s1, T, y1_3 + K, uL, (W - T) - (y1_3 + K))
    s1.shop_steps = [
        f"**Egoz Wood Panel Saw (8 cuts — 100% kerf-independent!):** Direct rip **`{D/10:.1f} cm`** (Cut 1) + direct rip **`{D/10:.1f} cm`** (Cut 2) → crosscut both at **`{c1_l/10:.1f} cm`** (Cuts 3 & 4 → **`C1-1` & `C1-2` FINISHED**). Rip **`{p1_h/10:.1f} cm`** (Cut 5) → crosscut **`{p1_l/10:.1f} cm`** twice (Cuts 6 & 7 → **`P1-1` & `P1-2` FINISHED** + `42.8×10 cm` hinge-test scrap!). Rip one `53.4×52.0 cm` offcut to **`{s1_w/10:.1f} cm`** (Cut 8 → **`S1-1`** width finished).",
        f"**Home Cuts (CUT LAST after carcass assembly):** **`S1-1`** (`53.4 × 46.5 cm`) needs **1 short crosscut** to `W_bay − 3` (`~{s1_l} mm`). **`S1-2`** (`53.4 × 52.0 cm`) needs **1 short 53.4 cm rip** to `{s1_w} mm` (longest home cut in the whole build!) + **1 crosscut** to `~{s1_l} mm`.",
    ]

    # -------------------------------------------------------------------------
    # SHEET 2 (16 mm): 8 Egoz Wood Cuts
    #   Finished off truck: C2-1, C2-2 (968x520), DF1-1, DF1-2 (496x370) [4 pcs]
    #   Exact-width strips: 2440x280 (4x DS1 + DB1-1), 1436x330 (DF2-1/2 + DB1-2), 492x520 (S1-3)
    # -------------------------------------------------------------------------
    s2 = make_sheet(
        1,
        "Sheet 2 (16 mm) — Top/Bot (C2), Shelf (S1-3), Drawer Sides (DS1) & Fronts (DF1/DF2)",
        "Egoz Wood Panel-Saw Cuts (8 Cuts)",
    )
    y2_1 = T + D                    # 520
    x2_1 = T + c2_l                 # 968
    x2_2 = x2_1 + K + c2_l          # 1942
    y2_2 = y2_1 + K + ds1_h         # 806
    y2_3 = y2_2 + K + df1_h         # 1182
    x2_3 = T + df1_l                # 496
    x2_4 = x2_3 + K + df1_l         # 998
    y2_4 = y2_2 + K + df2_h         # 1142
    s2.rough_cuts = [
        RoughCut(1, "y", y2_1, 0, L,          f"Cut 1 · {D/10:.1f} cm"),
        RoughCut(2, "x", x2_1, 0, y2_1,       f"Cut 2 · {c2_l/10:.1f} cm"),
        RoughCut(3, "x", x2_2, 0, y2_1,       f"Cut 3 · {c2_l/10:.1f} cm"),
        RoughCut(4, "y", y2_2, 0, L,          f"Cut 4 · {ds1_h/10:.1f} cm"),
        RoughCut(5, "y", y2_3, 0, L,          f"Cut 5 · {df1_h/10:.1f} cm"),
        RoughCut(6, "x", x2_3, y2_2 + K, y2_3, f"Cut 6 · {df1_l/10:.1f} cm"),
        RoughCut(7, "x", x2_4, y2_2 + K, y2_3, f"Cut 7 · {df1_l/10:.1f} cm"),
        RoughCut(8, "y", y2_4, x2_4 + K, L,   f"Cut 8 · {df2_h/10:.1f} cm"),
    ]
    s2.transport_summary = "4/13 parts 100% FINISHED off truck (C2-1/2, DF1-1/2); exact 28.0 cm & 33.0 cm drawer strips -> short crosscuts only!"
    s2.transport_chunks = [
        TransportChunk("2A", f"{c2_l/10:.1f} × {D/10:.1f} cm (×2)", "finished", "Top & Bottom Carcass Panels (C2-1, C2-2) — ready for assembly"),
        TransportChunk("2B", f"{df1_l/10:.1f} × {df1_h/10:.1f} cm (×2)", "finished", "Bottom Drawer Fronts (DF1-1, DF1-2) — grain-matched & finished"),
        TransportChunk("2C", f"{L/10:.1f} × {ds1_h/10:.1f} cm", "strip", "4× Bot Drawer Sides (DS1) + DB1-1 (CUT LAST) — short 28 cm crosscuts only"),
        TransportChunk("2D", f"{(L - x2_4 - K)/10:.1f} × {df2_h/10:.1f} cm", "strip", "Upper Fronts (DF2-1/2) + DB1-2 (CUT LAST) — short 33 cm crosscuts"),
        TransportChunk("2E", f"{(L - x2_2 - K)/10:.1f} × {D/10:.1f} cm", "strip", "Removable Shelf (S1-3 — CUT LAST: short 49.2 cm rip + crosscut)"),
    ]
    for rc in s2.rough_cuts:
        add_cut_abs(s2, "H" if rc.axis == "y" else "V", rc.pos_mm, rc.from_mm, rc.to_mm, 1, rc.label)
    place_abs(s2, "C2", T, T)
    place_abs(s2, "C2", x2_1 + K, T)
    x_s13 = x2_2 + K
    place_abs(s2, "S1", x_s13, T)
    add_cut_abs(s2, "H", T + s1_w, x_s13, L - T, 3)
    add_offcut_abs(s2, x_s13, T + s1_w + K, (L - T) - x_s13, y2_1 - (T + s1_w + K))
    # Strip 2 (exact 280 mm wide): 4x DS1 + DB1-1
    y_ds1 = y2_1 + K
    for i in range(4):
        xp = T + i * (ds1_l + K)
        place_abs(s2, "DS1", xp, y_ds1)
        add_cut_abs(s2, "V", xp + ds1_l, y_ds1, y2_2, 3)
    x_db11 = T + 4 * (ds1_l + K)
    place_abs(s2, "DB1", x_db11, y_ds1)
    # Strip 3: DF1-1/2 (370 mm finished) + DF2-1/2 & DB1-2 (in 330 mm strip!)
    y_df = y2_2 + K
    place_abs(s2, "DF1", T, y_df)
    place_abs(s2, "DF1", x2_3 + K, y_df)
    x_df21 = x2_4 + K
    place_abs(s2, "DF2", x_df21, y_df)
    add_cut_abs(s2, "V", x_df21 + df2_l, y_df, y2_4, 3)
    x_df22 = x_df21 + df2_l + K
    place_abs(s2, "DF2", x_df22, y_df)
    add_cut_abs(s2, "V", x_df22 + df2_l, y_df, y2_4, 3)
    x_db12 = x_df22 + df2_l + K
    place_abs(s2, "DB1", x_db12, y_df)
    add_cut_abs(s2, "H", y_df + db1_h, x_db12, L - T, 4)
    add_offcut_abs(s2, x_db12, y_df + db1_h + K, (L - T) - x_db12, y2_4 - (y_df + db1_h + K))
    s2.shop_steps = [
        f"**Egoz Wood Panel Saw (8 cuts):** Rip **`{D/10:.1f} cm`** (Cut 1) → crosscut **`{c2_l/10:.1f} cm`** twice (Cuts 2 & 3 → **`C2-1` & `C2-2` FINISHED** + `49.2×52 cm` `S1-3` blank). Rip **`{ds1_h/10:.1f} cm`** (Cut 4 → exact `244×28 cm` `DS1/DB1` strip). Rip **`{df1_h/10:.1f} cm`** (Cut 5) → crosscut **`{df1_l/10:.1f} cm`** twice (Cuts 6 & 7 → **`DF1-1` & `DF1-2` FINISHED**). Rip remaining `143.6 cm` piece down to **`{df2_h/10:.1f} cm`** (Cut 8 → exact `143.6×33 cm` `DF2/DB1-2` strip).",
        f"**Home Cuts (zero long rips!):** **`2C`** (`244×28 cm`): 4 short 28 cm crosscuts at `{ds1_l} mm` (`DS1-1..4`), hold remainder for **CUT LAST `DB1-1`**. **`2D`** (`143.6×33 cm`): 2 short 33 cm crosscuts at `{df2_l} mm` (`DF2-1/2` grain-matched!), trim remainder to **CUT LAST `DB1-2`** (`~{db1_l}×{db1_h}`). **`2E`** (`49.2×52 cm`): hold for **CUT LAST `S1-3`** (`~{s1_l}×{s1_w}`).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 3 (16 mm): 8 Egoz Wood Cuts (P2-1 on top 2440x106 strip!)
    #   Finished off truck: C3, C4 (968x520), DR1-1, DR1-2 (1191x496), N1 (968x80) [5 pcs]
    #   Short home cuts:    N2-1/2 (1466x80 strip), P2-1 (2440x106 strip), S1-4 (492x520 blank)
    # -------------------------------------------------------------------------
    s3 = make_sheet(
        2,
        "Sheet 3 (16 mm) — Fixed Shelves (C3/C4), Doors (DR1), Nailers (N1/N2) & Brace (P2-1)",
        "Egoz Wood Panel-Saw Cuts (8 Cuts)",
    )
    y3_1 = T + D                    # 520
    x3_1 = T + c2_l                 # 968
    x3_2 = x3_1 + K + c2_l          # 1942
    y3_2 = y3_1 + K + dr_w          # 1022
    x3_3 = T + dr_l                 # 1191
    x3_4 = x3_3 + K + dr_l          # 2388
    y3_3 = y3_2 + K + n1_h          # 1108
    x3_5 = T + n1_l                 # 968
    s3.rough_cuts = [
        RoughCut(1, "y", y3_1, 0, L,          f"Cut 1 · {D/10:.1f} cm"),
        RoughCut(2, "x", x3_1, 0, y3_1,       f"Cut 2 · {c2_l/10:.1f} cm"),
        RoughCut(3, "x", x3_2, 0, y3_1,       f"Cut 3 · {c2_l/10:.1f} cm"),
        RoughCut(4, "y", y3_2, 0, L,          f"Cut 4 · {dr_w/10:.1f} cm"),
        RoughCut(5, "x", x3_3, y3_1 + K, y3_2, f"Cut 5 · {dr_l/10:.1f} cm"),
        RoughCut(6, "x", x3_4, y3_1 + K, y3_2, f"Cut 6 · {dr_l/10:.1f} cm"),
        RoughCut(7, "y", y3_3, 0, L,          f"Cut 7 · {n1_h/10:.1f} cm"),
        RoughCut(8, "x", x3_5, y3_2 + K, y3_3, f"Cut 8 · {n1_l/10:.1f} cm"),
    ]
    s3.transport_summary = "5/9 parts 100% FINISHED off truck (C3, C4, matched doors DR1-1/2, N1); P2-1 sits on top 244×10.6 cm strip!"
    s3.transport_chunks = [
        TransportChunk("3A", f"{c2_l/10:.1f} × {D/10:.1f} cm (×2)", "finished", "Fixed Mid & Top Shelves (C3, C4) — ready for assembly"),
        TransportChunk("3B", f"{dr_l/10:.1f} × {dr_w/10:.1f} cm (×2)", "finished", "Upper Doors (DR1-1, DR1-2) — matched vertical grain & finished"),
        TransportChunk("3C", f"{n1_l/10:.1f} × {n1_h/10:.1f} cm", "finished", "Top Wall Nailer (N1) — ready for wall anchoring"),
        TransportChunk("3D", f"{(L - x3_5 - K)/10:.1f} × {n1_h/10:.1f} cm", "strip", "Mid Wall Nailers (N2-1, N2-2) — 2 short crosscuts + 10 mm shave"),
        TransportChunk("3E", f"{L/10:.1f}×{(W - y3_3 - K)/10:.1f} & {(L - x3_2 - K)/10:.1f}×{D/10:.1f} cm", "strip", "Plinth Brace (P2-1, 43.8 cm shave) & Shelf (S1-4 — CUT LAST)"),
    ]
    for rc in s3.rough_cuts:
        add_cut_abs(s3, "H" if rc.axis == "y" else "V", rc.pos_mm, rc.from_mm, rc.to_mm, 1, rc.label)
    place_abs(s3, "C3", T, T)
    place_abs(s3, "C4", x3_1 + K, T)
    x_s14 = x3_2 + K
    place_abs(s3, "S1", x_s14, T)
    add_cut_abs(s3, "H", T + s1_w, x_s14, L - T, 3)
    add_offcut_abs(s3, x_s14, T + s1_w + K, (L - T) - x_s14, y3_1 - (T + s1_w + K))
    # Strip 2: DR1-1 & DR1-2 (matched vertical grain!)
    y_dr = y3_1 + K
    place_abs(s3, "DR1", T, y_dr)
    place_abs(s3, "DR1", x3_3 + K, y_dr)
    add_offcut_abs(s3, x3_4 + K, y_dr, (L - T) - (x3_4 + K), dr_w)
    # Strip 3: N1 (finished) + N2-1/2
    y_n = y3_2 + K
    place_abs(s3, "N1", T, y_n)
    x_n21 = x3_5 + K
    place_abs(s3, "N2", x_n21, y_n)
    add_cut_abs(s3, "V", x_n21 + n2_l, y_n, y3_3, 3)
    x_n22 = x_n21 + n2_l + K
    place_abs(s3, "N2", x_n22, y_n)
    add_cut_abs(s3, "V", x_n22 + n2_l, y_n, y3_3, 3)
    add_offcut_abs(s3, x_n22 + n2_l + K, y_n, (L - T) - (x_n22 + n2_l + K), n1_h)
    # Strip 4 (top 2440 x 106 mm strip): P2-1 + massive 1996 x 106 mm spare offcut!
    y_p21 = y3_3 + K
    place_abs(s3, "P2", T, y_p21)
    add_cut_abs(s3, "V", T + p2_l, y_p21, W - T, 3)
    add_offcut_abs(s3, T + p2_l + K, y_p21, (L - T) - (T + p2_l + K), (W - T) - y_p21)
    s3.shop_steps = [
        f"**Egoz Wood Panel Saw (8 cuts):** Rip **`{D/10:.1f} cm`** (Cut 1) → crosscut **`{c2_l/10:.1f} cm`** twice (Cuts 2 & 3 → **`C3` & `C4` FINISHED** + `49.2×52 cm` `S1-4` blank). Rip **`{dr_w/10:.1f} cm`** (Cut 4) → crosscut **`{dr_l/10:.1f} cm`** twice (Cuts 5 & 6 → **`DR1-1` & `DR1-2` FINISHED**, matched vertical grain!). Rip **`{n1_h/10:.1f} cm`** (Cut 7 → leaves `244×10.6 cm` top strip for `P2-1`!) → crosscut **`{n1_l/10:.1f} cm`** (Cut 8 → **`N1` FINISHED** + `146.6×8 cm` `N2` strip).",
        f"**Home Cuts:** **`3D`** (`146.6×8 cm`): crosscut 2× **`N2`** (`{n2_l} mm`) and shave `10 mm` off width (`80 → 70 mm`, or leave `80 mm` — clears `S1`!). **`3E`** (`244×10.6 cm`): crosscut **`P2-1`** (`{p2_l} mm`) and shave `6 mm` to `{p2_h} mm` (bonus `199×10.6 cm` scrap!). Hold `49.2×52 cm` for **CUT LAST `S1-4`** (`~{s1_l}×{s1_w}`).",
    ]

    # -------------------------------------------------------------------------
    # SHEET 4 (16 mm): 8 Egoz Wood Cuts
    #   Finished off truck: D1 (681x520), D2 (835x520), P2-2, P2-3 (438x100) [4 pcs]
    #   Exact-width strips: 2440x250 (4x DS2 + DB2-4), 2440x438 (4x DM1 + DB1-3/4 CUT LAST),
    #                       912x250 (DB2-1/2), 468x264 (DB2-3)
    # -------------------------------------------------------------------------
    s4 = make_sheet(
        3,
        "Sheet 4 (16 mm) — Dividers (D1/D2), Plinth Braces (P2-2/3), Upper Drawers & Bottoms (DM1)",
        "Egoz Wood Panel-Saw Cuts (8 Cuts)",
    )
    y4_1 = T + D                    # 520
    x4_1 = T + d1_l                 # 681
    x4_2 = x4_1 + K + d2_l          # 1522
    y4_2 = y4_1 + K + ds2_h         # 776
    x4_blk = x4_2 + K               # 1528
    y4_5 = T + db2_h                # 250
    x4_6 = x4_blk + p2_l            # 1966
    y4_7 = y4_5 + K + p2_h          # 356
    y4_8 = y4_7 + K + p2_h          # 462
    s4.rough_cuts = [
        RoughCut(1, "y", y4_1, 0, L,            f"Cut 1 · {D/10:.1f} cm"),
        RoughCut(2, "x", x4_1, 0, y4_1,         f"Cut 2 · {d1_l/10:.1f} cm"),
        RoughCut(3, "x", x4_2, 0, y4_1,         f"Cut 3 · {d2_l/10:.1f} cm"),
        RoughCut(4, "y", y4_2, 0, L,            f"Cut 4 · {ds2_h/10:.1f} cm"),
        RoughCut(5, "y", y4_5, x4_blk, L,       f"Cut 5 · {db2_h/10:.1f} cm"),
        RoughCut(6, "x", x4_6, y4_5 + K, y4_1,  f"Cut 6 · {p2_l/10:.1f} cm"),
        RoughCut(7, "y", y4_7, x4_blk, x4_6,    f"Cut 7 · {p2_h/10:.1f} cm"),
        RoughCut(8, "y", y4_8, x4_blk, x4_6,    f"Cut 8 · {p2_h/10:.1f} cm"),
    ]
    s4.transport_summary = "4/18 parts 100% FINISHED off truck (D1, D2, P2-2/3); exact 25.0 cm DS2 strip & 43.8 cm Cut-Last DM1/DB1 strip!"
    s4.transport_chunks = [
        TransportChunk("4A", f"{d1_l/10:.1f}×{D/10:.1f} & {d2_l/10:.1f}×{D/10:.1f} cm", "finished", "Lower & Upper Center Dividers (D1, D2) — ready for assembly"),
        TransportChunk("4B", f"{p2_l/10:.1f} × {p2_h/10:.1f} cm (×2)", "finished", "Plinth Center & Right Braces (P2-2, P2-3) — ready for assembly"),
        TransportChunk("4C", f"{L/10:.1f} × {ds2_h/10:.1f} cm", "strip", "4× Upper Drawer Sides (DS2) + DB2-4 (CUT LAST) — short 25 cm crosscuts only"),
        TransportChunk("4D", f"{L/10:.1f} × {(W - y4_2 - K)/10:.1f} cm", "strip", "4× Bottoms (DM1) + DB1-3/4 (CUT LAST) — crosscut first, then short 41.7 cm trims"),
        TransportChunk("4E", f"{(L - x4_blk)/10:.1f}×{db2_h/10:.1f} & {(L - x4_6 - K)/10:.1f}×{(y4_1 - y4_5 - K)/10:.1f} cm", "strip", "Upper Drawer Ends (DB2-1, DB2-2, DB2-3 — CUT LAST)"),
    ]
    for rc in s4.rough_cuts:
        add_cut_abs(s4, "H" if rc.axis == "y" else "V", rc.pos_mm, rc.from_mm, rc.to_mm, 1, rc.label)
    place_abs(s4, "D1", T, T)
    place_abs(s4, "D2", x4_1 + K, T)
    # Right block (912 x 520): DB2-1/2 (lower 250 mm strip), P2-2/3 (finished), DB2-3 (upper-right blank)
    place_abs(s4, "DB2", x4_blk, T)
    add_cut_abs(s4, "V", x4_blk + db2_l, T, y4_5, 3)
    place_abs(s4, "DB2", x4_blk + db2_l + K, T)
    add_cut_abs(s4, "V", x4_blk + 2 * db2_l + K, T, y4_5, 3)
    add_offcut_abs(s4, x4_blk + 2 * db2_l + 2 * K, T, (L - T) - (x4_blk + 2 * db2_l + 2 * K), y4_5 - T)
    place_abs(s4, "P2", x4_blk, y4_5 + K)
    place_abs(s4, "P2", x4_blk, y4_7 + K)
    add_offcut_abs(s4, x4_blk, y4_8 + K, p2_l, y4_1 - (y4_8 + K))
    x_db23 = x4_6 + K
    place_abs(s4, "DB2", x_db23, y4_5 + K)
    add_cut_abs(s4, "V", x_db23 + db2_l, y4_5 + K, y4_1, 3)
    add_offcut_abs(s4, x_db23 + db2_l + K, y4_5 + K, (L - T) - (x_db23 + db2_l + K), y4_1 - (y4_5 + K))
    # Strip 2 (exact 250 mm wide): 4x DS2 + DB2-4
    y_ds2 = y4_1 + K
    for i in range(4):
        xp = T + i * (ds2_l + K)
        place_abs(s4, "DS2", xp, y_ds2)
        add_cut_abs(s4, "V", xp + ds2_l, y_ds2, y4_2, 3)
    place_abs(s4, "DB2", T + 4 * (ds2_l + K), y_ds2)
    # Strip 3 (438 mm tall Cut-Last strip): 4x DM1 + DB1-3/4 (rotated)
    y_dm = y4_2 + K
    for i in range(4):
        xp = T + i * (dm_l + K)
        place_abs(s4, "DM1", xp, y_dm)
        add_cut_abs(s4, "V", xp + dm_l, y_dm, W - T, 3)
    x_db13 = T + 4 * (dm_l + K)
    place_abs(s4, "DB1", x_db13, y_dm, rot=True)
    add_cut_abs(s4, "V", x_db13 + db1_h, y_dm, W - T, 3)
    place_abs(s4, "DB1", x_db13 + db1_h + K, y_dm, rot=True)
    s4.shop_steps = [
        f"**Egoz Wood Panel Saw (8 cuts):** Rip **`{D/10:.1f} cm`** (Cut 1) → crosscut **`{d1_l/10:.1f} cm`** & **`{d2_l/10:.1f} cm`** (Cuts 2 & 3 → **`D1` & `D2` FINISHED** + `91.2×52 cm` block). Rip **`{ds2_h/10:.1f} cm`** (Cut 4 → exact `244×25 cm` `DS2` strip + `244×43.8 cm` Cut-Last `DM1/DB1` strip!). Split the `91.2×52 cm` block at **`{db2_h/10:.1f} cm`** (Cut 5 → `91.2×25 cm` `DB2-1/2`), crosscut **`{p2_l/10:.1f} cm`** (Cut 6), and rip **`{p2_h/10:.1f} cm`** twice (Cuts 7 & 8 → **`P2-2` & `P2-3` FINISHED** + `46.8×26.4 cm` `DB2-3` blank!).",
        f"**Home Cuts (zero long rips!):** **`4C`** (`244×25 cm`): 4 short 25 cm crosscuts (`DS2-1..4`), hold remainder for **CUT LAST `DB2-4`**. **`4D`** (`244×43.8 cm`, **CUT LAST**): crosscut 4× `{dm_l} mm` (`DM1`) & 2× `{db1_h} mm` (`DB1-3/4`) FIRST, then trim each short piece (`≤ 45.8 cm`) to your exact measured `W_bay − 26.5 − 2×t` (`~{dm_w} mm`)! **`4E`**: hold for **CUT LAST `DB2-1..3`**.",
    ]

    # -------------------------------------------------------------------------
    # SHEET 5 (4 mm Birch Plywood): 2 Optional Egoz Wood Cuts — 2-Piece Split Back
    #   B1b (1185x996) FINISHED off truck + B1a (1249x996 Cut-Last blank; nominal 711x996)
    # -------------------------------------------------------------------------
    s5 = make_sheet(
        4,
        "Sheet 5 (4 mm Plywood) — 2-Piece Split Back Panel (B1b Upper + B1a Lower)",
        "Egoz Wood Panel-Saw Cuts (2 Cuts)",
        thickness=4,
    )
    bmap = {pt.code: pt for pt in parts_4mm}
    b1a = bmap["B1a"]  # 711 x 996
    b1b = bmap["B1b"]  # 1185 x 996
    y5_cut = T + b1b.width   # 996
    x5_cut = T + b1b.length  # 1185
    s5.rough_cuts = [
        RoughCut(1, "y", y5_cut, 0, L,      f"Cut 1 · {y5_cut/10:.1f} cm"),
        RoughCut(2, "x", x5_cut, 0, y5_cut, f"Cut 2 · {x5_cut/10:.1f} cm"),
    ]
    s5.transport_summary = "B1b (118.5×99.6 cm) 100% FINISHED; B1a arrives as 124.9×99.6 cm Cut-Last blank (optional 1-piece 189.6×99.6 cm also possible with delivery!)."
    s5.transport_chunks = [
        TransportChunk("5A", f"{b1b.length/10:.1f} × {b1b.width/10:.1f} cm", "finished", f"Upper Back Panel (B1b, y=813–1998, screws into N2 & D2) — finished"),
        TransportChunk("5B", f"{(L - x5_cut - K)/10:.1f} × {b1a.width/10:.1f} cm", "strip", f"Lower Back Panel (B1a ~{b1a.length}×{b1a.width} mm — CUT LAST to C3 top − 102)"),
    ]
    for rc in s5.rough_cuts:
        add_cut_abs(s5, "H" if rc.axis == "y" else "V", rc.pos_mm, rc.from_mm, rc.to_mm, 1, rc.label)
    place_abs(s5, "B1b", T, T, rot=False, src=bmap)
    place_abs(s5, "B1a", x5_cut + K, T, rot=False, src=bmap)
    add_cut_abs(s5, "V", x5_cut + K + b1a.length, T, y5_cut, 3)
    add_offcut_abs(s5, T, y5_cut + K, uL, (W - T) - (y5_cut + K))
    add_offcut_abs(s5, x5_cut + K + b1a.length + K, T, (L - T) - (x5_cut + K + b1a.length + K), y5_cut - T)
    s5.shop_steps = [
        f"**Egoz Wood Panel Saw (2 optional cuts on 4 mm sheet):** Cut 1 full rip at **`{y5_cut/10:.1f} cm`** (`+21.8 cm` scrap). Cut 2 crosscut at **`{x5_cut/10:.1f} cm`** → **`B1b` (`{b1b.length} × {b1b.width} mm`) 100% FINISHED** + **`5B`** (`124.9 × 99.6 cm`) Cut-Last blank for **`B1a`** *(or with truck delivery, ask for a single `189.6 × 99.6 cm` 1-piece back if preferred — keep 2-piece `B1a/B1b` if easier to carry & square solo!)*. ",
        f"**Home Cut (`5B` — CUT LAST):** After dry-fitting carcass, measure actual `C3` top height minus `102 mm` (`~{b1a.length} mm`) and make 1 straight crosscut for **`B1a`** (`~{b1a.length} × {b1a.width} × 4 mm`; screws cleanly into `C3` center `y ≈ 805 mm`, `B1b` into `N2` at `y ≈ 845 mm` + `D2`).",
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
  <text x="36" y="55" class="subtitle">Locked v4: 2000×1000×524 mm Carcass (542 Overall) | 4×16 mm + 1×4 mm (2440×1220, Egoz Wood 32+2 Cuts) | 4 Drawers (500 mm Rails) | 4 Shelves (S1) + Fixed C4</text>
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
      .rough-line {{ stroke: #D97706; stroke-width: 2.0; stroke-dasharray: 5,2.5; fill: none; }}
      .rough-pill {{ fill: #FEF3C7; stroke: #B45309; stroke-width: 0.9; }}
      .rough-txt {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; font-size: 6.6px; font-weight: 700; fill: #92400E; }}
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
  <text x="{pad_x:.0f}" y="56" class="sub">Egoz Wood 32+2 Panel-Saw Cuts (8/sheet on 16 mm + 2 on 4 mm) | 6 mm Cut Budget | 18/48 Parts FINISHED Off Truck | Zero Long Home Rips</text>
''')

    for idx, sh in enumerate(all_sheets):
        col = idx % 2
        row = idx // 2
        ox = pad_x + col * (sw_px + col_gap)
        oy = top_y + row * (sh_px + row_gap)

        ug = sh.utilization_gross() * 100.0
        uu = sh.utilization_usable() * 100.0
        out.append(f'  <text x="{ox:.1f}" y="{oy - 22:.1f}" class="sh-title">{html.escape(sh.title)}</text>')
        meta_str = f'{len(sh.placements)} pcs | {len(sh.rough_cuts)} Egoz Wood cuts | {ug:.1f}% gross'
        if sh.edge_trim > 0:
            meta_str += f' ({uu:.1f}% usable)'
        out.append(
            f'  <text x="{ox + sw_px:.1f}" y="{oy - 6:.1f}" text-anchor="end" class="sh-meta">'
            f'{meta_str}</text>'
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

        # Track text bounding boxes on this sheet so 8-cut badges NEVER overlap part/offcut labels or each other!
        text_boxes: List[Tuple[float, float, float, float]] = []

        def rec_text(xc: float, y_base: float, txt: str, fs: float) -> None:
            tw = len(txt) * fs * 0.56
            text_boxes.append((xc - tw / 2.0, y_base - fs * 0.85, xc + tw / 2.0, y_base + fs * 0.25))

        for oc in sh.offcuts:
            rx, ry, rw, rh = rect_svg(oc.x, oc.y, oc.w, oc.h)
            out.append(f'  <rect x="{rx:.1f}" y="{ry:.1f}" width="{rw:.1f}" height="{rh:.1f}" class="offcut"/>')
            if rw >= 76 and rh >= 18:
                otxt = f'Offcut {oc.w}×{oc.h}'
                out.append(
                    f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 + 3:.1f}" text-anchor="middle" class="off-lbl">'
                    f'{otxt}</text>'
                )
                rec_text(rx + rw / 2, ry + rh / 2 + 3, otxt, 8.4)
            elif rw >= 46 and rh >= 26:
                otxt2 = f'{oc.w}×{oc.h}'
                out.append(f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 - 2:.1f}" text-anchor="middle" class="off-lbl" style="font-size:7.3px;">Offcut</text>')
                out.append(f'  <text x="{rx + rw/2:.1f}" y="{ry + rh/2 + 7:.1f}" text-anchor="middle" class="off-lbl" style="font-size:7.3px;">{otxt2}</text>')
                rec_text(rx + rw / 2, ry + rh / 2 - 2, 'Offcut', 7.3)
                rec_text(rx + rw / 2, ry + rh / 2 + 7, otxt2, 7.3)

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
                single_txt = f"{human_lbl} ({pp.uid}) · {dim_txt}"
                fs = fit_font_size(single_txt, rw - 6.0, 8.4, 6.2)
                yb = cy + fs * 0.35
                out.append(f'  <text x="{cx:.1f}" y="{yb:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs:.2f}px;">{html.escape(single_txt)}</text>')
                rec_text(cx, yb, single_txt, fs)
            elif rh < 38:
                if rw >= 190:
                    single_txt = f"{human_lbl} ({pp.uid}) · {dim_txt}"
                    fs = fit_font_size(single_txt, rw - 8.0, 9.0, 6.8)
                    yb = cy + fs * 0.35
                    out.append(f'  <text x="{cx:.1f}" y="{yb:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs:.2f}px;">{html.escape(single_txt)}</text>')
                    rec_text(cx, yb, single_txt, fs)
                else:
                    sub_txt = f"{code_txt} · {dim_txt}"
                    fs_name = fit_font_size(human_lbl, rw - 6.0, 8.0, 6.2)
                    fs_sub = fit_font_size(sub_txt, rw - 6.0, 6.9, 6.0)
                    y1b, y2b = cy - 1.5, cy + fs_sub + 1.2
                    out.append(f'  <text x="{cx:.1f}" y="{y1b:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs_name:.2f}px;">{html.escape(human_lbl)}</text>')
                    out.append(f'  <text x="{cx:.1f}" y="{y2b:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_sub:.2f}px;">{html.escape(sub_txt)}</text>')
                    rec_text(cx, y1b, human_lbl, fs_name)
                    rec_text(cx, y2b, sub_txt, fs_sub)
            elif rw < 90 and rh >= 75:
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
                    rec_text(cx, cy - 13.5, line1, fs_name)
                    rec_text(cx, cy - 3.0, line2, fs_name)
                    rec_text(cx, cy + 7.5, code_txt, fs_sub)
                    rec_text(cx, cy + 17.5, dim_txt, fs_dim)
                else:
                    out.append(f'  <text x="{cx:.1f}" y="{cy - 7.0:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs_name:.2f}px;">{html.escape(line1)}</text>')
                    out.append(f'  <text x="{cx:.1f}" y="{cy + 4.0:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_sub:.2f}px;">{html.escape(code_txt)}</text>')
                    out.append(f'  <text x="{cx:.1f}" y="{cy + 14.0:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_dim:.2f}px;">{dim_txt}</text>')
                    rec_text(cx, cy - 7.0, line1, fs_name)
                    rec_text(cx, cy + 4.0, code_txt, fs_sub)
                    rec_text(cx, cy + 14.0, dim_txt, fs_dim)
            else:
                sub_txt = f"{code_txt} · {dim_txt}"
                max_name_fs = 11.2 if (rw >= 180 and rh >= 95) else (9.6 if (rw >= 115 and rh >= 58) else 8.4)
                max_sub_fs = 9.0 if (rw >= 180 and rh >= 95) else (7.8 if (rw >= 115 and rh >= 58) else 7.0)
                fs_name = fit_font_size(human_lbl, rw - 8.0, max_name_fs, 6.4)
                fs_sub = fit_font_size(sub_txt, rw - 8.0, max_sub_fs, 6.2)
                y_shift = -3.0 if (pp.part.grain_locked and rw >= 115 and rh >= 68) else 0.0
                y1b, y2b = cy - 2.0 + y_shift, cy + fs_sub + 2.2 + y_shift
                out.append(f'  <text x="{cx:.1f}" y="{y1b:.1f}" text-anchor="middle" class="p-code" style="font-size:{fs_name:.2f}px;">{html.escape(human_lbl)}</text>')
                out.append(f'  <text x="{cx:.1f}" y="{y2b:.1f}" text-anchor="middle" class="p-dim" style="font-size:{fs_sub:.2f}px;">{html.escape(sub_txt)}</text>')
                rec_text(cx, y1b, human_lbl, fs_name)
                rec_text(cx, y2b, sub_txt, fs_sub)
                if pp.part.grain_locked and rw >= 115 and rh >= 68:
                    out.append(
                        f'  <line x1="{cx - 18:.1f}" y1="{cy + fs_sub + 10.0 + y_shift:.1f}" '
                        f'x2="{cx + 18:.1f}" y2="{cy + fs_sub + 10.0 + y_shift:.1f}" '
                        f'stroke="{stroke}" stroke-opacity="0.55" stroke-width="0.9" marker-end="url(#grainArr)"/>'
                    )

        # Render bold dashed amber Egoz Wood panel-saw lines first, then place collision-free pills!
        for rc in sh.rough_cuts:
            if rc.axis == "y":
                y_svg = oy + sh_px - (rc.pos_mm + sh.kerf / 2.0) * S
                x0_svg = ox + rc.from_mm * S
                x1_svg = ox + rc.to_mm * S
                out.append(f'  <line x1="{x0_svg:.1f}" y1="{y_svg:.1f}" x2="{x1_svg:.1f}" y2="{y_svg:.1f}" stroke="#FFFFFF" stroke-width="3.2" stroke-opacity="0.85"/>')
                out.append(f'  <line x1="{x0_svg:.1f}" y1="{y_svg:.1f}" x2="{x1_svg:.1f}" y2="{y_svg:.1f}" class="rough-line"/>')
            else:
                x_svg = ox + (rc.pos_mm + sh.kerf / 2.0) * S
                y_bot = oy + sh_px - rc.from_mm * S
                y_top = oy + sh_px - rc.to_mm * S
                out.append(f'  <line x1="{x_svg:.1f}" y1="{y_top:.1f}" x2="{x_svg:.1f}" y2="{y_bot:.1f}" stroke="#FFFFFF" stroke-width="3.2" stroke-opacity="0.85"/>')
                out.append(f'  <line x1="{x_svg:.1f}" y1="{y_top:.1f}" x2="{x_svg:.1f}" y2="{y_bot:.1f}" class="rough-line"/>')

        def box_conflict(cand: Tuple[float, float, float, float], pad: float = 2.0) -> float:
            ax0, ay0, ax1, ay1 = cand
            ov = 0.0
            for bx0, by0, bx1, by1 in text_boxes:
                ox_i = min(ax1 + pad, bx1) - max(ax0 - pad, bx0)
                oy_i = min(ay1 + pad, by1) - max(ay0 - pad, by0)
                if ox_i > 0 and oy_i > 0:
                    ov += ox_i * oy_i
            return ov

        for rc in sh.rough_cuts:
            # Compact badge text ("C1 · 52.0") keeps 8 cuts/sheet crisp and collision-free
            short_val = rc.label.replace("Cut ", "C").replace(" cm", "")
            pw_pill = len(short_val) * 4.0 + 8.0
            ph_pill = 10.6
            cands: List[Tuple[float, float]] = []
            if rc.axis == "y":
                y_svg = oy + sh_px - (rc.pos_mm + sh.kerf / 2.0) * S
                x0_svg = ox + rc.from_mm * S
                x1_svg = ox + rc.to_mm * S
                seg_w = max(x1_svg - x0_svg, 1.0)
                # Prefer ends and clear fractions along the cut line, then slight vertical nudges if tight
                fracs = [0.02, 0.98, 0.14, 0.86, 0.28, 0.72, 0.42, 0.58, 0.50]
                for dy_off in (0.0, -6.5, 6.5):
                    for fr in fracs:
                        px = x0_svg + fr * (seg_w - pw_pill) if seg_w > pw_pill + 4 else (x0_svg + x1_svg - pw_pill) / 2.0
                        px = max(ox + 2.0, min(ox + sw_px - pw_pill - 2.0, px))
                        py = max(oy + 2.0, min(oy + sh_px - ph_pill - 2.0, y_svg - ph_pill / 2.0 + dy_off))
                        cands.append((px, py))
            else:
                x_svg = ox + (rc.pos_mm + sh.kerf / 2.0) * S
                y_bot = oy + sh_px - rc.from_mm * S
                y_top = oy + sh_px - rc.to_mm * S
                seg_h = max(y_bot - y_top, 1.0)
                fracs = [0.06, 0.94, 0.20, 0.80, 0.35, 0.65, 0.50]
                for dx_off in (0.0, -pw_pill * 0.55, pw_pill * 0.55):
                    for fr in fracs:
                        py = y_top + fr * (seg_h - ph_pill) if seg_h > ph_pill + 4 else (y_top + y_bot - ph_pill) / 2.0
                        px = max(ox + 2.0, min(ox + sw_px - pw_pill - 2.0, x_svg - pw_pill / 2.0 + dx_off))
                        py = max(oy + 2.0, min(oy + sh_px - ph_pill - 2.0, py))
                        cands.append((px, py))

            best_xy = cands[0]
            best_score = 1e18
            for px, py in cands:
                sc = box_conflict((px, py, px + pw_pill, py + ph_pill))
                if sc < best_score:
                    best_score = sc
                    best_xy = (px, py)
                    if sc == 0.0:
                        break
            px_pill, py_pill = best_xy
            text_boxes.append((px_pill, py_pill, px_pill + pw_pill, py_pill + ph_pill))
            out.append(f'  <rect x="{px_pill:.1f}" y="{py_pill:.1f}" width="{pw_pill:.1f}" height="{ph_pill:.1f}" rx="2.5" class="rough-pill"/>')
            out.append(f'  <text x="{px_pill + pw_pill/2:.1f}" y="{py_pill + ph_pill/2 + 2.3:.1f}" text-anchor="middle" class="rough-txt">{html.escape(short_val)}</text>')

        out.append(f'  <text x="{ox:.1f}" y="{oy + sh_px + 13:.1f}" class="off-lbl">0</text>')
        out.append(f'  <text x="{ox + sw_px/2:.1f}" y="{oy + sh_px + 13:.1f}" text-anchor="middle" class="off-lbl">2440 mm (X / Grain Axis)</text>')
        out.append(f'  <text x="{ox + sw_px:.1f}" y="{oy + sh_px + 13:.1f}" text-anchor="end" class="off-lbl">2440</text>')
        out.append(f'  <text x="{ox - 6:.1f}" y="{oy + sh_px:.1f}" text-anchor="end" class="off-lbl">0</text>')
        primary_rip_mm = next((rc.pos_mm for rc in sh.rough_cuts if rc.axis == "y"), 520 if sh.thickness == 16 else 996)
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
    # Egoz Wood panel-saw legend swatch
    out.append(f'  <line x1="{lx:.1f}" y1="{ly - 4.5:.1f}" x2="{lx + 20:.1f}" y2="{ly - 4.5:.1f}" class="rough-line"/>')
    out.append(f'  <text x="{lx + 25:.1f}" y="{ly - 1:.1f}" class="sh-meta" style="font-size:10px;fill:#92400E;font-weight:700;">Egoz Wood Panel-Saw Cut (32+2)</text>')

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

    eval_case("LOCKED v4: Egoz Wood 32+2 cuts, 6mm kerf, square edges", base, try_uniform=True)
    eval_case("Same @ 6 mm kerf + free 5 mm squaring shave (2435×1215)", dataclasses.replace(base, sheet_length=2435, sheet_width=1215), try_uniform=True)
    eval_case("Same @ 5 mm kerf (3 mm blade + 2 mm safety)", dataclasses.replace(base, kerf=5), try_uniform=True)
    eval_case("Same @ 4 mm kerf (3 mm blade + 1 mm safety)", dataclasses.replace(base, kerf=4), try_uniform=True)
    eval_case("Concealed undermount 500 mm (434 mm inner W), 5mm kerf", dataclasses.replace(base, drawer_side_deduction=10, kerf=5, edge_trim=0), try_uniform=True)
    eval_case("6 removable S1 shelves (instead of 4), 6mm kerf", dataclasses.replace(base, adj_shelves_per_bay=3))
    return rows


def main() -> None:
    out_dir = os.path.dirname(os.path.abspath(__file__))
    p = CabinetParams()
    parts_16mm, parts_4mm = generate_locked_parts(p)

    sheets_16mm, sheet_4mm = build_uniform_rip_plan(p, parts_16mm, parts_4mm)
    stats_16 = verify_sheets(sheets_16mm, parts_16mm, kerf=p.kerf, edge_trim=p.edge_trim, sheet_L=p.sheet_length, sheet_W=p.sheet_width)
    stats_4 = verify_sheets([sheet_4mm], parts_4mm, kerf=p.kerf, edge_trim=p.edge_trim, sheet_L=p.sheet_length, sheet_W=p.sheet_width)
    eb = compute_edge_banding(parts_16mm)

    total_cuts_16 = sum(len(sh.rough_cuts) for sh in sheets_16mm)
    total_cuts_4 = len(sheet_4mm.rough_cuts)
    print(f"=== VERIFIED LOCKED v4 CUTLIST (EGOZ WOOD {total_cuts_16}+{total_cuts_4} PANEL-SAW CUTS, 6 mm KERF, 2440×1220) ===")
    print(f"16 mm Birch Ply : {stats_16['sheets']} sheets | {stats_16['total_parts']} parts | {total_cuts_16} panel-saw cuts | "
          f"Part area {stats_16['part_area_m2']:.3f} / {stats_16['gross_area_m2']:.3f} m² "
          f"({stats_16['util_gross_pct']:.1f}% gross) | Min gap verified = {stats_16['min_gap_mm']} mm")
    for sh in sheets_16mm:
        mx = max(pp.x + pp.w for pp in sh.placements)
        my = max(pp.y + pp.h for pp in sh.placements)
        print(f"  Sheet {sh.sheet_idx+1}: {len(sh.placements):2d} pcs | {len(sh.rough_cuts)} cuts | gross {sh.utilization_gross()*100:5.1f}% | "
              f"bounds X≤{mx}/{p.sheet_length - p.edge_trim} (+{p.sheet_length - p.edge_trim - mx}), "
              f"Y≤{my}/{p.sheet_width - p.edge_trim} (+{p.sheet_width - p.edge_trim - my})")
    mx5 = max(pp.x + pp.w for pp in sheet_4mm.placements)
    my5 = max(pp.y + pp.h for pp in sheet_4mm.placements)
    print(f"4 mm Birch Ply  : {stats_4['sheets']} sheet  | {stats_4['total_parts']} parts | {total_cuts_4} cuts | "
          f"Part area {stats_4['part_area_m2']:.3f} / {stats_4['gross_area_m2']:.3f} m² ({stats_4['util_gross_pct']:.1f}% gross) | "
          f"bounds X≤{mx5}/{p.sheet_length - p.edge_trim} (+{p.sheet_length - p.edge_trim - mx5}), "
          f"Y≤{my5}/{p.sheet_width - p.edge_trim} (+{p.sheet_width - p.edge_trim - my5})")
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
