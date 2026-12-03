# 03 — Cutlist, Plywood Nesting & Shop Cutting Guide

> **Locked Specification:** `2000 mm H × 1000 mm W × 624 mm carcass D` (`642 mm` overall depth incl. 16 mm overlay fronts + 2 mm bumpers)  
> **Sheet Stock:** `2400 × 1200 mm` birch plywood (face grain along `2400 mm` length)  
> **Saw Kerf:** Verified strictly for **worst-case `5 mm` kerf** between every pair of adjacent cuts  
> **Factory Edge Trim:** Verified with **`5 mm` trim on all 4 edges** (usable sheet area `2390 × 1190 mm` = `10 mm` total trim margin per axis; if factory edges are clean and square, you gain an extra `10 mm` of breathing room on every sheet)  
> **Generated Assets:** [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## 1. Material Order & Nesting Summary

| Sheet Stock | Sheet Size | Qty to Order | Parts Cut | Net Part Area | Gross Sheet Area | Gross Utilization | Usable Utilization (`2390×1190`) | Total Waste (incl. Kerf + Trim) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **16 mm Birch Plywood** | `2400 × 1200 mm` | **5 sheets** | 58 pcs | `13.126 m²` | `14.400 m²` | **91.2%** | **92.3%** | **8.8%** (`1.274 m²`) |
| **4 mm Birch Plywood** *(Back)* | `2400 × 1200 mm` | **1 sheet** | 1 pc (`B1`) | `1.888 m²` | `2.880 m²` | **65.6%** | **66.4%** | **34.4%** (`0.992 m²`, 2 large reusable offcuts) |
| **Total Plywood** | — | **6 sheets** | **59 pcs** | `15.014 m²` | `17.280 m²` | **86.9%** | — | — |

### Per-Sheet Summary (Strict 5 mm Kerf, 5 mm Edge Trim All Around)

| Sheet | Stock | Primary Rip | Parts Count | Gross Util. | Usable Util. | Max X Used (`/ 2395`) | Max Y Used (`/ 1195`) | Key Contents |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Sheet 1** | 16 mm | **`620 mm`** | 5 pcs | 90.2% | 91.3% | `2384 mm` *(11 mm spare)* | `1126 mm` *(69 mm spare)* | `C1-1`, `S1-1`, `DR1-1`, `DR1-2`, `DB2-1` |
| **Sheet 2** | 16 mm | **`620 mm`** | 8 pcs | 94.2% | 95.4% | `2384 mm` *(11 mm spare)* | `1188 mm` *(7 mm spare)* | `C1-2`, `S1-2`, `DM1-1..5`, `DB1-1` |
| **Sheet 3** | 16 mm | **`620 mm`** | 11 pcs | 93.0% | 94.2% | `2383 mm` *(12 mm spare)* | `1195 mm` *(0 mm spare)* | `C2-1..2`, `DM1-6`, `S1-3..4`, `DF1-1..2`, `DB1-2..4`, `DB2-2` |
| **Sheet 4** | 16 mm | **`620 mm`** | 15 pcs | 89.0% | 90.1% | `2380 mm` *(15 mm spare)* | `1190 mm` *(5 mm spare)* | `C3`, `C4`, `DB2-3`, `DB3-1..2`, `DS3-1..4`, `DF2-1..2`, `DF3-1..2`, `P1-1..2` |
| **Sheet 5** | 16 mm | **`620 mm`** | 19 pcs | 89.4% | 90.5% | `2380 mm` *(15 mm spare)* | `1180 mm` *(15 mm spare)* | `D1`, `D2`, `DB2-4`, `DB3-3..4`, `P2-1..3`, `DS1-1..4`, `DS2-1..4`, `N1`, `N2-1..2` |
| **Sheet 6** | 4 mm | **`996 mm`** | 1 pc | 65.6% | 66.4% | `1901 mm` *(494 mm spare)* | `1001 mm` *(194 mm spare)* | `B1` (`1896 × 996 mm` surface-mounted back) |

> **Major Workshop Advantage:** **All five 16 mm structural sheets start with the exact same `620 mm` full-length primary rip.** Set your table saw rip fence or track saw parallel guides to `620 mm` once and break down all 5 sheets into a `620 mm` carcass strip (`Strip A`) and a `565 mm` companion strip (`Strip B`, or `575 mm` if factory edges are untrimmed). Every single cut in the plan is a **100% through-guillotine cut** (zero plunge/L-cuts).

---

## 2. Complete Verified Cutlist (59 Wooden Parts)

All dimensions are in **mm** (`Length × Width`), where **Length** is the nominal grain-axis dimension. Parts marked **Locked** maintain face-grain alignment along the `2400 mm` sheet length. Parts marked `(R)` are non-visible interior structural panels rotated 90° on the sheet for optimal nesting (16 mm multi-ply birch has cross-laminated plies with nearly isotropic stiffness).

### 16 mm Birch Plywood (58 Parts across Sheets 1–5)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet(s) | Exposed Edge Banding | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`C1`** | Outer Side Panels (L / R) | 2 | `1900` | `620` | Locked (Vert.) | Sh 1, Sh 2 | 1 × `1900` (front) | Full carcass height above plinth |
| **`C2`** | Top & Bottom Carcass Panels | 2 | `968` | `620` | Locked (Horiz.) | Sh 3 | 1 × `968` (front) | Butt-jointed between `C1` |
| **`C3`** | Fixed Mid-Shelf (Zone Divider) | 1 | `968` | `620` | Locked (Horiz.) | Sh 4 | 1 × `968` (front) | Separates kid drawers & upper doors (`y=920..936`) |
| **`C4`** | Fixed Upper-Top Shelf (Penthouse) | 1 | `968` | `620` | Locked (Horiz.) | Sh 4 | 1 × `968` (front) | Center-supported by `D2`; forms `320 mm` top bay |
| **`D1`** | Lower Center Vertical Divider | 1 | `804` | `620` | Locked (Vert.) | Sh 5 | 1 × `804` (front) | Creates two `476 mm` drawer bays |
| **`D2`** | Upper Center Vertical Divider | 1 | `712` | `620` | Locked (Vert.) | Sh 5 | 1 × `712` (front) | Eliminates shelf sag across upper main bay |
| **`S1`** | Upper Adjustable Shelves | 4 | `474` | `565` | Locked (Span) | Sh 1, 2, 3 | 1 × `474` (front) | Grain runs along `474 mm` span; 2 per upper bay |
| **`N1`** | Top Wall-Anchoring Nailer | 1 | `968` | `80` | Locked | Sh 5 | None | Rear flush under `C2` (`y=1904..1984`) |
| **`N2`** | Mid Wall-Anchoring Nailers | 2 | `476` | `70` | Locked | Sh 5 | None | Rear flush above `C3` (`y=936..1006`) |
| **`P1`** | Plinth Front & Back Rails | 2 | `1000` | `100` | Locked | Sh 4 | None *(visible face finished)* | `50 mm` recessed front toe-kick |
| **`P2`** | Plinth Side & Center Stretchers | 3 | `538` | `100` | Flexible `(R)` | Sh 5 | None | Hidden under carcass (`570 - 32 = 538 mm`) |
| **`DR1`** | Upper Doors (Full Overlay) | 2 | `1068` | `496` | Locked (Vert.) | Sh 1 | All 4 edges | Cut end-to-end on Sh 1 for matched grain |
| **`DF1`** | Bottom Drawer Fronts (`320 mm`) | 2 | `496` | `320` | Locked (Horiz.) | Sh 3 | All 4 edges | Cut side-by-side on Sh 3 for matched grain |
| **`DF2`** | Middle Drawer Fronts (`270 mm`) | 2 | `496` | `270` | Locked (Horiz.) | Sh 4 | All 4 edges | Cut side-by-side on Sh 4 for matched grain |
| **`DF3`** | Top Drawer Fronts (`230 mm`) | 2 | `496` | `230` | Locked (Horiz.) | Sh 4 | All 4 edges | Cut side-by-side on Sh 4 for matched grain |
| **`DS1`** | Bottom Drawer Sides (`240 mm`) | 4 | `590` | `240` | Locked | Sh 5 | Opt. 1 × `590` (top) | All 4 cut from one `240 mm` strip |
| **`DB1`** | Bottom Drawer Front/Back (`240 mm`) | 4 | `418` | `240` | Flexible | Sh 2 `(R)`, Sh 3 | Opt. 1 × `418` (top) | Fits between `DS1` (`450 - 32 = 418 mm`) |
| **`DS2`** | Middle Drawer Sides (`220 mm`) | 4 | `590` | `220` | Locked | Sh 5 | Opt. 1 × `590` (top) | All 4 cut from one `220 mm` strip |
| **`DB2`** | Middle Drawer Front/Back (`220 mm`) | 4 | `418` | `220` | Flexible | Sh 1 `(R)`, 3, 4, 5 | Opt. 1 × `418` (top) | Fits between `DS2` |
| **`DS3`** | Top Drawer Sides (`180 mm`) | 4 | `590` | `180` | Locked | Sh 4 | Opt. 1 × `590` (top) | All 4 cut from one `180 mm` strip |
| **`DB3`** | Top Drawer Front/Back (`180 mm`) | 4 | `418` | `180` | Flexible | Sh 4, Sh 5 | Opt. 1 × `418` (top) | Fits between `DS3` |
| **`DM1`** | Drawer Bottoms (16 mm Inset) | 6 | `558` | `418` | Flexible `(R)` | Sh 2, Sh 3 | None | Flush inset (`590 - 32 = 558 mm`); zero sag |

### 4 mm Birch Plywood (1 Part on Sheet 6)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`B1`** | Surface-Mounted Back Panel | 1 | `1896` | `996` | Locked (Vert.) | Sh 6 (4 mm) | Inset `2 mm` from outer carcass perimeter; glued + fastened to `C1–C4, D1–D2, N1–N2` |

---

## 3. Sheet-by-Sheet Shop Cutting Sequence (Rip First, Then Crosscut)

Refer visually to [`sheet-layouts.svg`](./sheet-layouts.svg). All coordinates below assume a `5 mm` factory-edge clean-up trim on all 4 edges (usable `2390 × 1190 mm`, origin `x=5, y=5`) and a **strict `5 mm` saw kerf** between cuts. Label every part with painter's tape and its code (`C1-1`, `DR1-1`, etc.) immediately as it comes off the saw.

### Sheet 1 (16 mm) — Outer Side `C1-1`, Doors `DR1-1/2`, Shelf `S1-1`, `DB2-1`
- **Utilization:** `90.2%` gross (`91.3%` usable) | **5 parts**
1. **Factory Trim (optional):** Trim `5 mm` off edges to square sheet to `2390 × 1190 mm`.
2. **Primary Rip:** Rip full length at **`620 mm`** → `Strip A` (`2390 × 620 mm`) and `Strip B` (`2390 × 565 mm`).
3. **Cut `Strip A` (`620 mm`):**
   - Crosscut at `1900 mm` → **`C1-1`** (`1900 × 620 mm`).
   - From the `485 × 620 mm` end offcut, crosscut to `474 mm` and rip to `565 mm` → **`S1-1`** (`474 × 565 mm`, grain running along the `474 mm` span).
4. **Cut `Strip B` (`565 mm`):**
   - Crosscut at `2141 mm` (`1068 + 5 + 1068`) to separate the door pair from the `244 × 565 mm` right end block.
   - Rip the `2141 × 565 mm` door blank to **`496 mm`** wide, then crosscut into **`DR1-1`** (`1068 × 496 mm`) and **`DR1-2`** (`1068 × 496 mm`) — keep in sequence for continuous vertical grain matching across the two doors!
   - Trim the `244 × 565 mm` right end block to **`DB2-1`** (`220 × 418 mm`, rotated).
- **Reusable Offcuts:** `2141 × 64 mm` (great for shop jigs/French cleats), `220 × 142 mm`, `474 × 50 mm`.

### Sheet 2 (16 mm) — Outer Side `C1-2`, Shelf `S1-2`, Drawer Bottoms `DM1-1..5`, `DB1-1`
- **Utilization:** `94.2%` gross (`95.4%` usable) | **8 parts**
1. **Factory Trim (optional):** Square sheet to `2390 × 1190 mm`.
2. **Primary Rip:** Rip full length at **`620 mm`** → `Strip A` (`620 mm`) and `Strip B` (`565 mm`).
3. **Cut `Strip A` (`620 mm`):**
   - Crosscut at `1900 mm` → **`C1-2`** (`1900 × 620 mm`).
   - Trim the `485 × 620 mm` end block to **`S1-2`** (`474 × 565 mm`).
4. **Cut `Strip B` (`565 mm`):**
   - Rip the first `2110 mm` (or full strip after crosscutting off the `275 mm` end) down by `7 mm` to **`558 mm`** wide.
   - Crosscut five consecutive `418 mm` pieces → **`DM1-1` through `DM1-5`** (`418 × 558 mm`, rotated).
   - Trim the remaining `275 × 565 mm` right block to **`DB1-1`** (`240 × 418 mm`, rotated).
- **Reusable Offcuts:** `240 × 142 mm`, `474 × 50 mm`.

### Sheet 3 (16 mm) — Top/Bottom `C2-1/2`, `DM1-6`, Shelves `S1-3/4`, Bottom Fronts `DF1-1/2`, `DB1-2..4`, `DB2-2`
- **Utilization:** `93.0%` gross (`94.2%` usable) | **11 parts**
1. **Factory Trim (optional):** Square sheet to `2390 × 1190 mm`.
2. **Primary Rip:** Rip full length at **`620 mm`** → `Strip A` (`620 mm`) and `Strip B` (`565 mm`).
3. **Cut `Strip A` (`620 mm`):**
   - Crosscut two identical `968 mm` panels → **`C2-1`** & **`C2-2`** (`968 × 620 mm`).
   - Trim the remaining `444 × 620 mm` right block to **`DM1-6`** (`418 × 558 mm`, rotated).
4. **Cut `Strip B` (`565 mm`):**
   - Crosscut two identical `474 mm` panels right off the full `565 mm` strip → **`S1-3`** & **`S1-4`** (`474 × 565 mm`, zero width trim needed!).
   - Sub-rip the remaining `1432 × 565 mm` right block at **`320 mm`** → lower sub-strip (`1432 × 320 mm`) and upper sub-strip (`1432 × 240 mm`).
   - From the `320 mm` sub-strip, crosscut **`DF1-1`** (`496 × 320 mm`) and **`DF1-2`** (`496 × 320 mm`) consecutively (horizontal grain matched!), then trim the remaining `430 × 320 mm` piece to **`DB1-2`** (`418 × 240 mm`).
   - From the `240 mm` sub-strip, crosscut **`DB1-3`** (`418 × 240 mm`), **`DB1-4`** (`418 × 240 mm`), and **`DB2-2`** (`418 mm`, then rip `20 mm` off to `220 mm`).
- **Reusable Offcuts:** `430 × 75 mm`, `163 × 240 mm`, `418 × 57 mm`.

### Sheet 4 (16 mm) — Fixed Shelves `C3/C4`, `DB2-3`, `DB3-1/2`, Top Drawer Sides `DS3`, Fronts `DF2/DF3`, Plinth `P1`
- **Utilization:** `89.0%` gross (`90.1%` usable) | **15 parts**
1. **Factory Trim (optional):** Square sheet to `2390 × 1190 mm`.
2. **Primary Rip:** Rip full length at **`620 mm`** → `Strip A` (`620 mm`) and `Strip B` (`565 mm`).
3. **Cut `Strip A` (`620 mm`):**
   - Crosscut two `968 mm` panels → **`C3`** & **`C4`** (`968 × 620 mm`).
   - Trim the remaining `444 × 620 mm` block to `418 mm` wide, then sub-rip into **`DB2-3`** (`418 × 220 mm`), **`DB3-1`** (`418 × 180 mm`), and **`DB3-2`** (`418 × 180 mm`).
4. **Cut `Strip B` (`565 mm`)** — three full-length sub-rips:
   - **Sub-rip 1 (`180 mm`):** Crosscut four consecutive `590 mm` pieces → **`DS3-1` through `DS3-4`** (`590 × 180 mm`).
   - **Sub-rip 2 (`270 mm`):** Crosscut **`DF2-1`** & **`DF2-2`** (`496 × 270 mm`, grain matched!), then crosscut two `496 mm` pieces and rip `40 mm` off their width → **`DF3-1`** & **`DF3-2`** (`496 × 230 mm`, grain matched!).
   - **Sub-rip 3 (`105 mm` remaining):** Rip to `100 mm`, then crosscut **`P1-1`** & **`P1-2`** (`1000 × 100 mm`).
- **Reusable Offcuts:** `386 × 270 mm`, `380 × 105 mm`.

### Sheet 5 (16 mm) — Dividers `D1/D2`, `DB2-4`, `DB3-3/4`, Plinth `P2`, Drawer Sides `DS1/DS2`, Wall Nailers `N1/N2`
- **Utilization:** `89.4%` gross (`90.5%` usable) | **19 parts**
1. **Factory Trim (optional):** Square sheet to `2390 × 1190 mm`.
2. **Primary Rip:** Rip full length at **`620 mm`** → `Strip A` (`620 mm`) and `Strip B` (`565 mm`).
3. **Cut `Strip A` (`620 mm`):**
   - Crosscut **`D1`** (`804 × 620 mm`) and **`D2`** (`712 × 620 mm`).
   - From the remaining `864 × 620 mm` block, crosscut a `418 mm` section and sub-rip into **`DB2-4`** (`418 × 220 mm`), **`DB3-3`** (`418 × 180 mm`), and **`DB3-4`** (`418 × 180 mm`).
   - From the remaining `441 × 620 mm` piece, rip three `100 mm` strips and crosscut each to `538 mm` → **`P2-1`, `P2-2`, `P2-3`** (`538 × 100 mm`, rotated).
4. **Cut `Strip B` (`565 mm`)** — three full-length sub-rips:
   - **Sub-rip 1 (`240 mm`):** Crosscut four consecutive `590 mm` pieces → **`DS1-1` through `DS1-4`** (`590 × 240 mm`).
   - **Sub-rip 2 (`220 mm`):** Crosscut four consecutive `590 mm` pieces → **`DS2-1` through `DS2-4`** (`590 × 220 mm`).
   - **Sub-rip 3 (`95 mm` remaining):** Crosscut at `968 mm` and rip to `80 mm` → **`N1`** (`968 × 80 mm`); rip the remaining `1417 × 95 mm` piece to `70 mm` and crosscut two `476 mm` pieces → **`N2-1` & `N2-2`** (`476 × 70 mm`).
- **Reusable Offcuts:** `455 × 95 mm`, `126 × 620 mm`, `310 × 77 mm`.

### Sheet 6 (4 mm Birch Plywood) — Surface-Mounted Back Panel `B1`
- **Utilization:** `65.6%` gross (`66.4%` usable) | **1 part**
1. **Factory Trim (optional):** Square sheet to `2390 × 1190 mm`.
2. **Rip:** Rip full length at **`996 mm`** (leaves a clean `2390 × 189 mm` strip).
3. **Crosscut:** Crosscut at **`1896 mm`** → **`B1`** (`1896 × 996 × 4 mm`), leaving a `489 × 996 mm` spare sheet.

---

## 4. Edge-Banding Estimate (Optional — Birch Multi-Ply Can Also Be Left Exposed)

High-grade Baltic/birch plywood edges look great simply sanded and rounded over (`R2 mm`) with clear child-safe finish. If you prefer iron-on or pre-glued **19–22 mm real birch veneer edge banding** to hide the plies:

| Category | Banded Edges | Exact Net Length |
| :--- | :--- | :---: |
| **Doors (`DR1` × 2)** | All 4 edges (`2 × (2×1068 + 2×496)`) | `6.256 m` |
| **Drawer Fronts (`DF1–DF3` × 6)** | All 4 edges (`2×1632 + 2×1532 + 2×1452`) | `9.232 m` |
| **Carcass Front Edges (`C1–C4, D1–D2`)** | Front edges (`2×1900 + 4×968 + 804 + 712`) | `9.188 m` |
| **Adjustable Shelves (`S1` × 4)** | Front edge (`4 × 474`) | `1.896 m` |
| **Subtotal — All Visibly Exposed Edges** | — | **`26.57 m`** |
| **Optional — Drawer Box Top Edges (`DS1–3, DB1–3`)** | Top edge of all 6 boxes (`12×590 + 12×418`) | `12.10 m` |
| **Grand Total (Full Banding)** | — | **`38.67 m`** |
| **Recommended Purchase (+15% trim waste)** | — | **`31 m` (exposed only) or one `50 m` roll (full)** |

---

## 5. Sensitivity Analysis — Kerf, Trim & Dimensional Tweaks

All sensitivity runs below were independently verified via [`optimize_cutlist.py`](./optimize_cutlist.py) with strict guillotine nesting, zero overlap, and grain locking on all visible parts and shelves:

| Scenario | 16 mm Sheets | Gross Util. | Notes / Shop Impact |
| :--- | :---: | :---: | :--- |
| **LOCKED v2 (`2000×1000×624`, `590` box, `5 mm` kerf, `5 mm` trim)** | **5 sheets** | **91.2%** | Optimal! Identical `620 mm` primary rip on all 5 sheets; `10 mm` edge-trim margin built in. |
| Same locked v2 @ **`3 mm` kerf**, `5 mm` trim | **5 sheets** | **91.2%** | Same 5 sheets, plus **`+6 to +12 mm` extra margin** on every multi-cut strip (e.g., `4×590` uses `2369 mm` instead of `2375 mm`; Sheet 3 Strip B drops from `1195` to `1191 mm`). |
| Same locked v2 @ **`5 mm` kerf**, `0 mm` trim (square factory edges) | **5 sheets** | **91.2%** | Gains **`+10 mm` extra margin** in both X and Y on every sheet (`Sheet 3` max Y drops to `1190/1200 mm`). |
| **Drawer box length `600 mm`** (instead of `590 mm`), `5 mm` kerf | **6 sheets** | 76.3% | **Breaks 5 sheets!** `4 × 600 + 3 × 5 = 2415 mm > 2400 mm` → only 3 drawer sides fit per strip, spilling ~7% onto a 6th sheet. |
| **Outer width `W = 1020 mm`**, `590` box, `5 mm` kerf, `5 mm` trim | **6 sheets** | 77.0% | `C2-1 + C2-2 + DM1-6` (`988+5+988+5+428 = 2414 mm`) overflows `2400 mm`, spilling onto a 6th sheet. |
| **Outer height `H = 2020 mm`**, `590` box, `5 mm` kerf, `5 mm` trim | **6 sheets** | 76.3% | Side `1920 + 5 + 474 = 2399 mm` exceeds `2390 mm` trimmed length (fits on 5 sheets only if `trim = 0 mm` and `kerf ≤ 5 mm` with `1 mm` margin!). |
| **Side depth `630 mm`** (`D_out = 634 mm`), `590` box, `5 mm` kerf | **6 sheets** | 76.5% | Companion strip shrinks to `1200 - 630 - 5 = 565 mm` untrimmed (`555 mm` trimmed) → pushes `S1`/`DM1`/`DF1+DB1` over 1200 mm. |

### What Changes Once You Measure Your Existing ~60 cm Rails?

Use the Rail Measurement Checklist in [`02-hardware-and-mechanisms.md`](./02-hardware-and-mechanisms.md) before making any drawer-box cuts (**you can safely cut all carcass panels `C1–C4`, `D1–D2`, `S1`, `P1–P2`, `N1–N2`, `DR1`, `DF1–DF3`, and `B1` right away — they stay identical for all standard 600 mm rails!**):

1. **If rails are 600 mm side-mount (`12.7 mm/side`) or Euro roller (`12.5 mm/side`):** Build **exact cutlist above** (`DS* = 590 mm`, `DB* = 418 mm`, `DM1 = 558 × 418 mm`). Zero changes!
2. **If rails are 600 mm concealed undermount (Blum Tandem/Movento or Hettich Quadro, `10 mm` total outer deduction → `466 mm` box outer width, `434 mm` inner width):**
   - `DS1–DS3` stay **`590 mm`** (exact factory `NL − 10 mm` length!).
   - `DB1–DB3` and `DM1` widen by `+16 mm` (`418 → 434 mm`). At `W = 1000 mm` with all-16 mm drawer bottoms, the wider `434 × 240 mm` `DB1` pieces no longer fit in the remaining 5-sheet pockets (`Sheet 2` leaves only `200 mm` after `5 × 434 + 4 × 5 = 2190 mm`, and `Sheet 3` right block needs `496 + 5 + 496 + 5 + 434 = 1436 mm > 1432 mm` usable @ `5 mm` trim), so keeping 16 mm bottoms spills onto a **6th 16 mm sheet** (`76.5%` gross util). To stay at **5 sheets of 16 mm ply** with concealed undermounts, choose either:
     - **(a) Separate `9–12 mm` birch ply drawer bottoms (`DM1 = 558 × 434 mm`, 1 sheet):** keeps 16 mm at **5 sheets (`81.7%` gross util)** and makes undermount locking-device installation lighter/easier, **OR**
     - **(b) Trim cabinet outer width to `W = 980 mm`** (`bay = 466 mm`, `drawer_inner_width = 424 mm`, `0 mm` edge trim): keeps all 58 16 mm parts (including 16 mm bottoms) on **5 sheets (`90.6%` gross util)** even at strict `5 mm` kerf.
3. **If rails are shorter (`550 mm` nominal):** Shorten `DS*` to `540 mm` and `DM1` to `508 × 418 mm` — **still 5 sheets** with even more margin.
4. **If rails are longer (`610 mm` / 24" imperial side-mount):** Keep `DS* = 590 mm` (or `595 mm`: `4 × 595 + 15 = 2395 mm` at `0 mm` trim, or `2389 mm` at `3 mm` kerf) inside the `620 mm` `D_int` — **still 5 sheets**!
