# 03 — Cutlist, Plywood Nesting & Shop Cutting Guide (v4 — Full-Size 200×100 cm, 500 mm Rails, 6 mm Cut Budget & Kia Sportage 14-Cut Build)

> **Locked v4 Specification:** `2000 mm H × 1000 mm W × 524 mm carcass D` (`542 mm` overall depth incl. 16 mm overlay fronts + 2 mm reveal, **excluding pulls**)  
> **v4 Layout:** **4 split drawers** (2 per side, all 16 mm birch ply, `y = 100..803 mm`, sized for your existing **`500 mm × 13 mm/side` drawer rails** with `30–32 mm` rear box clearance inside `D_int = 520 mm`; **`DB1`, `DB2`, `DM1` cut LAST** to measured bay width!) + **2 matched-grain upper doors** (`1191 × 496 mm`, mandatory magnetic child locks) + **4 removable upper shelves** (`S1 = 473 × 465 mm` nominal, **buy pins first & cut LAST**, default bottoms **`y = 1091 / 1379 mm`** on the 32 mm grid) + **fixed `C4` top penthouse bay** (`968 × 320 mm`) + **2-piece split `4 mm` back** (`B1a = 711 × 996 mm` + `B1b = 1185 × 996 mm` meeting cleanly on **fixed mid-shelf `C3` top face `y = 813 mm`**!)  
> **Actual Sheet Stock:** **`2440 × 1220 mm`** birch plywood (`2.977 m²`/sheet; face grain along `2440 mm` length)  
> **Cut Allowance & Edge Rule (Explicit):** Every single cut — **both the 14 lumberyard rough cuts AND every home cut** — budgets **`6.0 mm` per cut (`3 mm` saw blade + `3 mm` safety allowance)**, plus **`5 mm` factory-edge trim** on all 4 outer sheet edges (usable area `2430 × 1210 mm`). **Lumberyard rough-cut edges are used as reference edges** (do NOT budget extra home clean-up cuts on tight rough edges such as Sheet 2 `2C`/`2D`, which hold `+3/+2 mm` spare at `6 mm/cut`!).  
> **Transport-Ready Breakdown:** Every sheet breaks down at the lumberyard with **ONLY 2–3 straight cuts (`14` cuts total across all 5 sheets)** so ALL **18 transport chunks** fit cleanly inside a **2021 Kia Sportage (rear seats folded)**!  
> **Generated Assets:** [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## 1. Material Order, Cost & Nesting Summary

| Sheet Stock (`2440 × 1220 mm`) | Qty to Order | Unit Price (ex-VAT / incl. 18% VAT) | Subtotal (incl. VAT) | Parts Cut | Net Part Area | Gross Sheet Area | Gross / Usable Util. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **16 mm Birch Plywood** | **4 sheets** | `180 ₪` / `212.4 ₪` | **`849.6 ₪`** | 46 pcs | `10.696 m²` | `11.907 m²` | **89.8% / 90.9%** |
| **4 mm Birch Plywood** *(2-pc Back)* | **1 sheet** | `100 ₪` / `118.0 ₪` | **`118.0 ₪`** | 2 pcs (`B1a/B1b`) | `1.888 m²` | `2.977 m²` | **63.4% / 64.2%** |
| **Total Plywood** | **5 sheets** | — | **`967.6 ₪`** *(~`968 ₪`)* | **48 pcs** | `12.584 m²` | `14.884 m²` | **84.5% / 85.7%** |

*(Restores the full **`200 × 100 cm`** target height & width of v1/v2 at the **`968 ₪`** 4-sheet price of v3 — saving **1 full `16 mm` sheet** = `212.4 ₪` wood + cutting vs v1/v2, while reusing your existing **`500 mm × 13 mm` rails** at `0 ₪` new slide cost!)*

---

## 2. Lumberyard 14-Cut Rough Breakdown Card (Kia Sportage 2021 Transport)

Hand this table directly to the lumberyard panel-saw operator (**only 2–3 straight cuts per sheet = 14 cuts total**, mathematically verified at **`6.0 mm` per cut** on BOTH lumberyard and home cuts + `5 mm` outer factory trim). Dashed amber lines on [`sheet-layouts.svg`](./sheet-layouts.svg) show each cut visually.

> **Important Reference-Edge Rule:** Treat the straight lumberyard panel-saw edges as your clean **reference edges** when finish-cutting at home (trim `5 mm` off the factory outer sheet edges only, not off the lumberyard rough edges, unless a chunk has large extra margin). Every single one of the **18 transport chunks** keeps **`≥ +2 mm` spare margin** even at `6.0 mm` per cut (`+3..20+ mm` on 17 of 18 chunks)! *(Note: asking the lumberyard to trim the factory edge and finish-rip to exact `52.0 cm` adds a 4th cut per sheet and only adds `+5 mm` to Strip B on Sheet 4 — stick to the 3 rough cuts below!)*

| Sheet | Stock | Cuts | Lumberyard Cut Sequence (`6 mm` Cut Budget) | Resulting Chunks (`cm`) & Min Home Margin (`@ 6 mm/cut`) | Kia Sportage 2021 Fit |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **Sh 1** | 16 mm | **3** | **1.** Full crosscut @ **`193.0 cm`** → `1D`<br>**2.** Rip `193 cm` block @ **`53.5 cm`** → `1A`<br>**3.** Rip remainder @ **`53.5 cm`** *(y=`107.6 cm`)* → `1B`, `1C` | `1A`: `193.0 × 53.5` (`C1-1`, `+25L/+10W`)<br>`1B`: `193.0 × 53.5` (`C1-2`, `+25L/+15W`)<br>`1C`: `193.0 × 13.8` (`N1, N2-1, P2-1`, `+31L/+33W`)<br>`1D`: `122.0 × 50.4` (`S1-1/2, N2-2`, `+23W/+198H`) | `1A/1B/1C`: **Passenger side** (`4.8 cm` thick stack!)<br>`1D`: **FLAT in trunk** |
| **Sh 2** | 16 mm | **3** | **1.** Full rip @ **`53.5 cm`** → Strip A + Strip B<br>**2.** Crosscut Strip A @ **`97.8 cm`** → `2A`, `2B`<br>**3.** Crosscut Strip B @ **`100.6 cm`** → `2C`, `2D` | `2A`: `97.8 × 53.5` (`C2-1`, `+5L/+10W`)<br>`2B`: `145.6 × 53.5` (`C2-2, S1-3`, `+4L/+10W`)<br>`2C`: `100.6 × 67.9` (`DS1-1/2, DF1-1/2`, `+3L/+18W`)<br>`2D`: `142.8 × 67.9` (`DS1-3/4, DF2-1/2, DB1-1/2`, `+2L/+18W`) | **All 4 FLAT in trunk** (`≤ 145.6 × 67.9 cm`) |
| **Sh 3** | 16 mm | **3** | **1.** Full rip @ **`53.5 cm`** → Strip A + Strip B<br>**2.** Crosscut Strip A @ **`97.8 cm`** → `3A`, `3B`<br>**3.** Crosscut Strip B @ **`121.7 cm`** → `3C`, `3D` | `3A`: `97.8 × 53.5` (`C3`, `+5L/+10W`)<br>`3B`: `145.6 × 53.5` (`C4, S1-4`, `+4L/+10W`)<br>`3C`: `121.7 × 67.9` (`DR1-1, P1-1`, `+21L/+72W`)<br>`3D`: `121.7 × 67.9` (`DR1-2, P1-2`, `+21L/+72W`) | **All 4 FLAT in trunk** (`≤ 145.6 × 67.9 cm`, `+21 mm` door margin!) |
| **Sh 4** | 16 mm | **3** | **1.** Full rip @ **`53.0 cm`** → Strip A + Strip B<br>**2.** Crosscut Strip A @ **`154.5 cm`** → `4A`, `4B`<br>**3.** Crosscut Strip B @ **`93.1 cm`** → `4C`, `4D` | `4A`: `154.5 × 53.0` (`D1, D2`, `+18L/+5W`)<br>`4B`: `88.9 × 53.0` (`P2-2/3, DB2-1..3`, `+23L/+19W`)<br>`4C`: `93.1 × 68.4` (`DS2-1, DB2-4, DM1-1/2`, `+4L/+6W`)<br>`4D`: `150.3 × 68.4` (`DS2-2..4, DM1-3/4, DB1-3/4`, `+4L/+6W`) | **All 4 FLAT in trunk** (`≤ 154.5 × 68.4 cm`) |
| **Sh 5** | 4 mm | **2** | **1.** Full rip @ **`101.0 cm`** *(discard `20.4 cm` scrap strip)*<br>**2.** Crosscut @ **`121.0 cm`** → `5A`, `5B` | `5A`: `121.0 × 101.0` (`B1b` `1185×996`, `+20L/+9W`)<br>`5B`: `122.4 × 101.0` (`B1a` `711×996`, `+508L/+9W`) | **Both FLAT in trunk** (`≤ 122.4 × 101.0 cm`) |

**Total Cargo Load (18 Transport Chunks):** **15 flat chunks** behind the normal front seats (`≤ 154.5 × 101.0 cm`, single-stack height only **`21.6 cm`** vs `73 cm` tailgate!) + **only 3 narrow strips** (`193 × 53.5/13.8 cm`, **`4.8 cm`** thick) riding safely along the passenger side with the front passenger seat slid forward *(plus one `244 × 20.4 cm` 4 mm scrap strip on Sheet 5 — leave at the lumberyard or snap in half)*.

### Per-Sheet Utilization Summary (`2440 × 1220 mm`, Strict `6 mm` Cut Budget + `5 mm` Outer Trim)

| Sheet | Stock | Rough Cuts | Parts Count | Gross / Usable Util. | Max X Used (`/ 2435`) | Max Y Used (`/ 1215`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Sheet 1** | 16 mm | 3 | 8 pcs | 87.5% / 88.6% | `2412 mm` *(23 mm spare)* | `1182 mm` *(33 mm spare)* |
| **Sheet 2** | 16 mm | 3 | 13 pcs | 90.8% / 91.9% | `2433 mm` *(2 mm spare)* | `1197 mm` *(18 mm spare)* |
| **Sheet 3** | 16 mm | 3 | 7 pcs | 87.6% / 88.7% | `2431 mm` *(4 mm spare)* | `1143 mm` *(72 mm spare)* |
| **Sheet 4** | 16 mm | 3 | 18 pcs | 93.4% / 94.6% | `2431 mm` *(4 mm spare)* | `1209 mm` *(6 mm spare)* |
| **Sheet 5** | 4 mm | 2 | 2 pcs | 63.4% / 64.2% | `1927 mm` *(508 mm spare)* | `1001 mm` *(214 mm spare)* |

---

## 3. Complete Verified Cutlist (48 Wooden Parts, 21 Part Codes)

All dimensions are in **mm** (`Length × Width`), where **Length** is the nominal grain-axis dimension.

> **CRITICAL "CUT LAST" RULE (Real Birch Ply `15.5–15.8 mm` & `13 mm` Rails):**  
> Do **NOT** cut **`DB1`, `DB2`, `DM1`, `S1`**, or **`B1a`** until the main carcass (`C1–C4`, `D1–D2`, `N1–N2`) is assembled, squared, and anchored! Measure each finished bay (front & back, at both slide heights) and your actual plywood thickness `t_measured` with calipers:
> - **Drawer ends & bottom width (`DB1`, `DB2`, `DM1` width):** `W_bay_min − 26.5 − 2 × t_measured` *(nominal **`417 mm`** at `16.0 mm` ply; `~418.5 mm` at `15.6 mm` ply — guarantees `0.5 mm` running clearance on `13 mm` rails instead of zero-clearance binding!)*
> - **Drawer bottom length (`DM1` length):** `DS_length − 2 × t_measured` *(nominal `458 mm`)*
> - **Removable shelves (`S1` length):** Buy your `Ø5 mm` locking pins FIRST! Cut `W_bay_min − 3 mm` (`~473 mm`) for spoon / underside-peg locking pins, or `W_bay_min − 4..6 mm` per datasheet for wrap-around spring clips.
> - **Lower back (`B1a` height):** Measure actual `C3` top face height minus `102 mm` *(nominal **`711 mm`**)*.

### 16 mm Birch Plywood (46 Parts across Sheets 1–4)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet / Chunk | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`C1`** | Outer Side Panel (L / R) | 2 | `1900` | `520` | Locked (Vert.) | Sh 1 (`1A`, `1B`) | Both outer sides on Sheet 1 (`+25 mm` L margin!) |
| **`C2`** | Top / Bottom Carcass Panel | 2 | `968` | `520` | Locked (Horiz.) | Sh 2 (`2A`, `2B`) | Fixed top (`y=1984..2000`) & bottom (`y=100..116`) |
| **`C3`** | Fixed Mid Shelf (Zone Divider) | 1 | `968` | `520` | Locked (Horiz.) | Sh 3 (`3A`) | Separates drawers & doors (`y=797..813`); top face = `B1a/B1b` seam |
| **`C4`** | Fixed Top Shelf (Penthouse Floor) | 1 | `968` | `520` | Locked (Horiz.) | Sh 3 (`3B`) | Center-supported by `D2`; forms `968×320 mm` top bay |
| **`D1`** | Lower Center Divider | 1 | `681` | `520` | Locked (Vert.) | Sh 4 (`4A`) | Splits lower drawer zone into two `476 mm` bays |
| **`D2`** | Upper Center Divider | 1 | `835` | `520` | Locked (Vert.) | Sh 4 (`4A`) | Supports `C4`; eliminates upper shelf sag (`y=813..1648`) |
| **`S1`** | Removable Shelf *(CUT LAST)* | 4 | `473`* | `465` | Locked (Span) | Sh 1 (`1D`), Sh 2 (`2B`), Sh 3 (`3B`) | **CUT LAST** (`W_bay − 3` nominal); default bottoms **`y = 1091 / 1379`** |
| **`N1`** | Top Wall Nailer | 1 | `968` | `80` | Locked | Sh 1 (`1C`) | Flush rear under `C2` (`y=1904..1984`); anchors within `~100 mm` of `C1` |
| **`N2`** | Mid Wall Nailer | 2 | `476` | `70` | Locked | Sh 1 (`1C`, `1D`) | Flush rear above `C3` (`y=813..883`); carries lower screws of `B1b`! |
| **`P1`** | Plinth Front / Back Rail | 2 | `1000` | `100` | Locked | Sh 3 (`3C`, `3D`) | `100 mm` tall plinth; front recessed `50 mm` |
| **`P2`** | Plinth Side / Center Brace | 3 | `438` | `100` | Flexible | Sh 1 (`1C`), Sh 4 (`4B`) | Flush with `C1` outer sides & centered under `D1` (`470−32`) |
| **`DR1`** | Upper Door (Full Overlay) | 2 | `1191` | `496` | Locked (Vert.) | Sh 3 (`3C`, `3D`) | Vertical grain matched across Sheet 3 center seam (`+21 mm` margin!) |
| **`DF1`** | Bottom Drawer Front (`370 mm`) | 2 | `496` | `370` | Locked (Horiz.) | Sh 2 (`2C`) | Continuous horizontal grain across L/R pair (`y=100..470`); `Ø4×25` screws |
| **`DF2`** | Upper Drawer Front (`330 mm`) | 2 | `496` | `330` | Locked (Horiz.) | Sh 2 (`2D`) | Continuous horizontal grain across L/R pair (`y=473..803`); `Ø4×25` screws |
| **`DS1`** | Bottom Drawer Side (`280 mm`) | 4 | `490` | `280` | Locked | Sh 2 (`2C`, `2D`) | `490 mm` box length for `500 mm` rails (`30–32 mm` rear gap; rear screw hole `≤475 mm`!) |
| **`DB1`** | Bottom Drawer End *(CUT LAST)* | 4 | `417`* | `280` | Flexible | Sh 2 (`2D`), Sh 4 (`4D` rot.) | **CUT LAST**: `W_bay_min − 26.5 − 2×t_measured` |
| **`DS2`** | Upper Drawer Side (`250 mm`) | 4 | `490` | `250` | Locked | Sh 4 (`4C`, `4D`) | `490 mm` box length for `500 mm` rails (`30–32 mm` rear gap; rear screw hole `≤475 mm`!) |
| **`DB2`** | Upper Drawer End *(CUT LAST)* | 4 | `417`* | `250` | Flexible | Sh 4 (`4B`, `4C`) | **CUT LAST**: `W_bay_min − 26.5 − 2×t_measured` |
| **`DM1`** | Drawer Bottom *(CUT LAST)* | 4 | `458`* | `417`* | Flexible | Sh 4 (`4C`, `4D`) | **CUT LAST**: match measured `DB` width & `DS − 2×t_measured` |

### 4 mm Birch Plywood (2 Parts on Sheet 5 — Seam at Fixed Mid-Shelf `C3` Top Face `y = 813 mm`)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet / Chunk | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`B1a`** | Lower Back Panel (`4 mm`, *CUT LAST*) | 1 | `711`* | `996` | Locked (Vert.) | Sh 5 (`5B`) | Covers `y = 102..813 mm` (cut to measured `C3_top − 102`); screws cleanly into `C3` center (`y ≈ 805`)! |
| **`B1b`** | Upper Back Panel (`4 mm`) | 1 | `1185` | `996` | Locked (Vert.) | Sh 5 (`5A`) | Covers `y = 813..1998 mm` (`711+1185=1896 mm`); screws into `N2` (`y ≈ 845`) + `D2` + perimeter! |

---

## 4. Home Finish-Cutting Sequence (From Your 18 Transport Chunks)

Before cutting `DB1`, `DB2`, and `DM1`, **complete the `500 mm × 13 mm/side` rail pre-cut check** in `02-hardware-and-mechanisms.md` §1.3 (confirm real thickness, rear screw hole `≤475 mm`, and `D1` hole stagger pattern!).

- **Stage A — Cut Carcass, Plinth & Nailers FIRST (then assemble, square & wall-anchor!):**
  - **Sheet 1 (`1A`, `1B`, `1C`, plus `N2-2` from `1D`):**
    1. `1A` & `1B` (`193.0 × 53.5 cm`): Reference off the lumberyard rip edge, trim `5 mm` factory edge, and finish-cut **`C1-1` & `C1-2`** (`1900 × 520 mm`).
    2. `1C` (`193.0 × 13.8 cm`): Cut **`N1`** (`968 × 80`), **`N2-1`** (`476 × 70`), and **`P2-1`** (`438 × 100`).
    3. `1D` (`50.4 × 122.0 cm`): Cut **`N2-2`** (`476 × 70 mm`) now; **hold `S1-1` & `S1-2` to Stage B** (save the `499 × 198 mm` spare offcut for Ø35 mm hinge-cup depth test bores!).
  - **Sheet 2 (`2A`, `2B` carcass only):**
    1. `2A` (`97.8 × 53.5 cm`) & `2B` (`145.6 × 53.5 cm`): Trim to `520 mm` wide and cut **`C2-1`** (`968`) and **`C2-2`** (`968`); **hold `S1-3` offcut to Stage B**.
  - **Sheet 3 (`3A`, `3B` carcass + `P1-1/2` from `3C/3D`):**
    1. `3A` (`97.8 × 53.5 cm`) & `3B` (`145.6 × 53.5 cm`): Trim to `520 mm` wide and cut **`C3`** (`968`) and **`C4`** (`968`); **hold `S1-4` offcut to Stage B**.
    2. `3C` & `3D` (`121.7 × 67.9 cm` each): Rip **`P1-1` & `P1-2`** (`1000 × 100 mm`) from the upper strip (or cut **`DR1-1` & `DR1-2`** after measuring final carcass width — `+21 mm` L / `+72 mm` W spare!).
  - **Sheet 4 (`4A` + `P2-2/3` from `4B`):**
    1. `4A` (`154.5 × 53.0 cm`): Trim to `520 mm` wide and cut **`D1`** (`681`) & **`D2`** (`835`).
    2. `4B` (`88.9 × 53.0 cm`): Cut **`P2-2` & `P2-3`** (`438 × 100 mm`); **hold `DB2-1..3` to Stage B**.
  - **Sheet 5 (`5A`, `5B` — 4 mm Back):**
    1. `5A` (`121.0 × 101.0 cm`): Trim to **`B1b`** (`1185 × 996 × 4 mm`).
    2. `5B` (`122.4 × 101.0 cm`): Measure actual `C3` top height minus `102 mm` (`~711 mm`) after dry-fitting carcass, then cut **`B1a`** (`~711 × 996 × 4 mm`).
- **Stage B — CUT LAST (After Carcass Is Assembled, Squared & Wall-Anchored!):**
  > **Thin-Ply Cut-Last Margin Note (`t = 15.5–15.8 mm` on Chunks `2D`, `4C`, `4D`):** When real birch ply measures `15.6 mm`, your Cut-Last `DB` grows slightly to `~418.5 mm` (`+1.5 mm`) and `DM1` length to `~458.8 mm` (`+0.8 mm`). Using your actual `3 mm` home saw blade (`~3.5–4 mm` kerf instead of the conservative `6 mm` layout budget) restores **`5–7 mm` of spare margin** on `2D`, `4C`, and `4D` (or keep `DM1_length = 458 mm`!).
  - **Sheet 2 (`2C`, `2D`) & `S1-3`:**
    1. `2C` (`100.6 × 67.9 cm`): Reference off Cut 3 edge; sub-rip `280 mm` (**`DS1-1/2`** `490×280`) and `370 mm` (**`DF1-1/2`** `496×370`, continuous horizontal grain; `+3 mm` L spare at `6 mm/cut`, `+5 mm` with a `4 mm` kerf).
    2. `2D` (`142.8 × 67.9 cm`): Reference off Cut 3 edge; sub-rip `280 mm` (**`DS1-3/4`** `490×280` + **`DB1-1`** cut to measured bay formula) and `330 mm` (**`DF2-1/2`** `496×330` grain-matched + **`DB1-2`** cut to measured bay formula; `+2 mm` L spare at nominal `417 mm` & `6 mm/cut`, **`+5–7 mm` spare** with your actual `3–4 mm` home blade even at `418.5 mm`!).
  - **Sheet 4 (`4B` remainder, `4C`, `4D`):**
    1. `4B` remainder: Cut **`DB2-1, DB2-2, DB2-3`** (`~417 × 250 mm`) to measured bay formula.
    2. `4C` (`93.1 × 68.4 cm`): Sub-rip `250 mm` (**`DS2-1`** `490×250` + **`DB2-4`** measured) and `~417 mm` (**`DM1-1/2`** measured).
    3. `4D` (`150.3 × 68.4 cm`): Sub-rip `250 mm` (**`DS2-2/3/4`** `490×250`) and `~417 mm` (**`DM1-3/4`** measured + **`DB1-3/4`** rotated `280 × ~417`).
  - **All 4 Removable Shelves (`S1-1..4` from `1D`, `2B`, `3B`):** Buy your `Ø5 mm` locking pins first, measure actual upper bays, and trim all 4 shelves (`W_bay − 3 ≈ 473 × 465 mm` for spoon/peg pins, or `−4..6 mm` for wrap-around clips).
  - **Upper Doors (`DR1-1/2` from `3C`, `3D`):** Finish-cut **`1191 × 496 mm`** (check real carcass width — e.g. `999.2 mm` at `15.6 mm` ply gives `1.6 mm` outer reveals, or trim `0.4 mm` per door if desired).

---

## 5. Edge Prep Note (Edge Banding Skipped by Choice)

The user chose to **skip edge banding and lacquer**, letting the natural multi-ply birch edges show — simply ease and round all exposed toddler-zone edges (`DF1–DF2`, `DR1`, `C1–C4`, `S1`) to a smooth **`R2–3 mm` radius** with `180–220 grit` sandpaper. *(For reference, if edge banding is ever added later: exposed front/door/drawer edges total **`24.60 m`**, plus **`7.26 m`** optional drawer-box top edges = **`31.85 m`** net.)*

---

## 6. Sensitivity Analysis — Cut Budget, Trim, Rail Type & Shelf Count (`2440 × 1220 mm`)

| Scenario (`2440 × 1220 mm` sheets) | `16 mm` Sheets | Gross Util. | Shop / Rail Notes |
| :--- | :---: | :---: | :--- |
| **LOCKED v4 (`2000×1000×524`, `500×13 mm` rails, `4 S1`, 14-cut Sportage, `6 mm` cut + `5 mm` trim)** | **4 sheets** | **89.8%** | `968 ₪` total; **every one of the 18 chunks has `≥ +2 mm` margin** at `6 mm/cut`! |
| Same @ **`5 mm` kerf**, `5 mm` trim | **4 sheets** | 89.8% | Adds `+2..4 mm` extra length margin on Sheets 2 & 4 chunks |
| Same @ **`4 mm` kerf** *(3 mm blade + 1 mm safety)*, `5 mm` trim | **4 sheets** | 89.8% | Adds `+2..8 mm` extra length margin on home chunks (e.g., `2C` `+5 mm`, `2D` `+6 mm`, `4D` `+10 mm`) |
| Same @ **`6 mm` cut**, `0 mm` trim (square factory edges) | **4 sheets** | 89.8% | Adds `+5 mm` extra margin on outer edges of every chunk |
| **Concealed undermount `500 mm` rails** (`434 mm` inner W), `5 mm` kerf, **`0 mm` trim** | **4 sheets** | **90.4%** | Fits on 4 sheets when keeping factory edges square at `5 mm` kerf |
| **6 removable `S1` shelves** (instead of 4), `6 mm` cut + `5 mm` trim | 5 sheets | 74.8% | Adding 2× `S1` pushes net area over the 4-sheet packable ceiling (`+212 ₪`) |
