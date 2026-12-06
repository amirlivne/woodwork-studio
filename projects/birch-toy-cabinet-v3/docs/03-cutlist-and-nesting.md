# 03 — Cutlist, Plywood Nesting & Shop Cutting Guide (v3 — 4-Sheet Economy Build)

> **Locked v3 Specification:** `1900 mm H × 900 mm W × 609 mm carcass D` (`627 mm` overall depth incl. 16 mm overlay fronts + 2 mm bumpers)  
> **v3 Layout:** **4 split drawers** (2 per side, all 16 mm birch ply, `y = 100..703 mm`, keeping existing ~`600 mm` rails!) + **2 matched-grain upper doors** (`1191 × 446 mm`) + **4 removable upper shelves** (`S1 = 424 × 550 mm`, 2 per bay on `16× Ø5 mm` anti-tip locking pins) + **fixed `C4` top penthouse bay** (`868 × 320 mm`)  
> **Actual Sheet Stock:** **`2440 × 1220 mm`** birch plywood (`2.977 m²`/sheet; face grain along `2440 mm` length)  
> **Saw Kerf & Edge Assumption:** Verified strictly for **worst-case `5 mm` kerf**, **`0 mm` trim on the `1220 mm` width** so **TWO `605 mm` carcass strips fit side-by-side** (`605 + 5 + 605 = 1215 ≤ 1220 mm`). Clean, square factory edges are assumed along the `1220 mm` edges (with `28–106 mm` of spare length on every sheet for trimming factory ends; a `3–4 mm` saw blade adds `2–4 mm` extra Y margin or allows bumping `D_int` up to `607 mm`).  
> **Generated Assets:** [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## 1. Material Order, Cost & Nesting Summary

| Sheet Stock (`2440 × 1220 mm`) | Qty to Order | Unit Price (ex-VAT / incl. 18% VAT) | Subtotal (incl. VAT) | Parts Cut | Net Part Area | Gross Sheet Area | Gross Utilization |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **16 mm Birch Plywood** | **4 sheets** | `180 ₪` / `212.4 ₪` | **`849.6 ₪`** | 46 pcs | `10.562 m²` | `11.907 m²` | **88.7%** |
| **4 mm Birch Plywood** *(Back)* | **1 sheet** | `100 ₪` / `118.0 ₪` | **`118.0 ₪`** | 1 pc (`B1`) | `1.609 m²` | `2.977 m²` | **54.1%** |
| **Total Plywood** | **5 sheets** | — | **`967.6 ₪`** *(~`968 ₪`)* | **47 pcs** | `12.171 m²` | `14.884 m²` | **81.8%** |

*(Saves **1 full `16 mm` sheet** vs v1/v2 = **`212.4 ₪`** wood + `~50 ₪` cutting = **`~262 ₪` net savings**, while keeping your existing ~`600 mm` drawer rails at `0 ₪` new slide cost!)*

### Per-Sheet Summary (Strict `5 mm` Kerf, `2440 × 1220 mm` Sheets)

| Sheet | Stock | Primary Rip(s) | Parts Count | Gross Util. | Max X Used (`/ 2440`) | Max Y Used (`/ 1220`) | Key Contents |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Sheet 1** | 16 mm | **`605 mm`** *(half-sheet)* | 6 pcs | 92.3% | `2334 mm` *(106 mm spare)* | `1215 mm` *(5 mm spare)* | **Both sides** `C1-1/2`, `S1-1/2`, `P2-1/2` |
| **Sheet 2** | 16 mm | **`605 mm`** *(half-sheet)* | 8 pcs | 91.2% | `2375 mm` *(65 mm spare)* | `1215 mm` *(5 mm spare)* | **All 4 fixed shelves** `C2-1/2`, `C3`, `C4`, `S1-3/4`, `DB2-1/2` |
| **Sheet 3** | 16 mm | **`605 mm`** *(half-sheet)* | 11 pcs | 87.1% | `2392 mm` *(48 mm spare)* | `1161 mm` *(59 mm spare)* | `D1`, `D2`, `DM1-1/2`, `DB1-1`, **Matched doors** `DR1-1/2`, `N1`, `N2-1/2`, `P2-3` |
| **Sheet 4** | 16 mm | `368/290/220/200/100` | 21 pcs | 84.2% | `2396 mm` *(44 mm spare)* | `1198 mm` *(22 mm spare)* | `DM1-3/4`, `DF1-1/2`, `DF2-1/2`, `DS1-1..4`, `DS2-1..4`, `DB1-2..4`, `DB2-3..4`, `P1-1/2` |
| **Sheet 5** | 4 mm | **`896 mm`** | 1 pc | 54.1% | `1796 mm` *(644 mm spare)* | `896 mm` *(324 mm spare)* | `B1` (`1796 × 896 mm` surface-mounted back) |

> **Major Workshop Advantage:** Sheets 1, 2, and 3 ALL start by ripping the `1220 mm` sheet cleanly in half at **`605 mm`** (`605 + 5 + 605 = 1215 ≤ 1220 mm`), and Sheet 4 breaks down cleanly with 5 straight full-length rips (`368 / 290 / 220 / 200 / 100 mm`). Every single cut across all 5 sheets is a **100% through-guillotine cut** (zero plunge/L-cuts).

---

## 2. Complete Verified Cutlist (47 Wooden Parts, 20 Part Codes)

All dimensions are in **mm** (`Length × Width`), where **Length** is the nominal grain-axis dimension.

### 16 mm Birch Plywood (46 Parts across Sheets 1–4)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet(s) | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`C1`** | Outer Side Panels (L / R) | 2 | `1800` | `605` | Locked (Vert.) | Sh 1 | Both outer sides cut side-by-side on Sheet 1! |
| **`C2`** | Top & Bottom Carcass Panels | 2 | `868` | `605` | Locked (Horiz.) | Sh 2 | Fixed top (`y=1884..1900`) & bottom (`y=100..116`) |
| **`C3`** | Fixed Mid-Shelf (Zone Divider) | 1 | `868` | `605` | Locked (Horiz.) | Sh 2 | Fixed shelf separating drawers & doors (`y=697..713`) |
| **`C4`** | Fixed Upper-Top Shelf (Penthouse) | 1 | `868` | `605` | Locked (Horiz.) | Sh 2 | Center-supported by `D2`; forms `868×320 mm` top bay |
| **`D1`** | Lower Center Vertical Divider | 1 | `581` | `605` | Locked (Vert.) | Sh 3 | Splits lower drawer zone into two `426 mm` bays |
| **`D2`** | Upper Center Vertical Divider | 1 | `835` | `605` | Locked (Vert.) | Sh 3 | Supports `C4`; eliminates upper shelf sag (`y=713..1548`) |
| **`S1`** | Removable Upper Shelves | 4 | `424` | `550` | Locked (Span) | Sh 1, Sh 2 | 2 removable shelves per bay on `16× Ø5 mm` anti-tip pins |
| **`N1`** | Top Wall-Anchoring Nailer | 1 | `868` | `80` | Locked | Sh 3 | Flush rear under `C2` (`y=1804..1884`) |
| **`N2`** | Mid Wall-Anchoring Nailers | 2 | `426` | `70` | Locked | Sh 3 | Flush rear above `C3` (`y=713..783`) |
| **`P1`** | Plinth Front & Back Rails | 2 | `900` | `100` | Locked | Sh 4 | `100 mm` tall plinth; front recessed `50 mm` |
| **`P2`** | Plinth Side & Center Stretchers | 3 | `523` | `100` | Flexible | Sh 1 `(R)`, Sh 3 | Flush with `C1` outer sides & centered under `D1` (`555−32`) |
| **`DR1`** | Upper Doors (Full Overlay) | 2 | `1191` | `446` | Locked (Vert.) | Sh 3 | `2×1191+5 = 2387 ≤ 2440 mm` → 1-strip matched vertical pair! |
| **`DF1`** | Bottom Drawer Fronts (`310 mm`) | 2 | `446` | `310` | Locked (Horiz.) | Sh 4 | Continuous horizontal grain across L/R pair (`y=100..410`) |
| **`DF2`** | Upper Kid Drawer Fronts (`290 mm`) | 2 | `446` | `290` | Locked (Horiz.) | Sh 4 | Continuous horizontal grain across L/R pair (`y=413..703`) |
| **`DS1`** | Bottom Drawer Sides (`220 mm`) | 4 | `590` | `220` | Locked | Sh 4 | All 4 cut from one `220 mm` strip (`2375 ≤ 2440 mm`) |
| **`DB1`** | Bottom Drawer Sub-Front/Back (`220 mm`) | 4 | `368` | `220` | Flexible | Sh 3 `(R)`, Sh 4 | Fits between `DS1` (`400 − 32 = 368 mm`) |
| **`DS2`** | Upper Kid Drawer Sides (`200 mm`) | 4 | `590` | `200` | Locked | Sh 4 | All 4 cut from one `200 mm` strip (`2375 ≤ 2440 mm`) |
| **`DB2`** | Upper Kid Drawer Sub-Front/Back (`200 mm`) | 4 | `368` | `200` | Flexible | Sh 2 `(R)`, Sh 4 | Fits between `DS2` (`400 − 32 = 368 mm`) |
| **`DM1`** | Drawer Bottoms (16 mm Inset) | 4 | `558` | `368` | Flexible | Sh 3 `(R)`, Sh 4 | Structural 16 mm inset bottom (`590 − 32 = 558 mm`); zero sag |

### 4 mm Birch Plywood (1 Part on Sheet 5)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`B1`** | Surface-Mounted Back Panel | 1 | `1796` | `896` | Locked (Vert.) | Sh 5 (4 mm) | Inset `2 mm` from outer carcass perimeter; glued + fastened to `C1–C4, D1–D2, N1–N2` |

---

## 3. Sheet-by-Sheet Shop Cutting Sequence (Rip First, Then Crosscut)

Refer visually to [`sheet-layouts.svg`](./sheet-layouts.svg). Before cutting, **verify your existing ~600 mm rails have closed length `≤ 605 mm`** (see `02-hardware-and-mechanisms.md` §1.2; if your saw kerf is `3–4 mm` and a rear damper needs `606–607 mm`, rip Sheets 1–3 at **`607 mm`** instead of `605 mm` — `607 + 4 + 607 = 1218 ≤ 1220 mm`!).

### Sheet 1 (16 mm, `2440 × 1220 mm`) — Both Outer Sides `C1-1/2`, Shelves `S1-1/2`, Plinth `P2-1/2`
- **Utilization:** `92.3%` gross | **6 parts**
1. **Primary Rip:** Rip full `2440 mm` length at **`605 mm`** → `Strip A` (`605 mm`) & `Strip B` (`610 mm`, trim `5 mm` to `605 mm`).
2. **Cut `Strip A` (`605 mm`):** Crosscut **`C1-1`** (`1800 mm`), **`S1-1`** (`424 mm`, then rip `55 mm` off width to `550 mm`), and **`P2-1`** (`100 mm` wide × `523 mm` tall, rotated).
3. **Cut `Strip B` (`605 mm`):** Identical cuts → **`C1-2`** (`1800 × 605 mm`), **`S1-2`** (`424 × 550 mm`), and **`P2-2`** (`100 × 523 mm`, rotated). Leaves two clean `101 × 605 mm` end offcuts!

### Sheet 2 (16 mm, `2440 × 1220 mm`) — All 4 Fixed Shelves `C2-1/2, C3, C4`, Shelves `S1-3/4`, `DB2-1/2`
- **Utilization:** `91.2%` gross | **8 parts**
1. **Primary Rip:** Rip full length at **`605 mm`** → `Strip A` (`605 mm`) & `Strip B` (`610 mm`, trim `5 mm` to `605 mm`).
2. **Cut `Strip A` (`605 mm`):** Crosscut **`C2-1`** (`868 mm`), **`C2-2`** (`868 mm`), **`S1-3`** (`424 × 550 mm`), and **`DB2-1`** (`200 mm` wide × `368 mm` tall, rotated).
3. **Cut `Strip B` (`605 mm`):** Identical cuts → **`C3`** (`868 × 605 mm`), **`C4`** (`868 × 605 mm`), **`S1-4`** (`424 × 550 mm`), and **`DB2-2`** (`200 × 368 mm`, rotated).

### Sheet 3 (16 mm, `2440 × 1220 mm`) — Dividers `D1/D2`, `DM1-1/2`, `DB1-1`, Matched Doors `DR1-1/2`, Nailers `N1/N2`, `P2-3`
- **Utilization:** `87.1%` gross | **11 parts**
1. **Primary Rip:** Rip full length at **`605 mm`** → `Strip A` (`605 mm`) & `Strip B` (`610 mm`).
2. **Cut `Strip A` (`605 mm`):** Crosscut **`D1`** (`581 mm`), **`D2`** (`835 mm`), **`DM1-1` & `DM1-2`** (`368 mm` wide × `558 mm` tall, rotated), and **`DB1-1`** (`220 mm` wide × `368 mm` tall, rotated).
3. **Cut `Strip B` (`610 mm`):**
   - Sub-rip full length at **`446 mm`** → crosscut **`DR1-1`** (`1191 × 446 mm`) & **`DR1-2`** (`1191 × 446 mm`) in sequence for continuous vertical grain matching (`53 mm` spare length!).
   - From the remaining `159 mm` top strip: crosscut **`N1`** (`868 × 80 mm`), **`N2-1` & `N2-2`** (`426 × 70 mm`), and **`P2-3`** (`523 × 100 mm`, unrotated!).

### Sheet 4 (16 mm, `2440 × 1220 mm`) — Drawer Fronts `DF1/DF2`, Drawer Boxes `DS/DB/DM1`, Plinth `P1`
- **Utilization:** `84.2%` gross | **21 parts**
- Make **5 clean full-length rips** across the `1220 mm` sheet width (`368 + 5 + 290 + 5 + 220 + 5 + 200 + 5 + 100 = 1198 ≤ 1220 mm`, leaving `22 mm` spare!):
  1. **Rip 1 (`368 mm`):** Crosscut **`DM1-3` & `DM1-4`** (`558 × 368 mm`), **`DF1-1` & `DF1-2`** (`446 × 310 mm`, horizontal grain matched!), and **`DB1-2`** (`368 × 220 mm`).
  2. **Rip 2 (`290 mm`):** Crosscut **`DF2-1` & `DF2-2`** (`446 × 290 mm`, horizontal grain matched!), **`DB1-3` & `DB1-4`** (`368 × 220 mm`), and **`DB2-3` & `DB2-4`** (`368 × 200 mm`).
  3. **Rip 3 (`220 mm`):** Crosscut four consecutive `590 mm` pieces → **`DS1-1` through `DS1-4`** (`590 × 220 mm`).
  4. **Rip 4 (`200 mm`):** Crosscut four consecutive `590 mm` pieces → **`DS2-1` through `DS2-4`** (`590 × 200 mm`).
  5. **Rip 5 (`100 mm`):** Crosscut **`P1-1` & `P1-2`** (`900 × 100 mm`), leaving a `630 × 100 mm` spare strip (great for hinge-cup test bores!).

### Sheet 5 (4 mm, `2440 × 1220 mm`) — Surface-Mounted Back Panel `B1`
- **Utilization:** `54.1%` gross | **1 part**
1. **Rip:** Rip full length at **`896 mm`** (leaves a clean `2440 × 319 mm` spare strip).
2. **Crosscut:** Crosscut at **`1796 mm`** → **`B1`** (`1796 × 896 × 4 mm`), leaving a `639 × 896 mm` spare sheet.

---

## 4. Edge Prep Note (Edge Banding Skipped by Choice)

The user chose to **skip edge banding and lacquer**, letting the natural multi-ply birch edges show — simply ease and round all exposed toddler-zone edges (`DF1–DF2`, `DR1`, `C1–C4`, `S1`) to a smooth **`R2–3 mm` radius** with `180–220 grit` sandpaper. *(For reference, if edge banding is ever added later: exposed front/door/drawer edges total **`22.70 m`**, plus **`7.66 m`** optional drawer-box top edges = **`30.36 m`** net.)*

---

## 5. Sensitivity Analysis — Kerf, `607 mm` Rail Option & Variants (`2440 × 1220 mm`)

| Scenario (`2440 × 1220 mm` sheets) | `16 mm` Sheets | Gross Util. | Shop / Rail Notes |
| :--- | :---: | :---: | :--- |
| **LOCKED v3 (`1900×900×609`, `D_int = 605`, `5 mm` kerf, `0 mm` trim)** | **4 sheets** | **88.7%** | **Optimal!** `605 + 5 + 605 = 1215 ≤ 1220 mm`; saves 1 full sheet (`~262 ₪`) while keeping existing `600 mm` slides. |
| **3–4 mm saw blade → `D_int = 607 mm`** (`607 + 3 + 607 = 1217 ≤ 1220`) | **4 sheets** | **88.9%** | Gives `+2 mm` extra rear rail clearance if a soft-close damper needs `606–607 mm`, still on the exact same 4 sheets! |
| **Concealed undermount rails (`384 mm` inner W, `16 mm` bottoms)** | **4 sheets** | **89.2%** | Still fits cleanly on **4 sheets** even with `16 mm` drawer bottoms! |
| **6 removable `S1` shelves** (instead of 4) | 5 sheets | 74.1% | Adds `0.47 m²` of wide strips → spills onto a 5th sheet (`4` shelves is the 4-sheet sweet spot). |
| **Full `2000 × 1000 × 609 mm`**, 4 `S1` shelves | 5 sheets | 78.0% | `12.05 m² > 11.91 m²` gross of 4 sheets → `1900 × 900` is the exact threshold that saves a full sheet. |
