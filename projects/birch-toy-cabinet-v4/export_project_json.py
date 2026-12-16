#!/usr/bin/env python3
"""
Parametric v4 Exporter: Generates projects/birch-toy-cabinet-v4/project.json directly from
the locked v4 full-size 200x100 cm, 500 mm rail, 4-sheet 2440x1220 mm cabinet specification
and docs/optimize_cutlist.py.

Locked v4 Highlights:
  - 2000 x 1000 x 524 mm carcass (542 mm overall w/ 16 mm overlay fronts + 2 mm bumpers)
  - Actual 2440 x 1220 mm birch ply sheets: 4 x 16 mm (89.8% gross) + 1 x 4 mm back = 5 sheets total
  - Unified Carcass-First Sequential 8-Cut Plan (8 cuts/sheet x 4 on 16 mm + 2 optional cuts on 4 mm back = 34 cuts total):
    * 4-sheet yard cutting + delivery = 1,140 NIS ex-VAT / 1,345 NIS incl. 18% VAT (or 3-sheet yard + Sheet 3 DIY = 1,060 NIS ex-VAT, saving 80 NIS!) + 1x 4 mm back (+100/+118 NIS)
    * 6.0 mm cut budget on ALL cuts; 0 mm outer trim (direct square-edge cuts with >=+12 mm X & >=+21 mm Y spare on every sheet!)
    * Strict sequential guillotine order 1 -> 8; ZERO 244 cm strips remaining (every non-C1 piece/strip <= 150.6 cm!); 15/46 16 mm parts (16/48 incl. B1b) FINISHED!
    * Sheet 3 (D1, D2, P2-2/3, DS2x4, DB2x4, DM1x4, DB1-3/4, max piece 83.5 cm) doubles as an ideal optional DIY-from-0 home sheet (1 crosscut @ 152.0 cm = 0 long rips!)
  - Built for user's existing 500 x 13 mm drawer rails (D_int = 520 mm; 30–32 mm rear box clearance; maxTravel = 490 mm)
  - 4 split drawers (2 per side, all 16 mm ply, y=100..803 mm, 280/250 mm boxes, 370/330 mm fronts; DB/DM1 nominal 417 mm CUT LAST!)
  - 2 matched-grain upper doors (1191 x 496 mm, y=807..1998 mm, 3 hinges/door @ y=907/1580/1898, pulls @ y=1250..1378, magnetic locks REQUIRED)
  - Fixed C4 upper-top shelf (y=1648..1664 -> 968 x 320 mm full-width penthouse bay)
  - 4 removable upper shelves S1 (473 x 465 mm CUT LAST, 2 per bay @ y=1091/1379 on 16x Ø5 mm anti-tip locking pins)
  - 2-piece horizontal split 4 mm back panel (B1a 711x996 y=102..813 + B1b 1185x996 y=813..1998; meets at C3 top face y=813)
"""

from __future__ import annotations

import json
import math
import os
import sys
from typing import Any, Dict, List, Tuple

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DOCS_DIR = os.path.join(SCRIPT_DIR, "docs")
sys.path.insert(0, DOCS_DIR)

from optimize_cutlist import (  # noqa: E402
    CabinetParams,
    Part,
    build_uniform_rip_plan,
    compute_edge_banding,
    generate_locked_parts,
    verify_sheets,
)


def aabb_overlap_mm3(a: List[float], b: List[float], eps: float = 1e-4) -> float:
    ox = min(a[0] + a[3], b[0] + b[3]) - max(a[0], b[0])
    oy = min(a[1] + a[4], b[1] + b[4]) - max(a[1], b[1])
    oz = min(a[2] + a[5], b[2] + b[5]) - max(a[2], b[2])
    if ox > eps and oy > eps and oz > eps:
        return ox * oy * oz
    return 0.0


def verify_door_kinematics(
    door_box: List[float],
    pivot: List[float],
    direction: int,
    max_deg: float,
    carcass_boxes: List[Tuple[str, List[float]]],
) -> None:
    x0, y0, z0, dx, dy, dz = door_box
    px, _, pz = pivot
    sample_pts = [
        (x0 + u * dx, z0 + v * dz)
        for u in (0.01, 0.05, 0.25, 0.5, 0.75, 0.99)
        for v in (0.01, 0.5, 0.99)
    ]
    for deg in (5, 15, 30, 60, 90, max_deg):
        rad = math.radians(direction * deg)
        c, s = math.cos(rad), math.sin(rad)
        max_z_swing = -1e9
        for sx, sz in sample_pts:
            rx = px + (sx - px) * c + (sz - pz) * s
            rz = pz - (sx - px) * s + (sz - pz) * c
            if rz > max_z_swing:
                max_z_swing = rz
            for cid, cb in carcass_boxes:
                if y0 + dy <= cb[1] + 0.1 or y0 >= cb[1] + cb[4] - 0.1:
                    continue
                if cb[0] + 0.1 < rx < cb[0] + cb[3] - 0.1 and cb[2] + 0.1 < rz < cb[2] + cb[5] - 0.1:
                    raise AssertionError(
                        f"Door collision at {deg} deg against {cid}: ({rx:.1f}, {rz:.1f}) inside {cb}"
                    )
        if deg >= 30 and max_z_swing <= z0 + dz + 20:
            raise AssertionError(f"Door did not swing outward toward +Z at {deg} deg")


def build_project_data(p: CabinetParams) -> Dict[str, Any]:
    parts_16mm, parts_4mm = generate_locked_parts(p)
    sheets_16mm, sheet_4mm = build_uniform_rip_plan(p, parts_16mm, parts_4mm)
    stats_16 = verify_sheets(sheets_16mm, parts_16mm, kerf=p.kerf, edge_trim=p.edge_trim, sheet_L=p.sheet_length, sheet_W=p.sheet_width)
    stats_4 = verify_sheets([sheet_4mm], parts_4mm, kerf=p.kerf, edge_trim=p.edge_trim, sheet_L=p.sheet_length, sheet_W=p.sheet_width)
    eb = compute_edge_banding(parts_16mm)

    uid_to_sheet: Dict[str, int] = {}
    for sh in sheets_16mm + [sheet_4mm]:
        for pp in sh.placements:
            uid_to_sheet[pp.uid] = sh.sheet_idx + 1

    part_defs: Dict[str, Part] = {pt.code: pt for pt in parts_16mm + parts_4mm}

    def eb_info(code: str) -> Dict[str, Any]:
        pt = part_defs[code]
        per_pc = pt.edge_band_long * pt.length + pt.edge_band_short * pt.width
        return {
            "edges": "Exposed birch ply (sanded R2–3 mm; edge banding skipped)" if per_pc > 0 else "None",
            "lengthMm": per_pc,
            "optional": True,
        }

    t = p.thickness               # 16
    bt = p.back_thickness         # 4
    z_carc0 = bt                  # 4
    z_carc1 = bt + p.side_depth   # 524
    z_front0 = z_carc1 + p.bumper_gap  # 526
    z_front1 = z_front0 + t       # 542
    W = p.width                   # 1000
    H = p.height                  # 2000
    W_int = p.internal_width      # 968
    bay_w = p.bay_width           # 476
    x_div = t + bay_w             # 492
    x_bayR = x_div + t            # 508
    y_plinth = p.plinth_height    # 100
    y_bot1 = y_plinth + t         # 116
    y_mid0 = y_bot1 + p.lower_clear_h  # 797
    y_mid1 = y_mid0 + t           # 813
    y_up0 = y_mid1 + p.upper_div_height  # 1648
    y_up1 = y_up0 + t             # 1664
    y_top0 = H - t                # 1984

    parts_3d: List[Dict[str, Any]] = []

    def add_wood(
        uid: str,
        code: str,
        name: str,
        box: List[int],
        grain_axis: str,
        opacity_group: str = "body",
        mechanism_id: str | None = None,
        explode_dir: List[float] | None = None,
        notes: str = "",
    ) -> None:
        pt = part_defs[code]
        parts_3d.append({
            "id": uid,
            "code": code,
            "name": name,
            "category": pt.category,
            "material": "birch_4mm" if pt.thickness == 4 else "birch_16mm",
            "isHardware": False,
            "opacityGroup": opacity_group,
            "box": box,
            "cutL": pt.length,
            "cutW": pt.width,
            "thickness": pt.thickness,
            "grainAxis": grain_axis,
            "sheet": uid_to_sheet[uid],
            "edgeBanding": eb_info(code),
            "mechanismId": mechanism_id,
            "explodeDir": explode_dir or [0, 0, 0],
            "notes": notes or pt.notes,
        })

    def add_hw(
        uid: str,
        code: str,
        name: str,
        category: str,
        material: str,
        box: List[float],
        opacity_group: str = "body",
        mechanism_id: str | None = None,
        explode_dir: List[float] | None = None,
        notes: str = "",
    ) -> None:
        parts_3d.append({
            "id": uid,
            "code": code,
            "name": name,
            "category": category,
            "material": material,
            "isHardware": True,
            "opacityGroup": opacity_group,
            "box": box,
            "cutL": None,
            "cutW": None,
            "thickness": None,
            "grainAxis": None,
            "sheet": None,
            "edgeBanding": None,
            "mechanismId": mechanism_id,
            "explodeDir": explode_dir or [0, 0, 0],
            "notes": notes,
        })

    # --- 1. 2-Piece Split Back Panel (4 mm surface-mounted at z=0..4, seam on C3 top face y=813!) ---
    y_c3_top = y_mid1                       # 813 mm
    b1a_h = y_c3_top - (y_plinth + 2)       # 711 mm (y=102..813; cut to measured C3 top - 102!)
    b1b_h = (H - 2) - y_c3_top              # 1185 mm (y=813..1998; screws into N2 y~845 & D2!)
    add_wood("B1a", "B1a", "Lower Back Panel (4 mm, y=102–813)",
             [2, y_plinth + 2, 0, W - 4, b1a_h, bt],
             grain_axis="y", opacity_group="body", explode_dir=[0, -0.15, -1.4])
    add_wood("B1b", "B1b", "Upper Back Panel (4 mm, y=813–1998)",
             [2, y_c3_top, 0, W - 4, b1b_h, bt],
             grain_axis="y", opacity_group="body", explode_dir=[0, 0.15, -1.4])

    # --- 2. Plinth Base (y=0..100, z=4..474, 50 mm front toe-kick recess) ---
    z_plinth_front = z_carc1 - p.plinth_recess - t  # 524 - 50 - 16 = 458
    plinth_brace_l = z_plinth_front - (z_carc0 + t)  # 458 - 20 = 438
    add_wood("P1-1", "P1", "Plinth Back Rail",
             [0, 0, z_carc0, W, y_plinth, t], grain_axis="x", explode_dir=[0, -1.0, -0.4])
    add_wood("P1-2", "P1", "Plinth Front Toe-Kick Rail",
             [0, 0, z_plinth_front, W, y_plinth, t], grain_axis="x", explode_dir=[0, -1.0, 0.4])
    add_wood("P2-1", "P2", "Plinth Side Brace (Left)",
             [0, 0, z_carc0 + t, t, y_plinth, plinth_brace_l], grain_axis="z", explode_dir=[-0.5, -1.0, 0])
    add_wood("P2-2", "P2", "Plinth Center Brace",
             [x_div, 0, z_carc0 + t, t, y_plinth, plinth_brace_l], grain_axis="z", explode_dir=[0, -1.0, 0])
    add_wood("P2-3", "P2", "Plinth Side Brace (Right)",
             [W - t, 0, z_carc0 + t, t, y_plinth, plinth_brace_l], grain_axis="z", explode_dir=[0.5, -1.0, 0])

    # --- 3. Carcass Fixed Panels & Center Dividers ---
    add_wood("C1-1", "C1", "Outer Side Panel (Left)",
             [0, y_plinth, z_carc0, t, p.carcass_height, p.side_depth], grain_axis="y", explode_dir=[-1.3, 0, 0])
    add_wood("C1-2", "C1", "Outer Side Panel (Right)",
             [W - t, y_plinth, z_carc0, t, p.carcass_height, p.side_depth], grain_axis="y", explode_dir=[1.3, 0, 0])
    add_wood("C2-1", "C2", "Bottom Carcass Panel (Fixed)",
             [t, y_plinth, z_carc0, W_int, t, p.side_depth], grain_axis="x", explode_dir=[0, -0.5, 0])
    add_wood("C2-2", "C2", "Top Carcass Panel (Fixed)",
             [t, y_top0, z_carc0, W_int, t, p.side_depth], grain_axis="x", explode_dir=[0, 1.1, 0])
    add_wood("C3", "C3", "Fixed Mid Shelf (Zone Divider)",
             [t, y_mid0, z_carc0, W_int, t, p.side_depth], grain_axis="x", explode_dir=[0, 0, 0.25])
    add_wood("C4", "C4", "Fixed Top Shelf (Penthouse Floor)",
             [t, y_up0, z_carc0, W_int, t, p.side_depth], grain_axis="x", explode_dir=[0, 0.5, 0.25])
    add_wood("D1", "D1", "Lower Center Divider",
             [x_div, y_bot1, z_carc0, t, p.lower_clear_h, p.side_depth], grain_axis="y", explode_dir=[0, -0.15, 0.15])
    add_wood("D2", "D2", "Upper Center Divider",
             [x_div, y_mid1, z_carc0, t, p.upper_div_height, p.side_depth], grain_axis="y", explode_dir=[0, 0.2, 0.15])

    # --- 4. Anti-Tip Wall-Anchoring Nailers (z=4..20) ---
    add_wood("N1", "N1", "Top Wall Nailer",
             [t, y_top0 - p.top_nailer_h, z_carc0, W_int, p.top_nailer_h, t],
             grain_axis="x", explode_dir=[0, 0.8, -0.7])
    add_wood("N2-1", "N2", "Mid Wall Nailer (Left)",
             [t, y_mid1, z_carc0, bay_w, p.mid_nailer_h, t],
             grain_axis="x", explode_dir=[-0.3, 0.1, -0.7])
    add_wood("N2-2", "N2", "Mid Wall Nailer (Right)",
             [x_bayR, y_mid1, z_carc0, bay_w, p.mid_nailer_h, t],
             grain_axis="x", explode_dir=[0.3, 0.1, -0.7])

    # --- 5. 4 Removable Upper Shelves (S1-1..4, 2 per bay at y=1091, 1379 mm on 32 mm grid; CUT LAST!) ---
    z_shelf0 = z_carc1 - 20 - p.adj_shelf_depth  # 524 - 20 - 465 = 39 (19 mm clear of N2 at z=4..20!)
    shelf_w = bay_w - 3  # 473 (nominal bay - 3 mm; buy pins first & cut last!)
    shelf_specs = [
        ("S1-1", "Removable Shelf (Left Lower)",  t + 1.5,      p.adj_shelf_ys[0], [-0.4, 0.10, 0.5]),
        ("S1-2", "Removable Shelf (Left Upper)",  t + 1.5,      p.adj_shelf_ys[1], [-0.4, 0.30, 0.5]),
        ("S1-3", "Removable Shelf (Right Lower)", x_bayR + 1.5, p.adj_shelf_ys[0], [0.4,  0.10, 0.5]),
        ("S1-4", "Removable Shelf (Right Upper)", x_bayR + 1.5, p.adj_shelf_ys[1], [0.4,  0.30, 0.5]),
    ]
    for uid, name, sx, sy, edir in shelf_specs:
        add_wood(uid, "S1", name, [sx, sy, z_shelf0, shelf_w, t, p.adj_shelf_depth],
                 grain_axis="x", explode_dir=edir,
                 notes="CUT LAST after carcass assembly (buy Ø5 mm locking pins first; 278/272/253 mm cubbies on 32 mm grid)")

    # --- 6. Upper Doors (DR1-1 & DR1-2, 1191 x 496 mm, y=807..1998) + Pulls + 6 Hinges + 4 Bumpers ---
    mechanisms: List[Dict[str, Any]] = []
    fw = p.front_width   # 496
    dh = p.door_height   # 1191
    y_door0 = H - p.outer_reveal - dh  # 807

    door_configs = [
        ("door_L", "Left Upper Door",  "DR1-1", p.outer_reveal, [p.outer_reveal, y_door0 + dh / 2, z_front0], -1,
         p.outer_reveal + fw - 42, t, [-0.8, 0.3, 1.3], "L"),
        ("door_R", "Right Upper Door", "DR1-2", p.outer_reveal + fw + p.center_gap,
         [W - p.outer_reveal, y_door0 + dh / 2, z_front0], 1,
         p.outer_reveal + fw + p.center_gap + 24, W - t - 12, [0.8, 0.3, 1.3], "R"),
    ]
    for mid, label, dr_uid, dx0, pivot, direction, pull_x, plate_x, edir, side_tag in door_configs:
        m_parts = [dr_uid]
        add_wood(dr_uid, "DR1", f"Upper Door ({'Left' if side_tag=='L' else 'Right'}, Full Overlay)",
                 [dx0, y_door0, z_front0, fw, dh, t],
                 grain_axis="y", opacity_group="front", mechanism_id=mid, explode_dir=edir)
        # Adult vertical wooden bar pull at y = 1250..1378 mm (above 3yo reach per 02-hardware v4)
        pull_id = f"HW-PULL-D{side_tag}"
        add_hw(pull_id, "HW-PULL", f"Adult Door Pull ({'Left' if side_tag=='L' else 'Right'})",
               "hardware_pull", "wood_pull", [pull_x, 1250, z_front1, 18, 128, 26],
               opacity_group="front", mechanism_id=mid, explode_dir=[edir[0], edir[1], edir[2] + 0.3],
               notes="128 mm rounded solid birch D-pull mounted high at y=1250–1378 mm (above 3yo reach)")
        m_parts.append(pull_id)
        # Press-in door bumpers ONLY on the LATCH edge (top-latch C2 @ y=1988, bottom-latch C3 @ y=809.5; NEVER on hinge stile C1!)
        latch_x_top = 476.0 if side_tag == "L" else 516.0  # center x = 480 / 520 on C2 14 mm top land
        latch_x_bot = 477.5 if side_tag == "L" else 517.5  # center x = 480 / 520 on C3 front edge
        door_bumpers = [
            (1, latch_x_bot, 807.0, 5, 5, "Press-in Ø5×2 mm door bumper at bottom-latch corner on C3 front edge (x=480/520, y=809.5; optional w/ soft-close)"),
            (2, latch_x_top, 1984.0, 8, 8, "Press-in Ø6–8×2 mm door bumper at top-latch corner on C2 14 mm land (x=480/520, y=1988)"),
        ]
        for bi, bx_pos, by_pos, bw, bh, bnote in door_bumpers:
            bid = f"HW-BMP-D{side_tag}{bi}"
            add_hw(bid, "HW-BMP", f"Press-In Latch Door Bumper ({label} #{bi})",
                   "hardware_bumper", "silicone_bumper", [bx_pos, by_pos, z_carc1, bw, bh, 2],
                   opacity_group="front", mechanism_id=mid, explode_dir=edir,
                   notes=bnote)
            m_parts.append(bid)
        for hi, hy in enumerate(p.hinge_ys, start=1):
            hid = f"HW-HNG-{side_tag}{hi}"
            add_hw(hid, "HW-HNG", f"35 mm Soft-Close Cup Hinge ({side_tag}#{hi}, y={hy})",
                   "hardware_hinge", "hinge_steel", [plate_x, hy - 24, z_carc1 - 60, 12, 48, 54],
                   opacity_group="body", mechanism_id=None, explode_dir=[-0.6 if side_tag == "L" else 0.6, 0, 0.2],
                   notes="Full-overlay 110° soft-close hinge, 0 mm plate (Euro plates: 6.3×13 in Ø5<=11 mm pilot; slotted plates: Ø4×13), 37 mm setback")

        mechanisms.append({
            "id": mid,
            "label": label,
            "type": "hinge",
            "pivot": pivot,
            "axis": [0, 1, 0],
            "direction": direction,
            "maxAngleDeg": 110,
            "partIds": m_parts,
        })

    # --- 7. 4 Split Drawers (2 Columns x 2 Tiers) + Telescoping 500 mm Rails + Pulls + Bumpers ---
    tier_defs = [
        (1, "bottom", "Bottom (Blocks / Bulky)",  "DF1", "DS1", "DB1", 100, 370, 136, 280, 276),
        (2, "upper",  "Upper Kid (Games / Toys)", "DF2", "DS2", "DB2", 473, 330, 493, 250, 618),
    ]
    bay_defs = [
        ("left",  "L", "Left",  t,      p.outer_reveal,                    -0.5),
        ("right", "R", "Right", x_bayR, p.outer_reveal + fw + p.center_gap, 0.5),
    ]

    ds_cnt = {"DS1": 0, "DS2": 0}
    db_cnt = {"DB1": 0, "DB2": 0}
    df_cnt = {"DF1": 0, "DF2": 0}
    dm_cnt = 0

    side_gap = p.drawer_side_deduction / 2.0  # 13.5 mm (13.0 mm rail + 0.5 mm running clearance/side!)
    box_w = p.drawer_box_outer_width          # 449 mm (nominal; CUT DB/DM1 LAST!)
    in_w = p.drawer_inner_width               # 417 mm
    box_l = p.drawer_box_length               # 490 mm
    in_l = p.drawer_inner_length              # 458 mm
    z_box1 = z_front0                         # 526 (DB sub-front sits FLUSH against DF back face — zero air gap!)
    z_box0 = z_box1 - box_l                   # 526 - 490 = 36 (32 mm rear gap from back panel z=4!)

    for t_idx, t_key, t_label, df_c, ds_c, db_c, df_y0, df_h, box_y0, box_h, slide_cy in tier_defs:
        for b_key, b_tag, b_label, bay_x0, front_x0, exp_x in bay_defs:
            mech_id = f"drawer_{b_tag}{t_idx}"
            mech_label = f"{b_label} {t_label}"
            bx0 = bay_x0 + side_gap
            bx_in0 = bx0 + t
            bx_r = bx0 + box_w - t
            exp_y = -0.20 if t_idx == 1 else 0.15

            df_cnt[df_c] += 1
            df_uid = f"{df_c}-{df_cnt[df_c]}"
            ds_cnt[ds_c] += 1
            ds_l_uid = f"{ds_c}-{ds_cnt[ds_c]}"
            ds_cnt[ds_c] += 1
            ds_r_uid = f"{ds_c}-{ds_cnt[ds_c]}"
            db_cnt[db_c] += 1
            db_bk_uid = f"{db_c}-{db_cnt[db_c]}"
            db_cnt[db_c] += 1
            db_fr_uid = f"{db_c}-{db_cnt[db_c]}"
            dm_cnt += 1
            dm_uid = f"DM1-{dm_cnt}"

            tier_word = "Bottom" if t_idx == 1 else "Upper"
            add_wood(df_uid, df_c, f"{tier_word} Drawer Front ({b_label})",
                     [front_x0, df_y0, z_front0, fw, df_h, t],
                     grain_axis="x", opacity_group="front", mechanism_id=mech_id,
                     explode_dir=[exp_x, exp_y, 1.5])
            add_wood(ds_l_uid, ds_c, f"{tier_word} Drawer Side ({b_label} — Left)",
                     [bx0, box_y0, z_box0, t, box_h, box_l],
                     grain_axis="z", opacity_group="body", mechanism_id=mech_id,
                     explode_dir=[exp_x - 0.25, exp_y, 0.8])
            add_wood(ds_r_uid, ds_c, f"{tier_word} Drawer Side ({b_label} — Right)",
                     [bx_r, box_y0, z_box0, t, box_h, box_l],
                     grain_axis="z", opacity_group="body", mechanism_id=mech_id,
                     explode_dir=[exp_x + 0.25, exp_y, 0.8])
            add_wood(db_bk_uid, db_c, f"{tier_word} Drawer Back ({b_label})",
                     [bx_in0, box_y0, z_box0, in_w, box_h, t],
                     grain_axis="x", opacity_group="body", mechanism_id=mech_id,
                     explode_dir=[exp_x, exp_y, 0.45])
            add_wood(db_fr_uid, db_c, f"{tier_word} Drawer Sub-Front ({b_label})",
                     [bx_in0, box_y0, z_box1 - t, in_w, box_h, t],
                     grain_axis="x", opacity_group="body", mechanism_id=mech_id,
                     explode_dir=[exp_x, exp_y, 1.15])
            add_wood(dm_uid, "DM1", f"Drawer Bottom ({b_label} {tier_word})",
                     [bx_in0, box_y0, z_box0 + t, in_w, t, in_l],
                     grain_axis="z", opacity_group="body", mechanism_id=mech_id,
                     explode_dir=[exp_x, exp_y - 0.25, 0.8])

            pull_id = f"HW-PULL-{b_tag}{t_idx}"
            # Mount drawer pulls cleanly in the UPPER DF overhang ABOVE DB (DF1 center y=440, DF2 center y=773 -> standard M4×22–25 bolts through 16 mm DF alone!)
            pull_cy = 440 if t_idx == 1 else 773
            add_hw(pull_id, "HW-PULL", f"Toddler-Safe Wood Pull ({mech_label})",
                   "hardware_pull", "wood_pull",
                   [front_x0 + (fw - 128) // 2, pull_cy - 9, z_front1, 128, 18, 22],
                   opacity_group="front", mechanism_id=mech_id,
                   explode_dir=[exp_x, exp_y, 1.75],
                   notes=f"Mounted in upper DF overhang above DB (center y={pull_cy} mm) w/ standard M4×22–25 mm bolts through 16 mm DF alone (alt: through DF+DB at y<=390/715 w/ M4×40–45)")

            # NO stick-on bumpers on toddler drawer fronts (choking hazard; soft-close slides cushion closing!)
            inner_rail_ids = []
            mid_rail_ids = []
            for side_name, gap_x0, is_left in [("L", bay_x0, True), ("R", bx0 + box_w, False)]:
                if is_left:
                    x_out, x_mid, x_in = gap_x0 + 0.5, gap_x0 + 5.0, gap_x0 + 9.0
                else:
                    x_in, x_mid, x_out = gap_x0 + 1.0, gap_x0 + 5.0, gap_x0 + 9.0

                out_id = f"HW-SLIDE-{b_tag}{t_idx}-{side_name}-OUT"
                mid_id = f"HW-SLIDE-{b_tag}{t_idx}-{side_name}-MID"
                in_id  = f"HW-SLIDE-{b_tag}{t_idx}-{side_name}-IN"

                add_hw(out_id, "HW-SLIDE", f"500 mm Slide Outer Member ({mech_label} {side_name})",
                       "hardware_slide", "steel_slide",
                       [x_out, slide_cy - 22.5, z_carc1 - 500, 4.0, 45.0, 500.0],
                       opacity_group="body", mechanism_id=None, explode_dir=[exp_x, exp_y, 0.2],
                       notes="Stationary 500×13 mm outer rail flush at carcass front (z=0–1 mm setback; 20 mm rear gap)")
                add_hw(mid_id, "HW-SLIDE", f"500 mm Slide Telescoping Member ({mech_label} {side_name})",
                       "hardware_slide", "steel_slide",
                       [x_mid, slide_cy - 18.0, z_carc1 - 20 - 460, 3.5, 36.0, 460.0],
                       opacity_group="body", mechanism_id=mech_id, explode_dir=[exp_x, exp_y, 0.5],
                       notes="Ball-bearing intermediate member (travels 0.5× drawer extension)")
                add_hw(in_id, "HW-SLIDE", f"500 mm Slide Inner Member ({mech_label} {side_name})",
                       "hardware_slide", "steel_slide",
                       [x_in, slide_cy - 14.0, z_box1 - 480, 3.5, 28.0, 480.0],
                       opacity_group="body", mechanism_id=mech_id, explode_dir=[exp_x, exp_y, 0.8],
                       notes="Drawer-mounted inner rail flush with box front (use screw hole <=475 mm from front!)")
                mid_rail_ids.append(mid_id)
                inner_rail_ids.append(in_id)

            mechanisms.append({
                "id": mech_id,
                "label": mech_label,
                "type": "slide",
                "axis": [0, 0, 1],
                "maxTravel": 490,
                "tier": t_key,
                "bay": b_key,
                "partIds": [df_uid, ds_l_uid, ds_r_uid, db_bk_uid, db_fr_uid, dm_uid, pull_id] + inner_rail_ids,
                "halfTravelPartIds": mid_rail_ids,
            })

    # =========================================================================
    # Programmatic 3D Geometry & Kinematics Verification
    # =========================================================================
    wood_parts = [pt for pt in parts_3d if not pt["isHardware"]]
    expected_total_wood = sum(pt.qty for pt in parts_16mm + parts_4mm)
    assert len(wood_parts) == expected_total_wood == 48, f"Expected 48 wood parts, got {len(wood_parts)}"

    for wp in wood_parts:
        dims_box = sorted(wp["box"][3:6])
        dims_cut = sorted([wp["cutL"], wp["cutW"], wp["thickness"]])
        if dims_box != dims_cut:
            raise AssertionError(f"3D box mismatch for {wp['id']}: box={dims_box} vs cut={dims_cut}")

    for i in range(len(parts_3d)):
        a = parts_3d[i]
        for j in range(i + 1, len(parts_3d)):
            b = parts_3d[j]
            vol = aabb_overlap_mm3(a["box"], b["box"])
            if vol > 0.0:
                raise AssertionError(
                    f"3D OVERLAP ({vol:.1f} mm^3) between {a['id']} {a['box']} and {b['id']} {b['box']}"
                )

    carcass_boxes = [
        (pt["id"], pt["box"]) for pt in wood_parts
        if pt["category"] in ("carcass", "divider", "plinth", "drawer_front")
    ]
    for m in mechanisms:
        if m["type"] == "hinge":
            dpart = next(pt for pt in wood_parts if pt["id"] == m["partIds"][0])
            verify_door_kinematics(dpart["box"], m["pivot"], m["direction"], m["maxAngleDeg"], carcass_boxes)

    static_wood = [pt for pt in wood_parts if pt["mechanismId"] is None]
    for m in mechanisms:
        if m["type"] == "slide":
            moving_wood = [pt for pt in wood_parts if pt["id"] in m["partIds"]]
            for travel in (100, 250, m["maxTravel"]):
                for mp in moving_wood:
                    moved = [mp["box"][0], mp["box"][1], mp["box"][2] + travel, mp["box"][3], mp["box"][4], mp["box"][5]]
                    for sp in static_wood:
                        if aabb_overlap_mm3(moved, sp["box"]) > 0.0:
                            raise AssertionError(f"Drawer {m['id']} part {mp['id']} clips {sp['id']} at travel={travel}")

    # =========================================================================
    # Build Sheets, Schematics, Hardware & Assembly Sections (v4)
    # =========================================================================
    sheets_json = [
        {
            "sheetNumber": sh.sheet_idx + 1,
            "title": sh.title,
            "lumberyardTitle": sh.lumberyard_title,
            "material": "birch_4mm" if sh.thickness == 4 else "birch_16mm",
            "thickness": sh.thickness,
            "length": sh.sheet_length,
            "width": sh.sheet_width,
            "kerf": sh.kerf,
            "edgeTrim": sh.edge_trim,
            "primaryRip": next((rc.pos_mm for rc in sh.rough_cuts if rc.axis == "y"), 520 if sh.thickness == 16 else 996),
            "utilizationGrossPct": round(sh.utilization_gross() * 100.0, 1),
            "utilizationUsablePct": round(sh.utilization_usable() * 100.0, 1),
            "partCount": len(sh.placements),
            "roughCuts": [
                {
                    "step": rc.step,
                    "axis": rc.axis,
                    "posMm": rc.pos_mm,
                    "fromMm": rc.from_mm,
                    "toMm": rc.to_mm,
                    "label": rc.label,
                }
                for rc in sh.rough_cuts
            ],
            "transportSummary": sh.transport_summary,
            "transportChunks": [
                {
                    "id": tc.id,
                    "sizeCm": tc.size_cm,
                    "fit": tc.fit,
                    "contents": tc.contents,
                }
                for tc in sh.transport_chunks
            ],
            "placements": [
                {
                    "id": pp.uid,
                    "code": pp.part.code,
                    "label": pp.uid,
                    "name": pp.part.name,
                    "category": pp.part.category,
                    "x": pp.x,
                    "y": pp.y,
                    "w": pp.w,
                    "h": pp.h,
                    "rotated": pp.rotated,
                    "grainLocked": pp.part.grain_locked,
                }
                for pp in sh.placements
            ],
            "cuts": [
                {
                    "orientation": c.orientation,
                    "pos": c.pos,
                    "spanStart": c.span_start,
                    "spanEnd": c.span_end,
                    "stage": c.stage,
                    "label": c.label,
                }
                for c in sh.cuts
            ],
            "offcuts": [{"x": oc.x, "y": oc.y, "w": oc.w, "h": oc.h} for oc in sh.offcuts],
            "shopSteps": sh.shop_steps,
        }
        for sh in sheets_16mm + [sheet_4mm]
    ]

    schematics = {
        "svgFiles": {
            "elevation": "projects/birch-toy-cabinet-v4/docs/cabinet-elevation.svg",
            "sheets": "projects/birch-toy-cabinet-v4/docs/sheet-layouts.svg",
        },
        "views": {
            "front_elevation": {
                "title": "Front Elevation v4 (2000×1000 mm, 4 Drawers + 1191 mm Doors)",
                "plane": {"axis": "z", "offsetMm": z_front1 + 3, "widthMm": W, "heightMm": H},
                "zones": [
                    {"label": "Upper Adult / Household Zone (y=807–1998 mm)", "x": 0, "y": 807, "w": W, "h": 1191, "color": "#2563EB"},
                    {"label": "Lower 3yo Kid Zone (y=100–803 mm, 4 Drawers)", "x": 0, "y": 100, "w": W, "h": 703, "color": "#D97706"},
                ],
                "referenceLines": [
                    {"y": 980, "label": "3yo Height (~98 cm)", "color": "#D97706", "dashed": True},
                    {"y": 1250, "label": "Adult Door Pulls (125–138 cm)", "color": "#2563EB", "dashed": True},
                ],
                "dimensions": [
                    {"x1": 0, "y1": 0, "x2": 0, "y2": 2000, "label": "2000 mm (200 cm) TOTAL", "offset": -90},
                    {"x1": 0, "y1": 0, "x2": 0, "y2": 100, "label": "100", "offset": -38},
                    {"x1": 0, "y1": 100, "x2": 0, "y2": 803, "label": "703 (Kid Zone)", "offset": -38},
                    {"x1": 0, "y1": 807, "x2": 0, "y2": 1998, "label": "1191 (Doors)", "offset": -38},
                    {"x1": 0, "y1": 2000, "x2": 1000, "y2": 2000, "label": "1000 mm OUTER WIDTH", "offset": 46},
                    {"x1": 2, "y1": 0, "x2": 498, "y2": 0, "label": "496 mm", "offset": -36},
                    {"x1": 502, "y1": 0, "x2": 998, "y2": 0, "label": "496 mm", "offset": -36},
                ],
                "callouts": [
                    {"x": 250, "y": 1450, "text": "Upper Door L (DR1-1 · 1191×496)", "color": "#1E3A8A"},
                    {"x": 750, "y": 1450, "text": "Upper Door R (DR1-2 · 1191×496)", "color": "#1E3A8A"},
                    {"x": 250, "y": 638, "text": "Upper Drawer Front L (DF2-1 · 330 H)", "color": "#92400E"},
                    {"x": 750, "y": 638, "text": "Upper Drawer Front R (DF2-2 · 330 H)", "color": "#92400E"},
                    {"x": 250, "y": 285, "text": "Bottom Drawer Front L (DF1-1 · 370 H)", "color": "#92400E"},
                    {"x": 750, "y": 285, "text": "Bottom Drawer Front R (DF1-2 · 370 H)", "color": "#92400E"},
                ],
            },
            "internal_layout": {
                "title": "Internal Layout v4 (4 Removable Shelves + Fixed C4)",
                "plane": {"axis": "z", "offsetMm": z_carc1 + 1, "widthMm": W, "heightMm": H},
                "zones": [
                    {"label": "Fixed C4 Penthouse (968×320 mm)", "x": 16, "y": 1664, "w": 968, "h": 320, "color": "#1D4ED8"},
                    {"label": "Twin 476 mm Bays (4 Removable S1)", "x": 16, "y": 813, "w": 968, "h": 835, "color": "#16A34A"},
                    {"label": "Twin 476 mm Drawer Bays (681 H)", "x": 16, "y": 116, "w": 968, "h": 681, "color": "#D97706"},
                ],
                "referenceLines": [
                    {"y": 1904, "label": "N1 Nailer (968×80)", "color": "#DC2626", "dashed": False},
                    {"y": 883, "label": "N2 Nailers (476×70)", "color": "#DC2626", "dashed": False},
                ],
                "dimensions": [
                    {"x1": 16, "y1": 2000, "x2": 492, "y2": 2000, "label": "476 bay", "offset": 46},
                    {"x1": 508, "y1": 2000, "x2": 984, "y2": 2000, "label": "476 bay", "offset": 46},
                    {"x1": 1000, "y1": 116, "x2": 1000, "y2": 797, "label": "681 (Lower)", "offset": 42},
                    {"x1": 1000, "y1": 813, "x2": 1000, "y2": 1648, "label": "835 (4 Remov. S1)", "offset": 42},
                    {"x1": 1000, "y1": 1664, "x2": 1000, "y2": 1984, "label": "320 (Penthouse)", "offset": 42},
                ],
                "callouts": [
                    {"x": 500, "y": 1944, "text": "Top Wall Nailer (N1 · 968×80)", "color": "#B91C1C"},
                    {"x": 500, "y": 1800, "text": "Fixed Top Shelf Penthouse (C4 · 968×320)", "color": "#1E3A8A"},
                    {"x": 254, "y": 1235, "text": "2× Removable Shelves (S1 · 473×465)", "color": "#166534"},
                    {"x": 746, "y": 1235, "text": "2× Removable Shelves (S1 · 473×465)", "color": "#166534"},
                    {"x": 254, "y": 848, "text": "Mid Wall Nailer (N2 · 476×70)", "color": "#B91C1C"},
                    {"x": 746, "y": 848, "text": "Mid Wall Nailer (N2 · 476×70)", "color": "#B91C1C"},
                    {"x": 254, "y": 276, "text": "Bottom Drawer Box 449×280 (50.4 L)", "color": "#92400E"},
                    {"x": 746, "y": 276, "text": "Bottom Drawer Box 449×280 (50.4 L)", "color": "#92400E"},
                ],
            },
            "side_section": {
                "title": "Side Section v4 (520 D_int, 500 mm Rails & Anchors)",
                "plane": {"axis": "x", "offsetMm": W + 3, "widthMm": p.overall_depth, "heightMm": H},
                "zones": [
                    {"label": "30–32 mm Rear Box Clearance", "x": 4, "y": 116, "w": 32, "h": 681, "color": "#059669"},
                    {"label": "490 mm Drawer Boxes / 500 mm Slides", "x": 36, "y": 116, "w": 490, "h": 681, "color": "#D97706"},
                    {"label": "4× Removable S1 Shelves (465 D)", "x": 39, "y": 813, "w": 465, "h": 835, "color": "#16A34A"},
                ],
                "referenceLines": [
                    {"y": 1944, "label": "Anti-Tip Anchor N1", "color": "#DC2626", "dashed": False},
                    {"y": 848, "label": "Anti-Tip Anchor N2", "color": "#DC2626", "dashed": False},
                ],
                "dimensions": [
                    {"x1": 0, "y1": 2000, "x2": 542, "y2": 2000, "label": "542 mm OVERALL (excl. pulls)", "offset": 84},
                    {"x1": 0, "y1": 2000, "x2": 524, "y2": 2000, "label": "524 (4 Back + 520 Carcass)", "offset": 42},
                    {"x1": 36, "y1": 0, "x2": 526, "y2": 0, "label": "490 Box (500 Rail)", "offset": -36},
                    {"x1": 474, "y1": 0, "x2": 524, "y2": 0, "label": "50 Toe-Kick", "offset": -74},
                ],
                "callouts": [
                    {"x": 281, "y": 618, "text": "500 mm Slide / 490 Drawer Box (30–32 mm gap)", "color": "#92400E"},
                    {"x": 272, "y": 1235, "text": "4× Removable Shelves (S1 · 465 D)", "color": "#166534"},
                    {"x": 239, "y": 50, "text": "Plinth Base 470 D × 100 H", "color": "#6B21A8"},
                ],
            },
        },
    }

    hardware_data = {
        "bom": [
            {"category": "To Buy — Hinges", "item": "35 mm Soft-Close Cup Hinges + 0 mm Plates", "spec": "Full-overlay (0 mm crank), 110°, Ø35 mm cup; set bore depth from bought hinge datasheet (prefer 11–12 mm; Blum Clip Top 71T3550 = 13.0 mm; keep ≥3.0 mm cover in measured 15.5–15.8 mm ply!)", "qty": "6 (3/door)", "unit": "pcs", "notes": "1191×496 mm doors (6.62 kg each); y = 907 / 1580 / 1898 mm; Euro-screw plates use Ø6.3×13 in Ø5<=11 mm pilot (incl. spur), slotted retail plates use Ø4×13 in Ø2.5<=11 mm pilot; test-bore scrap; switch off middle damper if over-damped; ≥30 mm side-wall clearance"},
            {"category": "To Buy — Shelves", "item": "Anti-Tip Locking Shelf Pins", "spec": "Ø5 mm locking shelf supports for 16 mm ply (spoon / underside-peg locking pins preferred, 8–9 mm shank)", "qty": "16 (buy 20-pack)", "unit": "pcs", "notes": "BUY PINS FIRST before cutting S1 (cut S1 LAST: W_bay−3 for spoon/peg, −4..6 for wrap-around clips)! Stagger D2 z-columns (60/430 vs 92/450 mm); drill ≤10 mm incl. brad spur"},
            {"category": "To Buy — Safety (REQUIRED)", "item": "Hidden Magnetic Child Door Locks", "spec": "Adhesive/screw-on magnetic tot-locks with external key (mounted high near y≈1600 mm or on C4 underside)", "qty": "2 (1/door)", "unit": "pcs", "notes": "REQUIRED for 3yo safety! Door bottom sits at y=807 mm (toddler chest height); high pulls alone do not stop a child pulling the door bottom edge"},
            {"category": "To Buy — Pulls", "item": "Kid-Drawer Pulls (DF1–DF2)", "spec": "Rounded solid birch/beech knobs (Ø35–40 mm) or flush recessed wood cups + standard M4×22–25 mm bolts (mounted in upper DF overhang above DB: DF1 y=440, DF2 y=773!)", "qty": "4", "unit": "pcs", "notes": "Mounted cleanly through 16 mm DF alone (alt: through DF+DB at y<=390/715 w/ M4×40–45); zero sharp metal corners at toddler eye height"},
            {"category": "To Buy — Pulls", "item": "Upper-Door Pulls (DR1)", "spec": "Matching rounded solid wood D-pulls (128 mm C-to-C)", "qty": "2", "unit": "pcs", "notes": "Mounted high at y=1250–1378 mm (paired with mandatory magnetic locks)"},
            {"category": "To Buy — Safety", "item": "Press-In Door Bumpers (Latch Edge ONLY)", "spec": "2× Ø6–8×2 mm press-in bumpers at top-latch corners on C2 (x=480/520, y=1988) + 2× Ø5×2 mm press-in bumpers at bottom-latch corners on C3 front edge (x=480/520, y=809; optional w/ soft-close) — NEVER on hinge stile C1 or toddler drawers!", "qty": "2–4 (1–2/door)", "unit": "pcs", "notes": "Cushions the latch edge where doors close; eliminates toddler choking hazard on drawers"},
            {"category": "To Buy — Anchoring", "item": "Primary Anti-Tip Wall Anchors (Phase 4!)", "spec": "Studs: Ø6×80+ mm washer-head screws OR Masonry: Fischer DuoPower 8×65 + Ø6×100 mm MIN screws (110–120 mm w/ plaster/spacer) + M6 fender washers (push-through install)", "qty": "4+ (2 in N1, 2 in N2)", "unit": "pcs", "notes": "MANDATORY IN PHASE 4 BEFORE ANY SLIDES/DRAWERS/DOORS! Place N1 anchors within ~100 mm of C1 sides; drive through 16 mm N1/N2 + 4 mm B1b into wall"},
            {"category": "To Buy — Anchoring", "item": "Backup Top Anti-Tip Brackets", "spec": "Galvanized steel L-brackets (40×40×3 mm) + fasteners", "qty": "2", "unit": "pcs", "notes": "Hidden on top of C2 (y=2000 mm)"},
            {"category": "Conditional", "item": "Add-On Drawer Dampers", "spec": "Universal screw-on drawer soft-close dampers (ONLY if existing 500 mm rails lack integrated soft-close)", "qty": "0–4", "unit": "pcs", "notes": "Required for 3yo finger safety if existing rails are non-soft-close"},
            {"category": "Already Owned", "item": "Drawer Slides (500 mm × 13 mm/side)", "spec": "45 mm full-extension side-mount ball-bearing, 500 mm NL, 13.0 mm/side (CUT DB1/DB2/DM1 LAST: W_bay_min − 26.5 − 2×t_measured -> 417.5 @ 16.0 / 418.5 @ 15.6!)", "qty": "4 pairs (8 rails)", "unit": "Owned", "notes": "Mount cabinet member at z=0–1 mm, drawer member flush w/ DB front, rear screw hole <=475 mm from front, real D1 hole stagger >=10 mm C-to-C"},
            {"category": "Already Owned", "item": "Wood Screws & PVA Glue", "spec": "Carcass 7×50 Confirmat or Ø4.5×50 (5 mm clr + 3×45 pilot); Box Ø4×35–40 (2.5–2.8 pilot, outside CL±25 mm); Fronts Ø4×25 MAX (2.5 pilot + stop!); Slides Ø4×13–14 MAX; Hinges 12× cup + 12× plate (Ø6.3×13 Euro OR Ø4×13 slotted, <=11 mm pilot!); Back Ø3.5×20 / 18ga staples", "qty": "On hand", "unit": "set", "notes": "CRITICAL: Ø4×25 MAX for DF fronts (prevents piercing 15.5 mm show face); Ø4×13–14 MAX for slides; <=11 mm pilot depth for hinge plates!"},
            {"category": "Skipped by Choice", "item": "Lacquer & Edge Banding", "spec": "Raw natural birch plywood (no finish, no veneer banding)", "qty": "0", "unit": "skipped", "notes": "Sand all exposed toddler-zone edges smooth to R2–3 mm radius (180–220 grit)"},
        ],
        "railChecklist": [
            {"step": 1, "title": "Pair Count & Real Thickness", "target": "4 pairs of 500 mm rails; measure real t_rail (~13.0 mm/side) & real ply t (~15.5–15.8 mm)", "why": "At t=16.0 mm and 13.0 mm rails, 418 mm DB gives 0.0 mm clearance (binds!). Cut DB1/DB2/DM1 LAST using W_bay_min − 26.5 − 2×t_measured (~417 mm nominal)."},
            {"step": 2, "title": "Real D1 Hole Pattern Stagger", "target": "Verify left vs right slide screws on 16 mm D1 are >=10 mm C-to-C apart", "why": "Two opposing 14 mm screws in a 15.6 mm divider collide face-to-face! Lay actual rails on D1 to pick staggered holes (or raise right-bay cabinet + drawer rails 10 mm)."},
            {"step": 3, "title": "Rear Box Hole Check (<=475 mm)", "target": "Use a drawer-member screw hole <=475 mm from front (>=15 mm from 490 mm box rear end)", "why": "A 500 mm drawer member overhangs a 490 mm box by 10 mm; placing a screw within 3 mm of DS rear end splits the plywood."},
            {"step": 4, "title": "Soft-Close & Flush Test Fit", "target": "Cabinet member z=0–1 mm, drawer member flush w/ DB; test-fit ONE drawer first", "why": "Confirms firm soft-close engagement and zero bind before drilling all 4 drawers (add 4× universal dampers if rails lack soft-close)."},
        ],
        "railAdjustments": [
            {"railType": "45 mm Side-Mount Ball-Bearing (500 × 13 mm — DEFAULT)", "sideDeductionMm": "26.5 (2×13 + 0.5 clr)", "boxOuterW": "449 mm (nominal, CUT LAST)", "boxInnerW": "417 mm (W_bay−26.5−2t)", "boxLength": "490 mm", "bottomRecess": "Flush (0 mm)", "sheetImpact": "Locked 4× 16 mm sheets (89.8% gross, Egoz Wood 32-cut 6 mm kerf plan)"},
            {"railType": "Imperial 20\" Side-Mount (508 × 13 mm)", "sideDeductionMm": "26.5 (2×13 + 0.5 clr)", "boxOuterW": "449 mm (CUT LAST)", "boxInnerW": "417 mm", "boxLength": "490 mm", "bottomRecess": "Flush (0 mm)", "sheetImpact": "Zero changes — fits 520 mm D_int with 12 mm rear clearance!"},
            {"railType": "Euro Epoxy Roller (500 × 12.5 mm)", "sideDeductionMm": "25.5 (2×12.5 + 0.5 clr)", "boxOuterW": "450 mm (CUT LAST)", "boxInnerW": "418 mm", "boxLength": "490 mm", "bottomRecess": "Flush (0 mm)", "sheetImpact": "Zero changes — still 4× 16 mm sheets (Egoz Wood 32-cut 6 mm kerf plan)"},
            {"railType": "Concealed Undermount (Blum/Hettich 500 mm)", "sideDeductionMm": "10 (outer W = bay − 10)", "boxOuterW": "466 mm (ply <=16.0 mm!)", "boxInnerW": "434 mm", "boxLength": "490 mm (exact NL−10!)", "bottomRecess": "13 mm recessed up + rear notch", "sheetImpact": "STILL 4× 16 mm sheets (90.4% gross) on exact 32-cut plan at 5 mm kerf!"},
        ],
    }

    assembly_data = {
        "phases": [
            {
                "phase": 1,
                "title": "Pre-Cut Checks, Sequential 8-Cut Plan (Zero 244 cm Strips) & Short Home Cuts",
                "summary": "Budget 6.0 mm per cut; Unified Carcass-First sequential cuts 1→8 on 4×16 mm sheets leave ZERO 244 cm strips (max non-C1 <= 150.6 cm), finish 15/46 parts (16/48 incl. B1b), and let you optionally DIY Sheet 3 from 0 at home (saving 80 ₪)!",
                "steps": [
                    "PRE-CUT CHECKS: Buy your Ø5 mm locking shelf pins, hinges (check cup depth datasheet!), and magnetic locks first; measure real plywood thickness t (~15.5–15.8 mm) and real 500 mm rail thickness (~13.0 mm/side) + rail hole patterns.",
                    "UNIFIED SEQUENTIAL 8-CUT ORDER (1→8, ZERO 244 cm strips; 1,140 ₪ ex-VAT for all 4 yard sheets + delivery, or 1,060 ₪ if DIYing Sheet 3, plus 1×4 mm back +100/+118 ₪): Sh 1 (kerf-indep. 52.0 rips → C1-1/2 & P1-1/2 FINISHED, max non-C1 100.0 cm); Sh 2 (kerf-indep. 52.0 rips → C2-1/2, C3, C4 & N1 FINISHED, max 146.6 cm); Sh 3 (→ D1 & D2 FINISHED + strips <=150.6 cm, OR optional DIY-from-0 sheet: max piece 83.5 cm, 1 crosscut @ 152.0 cm = 0 long rips!); Sh 4 (→ matched DR1-1/2 & DF1-1/2 FINISHED + strips <=143.6 cm); Sh 5 (2 optional cuts → B1b FINISHED + B1a blank, or 1-pc 189.6×99.6 back).",
                    "VERIFY FINISHED PIECES & PRE-ASSEMBLY SHORT CUTS (<= 49.6 cm): Label all 16 finished pieces (save Sh 1 42.8×10 cm offcut for hinge test bore!). Cut N2-1/2 (476×70) & P2-1 (438×100) from Sh 2 2D (146.6×16.8 cm), P2-2/3 (438×100) from Sh 3 3B (43.8×26.4 cm), plus optional short crosscuts for DS1 (Sh 4 28 cm strips), DF2 (Sh 4 4E), and DS2 (Sh 3 25 cm strips) — leaving tails uncut for DB1/DB2!",
                    "STOP — HOLD CUT-LAST STRIPS FOR PHASE 5/6: Do NOT cut DB1, DB2, DM1 (Sh 3 3D strips & Sh 3/4 tails), S1-1..4 (Sh 1–2 blanks; max cut 53.4 cm on S1-2), or B1a until the carcass is assembled, squared, and wall-anchored!"
                ],
            },
            {
                "phase": 2,
                "title": "Edge Rounding, Part-Relative Marks & Shelf-Pin Grid",
                "summary": "Sand exposed edges smooth to R2–3 mm and mark/drill all blind holes using PART-RELATIVE dimensions (never floor heights!).",
                "steps": [
                    "Sand all exposed raw birch edges smooth to R2–3 mm radius (180–220 grit; edge banding & lacquer skipped).",
                    "Drill staggered Ø5 mm blind shelf-pin columns (total depth <=10 mm INCLUDING brad spur — test on scrap!) using ONE jig referenced to C3 top face: on C1-1/C1-2 mark 863..1407 mm from C1 bottom edge (32 mm pitch); on D2 mark 150..694 mm from D2 bottom edge (stagger z = 60/430 Left vs 92/450 Right).",
                    "Mark PART-RELATIVE drawer slide centerlines (or cut exact spacer boards using formula 160 − slide_height/2 and 502 − slide_height/2 -> 137.5 / 479.5 mm for a 45 mm rail!): on C1-1 & C1-2 mark 176 & 518 mm from C1 bottom edge; on D1 mark 160 & 502 mm from D1 bottom edge. Lay actual rails on D1 to confirm >=10 mm C-to-C screw stagger (or raise right-bay rails +10 mm).",
                    "TEST-BORE one Ø35 mm hinge cup on the Sheet 1 offcut first! Set depth stop strictly from your bought hinge datasheet (keep >=3.0 mm cover in measured ply; Blum Clip Top = 13.0 mm!). Bore 3 cups/DR1 (20.5 mm from outer edge; 100, 773, 1091 mm from DR1 bottom)."
                ],
            },
            {
                "phase": 3,
                "title": "Plinth Base Assembly & Leveling",
                "summary": "Build and level the 100 × 1000 × 470 mm recessed plinth in its final room spot.",
                "steps": [
                    "Glue and screw P1 front/back rails (1000×100) into the three P2 braces (438×100) flush left (x=0..16), flush right (x=984..1000), and center (x=492..508 under D1).",
                    "If clearing a rear wall baseboard, shorten P2 by the baseboard thickness when shifting rear P1 forward (and shift the rear C2->P1 screws forward to match!), OR keep plinth full depth and use solid rear spacer blocks behind N1/N2.",
                    "Level plinth front-to-back and side-to-side in final room location (note: leave >=30 mm side-wall clearance so 110° full-overlay doors open freely)."
                ],
            },
            {
                "phase": 4,
                "title": "Carcass Assembly, 2-Piece Split Back & MANDATORY Wall Anchoring",
                "summary": "Assemble carcass (solving D1/D2 screw path), square with B1a/B1b meeting at C3 top (y=813), mount on plinth, and ANCHOR TO WALL BEFORE any drawers or doors!",
                "steps": [
                    "Center spine (correct screw sequence!): glue & screw C2 (bottom) -> D1 (681), then screw DOWN through C3 into D1's top end FIRST (7×50 Confirmat or Ø4.5×50 w/ 5 mm clearance + 3×45 pilot). Fix D2's bottom onto C3 via 3–4 pocket screws into D2's side faces near the rear (below y=963 pin holes), Ø8 dowels, or 2 rear angle brackets (NOT up through C3!). Screw D2's top down through C4.",
                    "Attach outer sides C1-1 & C1-2 across C2 (bottom), C3, C4, and C2 (top). Install N1 (968×80) flush rear under C2; fasten BOTH N2s (476×70) up through C3 (from the open back before B1a/B1b, 3 screws each) + through outer C1 + glue.",
                    "Square rear diagonals (2147.1 mm ± 1 mm). Measure actual C3 top height minus 102 mm (~711 mm) and cut B1a! Glue rear edges and fasten B1a (y=102..813, screws into C3 center y≈805 — full 16 mm bearing!) and B1b (1185×996, y=813..1998, screws into N2 at y≈845 + D2 + perimeter) every 120–150 mm w/ Ø3.5×20 screws or 18ga staples.",
                    "Stand carcass onto leveled plinth (50 mm front toe-kick) and screw down through C2 into front P1 (z=58 mm) and rear P1 (z=512 mm) ONLY (3–4× Ø4.5×35 per rail, avoiding x=492..508 — left/right P2 sit under C1 and center P2 sits under D1!; optional internal brackets inside plinth into C1).",
                    "MANDATORY WALL ANCHORING (NOW — BEFORE SLIDES/DRAWERS/DOORS!): Push-through drill Ø8 mm through N1 (×2, within ~100 mm of C1 sides) and N2 (×2) + 4 mm B1b into wall; anchor w/ Ø6×100 mm MIN masonry screws (110–120 mm w/ plaster/spacer) + Fischer DuoPower 8×65 + M6 fender washers (or Ø6×80+ into studs), PLUS 2 hidden steel L-brackets on top of C2!"
                ],
            },
            {
                "phase": 5,
                "title": "CUT LAST Drawer Parts, 500 mm Slides & Overlay Fronts",
                "summary": "Measure each anchored bay, cut DB1/DB2/DM1 to exact running clearance, fit 500 mm slides (lower tier first), and attach DF1/DF2 with Ø4×25 screws.",
                "steps": [
                    "MEASURE & CUT LAST: Measure each drawer bay (front & back, both slide heights) and real ply t. Cut DB1/DB2 & DM1 width = W_bay_min − 26.5 − 2×t_measured (417.5 mm @ 16.0; 418.5 mm @ 15.6) and DM1 length = DS − 2×t_measured (~458 mm). On Sheet 3's 3D strips (92.8×43.8 & 150.6×43.8 cm), crosscut 4× 45.8 cm (DM1) & 2× 28.0 cm (DB1-3/4) FIRST, then short-trim each piece to measured width — ZERO long rips!",
                    "Mount stationary 500 mm outer slide rails (lower tier first! use 150–300 mm bit extension) at z=0–1 mm front setback with Ø4×13–14 mm MAX screws, obeying your verified >=10 mm real-hole stagger on D1.",
                    "Assemble all 4 drawer boxes (glue + Ø4×35–40 screws w/ 2.5–2.8 mm pilots, keeping DS–DB screws OUTSIDE the slide band CL ± 25 mm!) with flush inset 16 mm DM1 bottoms. Mount inner drawer rails flush with box front using a rear hole <=475 mm from front. Test-fit ONE drawer first for crisp soft-close engagement!",
                    "Attach DF1 (370 H, flush at y=100) and DF2 (330 H, 3 mm shim above DF1) directly against DB sub-fronts using 4× Ø4×25 mm MAX washer-head screws/front (Ø2.5 mm pilot + depth stop — NEVER 30 mm!). Mount the 4 rounded wood pulls in the UPPER DF overhang above DB (DF1 center y=440, DF2 center y=773) w/ standard M4×22–25 mm bolts through 16 mm DF alone (alt: through DF+DB at y<=390/715 w/ M4×40–45). NO stick-on bumpers on toddler drawers!"
                ],
            },
            {
                "phase": 6,
                "title": "Door Hanging, Mandatory Magnetic Locks & CUT LAST Shelves",
                "summary": "Hang soft-close doors, install required hidden magnetic child locks + latch-edge press-in door bumpers, and drop in measured S1 shelves.",
                "steps": [
                    "Mount 0 mm hinge plates on C1 (z=37 mm; 807, 1480, 1798 mm from C1 bottom): Euro-screw plates use Ø6.3×13 Euro screws in Ø5<=11 mm pilots (incl. tip/spur); standard retail slotted plates use Ø4×13 in Ø2.5<=11 mm pilots. Snap on DR1-1 & DR1-2 (1191×496) and adjust 3-way cams (2 mm outer/top reveals, 4 mm center & zone gaps; switch off middle hinge soft-close damper if over-damped).",
                    "Install latch-edge press-in door bumpers (2× Ø6–8×2 mm at top-latch corners on C2 @ x=480/520, y=1988 + optional 2× Ø5×2 mm at bottom-latch corners on C3 front edge @ x=480/520, y=809 — NEVER on hinge stile C1!), high adult door pulls (y=1250–1378 mm), and REQUIRED hidden magnetic child locks (1/door, catch near y≈1600 or C4 underside).",
                    "MEASURE & CUT LAST S1 SHELVES: Measure actual upper bay widths and cut all 4 S1 shelves to match your bought Ø5 mm locking pins (W_bay − 3 ≈ 473×465 mm for spoon/peg pins, or −4..6 mm for wrap-around clips). Snap in 16× locking pins on the 32 mm grid (default y=1091 & 1379 mm -> 278/272/253 mm cubbies) and drop in all 4 shelves!"
                ],
            },
        ],
        "safetyChecklist": [
            "Wall anchoring completed in Phase 4 BEFORE installing slides, drawers, or doors: >=4 push-through structural anchors (Ø6×100 mm MIN masonry / 110–120 w/ plaster or Ø6×80+ stud screws) through N1 (within ~100 mm of C1) & N2 + 4 mm B1b, PLUS 2 top steel L-brackets.",
            "REQUIRED hidden magnetic child locks installed on BOTH upper doors (catch high near y≈1600 or C4 underside) — high door pulls alone do not block a 3yo pulling the y=807 mm bottom edge.",
            "NO stick-on bumpers on toddler drawer fronts (choking hazard); press-in bumpers used on upper door LATCH edges only (C2 top-latch y=1988 + optional C3 bottom-latch y=809 — never on hinge stile C1).",
            "Ø4×25 mm MAX screws (with depth stop) used on DF drawer fronts, Ø4×13–14 mm MAX on slides, and <=11 mm total pilot depth for hinge plates — zero protruding tips in 15.5–15.8 mm birch ply.",
            "16× Ø5 mm anti-tip locking shelf pins securing all 4 CUT-LAST removable S1 shelves on the 32 mm grid (default y=1091 & 1379 mm).",
            "Soft-close active on ALL 4 drawers and BOTH upper doors; rounded solid wood drawer pulls in upper DF overhang (DF1 y=440 / DF2 y=773, M4×22–25 bolts); all raw birch edges sanded smooth to R2–3 mm.",
        ],
    }

    return {
        "schemaVersion": "1.0",
        "meta": {
            "slug": "birch-toy-cabinet-v4",
            "title": "Birch Toy Cabinet v4 (Full-Size 200×100 cm, 500 mm Rails, 4-Sheet)",
            "subtitle": "2000 × 1000 × 524 mm Carcass (542 mm Overall excl. Pulls) · 4×16 mm + 1×4 mm · Sequential 8-Cut Plan",
            "summary": (
                "Pre-build audited v4 birch plywood cabinet built for your existing 500 × 13 mm drawer rails with the "
                "Unified Carcass-First, Zero-244 cm Sequential 8-Cut Layout (8 cuts/sheet × 4 + delivery = 1,140 ₪ ex-VAT / "
                "1,345 ₪ incl. VAT, or 1,060 ₪ ex-VAT if DIYing Sheet 3 from 0 at home, plus 1×4 mm back +100/+118 ₪): "
                "restores the full 200 × 100 cm height & width on 4 × 16 mm sheets (89.8% gross, strict 6.0 mm kerf, "
                "Y spare >= +21 mm) with ZERO 244 cm strips remaining (every non-C1 strip <= 150.6 cm) and 15/46 critical "
                "16 mm parts (16/48 incl. B1b) arriving 100% FINISHED! Features 4 split 16 mm drawers (CUT-LAST 417 mm "
                "nominal DB/DM1), matched 1191 mm doors w/ mandatory magnetic locks, 4 CUT-LAST removable shelves (473×465 mm), "
                "and a fixed C4 penthouse bay."
            ),
            "units": "mm",
            "dimensions": {
                "width": p.width,
                "height": p.height,
                "carcassDepth": p.carcass_depth,
                "overallDepth": p.overall_depth,
                "sideDepth": p.side_depth,
                "backThickness": p.back_thickness,
                "plinthHeight": p.plinth_height,
                "plinthRecess": p.plinth_recess,
            },
            "stock": {
                "sheetLength": p.sheet_length,
                "sheetWidth": p.sheet_width,
                "kerf": p.kerf,
                "edgeTrim": p.edge_trim,
                "thickness": p.thickness,
                "backThickness": p.back_thickness,
                "sheets16mm": stats_16["sheets"],
                "sheets4mm": stats_4["sheets"],
                "utilization16mmGrossPct": round(float(stats_16["util_gross_pct"]), 1),
                "utilization16mmUsablePct": round(float(stats_16["util_usable_pct"]), 1),
            },
            "zones": [
                {
                    "id": "plinth",
                    "name": "Recessed Plinth / Toe-Kick",
                    "yMin": 0,
                    "yMax": 100,
                    "color": "#7C3AED",
                    "description": "100 mm tall separate leveled base, recessed 50 mm from carcass front (68 mm from drawer fronts).",
                },
                {
                    "id": "kid_zone",
                    "name": "3yo Toddler Toy Zone (4 Drawers)",
                    "yMin": 100,
                    "yMax": 803,
                    "color": "#D97706",
                    "description": "4 split 16 mm drawers (top box rim 74.3 cm, 9.1–9.9 kg empty) built for existing 500 mm rails.",
                },
                {
                    "id": "upper_zone",
                    "name": "Removable Shelving Zone (4× S1)",
                    "yMin": 813,
                    "yMax": 1648,
                    "color": "#16A34A",
                    "description": "Twin 476 mm anti-sag bays behind 1191 mm doors with 4 removable shelves on 16× Ø5 mm anti-tip locking pins.",
                },
                {
                    "id": "penthouse",
                    "name": "Fixed C4 Top Penthouse Bay",
                    "yMin": 1664,
                    "yMax": 1984,
                    "color": "#1D4ED8",
                    "description": "Unobstructed 968 × 320 mm full-width upper bay supported by D2 below for wide/oversized boxes.",
                },
            ],
            "docs": [
                {"id": "design", "title": "01 — Design & Ergonomics (v4)", "path": "projects/birch-toy-cabinet-v4/docs/01-design-and-ergonomics.md", "type": "markdown"},
                {"id": "hardware", "title": "02 — Hardware & Mechanisms (v4)", "path": "projects/birch-toy-cabinet-v4/docs/02-hardware-and-mechanisms.md", "type": "markdown"},
                {"id": "cutlist", "title": "03 — Cutlist & Nesting Guide (v4)", "path": "projects/birch-toy-cabinet-v4/docs/03-cutlist-and-nesting.md", "type": "markdown"},
                {"id": "assembly", "title": "04 — Verification & Build Guide (v4)", "path": "projects/birch-toy-cabinet-v4/docs/04-verification-and-assembly.md", "type": "markdown"},
                {"id": "svg_elev", "title": "Technical Elevation SVG (v4)", "path": "projects/birch-toy-cabinet-v4/docs/cabinet-elevation.svg", "type": "svg"},
                {"id": "svg_sheets", "title": "Sheet Nesting Layouts SVG (v4)", "path": "projects/birch-toy-cabinet-v4/docs/sheet-layouts.svg", "type": "svg"},
                {"id": "optimizer", "title": "Cutlist Optimizer Script v4 (Python)", "path": "projects/birch-toy-cabinet-v4/docs/optimize_cutlist.py", "type": "code"},
            ],
        },
        "materials": {
            "birch_16mm": {
                "name": "16 mm Birch Plywood",
                "type": "plywood",
                "color": "#E6CFA8",
                "edgeColor": "#C49A6C",
                "roughness": 0.68,
                "metalness": 0.02,
                "thickness": 16,
            },
            "birch_4mm": {
                "name": "4 mm Birch Plywood (Back)",
                "type": "plywood",
                "color": "#D9C29C",
                "edgeColor": "#B89064",
                "roughness": 0.74,
                "metalness": 0.02,
                "thickness": 4,
            },
            "steel_slide": {
                "name": "Zinc-Plated Steel Drawer Slide",
                "type": "metal",
                "color": "#AEB6BF",
                "edgeColor": "#64748B",
                "roughness": 0.32,
                "metalness": 0.85,
                "thickness": 4,
            },
            "hinge_steel": {
                "name": "Nickel-Plated Concealed Hinge",
                "type": "metal",
                "color": "#C2C8D0",
                "edgeColor": "#64748B",
                "roughness": 0.28,
                "metalness": 0.88,
                "thickness": 12,
            },
            "wood_pull": {
                "name": "Solid Birch Rounded Pull",
                "type": "wood",
                "color": "#9A6B3F",
                "edgeColor": "#754C24",
                "roughness": 0.55,
                "metalness": 0.04,
                "thickness": 18,
            },
            "silicone_bumper": {
                "name": "Clear 2 mm Silicone Bumper",
                "type": "rubber",
                "color": "#E2E8F0",
                "edgeColor": "#94A3B8",
                "roughness": 0.25,
                "metalness": 0.0,
                "thickness": 2,
            },
        },
        "parts": parts_3d,
        "mechanisms": mechanisms,
        "schematics": schematics,
        "sheets": sheets_json,
        "edgeBandingSummary": {
            "exposedM": round(eb["required_m"], 2),
            "optionalDrawerTopsM": round(eb["optional_drawer_tops_m"], 2),
            "totalM": round(eb["total_m"], 2),
            "recommendedOrderM": 0.0,
        },
        "hardware": hardware_data,
        "assembly": assembly_data,
    }


def main() -> None:
    p = CabinetParams()
    data = build_project_data(p)
    out_path = os.path.join(SCRIPT_DIR, "project.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")

    wood_cnt = sum(1 for pt in data["parts"] if not pt["isHardware"])
    hw_cnt = sum(1 for pt in data["parts"] if pt["isHardware"])
    print(f"Exported and verified {out_path}")
    print(f"  Wood parts : {wood_cnt} (100% matched to v4 optimize_cutlist.py, 0 overlaps)")
    print(f"  HW parts   : {hw_cnt} (500 mm slides, pulls, hinges, bumpers, 0 overlaps)")
    print(f"  Mechanisms : {len(data['mechanisms'])} (2 doors 1191mm 0..110 deg + 4 drawers 0..490 mm, collision-free)")
    print(f"  Sheets     : {len(data['sheets'])} (4x 16 mm @ {data['meta']['stock']['utilization16mmGrossPct']}% gross + 1x 4 mm back on 2440x1220; Egoz Wood 32+2 cuts)")


if __name__ == "__main__":
    main()
