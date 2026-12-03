# 03 — Cutlist, Plywood Nesting & Shop Cutting Guide (v2)

> **Locked v2 Specification:** `2000 mm H × 1000 mm W × 624 mm carcass D` (`642 mm` overall depth incl. 16 mm overlay fronts + 2 mm bumpers)  
> **v2 Layout:** **4 split drawers** (2 per side, all 16 mm birch ply, `y = 100..803 mm`) + **2 matched-grain upper doors** (`1191 × 496 mm`) + **6 removable upper shelves** (`S1 = 474 × 565 mm`, 3 per bay on anti-tip Ø5 mm locking pins) + **fixed `C4` top penthouse bay** (`968 × 320 mm`)  
> **Sheet Stock:** `2400 × 1200 mm` birch plywood (face grain along `2400 mm` length)  
> **Saw Kerf & Edge Trim:** Verified strictly for **worst-case `5 mm` kerf** + **`5 mm` factory trim on all 4 edges** (usable `2390 × 1190 mm` = `10 mm` total margin per axis)  
> **Generated Assets:** [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## 1. Material Order & Nesting Summary

| Sheet Stock | Sheet Size | Qty to Order | Parts Cut | Net Part Area | Gross Sheet Area | Gross Utilization | Usable Utilization (`2390×1190`) | Total Waste (incl. Kerf + Trim) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **16 mm Birch Plywood** | `2400 × 1200 mm` | **5 sheets** | 48 pcs | `12.755 m²` | `14.400 m²` | **88.6%** | **89.7%** | **11.4%** (`1.645 m²`) |
| **4 mm Birch Plywood** *(Back)* | `2400 × 1200 mm` | **1 sheet** | 1 pc (`B1`) | `1.888 m²` | `2.880 m²` | **65.6%** | **66.4%** | **34.4%** (`0.992 m²`, 2 large reusable offcuts) |
| **Total Plywood** | — | **6 sheets** | **49 pcs** | `14.643 m²` | `17.280 m²` | **84.7%** | — | — |

### Per-Sheet Summary (Strict 5 mm Kerf, 5 mm Edge Trim All Around)

| Sheet | Stock | Primary Rip | Parts Count | Gross Util. | Usable Util. | Max X Used (`/ 2395`) | Max Y Used (`/ 1195`) | Key Contents |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Sheet 1** | 16 mm | **`620 mm`** | 4 pcs | 91.2% | 92.4% | `2392 mm` *(3 mm spare)* | `1126 mm` *(69 mm spare)* | `C1-1`, `S1-1`, `DR1-1`, `DR1-2` *(matched pair!)* |
| **Sheet 2** | 16 mm | **`620 mm`** | 8 pcs | 95.5% | 96.7% | `2384 mm` *(11 mm spare)* | `1195 mm` *(0 mm spare)* | `C1-2`, `S1-2..6`, `DB1-1..2` |
| **Sheet 3** | 16 mm | **`620 mm`** | 12 pcs | 91.7% | 92.9% | `2380 mm` *(15 mm spare)* | `1195 mm` *(0 mm spare)* | `C2-1..2`, `DM1-1`, `DS1-1..4`, `DB1-3..4`, `DB2-1..3` |
| **Sheet 4** | 16 mm | **`620 mm`** | 12 pcs | 85.8% | 86.9% | `2369 mm` *(26 mm spare)* | `1190 mm` *(5 mm spare)* | `C3`, `C4`, `DM1-2`, `DF1-1..2`, `DF2-1..2`, `P1-1..2`, `N1`, `N2-1..2` |
| **Sheet 5** | 16 mm | **`620 mm`** | 12 pcs | 78.6% | 79.5% | `2380 mm` *(15 mm spare)* | `1135 mm` *(60 mm spare)* | `D1`, `D2`, `DM1-3..4`, `DS2-1..4`, `DB2-4`, `P2-1..3` |
| **Sheet 6** | 4 mm | **`996 mm`** | 1 pc | 65.6% | 66.4% | `1901 mm` *(494 mm spare)* | `1001 mm` *(194 mm spare)* | `B1` (`1896 × 996 mm` surface-mounted back) |

> **Major Workshop Advantages of v2:**
> 1. **Identical `620 mm` Primary Rip on all 5 structural sheets:** Set your rip fence / track saw parallel guide to `620 mm` once and rip all 5 sheets into `Strip A` (`620 mm`) and `Strip B` (`565 mm`, or `575 mm` untrimmed).
> 2. **45 of 49 wooden parts are 100% unrotated (grain-aligned):** Even `DB1`, `DB2`, `P1`, `P2`, `N1`, and `N2` run unrotated along the face grain — only the 4 hidden inset drawer bottoms `DM1-1..4` are rotated 90°.
> 3. **All 6 removable shelves (`S1-1..6`) complete by Sheet 2**, and Sheet 5 leaves a generous `1967 × 205 mm` spare birch plywood offcut for shop jigs and hinge-boring test scraps.

---

## 2. Complete Verified Cutlist (49 Wooden Parts, 20 Part Codes)

All dimensions are in **mm** (`Length × Width`), where **Length** is the nominal grain-axis dimension.

### 16 mm Birch Plywood (48 Parts across Sheets 1–5)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet(s) | Exposed Edge Banding | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`C1`** | Outer Side Panels (L / R) | 2 | `1900` | `620` | Locked (Vert.) | Sh 1, Sh 2 | 1 × `1900` (front) | Full carcass height above plinth (`y=100..2000`) |
| **`C2`** | Top & Bottom Carcass Panels | 2 | `968` | `620` | Locked (Horiz.) | Sh 3 | 1 × `968` (front) | Fixed top & bottom diaphragms |
| **`C3`** | Fixed Mid-Shelf (Zone Divider) | 1 | `968` | `620` | Locked (Horiz.) | Sh 4 | 1 × `968` (front) | Fixed zone divider (`y=797..813`) |
| **`C4`** | Fixed Upper-Top Shelf (Penthouse) | 1 | `968` | `620` | Locked (Horiz.) | Sh 4 | 1 × `968` (front) | Center-supported by `D2`; forms `968×320` top bay |
| **`D1`** | Lower Center Vertical Divider | 1 | `681` | `620` | Locked (Vert.) | Sh 5 | 1 × `681` (front) | Splits lower drawer zone into two `476 mm` bays |
| **`D2`** | Upper Center Vertical Divider | 1 | `835` | `620` | Locked (Vert.) | Sh 5 | 1 × `835` (front) | Supports `C4`; eliminates upper shelf sag (`y=813..1648`) |
| **`S1`** | Removable Upper Shelves | 6 | `474` | `565` | Locked (Span) | Sh 1, Sh 2 | 1 × `474` (front) | 3 removable shelves per bay on `Ø5 mm` anti-tip pins |
| **`N1`** | Top Wall-Anchoring Nailer | 1 | `968` | `80` | Locked | Sh 4 | None | Flush rear under `C2` (`y=1904..1984`) |
| **`N2`** | Mid Wall-Anchoring Nailers | 2 | `476` | `70` | Locked | Sh 4 | None | Flush rear above `C3` (`y=813..883`) |
| **`P1`** | Plinth Front & Back Rails | 2 | `1000` | `100` | Locked | Sh 4 | None | `100 mm` tall plinth; front recessed `50 mm` |
| **`P2`** | Plinth Side & Center Stretchers | 3 | `538` | `100` | Flexible | Sh 5 | None | Flush with `C1` outer sides + centered under `D1` |
| **`DR1`** | Upper Doors (Full Overlay) | 2 | `1191` | `496` | Locked (Vert.) | Sh 1 | All 4 edges | `2×1191+5 = 2387 ≤ 2390 mm` → 1-strip matched pair! |
| **`DF1`** | Bottom Drawer Fronts (`370 mm`) | 2 | `496` | `370` | Locked (Horiz.) | Sh 4 | All 4 edges | Continuous horizontal grain across L/R pair |
| **`DF2`** | Upper Kid Drawer Fronts (`330 mm`) | 2 | `496` | `330` | Locked (Horiz.) | Sh 4 | All 4 edges | Continuous horizontal grain across L/R pair |
| **`DS1`** | Bottom Drawer Sides (`280 mm`) | 4 | `590` | `280` | Locked | Sh 3 | Opt. 1 × `590` (top) | All 4 cut from one `280 mm` strip |
| **`DB1`** | Bottom Drawer Sub-Front/Back (`280 mm`) | 4 | `418` | `280` | Flexible | Sh 2, Sh 3 | Opt. 1 × `418` (top) | Fits between `DS1` (`450 - 32 = 418 mm`) |
| **`DS2`** | Upper Kid Drawer Sides (`250 mm`) | 4 | `590` | `250` | Locked | Sh 5 | Opt. 1 × `590` (top) | All 4 cut from one `250 mm` strip |
| **`DB2`** | Upper Kid Drawer Sub-Front/Back (`250 mm`) | 4 | `418` | `250` | Flexible | Sh 3, Sh 5 | Opt. 1 × `418` (top) | Fits between `DS2` (`450 - 32 = 418 mm`) |
| **`DM1`** | Drawer Bottoms (16 mm Inset) | 4 | `558` | `418` | Flexible `(R)` | Sh 3, 4, 5 | None | Structural 16 mm inset bottom (`590 - 32 = 558 mm`) |

### 4 mm Birch Plywood (1 Part on Sheet 6)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`B1`** | Surface-Mounted Back Panel | 1 | `1896` | `996` | Locked (Vert.) | Sh 6 (4 mm) | Inset `2 mm` from outer carcass perimeter; glued + fastened to `C1–C4, D1–D2, N1–N2` |

---

## 3. Sheet-by-Sheet Shop Cutting Sequence (Rip First, Then Crosscut)

Refer visually to [`sheet-layouts.svg`](./sheet-layouts.svg). All coordinates assume a `5 mm` factory-edge clean-up trim on all 4 edges (usable `2390 × 1190 mm`) and strict `5 mm` saw kerf.

### Sheet 1 (16 mm) — Side `C1-1`, Matched Doors `DR1-1/2`, Shelf `S1-1`
- **Utilization:** `91.2%` gross (`92.4%` usable) | **4 parts**
1. **Factory Trim (optional):** Trim `5 mm` off edges to square sheet to `2390 × 1190 mm`.
2. **Primary Rip:** Rip full length at **`620 mm`** → `Strip A` (`620 mm`) & `Strip B` (`565 mm`).
3. **Cut `Strip A` (`620 mm`):** Crosscut **`C1-1`** at `1900 mm`; trim remaining `485 × 620 mm` end block to **`S1-1`** (`474 × 565 mm`, grain along `474 mm`).
4. **Cut `Strip B` (`565 mm`):** Rip full length to **`496 mm`** wide (leaves a clean `2390 × 64 mm` offcut strip), then crosscut **`DR1-1`** (`1191 × 496 mm`) and **`DR1-2`** (`1191 × 496 mm`) — keep in sequence for continuous vertical grain! *(Note: `1191 + 5 + 1191 = 2387 mm ≤ 2390 mm`, or `13 mm` spare if factory ends are untrimmed.)*

### Sheet 2 (16 mm) — Side `C1-2`, Removable Shelves `S1-2..6`, `DB1-1/2`
- **Utilization:** `95.5%` gross (`96.7%` usable) | **8 parts**
1. **Factory Trim (optional):** Square sheet to `2390 × 1190 mm`.
2. **Primary Rip:** Rip full length at **`620 mm`** → `Strip A` (`620 mm`) & `Strip B` (`565 mm`).
3. **Cut `Strip A` (`620 mm`):** Crosscut **`C1-2`** at `1900 mm`; trim end block to **`S1-2`** (`474 × 565 mm`).
4. **Cut `Strip B` (`565 mm`):** Crosscut four consecutive `474 mm` panels directly off the full `565 mm` strip → **`S1-3`, `S1-4`, `S1-5`, `S1-6`** (`474 × 565 mm`, zero width trim!). Sub-rip the remaining `474 × 565 mm` end block in half at `280 mm` (`280 + 5 + 280 = 565 mm`) and trim length to `418 mm` → **`DB1-1` & `DB1-2`** (`418 × 280 mm`).

### Sheet 3 (16 mm) — Top/Bottom `C2-1/2`, `DM1-1`, Tier 1 Sides `DS1-1..4`, `DB1-3/4`, `DB2-1..3`
- **Utilization:** `91.7%` gross (`92.9%` usable) | **12 parts**
1. **Factory Trim (optional):** Square sheet to `2390 × 1190 mm`.
2. **Primary Rip:** Rip full length at **`620 mm`** → `Strip A` (`620 mm`) & `Strip B` (`565 mm`).
3. **Cut `Strip A` (`620 mm`):** Crosscut **`C2-1`** & **`C2-2`** (`968 mm` each); trim remaining `444 × 620 mm` block to **`DM1-1`** (`418 × 558 mm`, rotated).
4. **Cut `Strip B` (`565 mm`):** Sub-rip full length in half at **`280 mm`**:
   - Lower `280 mm` strip: crosscut four consecutive `590 mm` pieces → **`DS1-1` through `DS1-4`** (`590 × 280 mm`).
   - Upper `280 mm` strip: crosscut five consecutive `418 mm` pieces → **`DB1-3` & `DB1-4`** (`418 × 280 mm`), then rip `30 mm` off the width of the last three → **`DB2-1`, `DB2-2`, `DB2-3`** (`418 × 250 mm`).

### Sheet 4 (16 mm) — Fixed Shelves `C3/C4`, `DM1-2`, Fronts `DF1/DF2`, Plinth `P1`, Nailers `N1/N2`
- **Utilization:** `85.8%` gross (`86.9%` usable) | **12 parts**
1. **Factory Trim (optional):** Square sheet to `2390 × 1190 mm`.
2. **Primary Rip:** Rip full length at **`620 mm`** → `Strip A` (`620 mm`) & `Strip B` (`565 mm`).
3. **Cut `Strip A` (`620 mm`):** Crosscut **`C3`** & **`C4`** (`968 mm` each); trim right block to **`DM1-2`** (`418 × 558 mm`, rotated).
4. **Cut `Strip B` (`565 mm`)** — three full-length sub-rips:
   - **Sub-rip 1 (`370 mm`):** Crosscut **`DF1-1` & `DF1-2`** (`496 × 370 mm`, horizontal grain matched!), then crosscut two `496 mm` pieces and rip `40 mm` off their width → **`DF2-1` & `DF2-2`** (`496 × 330 mm`, horizontal grain matched!).
   - **Sub-rip 2 (`100 mm`):** Crosscut **`P1-1` & `P1-2`** (`1000 × 100 mm`).
   - **Sub-rip 3 (`85 mm` remaining):** Crosscut **`N1`** (`968 × 80 mm`, trim `5 mm` width) + **`N2-1` & `N2-2`** (`476 × 70 mm`, trim `15 mm` width).

### Sheet 5 (16 mm) — Dividers `D1/D2`, `DM1-3/4`, Tier 2 Sides `DS2-1..4`, `DB2-4`, Plinth Stretchers `P2-1..3`
- **Utilization:** `78.6%` gross (`79.5%` usable) | **12 parts**
1. **Factory Trim (optional):** Square sheet to `2390 × 1190 mm`.
2. **Primary Rip:** Rip full length at **`620 mm`** → `Strip A` (`620 mm`) & `Strip B` (`565 mm`).
3. **Cut `Strip A` (`620 mm`):** Crosscut **`D1`** (`681 × 620 mm`) and **`D2`** (`835 × 620 mm`); from the remaining `864 × 620 mm` block, crosscut two `418 mm` pieces and trim to `558 mm` → **`DM1-3` & `DM1-4`** (`418 × 558 mm`, rotated).
4. **Cut `Strip B` (`565 mm`):**
   - **Sub-rip 1 (`250 mm`):** Crosscut four consecutive `590 mm` pieces → **`DS2-1` through `DS2-4`** (`590 × 250 mm`).
   - **Remaining `310 mm` top strip:** Crosscut `418 mm` off the left end and trim to `250 mm` → **`DB2-4`** (`418 × 250 mm`). Rip `100 mm` off the remaining `1967 × 310 mm` block and crosscut three `538 mm` stretchers → **`P2-1`, `P2-2`, `P2-3`** (`538 × 100 mm`, unrotated!). *(Leaves a clean **`1967 × 205 mm`** spare plywood board for shop jigs & hinge test bores!)*

### Sheet 6 (4 mm Birch Plywood) — Surface-Mounted Back Panel `B1`
- **Utilization:** `65.6%` gross (`66.4%` usable) | **1 part**
1. **Factory Trim (optional):** Square sheet to `2390 × 1190 mm`.
2. **Rip:** Rip full length at **`996 mm`** (leaves a `2390 × 189 mm` strip).
3. **Crosscut:** Crosscut at **`1896 mm`** → **`B1`** (`1896 × 996 × 4 mm`), leaving a `489 × 996 mm` spare panel.

---

## 4. Edge-Banding Estimate (Optional — Multi-Ply Birch Edges Can Also Stay Exposed)

| Category | Banded Edges | Exact Net Length |
| :--- | :--- | :---: |
| **Doors (`DR1` × 2)** | All 4 edges (`2 × (2×1191 + 2×496)`) | `6.748 m` |
| **Drawer Fronts (`DF1–DF2` × 4)** | All 4 edges (`2×1732 + 2×1652`) | `6.768 m` |
| **Carcass Front Edges (`C1–C4, D1–D2`)** | Front edges (`2×1900 + 4×968 + 681 + 835`) | `9.188 m` |
| **Removable Shelves (`S1` × 6)** | Front edge (`6 × 474`) | `2.844 m` |
| **Subtotal — All Visibly Exposed Edges** | — | **`25.55 m`** |
| **Optional — Drawer Box Top Edges (`DS1–2, DB1–2`)** | Top edge of all 4 boxes (`8×590 + 8×418`) | `8.06 m` |
| **Grand Total (Full Banding)** | — | **`33.61 m`** |
| **Recommended Purchase (+15% trim waste)** | — | **`30 m` (exposed only) or `40–50 m` roll (full)** |

---

## 5. Sensitivity Analysis — Kerf, Trim & Existing ~60 cm Rail Variants

Unlike v1 (6 drawers, `91.2%` packed), v2's 4-drawer geometry (`88.6%` gross, leaving spare offcuts on Sheet 5) absorbs **every common kerf, trim, and 600 mm rail variation cleanly on the exact same 5 × 16 mm sheets** (verified programmatically via [`optimize_cutlist.py`](./optimize_cutlist.py)):

| Scenario | 16 mm Sheets | Gross Util. | Notes / Shop Impact |
| :--- | :---: | :---: | :--- |
| **LOCKED v2 (`2000×1000×624`, 4 drw, 6 `S1`, `5 mm` kerf, `5 mm` trim)** | **5 sheets** | **88.6%** | Optimal! Identical `620 mm` primary rip on all 5 sheets + `10 mm` edge-trim margin built in. |
| Same locked v2 @ **`3 mm` kerf**, `5 mm` trim | **5 sheets** | **88.6%** | Gains `+6 to +12 mm` extra margin on multi-cut strips (e.g., `DR1` pair drops from `2387` to `2385 mm`; `4×590` drops to `2369 mm`). |
| Same locked v2 @ **`5 mm` kerf**, `0 mm` trim (square factory edges) | **5 sheets** | **88.6%** | Gains `+10 mm` extra margin in both X and Y on every sheet (`DR1` pair gets `13 mm` spare). |
| **Concealed undermount rails (`434 mm` inner W, `16 mm` bottoms)** | **5 sheets** | **89.1%** | **BIG v2 WIN:** Unlike v1 (which spilled to 6 sheets), v2 absorbs wider `434 mm` undermount drawer boxes right onto **5 sheets** even at strict `5 mm` kerf + `5 mm` trim! |
| **Drawer box `600 mm` length** (instead of `590 mm`, `0 mm` trim) | **5 sheets** | **88.8%** | Fits on **5 sheets** via general guillotine re-nesting (only 8 `DS*` sides instead of 12). |
| **Side depth `630 mm`** (`D_out = 634 mm`, `590` box, `0 mm` trim) | **5 sheets** | **89.2%** | Fits on **5 sheets** if 24" soft-close rails ever require `630 mm` `D_int`! |
