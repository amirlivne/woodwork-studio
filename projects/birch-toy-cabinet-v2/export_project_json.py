#!/usr/bin/env python3
"""
Parametric v2 Exporter: Generates projects/birch-toy-cabinet-v2/project.json directly from
the locked v2 cabinet specification and docs/optimize_cutlist.py (single source of truth).

Locked v2 Highlights:
  - 2000 x 1000 x 624 mm carcass (642 mm overall w/ 16 mm overlay fronts + 2 mm bumpers)
  - 4 split drawers (2 per side, all 16 mm birch ply, y=100..803 mm, 280/250 mm boxes)
  - 2 matched-grain upper doors (1191 x 496 mm, y=807..1998 mm, 3 hinges/door)
  - Fixed C4 upper-top shelf (y=1648..1664 -> 968 x 320 mm full-width penthouse bay)
  - 6 removable upper shelves S1 (474 x 565 mm, 3 per bay on 24x Ø5 mm anti-tip locking pins)
  - 5 sheets 16 mm birch ply (88.6% gross / 89.7% usable, identical 620 mm primary rip) + 1 sheet 4 mm back B1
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
    stats_16 = verify_sheets(sheets_16mm, parts_16mm, kerf=p.kerf, edge_trim=p.edge_trim)
    stats_4 = verify_sheets([sheet_4mm], parts_4mm, kerf=p.kerf, edge_trim=p.edge_trim)
    eb = compute_edge_banding(parts_16mm)

    uid_to_sheet: Dict[str, int] = {}
    for sh in sheets_16mm + [sheet_4mm]:
        for pp in sh.placements:
            uid_to_sheet[pp.uid] = sh.sheet_idx + 1

    part_defs: Dict[str, Part] = {pt.code: pt for pt in parts_16mm + parts_4mm}

    def eb_info(code: str) -> Dict[str, Any]:
        pt = part_defs[code]
        per_pc = pt.edge_band_long * pt.length + pt.edge_band_short * pt.width
        desc_parts = []
        if pt.edge_band_long:
            desc_parts.append(f"{pt.edge_band_long} × {pt.length} mm")
        if pt.edge_band_short:
            desc_parts.append(f"{pt.edge_band_short} × {pt.width} mm")
        if not desc_parts:
            edges_str = "None"
        elif pt.edge_band_long == 2 and pt.edge_band_short == 2:
            edges_str = "All 4 edges"
        elif pt.edge_band_optional:
            edges_str = f"Optional top ({', '.join(desc_parts)})"
        else:
            edges_str = f"Front ({', '.join(desc_parts)})"
        return {"edges": edges_str, "lengthMm": per_pc, "optional": pt.edge_band_optional}

    t = p.thickness               # 16
    bt = p.back_thickness         # 4
    z_carc0 = bt                  # 4
    z_carc1 = bt + p.side_depth   # 624
    z_front0 = z_carc1 + p.bumper_gap  # 626
    z_front1 = z_front0 + t       # 642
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

    # --- 1. Back Panel (4 mm surface-mounted at z=0..4) ---
    add_wood("B1", "B1", "Back Panel (4 mm Surface-Mounted)",
             [2, y_plinth + 2, 0, W - 4, p.carcass_height - 4, bt],
             grain_axis="y", opacity_group="body", explode_dir=[0, 0, -1.4])

    # --- 2. Plinth Base (y=0..100, z=4..574) ---
    z_plinth_front = z_carc1 - p.plinth_recess - t  # 558
    plinth_brace_l = z_plinth_front - (z_carc0 + t)  # 538
    add_wood("P1-1", "P1", "Plinth Back Rail",
             [0, 0, z_carc0, W, y_plinth, t], grain_axis="x", explode_dir=[0, -1.0, -0.4])
    add_wood("P1-2", "P1", "Plinth Front Toe-Kick Rail",
             [0, 0, z_plinth_front, W, y_plinth, t], grain_axis="x", explode_dir=[0, -1.0, 0.4])
    add_wood("P2-1", "P2", "Plinth Left Side Stretcher",
             [0, 0, z_carc0 + t, t, y_plinth, plinth_brace_l], grain_axis="z", explode_dir=[-0.5, -1.0, 0])
    add_wood("P2-2", "P2", "Plinth Center Load Stretcher",
             [x_div, 0, z_carc0 + t, t, y_plinth, plinth_brace_l], grain_axis="z", explode_dir=[0, -1.0, 0])
    add_wood("P2-3", "P2", "Plinth Right Side Stretcher",
             [W - t, 0, z_carc0 + t, t, y_plinth, plinth_brace_l], grain_axis="z", explode_dir=[0.5, -1.0, 0])

    # --- 3. Carcass Fixed Panels & Center Dividers ---
    add_wood("C1-1", "C1", "Outer Side Panel (Left)",
             [0, y_plinth, z_carc0, t, p.carcass_height, p.side_depth], grain_axis="y", explode_dir=[-1.3, 0, 0])
    add_wood("C1-2", "C1", "Outer Side Panel (Right)",
             [W - t, y_plinth, z_carc0, t, p.carcass_height, p.side_depth], grain_axis="y", explode_dir=[1.3, 0, 0])
    add_wood("C2-1", "C2", "Carcass Bottom Panel (Fixed)",
             [t, y_plinth, z_carc0, W_int, t, p.side_depth], grain_axis="x", explode_dir=[0, -0.5, 0])
    add_wood("C2-2", "C2", "Carcass Top Panel (Fixed)",
             [t, y_top0, z_carc0, W_int, t, p.side_depth], grain_axis="x", explode_dir=[0, 1.1, 0])
    add_wood("C3", "C3", "Fixed Mid-Shelf (Zone Divider)",
             [t, y_mid0, z_carc0, W_int, t, p.side_depth], grain_axis="x", explode_dir=[0, 0, 0.25])
    add_wood("C4", "C4", "Fixed Upper-Top Shelf (Penthouse Floor)",
             [t, y_up0, z_carc0, W_int, t, p.side_depth], grain_axis="x", explode_dir=[0, 0.5, 0.25])
    add_wood("D1", "D1", "Lower Center Vertical Divider",
             [x_div, y_bot1, z_carc0, t, p.lower_clear_h, p.side_depth], grain_axis="y", explode_dir=[0, -0.15, 0.15])
    add_wood("D2", "D2", "Upper Center Vertical Divider",
             [x_div, y_mid1, z_carc0, t, p.upper_div_height, p.side_depth], grain_axis="y", explode_dir=[0, 0.2, 0.15])

    # --- 4. Anti-Tip Wall-Anchoring Nailers (z=4..20) ---
    add_wood("N1", "N1", "Top Wall-Anchoring Nailer",
             [t, y_top0 - p.top_nailer_h, z_carc0, W_int, p.top_nailer_h, t],
             grain_axis="x", explode_dir=[0, 0.8, -0.7])
    add_wood("N2-1", "N2", "Mid Wall-Anchoring Nailer (Left)",
             [t, y_mid1, z_carc0, bay_w, p.mid_nailer_h, t],
             grain_axis="x", explode_dir=[-0.3, 0.1, -0.7])
    add_wood("N2-2", "N2", "Mid Wall-Anchoring Nailer (Right)",
             [x_bayR, y_mid1, z_carc0, bay_w, p.mid_nailer_h, t],
             grain_axis="x", explode_dir=[0.3, 0.1, -0.7])

    # --- 5. 6 Removable Upper Shelves (S1-1..6, 3 per bay at y=1010, 1223, 1436 mm) ---
    z_shelf0 = z_carc1 - 20 - p.adj_shelf_depth  # 39
    shelf_w = bay_w - 2  # 474
    shelf_specs = [
        ("S1-1", "Removable Shelf (Left Lower)",  t + 1,      p.adj_shelf_ys[0], [-0.4, 0.05, 0.5]),
        ("S1-2", "Removable Shelf (Left Mid)",    t + 1,      p.adj_shelf_ys[1], [-0.4, 0.20, 0.5]),
        ("S1-3", "Removable Shelf (Left Upper)",  t + 1,      p.adj_shelf_ys[2], [-0.4, 0.35, 0.5]),
        ("S1-4", "Removable Shelf (Right Lower)", x_bayR + 1, p.adj_shelf_ys[0], [0.4,  0.05, 0.5]),
        ("S1-5", "Removable Shelf (Right Mid)",   x_bayR + 1, p.adj_shelf_ys[1], [0.4,  0.20, 0.5]),
        ("S1-6", "Removable Shelf (Right Upper)", x_bayR + 1, p.adj_shelf_ys[2], [0.4,  0.35, 0.5]),
    ]
    for uid, name, sx, sy, edir in shelf_specs:
        add_wood(uid, "S1", name, [sx, sy, z_shelf0, shelf_w, t, p.adj_shelf_depth],
                 grain_axis="x", explode_dir=edir,
                 notes="Removable shelf on 4× Ø5 mm anti-tip locking pins (32 mm system grid)")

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
        pull_id = f"HW-PULL-D{side_tag}"
        add_hw(pull_id, "HW-PULL", f"Adult Door Pull ({'Left' if side_tag=='L' else 'Right'})",
               "hardware_pull", "wood_pull", [pull_x, 1250, z_front1, 18, 128, 26],
               opacity_group="front", mechanism_id=mid, explode_dir=[edir[0], edir[1], edir[2] + 0.3],
               notes="128 mm rounded solid birch D-pull mounted high at y=1250–1378 mm (above 3yo reach)")
        m_parts.append(pull_id)
        bump_x = (dx0 + fw - 18) if side_tag == "L" else (dx0 + 8)
        for bi, by_pos in enumerate((y_door0 + 18, y_door0 + dh - 28), start=1):
            bid = f"HW-BMP-D{side_tag}{bi}"
            add_hw(bid, "HW-BMP", f"Silicone Bumper ({label} #{bi})",
                   "hardware_bumper", "silicone_bumper", [bump_x, by_pos, z_carc1, 10, 10, 2],
                   opacity_group="front", mechanism_id=mid, explode_dir=edir,
                   notes="2 mm clear silicone soft-stop bumper")
            m_parts.append(bid)
        for hi, hy in enumerate(p.hinge_ys, start=1):
            hid = f"HW-HNG-{side_tag}{hi}"
            add_hw(hid, "HW-HNG", f"35 mm Soft-Close Cup Hinge ({side_tag}#{hi}, y={hy})",
                   "hardware_hinge", "hinge_steel", [plate_x, hy - 24, z_carc1 - 60, 12, 48, 54],
                   opacity_group="body", mechanism_id=None, explode_dir=[-0.6 if side_tag == "L" else 0.6, 0, 0.2],
                   notes="Full-overlay 110° soft-close hinge, 0 mm plate, 37 mm setback")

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

    # --- 7. 4 Split Drawers (2 Columns x 2 Tiers) + Telescoping 600 mm Rails + Pulls + Bumpers ---
    tier_defs = [
        # (tier_idx, tier_key, tier_name, df_code, ds_code, db_code, df_y0, df_h, box_y0, box_h, slide_cy)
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

    side_gap = p.drawer_side_deduction // 2  # 13 mm
    box_w = p.drawer_box_outer_width         # 450 mm
    in_w = p.drawer_inner_width              # 418 mm
    box_l = p.drawer_box_length              # 590 mm
    in_l = p.drawer_inner_length             # 558 mm
    z_box0 = z_carc1 - box_l                 # 34 (exact 30 mm rear gap)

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

            add_wood(df_uid, df_c, f"Drawer Front ({mech_label})",
                     [front_x0, df_y0, z_front0, fw, df_h, t],
                     grain_axis="x", opacity_group="front", mechanism_id=mech_id,
                     explode_dir=[exp_x, exp_y, 1.5])
            add_wood(ds_l_uid, ds_c, f"Drawer Left Side ({mech_label})",
                     [bx0, box_y0, z_box0, t, box_h, box_l],
                     grain_axis="z", opacity_group="body", mechanism_id=mech_id,
                     explode_dir=[exp_x - 0.25, exp_y, 0.8])
            add_wood(ds_r_uid, ds_c, f"Drawer Right Side ({mech_label})",
                     [bx_r, box_y0, z_box0, t, box_h, box_l],
                     grain_axis="z", opacity_group="body", mechanism_id=mech_id,
                     explode_dir=[exp_x + 0.25, exp_y, 0.8])
            add_wood(db_bk_uid, db_c, f"Drawer Back Wall ({mech_label})",
                     [bx_in0, box_y0, z_box0, in_w, box_h, t],
                     grain_axis="x", opacity_group="body", mechanism_id=mech_id,
                     explode_dir=[exp_x, exp_y, 0.45])
            add_wood(db_fr_uid, db_c, f"Drawer Sub-Front ({mech_label})",
                     [bx_in0, box_y0, z_carc1 - t, in_w, box_h, t],
                     grain_axis="x", opacity_group="body", mechanism_id=mech_id,
                     explode_dir=[exp_x, exp_y, 1.15])
            add_wood(dm_uid, "DM1", f"Drawer Bottom 16 mm Inset ({mech_label})",
                     [bx_in0, box_y0, z_box0 + t, in_w, t, in_l],
                     grain_axis="z", opacity_group="body", mechanism_id=mech_id,
                     explode_dir=[exp_x, exp_y - 0.25, 0.8])

            pull_id = f"HW-PULL-{b_tag}{t_idx}"
            add_hw(pull_id, "HW-PULL", f"Toddler-Safe Wood Pull ({mech_label})",
                   "hardware_pull", "wood_pull",
                   [front_x0 + (fw - 128) // 2, df_y0 + df_h - 65 - 9, z_front1, 128, 18, 22],
                   opacity_group="front", mechanism_id=mech_id,
                   explode_dir=[exp_x, exp_y, 1.75],
                   notes="Rounded solid birch wood pull (zero sharp metal corners at toddler eye level)")

            bmp_ids = []
            for bi, (bx_bmp, by_bmp) in enumerate([
                (front_x0 + 6, df_y0 + 12),
                (front_x0 + fw - 16, df_y0 + 12),
            ], start=1):
                bid = f"HW-BMP-{b_tag}{t_idx}-{bi}"
                add_hw(bid, "HW-BMP", f"Silicone Bumper ({mech_label} #{bi})",
                       "hardware_bumper", "silicone_bumper", [bx_bmp, by_bmp, z_carc1, 10, 10, 2],
                       opacity_group="front", mechanism_id=mech_id, explode_dir=[exp_x, exp_y, 1.4],
                       notes="2 mm clear silicone bumper")
                bmp_ids.append(bid)

            inner_rail_ids = []
            mid_rail_ids = []
            for side_name, gap_x0, is_left in [("L", bay_x0, True), ("R", bx0 + box_w, False)]:
                if is_left:
                    x_out, x_mid, x_in = gap_x0 + 0.5, gap_x0 + 4.75, gap_x0 + 8.5
                else:
                    x_in, x_mid, x_out = gap_x0 + 1.0, gap_x0 + 4.75, gap_x0 + 8.5

                out_id = f"HW-SLIDE-{b_tag}{t_idx}-{side_name}-OUT"
                mid_id = f"HW-SLIDE-{b_tag}{t_idx}-{side_name}-MID"
                in_id  = f"HW-SLIDE-{b_tag}{t_idx}-{side_name}-IN"

                add_hw(out_id, "HW-SLIDE", f"600 mm Slide Outer Member ({mech_label} {side_name})",
                       "hardware_slide", "steel_slide",
                       [x_out, slide_cy - 22.5, z_carc1 - 2 - 600, 4.0, 45.0, 600.0],
                       opacity_group="body", mechanism_id=None, explode_dir=[exp_x, exp_y, 0.2],
                       notes="Stationary 600 mm outer rail mounted to carcass wall (2 mm front setback)")
                add_hw(mid_id, "HW-SLIDE", f"600 mm Slide Telescoping Member ({mech_label} {side_name})",
                       "hardware_slide", "steel_slide",
                       [x_mid, slide_cy - 18.0, z_carc1 - 22 - 560, 3.5, 36.0, 560.0],
                       opacity_group="body", mechanism_id=mech_id, explode_dir=[exp_x, exp_y, 0.5],
                       notes="Ball-bearing intermediate member (travels 0.5× drawer extension)")
                add_hw(in_id, "HW-SLIDE", f"600 mm Slide Inner Member ({mech_label} {side_name})",
                       "hardware_slide", "steel_slide",
                       [x_in, slide_cy - 14.0, z_carc1 - 4 - 580, 3.5, 28.0, 580.0],
                       opacity_group="body", mechanism_id=mech_id, explode_dir=[exp_x, exp_y, 0.8],
                       notes="Drawer-mounted inner rail member (travels 1.0× drawer extension)")
                mid_rail_ids.append(mid_id)
                inner_rail_ids.append(in_id)

            mechanisms.append({
                "id": mech_id,
                "label": mech_label,
                "type": "slide",
                "axis": [0, 0, 1],
                "maxTravel": 590,
                "tier": t_key,
                "bay": b_key,
                "partIds": [df_uid, ds_l_uid, ds_r_uid, db_bk_uid, db_fr_uid, dm_uid, pull_id] + bmp_ids + inner_rail_ids,
                "halfTravelPartIds": mid_rail_ids,
            })

    # =========================================================================
    # Programmatic 3D Geometry & Kinematics Verification
    # =========================================================================
    wood_parts = [pt for pt in parts_3d if not pt["isHardware"]]
    expected_total_wood = sum(pt.qty for pt in parts_16mm + parts_4mm)
    assert len(wood_parts) == expected_total_wood == 49, f"Expected 49 wood parts, got {len(wood_parts)}"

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
            for travel in (100, 300, m["maxTravel"]):
                for mp in moving_wood:
                    moved = [mp["box"][0], mp["box"][1], mp["box"][2] + travel, mp["box"][3], mp["box"][4], mp["box"][5]]
                    for sp in static_wood:
                        if aabb_overlap_mm3(moved, sp["box"]) > 0.0:
                            raise AssertionError(f"Drawer {m['id']} part {mp['id']} clips {sp['id']} at travel={travel}")

    # =========================================================================
    # Build Sheets, Schematics, Hardware & Assembly Sections (v2)
    # =========================================================================
    sheets_json = [
        {
            "sheetNumber": sh.sheet_idx + 1,
            "title": sh.title,
            "material": "birch_4mm" if sh.thickness == 4 else "birch_16mm",
            "thickness": sh.thickness,
            "length": sh.sheet_length,
            "width": sh.sheet_width,
            "kerf": sh.kerf,
            "edgeTrim": sh.edge_trim,
            "primaryRip": 620 if sh.thickness == 16 else 996,
            "utilizationGrossPct": round(sh.utilization_gross() * 100.0, 1),
            "utilizationUsablePct": round(sh.utilization_usable() * 100.0, 1),
            "partCount": len(sh.placements),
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
            "elevation": "projects/birch-toy-cabinet-v2/docs/cabinet-elevation.svg",
            "sheets": "projects/birch-toy-cabinet-v2/docs/sheet-layouts.svg",
        },
        "views": {
            "front_elevation": {
                "title": "Front Elevation v2 (4 Drawers + 1191 mm Doors)",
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
                    {"x": 250, "y": 1460, "text": "DR1-1 (1191×496)", "color": "#1E3A8A"},
                    {"x": 750, "y": 1460, "text": "DR1-2 (1191×496)", "color": "#1E3A8A"},
                    {"x": 250, "y": 638, "text": "DF2-1 (330 H)", "color": "#92400E"},
                    {"x": 750, "y": 638, "text": "DF2-2 (330 H)", "color": "#92400E"},
                    {"x": 250, "y": 285, "text": "DF1-1 (370 H)", "color": "#92400E"},
                    {"x": 750, "y": 285, "text": "DF1-2 (370 H)", "color": "#92400E"},
                ],
            },
            "internal_layout": {
                "title": "Internal Layout v2 (6 Removable Shelves + Fixed C4)",
                "plane": {"axis": "z", "offsetMm": z_carc1 + 1, "widthMm": W, "heightMm": H},
                "zones": [
                    {"label": "Fixed C4 Penthouse (968×320 mm)", "x": 16, "y": 1664, "w": 968, "h": 320, "color": "#1D4ED8"},
                    {"label": "Twin 476 mm Bays (6 Removable S1)", "x": 16, "y": 813, "w": 968, "h": 835, "color": "#16A34A"},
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
                    {"x1": 1000, "y1": 813, "x2": 1000, "y2": 1648, "label": "835 (6 Remov. S1)", "offset": 42},
                    {"x1": 1000, "y1": 1664, "x2": 1000, "y2": 1984, "label": "320 (Penthouse)", "offset": 42},
                ],
                "callouts": [
                    {"x": 500, "y": 1944, "text": "N1 Wall Nailer (968×80)", "color": "#B91C1C"},
                    {"x": 500, "y": 1800, "text": "Fixed C4 Penthouse (968×320)", "color": "#1E3A8A"},
                    {"x": 254, "y": 1320, "text": "3× Removable S1 (474×565)", "color": "#166534"},
                    {"x": 746, "y": 1320, "text": "3× Removable S1 (474×565)", "color": "#166534"},
                    {"x": 254, "y": 848, "text": "N2 (476×70)", "color": "#B91C1C"},
                    {"x": 746, "y": 848, "text": "N2 (476×70)", "color": "#B91C1C"},
                    {"x": 254, "y": 276, "text": "Box 450×280 (61.6 L)", "color": "#92400E"},
                    {"x": 746, "y": 276, "text": "Box 450×280 (61.6 L)", "color": "#92400E"},
                ],
            },
            "side_section": {
                "title": "Side Section v2 (Depth, 600 mm Rails & Anchors)",
                "plane": {"axis": "x", "offsetMm": W + 3, "widthMm": p.overall_depth, "heightMm": H},
                "zones": [
                    {"label": "30 mm Rear Rail Clearance", "x": 4, "y": 116, "w": 30, "h": 681, "color": "#059669"},
                    {"label": "590 mm Drawer Boxes / 600 mm Slides", "x": 34, "y": 116, "w": 590, "h": 681, "color": "#D97706"},
                    {"label": "6× Removable S1 Shelves (565 D)", "x": 39, "y": 813, "w": 565, "h": 835, "color": "#16A34A"},
                ],
                "referenceLines": [
                    {"y": 1944, "label": "Anti-Tip Anchor N1", "color": "#DC2626", "dashed": False},
                    {"y": 848, "label": "Anti-Tip Anchor N2", "color": "#DC2626", "dashed": False},
                ],
                "dimensions": [
                    {"x1": 0, "y1": 2000, "x2": 642, "y2": 2000, "label": "642 mm OVERALL", "offset": 84},
                    {"x1": 0, "y1": 2000, "x2": 624, "y2": 2000, "label": "624 (4 Back + 620 Carcass)", "offset": 42},
                    {"x1": 34, "y1": 0, "x2": 624, "y2": 0, "label": "590 Box (600 Rail)", "offset": -36},
                    {"x1": 574, "y1": 0, "x2": 624, "y2": 0, "label": "50 Toe-Kick", "offset": -74},
                ],
                "callouts": [
                    {"x": 19, "y": 460, "text": "30 mm gap", "color": "#047857"},
                    {"x": 330, "y": 618, "text": "600 mm Slide / 590 Box", "color": "#92400E"},
                    {"x": 320, "y": 1320, "text": "6× Removable S1 (565 D)", "color": "#166534"},
                    {"x": 290, "y": 50, "text": "Plinth 570 D × 100 H", "color": "#6B21A8"},
                ],
            },
        },
    }

    hardware_data = {
        "bom": [
            {"category": "Slides", "item": "Drawer Slides (~600 mm)", "spec": "45 mm full-extension soft-close side-mount ball-bearing, 600 mm NL (12.7 mm/side, ≥35–45 kg/pair)", "qty": "4 pairs (8 rails)", "unit": "Existing", "notes": "Only 4 pairs needed in v2! Verify via 5-step Rail Measurement Card before cutting DB*/DM1"},
            {"category": "Slides", "item": "Add-On Drawer Dampers (conditional)", "spec": "Universal screw/clip-on soft-close piston dampers (e.g., Blum 970A)", "qty": "0 (or 4)", "unit": "pcs", "notes": "Required ONLY if existing rails lack soft-close (3yo finger safety)"},
            {"category": "Hinges", "item": "35 mm Soft-Close Cup Hinges", "spec": "Full-overlay (0 mm crank), 110°, Ø35 mm cup (11.5–12.0 mm preferred: Blum 71T3550 + 973A or Salice Silentia 200)", "qty": "6 (3/door)", "unit": "pcs", "notes": "For 1191×496 mm doors (6.62 kg each); y = 907 / 1580 / 1898 mm; ≤0.8 mm low-spur hinge bit!"},
            {"category": "Hinges", "item": "Hinge Mounting Plates", "spec": "0 mm height cruciform/inline plate (37 mm setback, 32 mm pitch)", "qty": "6", "unit": "pcs", "notes": "Match hinge brand; fasten w/ Ø3.5×13–14 mm screws"},
            {"category": "Shelves", "item": "Anti-Tip Locking Shelf Pins", "spec": "Ø5 mm locking shelf supports for 16 mm ply (spring-clip polycarbonate/nylon or locking-tooth spoon pins, 8–9 mm shank)", "qty": "24 (buy 30-pack)", "unit": "pcs", "notes": "Supports all 6 removable S1 shelves; stagger z-columns on 16 mm D2 (60/530 vs 92/550 mm)"},
            {"category": "Pulls", "item": "Kid-Drawer Pulls (DF1–DF2)", "spec": "Rounded solid birch/beech knobs (Ø35–40 mm) or recessed flush wood cups", "qty": "4", "unit": "pcs", "notes": "Rounded, zero sharp metal edges at toddler eye height"},
            {"category": "Pulls", "item": "Upper-Door Pulls (DR1)", "spec": "Matching rounded solid wood D-pulls (128 mm C-to-C)", "qty": "2", "unit": "pcs", "notes": "Mounted high at y=1250–1378 mm (above 3yo standing reach)"},
            {"category": "Safety", "item": "Silicone Bumpers", "spec": "Clear 2 mm thick × Ø8–10 mm self-adhesive silicone pads", "qty": "12 (buy 24-pack)", "unit": "pcs", "notes": "2/door (4) + 2/drawer (8); sets exact 2 mm front gap"},
            {"category": "Safety", "item": "Hidden Magnetic Child Locks (opt.)", "spec": "Adhesive or 12 mm screw-on magnetic tot-locks + key", "qty": "2 (1/door)", "unit": "kit", "notes": "Secures upper adult doors DR1 invisibly"},
            {"category": "Anchoring", "item": "Primary Anti-Tip Wall Anchors", "spec": "Studs: Ø6×80 mm structural washer-head screws OR Masonry: Fischer DuoPower 8×65 + Ø6×85 screws + M6 fender washers", "qty": "4+ (2 in N1, 2 in N2)", "unit": "pcs", "notes": "MANDATORY! Drive through 16 mm N1 (y=1904..1984) & N2 (y=813..883) + 4 mm B1 into wall"},
            {"category": "Anchoring", "item": "Backup Top Anti-Tip Brackets", "spec": "Galvanized steel L-brackets (40×40×3 mm) + fasteners", "qty": "2", "unit": "pcs", "notes": "Hidden on top of C2 (y=2000 mm)"},
            {"category": "Fasteners", "item": "Carcass & Plinth Screws", "spec": "Ø4.5×45–50 mm partial-thread wood screws (+ Ø4.5×35 mm for plinth)", "qty": "~80 (100-pack)", "unit": "pcs", "notes": "Pre-drill & countersink all birch ply joints"},
            {"category": "Fasteners", "item": "Drawer Box Screws", "spec": "Ø4×35–40 mm wood screws", "qty": "~80 (100-pack)", "unit": "pcs", "notes": "Countersink 0.5 mm below outer DS* faces so slides never rub"},
            {"category": "Fasteners", "item": "Drawer Front Screws", "spec": "Ø4×28–30 mm washer-head cabinet screws", "qty": "16 (4/drawer, 50-pk)", "unit": "pcs", "notes": "Through Ø6 mm adjustment holes in DB* into DF* (12–14 mm bite)"},
            {"category": "Fasteners", "item": "Slide Mounting Screws", "spec": "Ø4×13–14 mm pan-head wood screws (MAX 14 mm!)", "qty": "72–80 (100-pack)", "unit": "pcs", "notes": "18–20/pair; stagger 5 screws/rail on 16 mm D1"},
            {"category": "Fasteners", "item": "4 mm Back Fasteners (B1)", "spec": "Ø3.5×20 mm washer-head screws (or 18 ga × 20 mm staples)", "qty": "~80 (100-pack)", "unit": "pcs", "notes": "Every 120–150 mm along perimeter + C3/C4/D1/D2/N1/N2"},
            {"category": "Finish", "item": "Wood Glue & Child-Safe Finish", "spec": "PVA D2/D3 wood glue (500 ml) + EN 71-3 waterborne matte poly / hardwax oil", "qty": "1 each", "unit": "set", "notes": "Zero-VOC / toy-safe certified finish"},
        ],
        "railChecklist": [
            {"step": 1, "title": "Pair Count", "target": "4 pairs (8 individual rails)", "why": "v2 only requires 4 pairs of ~600 mm rails (down from 6 in v1)."},
            {"step": 2, "title": "Rail Family", "target": "45 mm Side-Mount Ball-Bearing (default)", "why": "Identifies side deduction: 26 mm (side-mount), 25 mm (Euro roller), or 10 mm + 13 mm recess/notch (undermount — in v2, even 434 mm undermount boxes still fit on 5× 16 mm sheets!)."},
            {"step": 3, "title": "Closed Length (NL)", "target": "600 mm (fits 620 mm D_int w/ 590 mm box)", "why": "550 mm → shorten DS* to 540 mm; 610 mm std fits as-is; 620–625 mm soft-close → bump D_int to 630 mm (still 5 sheets in v2!)."},
            {"step": 4, "title": "Side Thickness (t_rail)", "target": "12.7 mm/side (26 mm total deduction)", "why": "Sets exact drawer width: W_box = 476 − (2 × t_rail rounded up); DB* = W_box − 32 mm."},
            {"step": 5, "title": "Soft-Close Action", "target": "Integrated piston catches last 30–50 mm", "why": "If non-soft-close, add 4× universal screw-on drawer dampers for 3-year-old finger safety."},
        ],
        "railAdjustments": [
            {"railType": "45 mm Side-Mount Ball-Bearing (600 mm — DEFAULT)", "sideDeductionMm": "26 (12.7/side)", "boxOuterW": "450 mm", "boxInnerW": "418 mm", "boxLength": "590 mm", "bottomRecess": "Flush (0 mm)", "sheetImpact": "Locked 5× 16 mm sheets (88.6%)"},
            {"railType": "Euro Epoxy Roller (600 mm)", "sideDeductionMm": "25–26 (12.5/side)", "boxOuterW": "450 mm (+0.5 mm shim)", "boxInnerW": "418 mm", "boxLength": "590 mm", "bottomRecess": "Flush (0 mm)", "sheetImpact": "Zero changes — still 5× 16 mm sheets"},
            {"railType": "Concealed Undermount (Blum/Hettich 600 mm)", "sideDeductionMm": "10 (outer W = bay − 10)", "boxOuterW": "466 mm (ply ≤16.0 mm!)", "boxInnerW": "434 mm", "boxLength": "590 mm (exact NL−10)", "bottomRecess": "13 mm recessed up + rear notch", "sheetImpact": "STILL 5× 16 mm sheets (89.1% gross, even w/ 16 mm bottoms!)"},
            {"railType": "Shorter 550 mm Side-Mount", "sideDeductionMm": "26 (12.7/side)", "boxOuterW": "450 mm", "boxInnerW": "418 mm", "boxLength": "540 mm", "bottomRecess": "Flush (0 mm)", "sheetImpact": "Still 5× 16 mm sheets (extra margin)"},
            {"railType": "24\" Imperial Side-Mount (610 mm std)", "sideDeductionMm": "26 (12.7/side)", "boxOuterW": "450 mm", "boxInnerW": "418 mm", "boxLength": "590–600 mm", "bottomRecess": "Flush (0 mm)", "sheetImpact": "Still 5× 16 mm sheets (88.8% even @ 600 mm box)"},
        ],
    }

    assembly_data = {
        "phases": [
            {
                "phase": 1,
                "title": "Sheet Breakdown & Labeling (v2)",
                "summary": "Break down all 5× 16 mm sheets with one identical 620 mm primary rip, plus the 4 mm back sheet.",
                "steps": [
                    "Check your existing ~60 cm rails with the 5-step Rail Measurement Card before cutting DB1–DB2, DS1–DS2, and DM1.",
                    "Optional 5 mm factory-edge trim on all 4 edges (usable 2390 × 1190 mm).",
                    "Set rip fence / track saw parallel guide to 620 mm ONCE and rip all five 16 mm sheets into Strip A (620 mm) + Strip B (565 mm).",
                    "Cut Sheets 1–6 per the Sheet Nesting tab; keep DR1-1/2 (1191×496, cut end-to-end on Sheet 1) and DF1/DF2 pairs in sequence for continuous grain matching.",
                    "Save the large 1967 × 205 mm birch offcut from Sheet 5 for hinge-cup test bores and shop jigs."
                ],
            },
            {
                "phase": 2,
                "title": "Edge Prep, Staggered Shelf-Pin Grid & Hinge Boring",
                "summary": "Drill all blind holes while panels lie flat on the bench.",
                "steps": [
                    "Ease exposed birch edges (R2 mm radius on toddler fronts/pulls), or apply birch veneer edge banding (~25.6 m exposed / ~33.6 m incl. drawer tops).",
                    "Drill staggered Ø5 mm × 10 mm blind shelf-pin columns across D2 (18 holes on 32 mm pitch from y=963 to y=1507 mm): Left bay at z=60 & 530 mm; Right bay at z=92 & 550 mm (zero blow-through in 16 mm D2!).",
                    "Strike horizontal drawer slide centerlines on C1-1, C1-2, and both faces of D1 at Δy = 160 mm (y=276) and Δy = 502 mm (y=618) above C2 top, with 2 mm front setback.",
                    "TEST-BORE one Ø35 mm hinge cup in scrap first! Bore 3 cups per DR1 (20.5 mm from outer edge; 100, 773, and 1091 mm from DR1 bottom = y=907, 1580, 1898 mm) to 11.5–12.0 mm depth (max 13.0 mm ONLY w/ ≤0.8 mm low-spur bit + depth stop)."
                ],
            },
            {
                "phase": 3,
                "title": "Plinth Base Assembly & Leveling",
                "summary": "Assemble and level the 100 mm recessed plinth in its final room location.",
                "steps": [
                    "Glue and screw P1 front/back rails (1000×100) into the three P2 stretchers (538×100) flush left (x=0..16), flush right (x=984..1000), and center (x=492..508 under D1).",
                    "If clearing a rear wall baseboard, notch rear bottom corners of P2 and shift rear P1 forward by baseboard thickness.",
                    "Level plinth front-to-back and side-to-side in final room spot."
                ],
            },
            {
                "phase": 4,
                "title": "Main Carcass, Wall Nailers & Squaring with 4 mm Back (B1)",
                "summary": "Assemble face-down, install N1/N2 nailers, and permanently square the carcass with B1.",
                "steps": [
                    "Build center spine first: glue and screw C2 (bottom) → D1 (681) → C3 (y=797..813) → D2 (835) → C4 (y=1648..1664) centered at x=492..508 mm.",
                    "Attach outer sides C1-1 and C1-2 across C2 (bottom), C3, C4, and C2 (top); verify internal bays measure 476 ± 0.5 mm.",
                    "Glue and screw N1 (968×80, y=1904..1984) tight under top panel C2 and 2× N2 (476×70, y=813..883) tight above C3, strictly flush at the rear.",
                    "Square rear outer diagonals (2147.1 mm ± 1 mm), glue rear edges, center 4 mm B1 (1896×996, 2 mm inset), and fasten every 120–150 mm along perimeter + C3/C4/D1/D2/N1/N2.",
                    "Stand carcass onto the leveled plinth (50 mm front toe-kick) and screw down through C2 into P1/P2."
                ],
            },
            {
                "phase": 5,
                "title": "Drawer Slides, 4 Split Drawer Boxes & Overlay Fronts",
                "summary": "Install 4 pairs of 600 mm rails, assemble zero-sag 16 mm boxes, and align DF1/DF2 fronts.",
                "steps": [
                    "Mount outer 600 mm slide rails at Δy=160 & 502 mm (2 mm front setback) using Ø4×13–14 mm screws (MAX 14 mm!), staggering 5 screws/rail on opposite faces of 16 mm D1.",
                    "Assemble all 4 drawer boxes (450×590 mm outer; 280 & 250 mm H) with glue + countersunk Ø4×35–40 mm screws and flush inset 16 mm DM1 bottoms.",
                    "Mount inner slide rails centered on DS* faces (140 / 125 mm from box bottom), click boxes in, and verify smooth glide.",
                    "Attach DF1 (370 H, flush at y=100) and DF2 (330 H, 3 mm shim above DF1) with 27 mm outer / 19 mm inner overhang, 2 mm silicone bumpers, 4× Ø4×28–30 mm washer-head screws/front, and 4 toddler-safe wood pulls."
                ],
            },
            {
                "phase": 6,
                "title": "Door Hanging, Mandatory Wall Anchoring, 6 Removable Shelves & Finish",
                "summary": "Hang soft-close doors, anchor safely to wall, insert 6 removable shelves on anti-tip pins, and apply child-safe finish.",
                "steps": [
                    "Mount 0 mm hinge plates on C1 (z=37 mm; y=907, 1580, 1898 mm), snap on DR1-1 & DR1-2 (1191×496), and adjust 3-way cams to 2 mm outer/top reveals and 4 mm center & zone gaps.",
                    "Install 2 mm bumpers, adult door pulls at y=1250–1378 mm, and optional hidden magnetic child locks.",
                    "MANDATORY ANTI-TIP ANCHORING: Drive ≥4 primary structural anchors through 16 mm N1 (×2) and N2 (×2) + 4 mm B1 into wall studs or masonry plugs, plus 2 hidden steel L-brackets on top of C2.",
                    "Snap in 24× Ø5 mm anti-tip locking shelf pins (default heights y=1010, 1223, 1436 mm or closest 32 mm grid slots 995/1219/1443 mm) and drop in all 6 removable S1 shelves.",
                    "Apply 2–3 thin coats of EN 71-3 child-safe waterborne matte polyurethane or hardwax oil."
                ],
            },
        ],
        "safetyChecklist": [
            "Minimum 4 primary wall anchors driven through 16 mm birch nailers N1 (y=1904..1984) & N2 (y=813..883) + 4 mm B1 into studs or masonry.",
            "2 backup steel L-brackets anchored on top of C2 (y=2000 mm).",
            "24× Ø5 mm anti-tip locking shelf pins securing all 6 removable S1 shelves against accidental pull-out.",
            "Soft-close dampers active on ALL 4 drawers and BOTH upper doors to protect 3-year-old fingers.",
            "All 4 toddler-zone drawer pulls are rounded solid wood or flush recessed; upper adult door pulls mounted high at y=1250–1378 mm.",
            "All exposed birch edges rounded (R2 mm) and coated in EN 71-3 certified toy-safe finish.",
        ],
    }

    return {
        "schemaVersion": "1.0",
        "meta": {
            "slug": "birch-toy-cabinet-v2",
            "title": "Birch Toy Cabinet v2 (4 Drawers, 6 Removable Shelves)",
            "subtitle": "2000 × 1000 × 624 mm Carcass (642 mm Overall) · 16 mm Birch Ply + 4 mm Back",
            "summary": (
                "Refined v2 birch plywood cabinet with 4 deeper toddler-reachable split drawers (y=100..803 mm, "
                "all 16 mm birch ply on 4 pairs of ~600 mm rails), 2 matched-grain 1191 mm full-overlay soft-close "
                "doors, 6 fully removable upper shelves (3 per bay on Ø5 mm anti-tip locking pins), and a fixed C4 "
                "full-width top penthouse bay (968 × 320 mm). Optimized for 5 sheets of 16 mm birch ply (88.6% gross, "
                "strict 5 mm kerf + 5 mm edge trim, identical 620 mm primary rip) + 1 sheet of 4 mm back panel."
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
                    "description": "4 split full-extension drawers (top box rim 74.3 cm) sized for blocks, board games, and bulky toys.",
                },
                {
                    "id": "upper_zone",
                    "name": "Removable Shelving Zone (6× S1)",
                    "yMin": 813,
                    "yMax": 1648,
                    "color": "#16A34A",
                    "description": "Twin 476 mm anti-sag bays behind 1191 mm doors with 6 fully removable shelves on Ø5 mm anti-tip locking pins.",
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
                {"id": "design", "title": "01 — Design & Ergonomics (v2)", "path": "projects/birch-toy-cabinet-v2/docs/01-design-and-ergonomics.md", "type": "markdown"},
                {"id": "hardware", "title": "02 — Hardware & Mechanisms (v2)", "path": "projects/birch-toy-cabinet-v2/docs/02-hardware-and-mechanisms.md", "type": "markdown"},
                {"id": "cutlist", "title": "03 — Cutlist & Nesting Guide (v2)", "path": "projects/birch-toy-cabinet-v2/docs/03-cutlist-and-nesting.md", "type": "markdown"},
                {"id": "assembly", "title": "04 — Verification & Build Guide (v2)", "path": "projects/birch-toy-cabinet-v2/docs/04-verification-and-assembly.md", "type": "markdown"},
                {"id": "svg_elev", "title": "Technical Elevation SVG (v2)", "path": "projects/birch-toy-cabinet-v2/docs/cabinet-elevation.svg", "type": "svg"},
                {"id": "svg_sheets", "title": "Sheet Nesting Layouts SVG (v2)", "path": "projects/birch-toy-cabinet-v2/docs/sheet-layouts.svg", "type": "svg"},
                {"id": "optimizer", "title": "Cutlist Optimizer Script v2 (Python)", "path": "projects/birch-toy-cabinet-v2/docs/optimize_cutlist.py", "type": "code"},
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
            "recommendedOrderM": round(eb["recommended_order_m"], 1),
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
    print(f"  Wood parts : {wood_cnt} (100% matched to v2 optimize_cutlist.py, 0 overlaps)")
    print(f"  HW parts   : {hw_cnt} (slides, pulls, hinges, bumpers, 0 overlaps)")
    print(f"  Mechanisms : {len(data['mechanisms'])} (2 doors 1191mm 0..110 deg + 4 drawers 0..590 mm, collision-free)")
    print(f"  Sheets     : {len(data['sheets'])} (5x 16 mm @ {data['meta']['stock']['utilization16mmGrossPct']}% gross + 1x 4 mm back)")


if __name__ == "__main__":
    main()
