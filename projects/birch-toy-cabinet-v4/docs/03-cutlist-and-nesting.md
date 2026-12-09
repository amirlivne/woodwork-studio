# 03 — Cutlist, Plywood Nesting & Shop Cutting Guide (v4 — Full-Size 200×100 cm, 500 mm Rails, 4-Sheet Build)

> **Locked v4 Specification:** `2000 mm H × 1000 mm W × 524 mm carcass D` (`542 mm` overall depth incl. 16 mm overlay fronts + 2 mm bumpers)  
> **v4 Layout:** **4 split drawers** (2 per side, all 16 mm birch ply, `y = 100..803 mm`, sized for your existing **`500 mm` drawer rails** with `30 mm` rear margin inside `D_int = 520 mm`!) + **2 matched-grain upper doors** (`1191 × 496 mm`) + **4 removable upper shelves** (`S1 = 474 × 465 mm`, 2 per bay on `16× Ø5 mm` anti-tip locking pins) + **fixed `C4` top penthouse bay** (`968 × 320 mm`)  
> **Actual Sheet Stock:** **`2440 × 1220 mm`** birch plywood (`2.977 m²`/sheet; face grain along `2440 mm` length)  
> **Saw Kerf & Factory-Edge Trim:** Verified strictly for **worst-case `5 mm` kerf** AND **`5 mm` factory-edge trim on ALL 4 edges** (usable area `2430 × 1210 mm`). Even with full 4-edge trim and `5 mm` kerf, TWO `520 mm` carcass strips fit side-by-side (`520 + 5 + 520 = 1045 ≤ 1210 mm`) with `160 mm` left over for plinth rails!  
> **Generated Assets:** [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## 1. Material Order, Cost & Nesting Summary

| Sheet Stock (`2440 × 1220 mm`) | Qty to Order | Unit Price (ex-VAT / incl. 18% VAT) | Subtotal (incl. VAT) | Parts Cut | Net Part Area | Gross Sheet Area | Gross / Usable Util. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **16 mm Birch Plywood** | **4 sheets** | `180 ₪` / `212.4 ₪` | **`849.6 ₪`** | 46 pcs | `10.701 m²` | `11.907 m²` | **89.9% / 91.0%** |
| **4 mm Birch Plywood** *(Back)* | **1 sheet** | `100 ₪` / `118.0 ₪` | **`118.0 ₪`** | 1 pc (`B1`) | `1.888 m²` | `2.977 m²` | **63.4% / 64.2%** |
| **Total Plywood** | **5 sheets** | — | **`967.6 ₪`** *(~`968 ₪`)* | **47 pcs** | `12.589 m²` | `14.884 m²` | **84.6% / 85.7%** |

*(Restores the full **`200 × 100 cm`** target height & width of v1/v2 at the **`968 ₪`** 4-sheet price of v3 — saving **1 full `16 mm` sheet** = `212.4 ₪` wood + `~50 ₪` cutting vs v1/v2, while reusing your existing **`500 mm` rails** at `0 ₪` new slide cost!)*

### Per-Sheet Summary (Strict `5 mm` Kerf + `5 mm` Trim All Around → `2430 × 1210 mm` Usable)

| Sheet | Stock | Primary Rip(s) | Parts Count | Gross / Usable Util. | Max X Used (`/ 2435`) | Max Y Used (`/ 1215`) | Key Contents |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Sheet 1** | 16 mm | **2× `520 mm`** | 6 pcs | 87.9% / 89.0% | `2384 mm` *(51 mm spare)* | `1155 mm` *(60 mm spare)* | **Both sides** `C1-1/2`, `S1-1/2`, Plinth front/back `P1-1/2` |
| **Sheet 2** | 16 mm | **`520 mm`** | 13 pcs | 90.8% / 92.0% | `2427 mm` *(8 mm spare)* | `1185 mm` *(30 mm spare)* | `C2-1/2`, `S1-3`, **4× `DS1`**, **Matched `DF1/DF2`**, `DB1-1/2` |
| **Sheet 3** | 16 mm | **`520 mm`** | 9 pcs | 87.2% / 88.3% | `2425 mm` *(10 mm spare)* | `1131 mm` *(84 mm spare)* | `C3`, `C4`, `S1-4`, **Matched doors `DR1-1/2`**, `N1`, `N2-1/2`, `P2-1` |
| **Sheet 4** | 16 mm | **`520 mm`** | 18 pcs | 93.5% / 94.7% | `2422 mm` *(13 mm spare)* | `1203 mm` *(12 mm spare)* | `D1`, `D2`, `P2-2/3`, **4× `DS2`**, **All 4 `DM1`**, `DB1-3/4`, `DB2-1..4` |
| **Sheet 5** | 4 mm | **`996 mm`** | 1 pc | 63.4% / 64.2% | `1901 mm` *(534 mm spare)* | `1001 mm` *(214 mm spare)* | `B1` (`1896 × 996 mm` surface-mounted back) |

> **Major Workshop Advantage:** **ALL 4 structural `16 mm` sheets start with the EXACT SAME `520 mm` primary rip** (lock your panel saw or table saw fence ONCE at `520 mm` and rip all 4 sheets in one batch — Sheet 1 takes two `520 mm` rips!). Every single cut across all 5 sheets is a **100% through-guillotine cut** (zero plunge/L-cuts) with a mathematically verified minimum gap of `5 mm` everywhere.

---

## 2. Complete Verified Cutlist (47 Wooden Parts, 20 Part Codes)

All dimensions are in **mm** (`Length × Width`), where **Length** is the nominal grain-axis dimension.

### 16 mm Birch Plywood (46 Parts across Sheets 1–4)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet(s) | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`C1`** | Outer Side Panels (L / R) | 2 | `1900` | `520` | Locked (Vert.) | Sh 1 | Both outer sides cut side-by-side on Sheet 1 w/ 5 mm trim! |
| **`C2`** | Top & Bottom Carcass Panels | 2 | `968` | `520` | Locked (Horiz.) | Sh 2 | Fixed top (`y=1984..2000`) & bottom (`y=100..116`) |
| **`C3`** | Fixed Mid-Shelf (Zone Divider) | 1 | `968` | `520` | Locked (Horiz.) | Sh 3 | Fixed shelf separating drawers & doors (`y=797..813`) |
| **`C4`** | Fixed Upper-Top Shelf (Penthouse) | 1 | `968` | `520` | Locked (Horiz.) | Sh 3 | Center-supported by `D2`; forms `968×320 mm` top bay |
| **`D1`** | Lower Center Vertical Divider | 1 | `681` | `520` | Locked (Vert.) | Sh 4 | Splits lower drawer zone into two `476 mm` bays |
| **`D2`** | Upper Center Vertical Divider | 1 | `835` | `520` | Locked (Vert.) | Sh 4 | Supports `C4`; eliminates upper shelf sag (`y=813..1648`) |
| **`S1`** | Removable Upper Shelves | 4 | `474` | `465` | Locked (Span) | Sh 1, Sh 2, Sh 3 | 2 removable shelves per bay on `16× Ø5 mm` anti-tip pins |
| **`N1`** | Top Wall-Anchoring Nailer | 1 | `968` | `80` | Locked | Sh 3 | Flush rear under `C2` (`y=1904..1984`) |
| **`N2`** | Mid Wall-Anchoring Nailers | 2 | `476` | `70` | Locked | Sh 3 | Flush rear above `C3` (`y=813..883`) |
| **`P1`** | Plinth Front & Back Rails | 2 | `1000` | `100` | Locked | Sh 1 | `100 mm` tall plinth; front recessed `50 mm` |
| **`P2`** | Plinth Side & Center Stretchers | 3 | `438` | `100` | Flexible | Sh 3, Sh 4 | Flush with `C1` outer sides & centered under `D1` (`470−32`) |
| **`DR1`** | Upper Doors (Full Overlay) | 2 | `1191` | `496` | Locked (Vert.) | Sh 3 | `2×1191+5 = 2387 ≤ 2430 mm` → 1-strip matched vertical pair! |
| **`DF1`** | Bottom Drawer Fronts (`370 mm`) | 2 | `496` | `370` | Locked (Horiz.) | Sh 2 | Continuous horizontal grain across L/R pair (`y=100..470`) |
| **`DF2`** | Upper Kid Drawer Fronts (`330 mm`) | 2 | `496` | `330` | Locked (Horiz.) | Sh 2 | Continuous horizontal grain across L/R pair (`y=473..803`) |
| **`DS1`** | Bottom Drawer Sides (`280 mm`) | 4 | `490` | `280` | Locked | Sh 2 | `490 mm` box length for `500 mm` rails (`30 mm` rear gap) |
| **`DB1`** | Bottom Drawer Sub-Front/Back (`280 mm`) | 4 | `418` | `280` | Flexible | Sh 2, Sh 4 `(R)` | Fits between `DS1` (`450 − 32 = 418 mm`) |
| **`DS2`** | Upper Kid Drawer Sides (`250 mm`) | 4 | `490` | `250` | Locked | Sh 4 | `490 mm` box length for `500 mm` rails (`30 mm` rear gap) |
| **`DB2`** | Upper Kid Drawer Sub-Front/Back (`250 mm`) | 4 | `418` | `250` | Flexible | Sh 4 | Fits between `DS2` (`450 − 32 = 418 mm`) |
| **`DM1`** | Drawer Bottoms (16 mm Inset) | 4 | `458` | `418` | Flexible | Sh 4 | Structural 16 mm inset bottom (`490 − 32 = 458 mm`); zero sag |

### 4 mm Birch Plywood (1 Part on Sheet 5)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`B1`** | Surface-Mounted Back Panel | 1 | `1896` | `996` | Locked (Vert.) | Sh 5 (4 mm) | Inset `2 mm` from outer carcass perimeter; glued + fastened to `C1–C4, D1–D2, N1–N2` |

---

## 3. Sheet-by-Sheet Shop Cutting Sequence (Rip First, Then Crosscut)

Refer visually to [`sheet-layouts.svg`](./sheet-layouts.svg). Before cutting `DB1`, `DB2`, and `DM1`, **complete the 4-point `500 mm` rail pre-cut check** in `02-hardware-and-mechanisms.md` §1.2 (confirm side-mount thickness `12.7 mm`/side vs concealed undermount — see §5 below!).

### Sheet 1 (16 mm, `2440 × 1220 mm`) — Both Outer Sides `C1-1/2`, Shelves `S1-1/2`, Plinth `P1-1/2`
- **Utilization:** `87.9%` gross (`89.0%` usable) | **6 parts**
1. **Factory Edge Trim:** Trim `5 mm` off all 4 factory edges → clean `2430 × 1210 mm` sheet.
2. **Two Identical `520 mm` Primary Rips:** Rip two full-length **`520 mm`** strips (`Strip A`, `Strip B`) + a `160 mm` `Strip C`.
3. **Cut `Strip A` & `Strip B` (`520 mm` each):** Crosscut **`C1-1` & `C1-2`** (`1900 × 520 mm`), then crosscut **`S1-1` & `S1-2`** (`474 mm` long; rip `55 mm` off width to `465 mm`).
4. **Cut `Strip C` (`160 mm`):** Rip to **`100 mm`** wide and crosscut **`P1-1` & `P1-2`** (`1000 × 100 mm`), leaving a clean `425 × 100 mm` offcut (great for hinge-cup depth test bores!).

### Sheet 2 (16 mm, `2440 × 1220 mm`) — Top/Bottom `C2-1/2`, Shelf `S1-3`, 4× `DS1`, Matched `DF1/DF2`, `DB1-1/2`
- **Utilization:** `90.8%` gross (`92.0%` usable) | **13 parts**
1. **Factory Edge Trim:** Trim `5 mm` off all 4 factory edges → `2430 × 1210 mm`.
2. **Primary Rip:** Rip full length at **`520 mm`** → `Strip A` (`520 mm`) & `Strip B` (`685 mm`).
3. **Cut `Strip A` (`520 mm`):** Crosscut **`C2-1` & `C2-2`** (`968 × 520 mm`) and **`S1-3`** (`474 × 465 mm`, rip `55 mm` off width).
4. **Cut `Strip B` (`685 mm`):**
   - Sub-rip **`280 mm`** → crosscut **`DS1-1` through `DS1-4`** (`490 × 280 mm`) + **`DB1-1`** (`418 × 280 mm`).
   - Sub-rip **`370 mm`** → crosscut **`DF1-1` & `DF1-2`** (`496 × 370 mm`, continuous horizontal grain!) + **`DF2-1` & `DF2-2`** (`496 mm` long, trim `40 mm` off height to `330 mm`, continuous horizontal grain!) + **`DB1-2`** (`418 mm` long, trim to `280 mm`).

### Sheet 3 (16 mm, `2440 × 1220 mm`) — Fixed `C3/C4`, Shelf `S1-4`, Matched Doors `DR1-1/2`, Nailers `N1/N2`, `P2-1`
- **Utilization:** `87.2%` gross (`88.3%` usable) | **9 parts**
1. **Factory Edge Trim:** Trim `5 mm` off all 4 factory edges → `2430 × 1210 mm`.
2. **Primary Rip:** Rip full length at **`520 mm`** → `Strip A` (`520 mm`) & `Strip B` (`685 mm`).
3. **Cut `Strip A` (`520 mm`):** Crosscut **`C3` & `C4`** (`968 × 520 mm`) and **`S1-4`** (`474 × 465 mm`, rip `55 mm` off width).
4. **Cut `Strip B` (`685 mm`):**
   - Sub-rip **`496 mm`** → crosscut **`DR1-1` & `DR1-2`** (`1191 × 496 mm` matched vertical grain pair, `43 mm` spare length!).
   - From the remaining `184 mm` top strip: crosscut **`N1`** (`968 × 80 mm`), **`N2-1` & `N2-2`** (`476 × 70 mm`), and **`P2-1`** (`438 × 100 mm`).

### Sheet 4 (16 mm, `2440 × 1220 mm`) — Dividers `D1/D2`, `P2-2/3`, 4× `DS2`, All 4 `DM1`, `DB1-3/4`, `DB2-1..4`
- **Utilization:** `93.5%` gross (`94.7%` usable) | **18 parts**
1. **Factory Edge Trim:** Trim `5 mm` off all 4 factory edges → `2430 × 1210 mm`.
2. **Primary Rip:** Rip full length at **`520 mm`** → `Strip A` (`520 mm`) & `Strip B` (`685 mm`).
3. **Cut `Strip A` (`520 mm`):** Crosscut **`D1`** (`681 × 520 mm`) & **`D2`** (`835 × 520 mm`). Sub-rip the remaining `904 × 520 mm` block at **`250 mm`** → **`DB2-1` & `DB2-2`** (`418 × 250 mm`) on the lower half, and **`DB2-3`** (`418 × 250 mm`) + **`P2-2` & `P2-3`** (`438 × 100 mm` stacked) on the upper half.
4. **Cut `Strip B` (`685 mm`):**
   - Sub-rip **`250 mm`** → crosscut **`DS2-1` through `DS2-4`** (`490 × 250 mm`) + **`DB2-4`** (`418 × 250 mm`).
   - Trim remaining strip to **`418 mm`** → crosscut all four drawer bottoms **`DM1-1` through `DM1-4`** (`458 × 418 mm`) + **`DB1-3` & `DB1-4`** (`280 × 418 mm`, rotated).

### Sheet 5 (4 mm, `2440 × 1220 mm`) — Surface-Mounted Back Panel `B1`
- **Utilization:** `63.4%` gross (`64.2%` usable) | **1 part**
1. **Optional Factory Edge Trim:** Trim `5 mm` off all 4 factory edges → `2430 × 1210 mm`.
2. **Rip:** Rip full length at **`996 mm`** (leaves a clean `2430 × 209 mm` spare strip).
3. **Crosscut:** Crosscut at **`1896 mm`** → **`B1`** (`1896 × 996 × 4 mm`), leaving a `529 × 996 mm` spare sheet.

---

## 4. Edge Prep Note (Edge Banding Skipped by Choice)

The user chose to **skip edge banding and lacquer**, letting the natural multi-ply birch edges show — simply ease and round all exposed toddler-zone edges (`DF1–DF2`, `DR1`, `C1–C4`, `S1`) to a smooth **`R2–3 mm` radius** with `180–220 grit` sandpaper. *(For reference, if edge banding is ever added later: exposed front/door/drawer edges total **`24.60 m`**, plus **`7.26 m`** optional drawer-box top edges = **`31.86 m`** net.)*

---

## 5. Sensitivity Analysis — Kerf, Trim, Rail Type & Shelf Count (`2440 × 1220 mm`)

| Scenario (`2440 × 1220 mm` sheets) | `16 mm` Sheets | Gross Util. | Shop / Rail Notes |
| :--- | :---: | :---: | :--- |
| **LOCKED v4 (`2000×1000×524`, `500 mm` rails, `4 S1`, `5 mm` kerf + `5 mm` trim)** | **4 sheets** | **89.9%** | `968 ₪` total; all 4 sheets start with identical `520 mm` rip! |
| Same @ **`3 mm` kerf**, `5 mm` trim | **4 sheets** | 89.9% | Adds `+6..12 mm` extra length margin on Sheets 2–4 |
| Same @ **`5 mm` kerf**, `0 mm` trim (square factory edges) | **4 sheets** | 89.9% | Adds `+10 mm` extra length & width margin on every sheet |
| **Concealed undermount `500 mm` rails** (`434 mm` inner W), `5 mm` kerf, **`0 mm` trim** | **4 sheets** | **90.4%** | **STILL fits on 4 sheets** if factory edges are kept square (`2438 ≤ 2440 mm` on Sh 2, `1214 ≤ 1220 mm` on Sh 4)! |
| Concealed undermount `500 mm` rails (`434 mm` inner W), `5 mm` kerf + `5 mm` trim | 5 sheets | 72.3% | Exceeds `2430 × 1210` trimmed envelope by `8 mm` X / `4 mm` Y (use `0 mm` trim or `3 mm` kerf to stay on 4 sheets!) |
| **6 removable `S1` shelves** (instead of 4), `5 mm` kerf + `5 mm` trim | 5 sheets | 74.9% | Adding 2× `S1` pushes net area to `11.142 m²` > `~11.06 m²` 4-sheet packable ceiling (spills onto Sheet 5, `+$212 ₪`) |
