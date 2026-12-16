# 03 — Cutlist, Plywood Nesting & Egoz Wood 32-Cut Order Sheet (v4 — Full-Size 200×100 cm, 500 mm Rails, 6 mm Cut Budget)

> **Locked v4 Specification:** `2000 mm H × 1000 mm W × 524 mm carcass D` (`542 mm` overall depth incl. 16 mm overlay fronts + 2 mm reveal, **excluding pulls**)  
> **v4 Layout:** **4 split drawers** (2 per side, all 16 mm birch ply, `y = 100..803 mm`, sized for your existing **`500 mm × 13 mm/side` drawer rails** with `30–32 mm` rear box clearance inside `D_int = 520 mm`; **`DB1`, `DB2`, `DM1` cut LAST** to measured bay width!) + **2 matched-grain upper doors** (`1191 × 496 mm`, mandatory magnetic child locks) + **4 removable upper shelves** (`S1 = 473 × 465 mm` nominal, **buy pins first & cut LAST**, default bottoms **`y = 1091 / 1379 mm`** on the 32 mm grid) + **fixed `C4` top penthouse bay** (`968 × 320 mm`) + **2-piece split `4 mm` back** (`B1a = 711 × 996 mm` + `B1b = 1185 × 996 mm` meeting cleanly on **fixed mid-shelf `C3` top face `y = 813 mm`** — or keep 1-piece `1896 × 996 mm` with delivery!)  
> **Actual Sheet Stock:** **`2440 × 1220 mm`** birch plywood (`2.977 m²`/sheet; face grain along `2440 mm` length)  
> **Egoz Wood Panel-Saw Plan (`32 + 2` Cuts + Delivery):** Uses Egoz Wood's **`80 ₪/sheet` (`≤ 8 cuts/sheet`)** panel-saw service on all `4 × 16 mm` sheets (**32 cuts**) + **`100 ₪` truck delivery** (plus optional 2 cuts on the `4 mm` back sheet). **17 / 46 `16 mm` parts (`18 / 48` incl. `B1b`) arrive 100% FINISHED off the truck** — all 8 carcass & divider panels (`C1–C4`, `D1–D2`), both matched upper doors (`DR1`), both bottom drawer fronts (`DF1`), `P1-1/2`, `P2-2/3`, and `N1` — leaving **ZERO long rips at home** (longest home cut is **`53.4 cm`** on `S1-2`; every other strip is **`≤ 49.2 cm`**!).  
> **Cut Allowance & Square-Edge Rule (Explicit):** Every cut — **both Egoz Wood's 32+2 panel-saw cuts AND every home crosscut** — budgets **`6.0 mm` per cut (`3 mm` blade + `3 mm` safety)**. Direct fence cuts start off square `2440 × 1220` edges (`edge_trim = 0` so zero trim cuts are burned out of the 8-cut quota), AND every sheet STILL leaves **`+15..538 mm` X** and **`+6..224 mm` Y** spare, so even a free `3–5 mm` squaring shave on `x=0`/`y=0` still fits every single part!  
> **Generated Assets:** [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## 1. Egoz Wood Material, Cutting & Delivery Cost Summary

| Line Item (`2440 × 1220 mm` Birch Ply) | Qty | Ex-VAT | Incl. 18% VAT | Notes |
| :--- | :---: | :---: | :---: | :--- |
| **16 mm Birch Plywood** | **4 sheets** | `720 ₪` (`180 ₪`/sh) | `849.6 ₪` (`212.4 ₪`/sh) | 46 parts (`10.696 / 11.907 m²` = **89.8% gross**) |
| **Egoz Wood Panel-Saw Cutting (`≤ 8 cuts/sh`)** | **4 sheets (32 cuts)** | `320 ₪` (`80 ₪`/sh) | `377.6 ₪` *(if +VAT)* | **17 / 46 critical parts 100% FINISHED** + pre-ripped strips |
| **Truck Delivery** | **1 trip** | `100 ₪` | `118.0 ₪` *(if +VAT)* | Eliminates car breakdown; full `190×52` & `244×28` strips ride flat |
| **Subtotal (`16 mm` + 32 Cuts + Delivery)** | **4 sheets** | **`1,140 ₪`** | **`1,345 ₪`** *(or `1,270 ₪`)* | *(`1,270 ₪` if `80 ₪`/sh cutting & `100 ₪` delivery are quoted incl. VAT!)* |
| **4 mm Birch Plywood *(Back Sheet 5)*** | **1 sheet** | `+100 ₪` | `+118.0 ₪` | 2 pcs (`B1a/B1b`, optional 2 cuts; or 1-piece `1896×996` w/ delivery) |
| **Total All Wood + Cutting + Delivery** | **5 sheets** | **`1,240 ₪`** | **`1,463 ₪`** *(or `1,388 ₪`)* | Plus `0 ₪` drawer slides (reusing your existing `500 × 13 mm` rails!) |

---

## 2. Egoz Wood 32-Cut Panel-Saw Order Sheet (`8 Cuts/Sheet × 4` + Optional 2 Cuts on Back)

Hand this exact table (and [`sheet-layouts.svg`](./sheet-layouts.svg)) directly to the Egoz Wood panel-saw operator. Every dimension is the **exact fence setting** (`cm`) — **Sheet 1 uses TWO direct `52.0 cm` rips so it is 100% kerf-independent** even if Egoz Wood's actual blade is `3.2–4.0 mm` instead of `6.0 mm`!

> **Operator Note:** Zero trim cuts are burned out of the 8-cut budget. If the operator takes a free `3–5 mm` squaring shave on `x=0` and `y=0` before measuring, **every single sheet still fits** (minimum spare is `+15 mm` in X on Sheet 2 and `+6 mm` in Y on Sheet 3!).

| Sheet | Stock | Cuts | Exact Egoz Wood Panel-Saw Sequence (Fence Settings in `cm`) | 100% FINISHED Off Truck (`18 / 48` pcs!) | Remaining Short-Cut Strips for Home (`≤ 53.4 cm` Cuts!) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **Sh 1** | 16 mm | **8** | **1.** Full rip **`52.0`** → Strip 1<br>**2.** Full rip **`52.0`** → Strip 2 *(direct fence — kerf-independent!)*<br>**3.** Crosscut Strip 1 @ **`190.0`** → `C1-1` + `S1-1` blank<br>**4.** Crosscut Strip 2 @ **`190.0`** → `C1-2` + `S1-2` blank<br>**5.** Full rip top @ **`10.0`** → Plinth strip<br>**6.** Crosscut plinth @ **`100.0`** → `P1-1`<br>**7.** Crosscut plinth @ **`100.0`** → `P1-2` *(+ `42.8×10` test scrap)*<br>**8.** Rip `S1-1` blank @ **`46.5`** → `S1-1` strip | **`C1-1`** (`190.0×52.0`)<br>**`C1-2`** (`190.0×52.0`)<br>**`P1-1`** (`100.0×10.0`)<br>**`P1-2`** (`100.0×10.0`)<br>*(4 / 6 pcs finished!)* | `S1-1` (`53.4 × 46.5` — **1 Cut-Last crosscut**)<br>`S1-2` (`53.4 × 52.0` — **1 short `53.4 cm` rip** + Cut-Last crosscut) |
| **Sh 2** | 16 mm | **8** | **1.** Full rip **`52.0`** → Strip 1<br>**2.** Crosscut Strip 1 @ **`96.8`** → `C2-1`<br>**3.** Crosscut Strip 1 @ **`96.8`** → `C2-2` + `S1-3` blank<br>**4.** Full rip **`28.0`** → `DS1/DB1-1` strip (`244×28.0`)<br>**5.** Full rip **`37.0`** → `DF1/DF2` strip (`244×37.0`)<br>**6.** Crosscut `37.0` strip @ **`49.6`** → `DF1-1`<br>**7.** Crosscut `37.0` strip @ **`49.6`** → `DF1-2` *(matched grain!)*<br>**8.** Rip remainder (`143.6×37.0`) @ **`33.0`** → `DF2/DB1-2` strip | **`C2-1`** (`96.8×52.0`)<br>**`C2-2`** (`96.8×52.0`)<br>**`DF1-1`** (`49.6×37.0`)<br>**`DF1-2`** (`49.6×37.0`)<br>*(4 / 13 pcs finished!)* | `2C` (`244.0 × 28.0` — 4× `28 cm` crosscuts `DS1` + Cut-Last `DB1-1`)<br>`2D` (`143.6 × 33.0` — 2× `33 cm` crosscuts `DF2` + Cut-Last `DB1-2`)<br>`2E` (`49.2 × 52.0` — Cut-Last `S1-3`) |
| **Sh 3** | 16 mm | **8** | **1.** Full rip **`52.0`** → Strip 1<br>**2.** Crosscut Strip 1 @ **`96.8`** → `C3`<br>**3.** Crosscut Strip 1 @ **`96.8`** → `C4` + `S1-4` blank<br>**4.** Full rip **`49.6`** → Door strip (`244×49.6`)<br>**5.** Crosscut door strip @ **`119.1`** → `DR1-1`<br>**6.** Crosscut door strip @ **`119.1`** → `DR1-2` *(matched grain!)*<br>**7.** Full rip **`8.0`** → Nailer strip + top `244×10.6` strip (`P2-1`!)<br>**8.** Crosscut `8.0` strip @ **`96.8`** → `N1` + `N2` strip | **`C3`** (`96.8×52.0`)<br>**`C4`** (`96.8×52.0`)<br>**`DR1-1`** (`119.1×49.6`)<br>**`DR1-2`** (`119.1×49.6`)<br>**`N1`** (`96.8×8.0`)<br>*(5 / 9 pcs finished!)* | `3D` (`146.6 × 8.0` — 2× `N2` crosscuts + `10 mm` shave)<br>`3E` (`244.0 × 10.6` — `P2-1` `43.8 cm` shave + huge `199×10.6` jig/spacer stock!)<br>`S1-4` (`49.2 × 52.0` — Cut-Last) |
| **Sh 4** | 16 mm | **8** | **1.** Full rip **`52.0`** → Strip 1<br>**2.** Crosscut Strip 1 @ **`68.1`** → `D1`<br>**3.** Crosscut Strip 1 @ **`83.5`** → `D2` + `91.2×52.0` block<br>**4.** Full rip **`25.0`** → `DS2` strip (`244×25.0`) + `DM1` strip (`244×43.8`)<br>**5.** Rip `91.2×52.0` block @ **`25.0`** → `DB2-1/2` (`91.2×25.0`)<br>**6.** Crosscut upper `91.2×26.4` @ **`43.8`** → `P2` block + `DB2-3`<br>**7.** Rip `43.8×26.4` @ **`10.0`** → `P2-2`<br>**8.** Rip remainder @ **`10.0`** → `P2-3` | **`D1`** (`68.1×52.0`)<br>**`D2`** (`83.5×52.0`)<br>**`P2-2`** (`43.8×10.0`)<br>**`P2-3`** (`43.8×10.0`)<br>*(4 / 18 pcs finished!)* | `4C` (`244.0 × 25.0` — 4× `25 cm` crosscuts `DS2` + Cut-Last `DB2-4`)<br>`4D` (`244.0 × 43.8` — **Cut-Last `4× DM1` + `DB1-3/4`**: crosscut first, then short `41.7 cm` trims!)<br>`4E` (`91.2×25.0` & `46.8×26.4` — Cut-Last `DB2-1..3`) |
| **Sh 5** | 4 mm | **2** *(opt.)* | **1.** Full rip **`99.6`** → Back strip (`244×99.6`)<br>**2.** Crosscut @ **`118.5`** → `B1b` + `B1a` blank (`124.9×99.6`)<br>*(Optional with delivery: cut 1-piece **`189.6 × 99.6 cm`** instead if preferred!)* | **`B1b`** (`118.5×99.6`)<br>*(1 / 2 pcs finished!)* | `5B` (`124.9 × 99.6` — **1 Cut-Last crosscut** for `B1a` to measured `C3_top − 102 ≈ 71.1 cm`) |

### Per-Sheet Verification & Margin Summary (`2440 × 1220 mm`, Strict `6.0 mm` Kerf, `0` Overlaps, `0` Cut Hits)

| Sheet | Stock | Panel-Saw Cuts | Parts Count | Finished Off Truck | Gross Util. | Max X Used (`/ 2440`) | Max Y Used (`/ 1220`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Sheet 1** | 16 mm | **8** | 6 pcs | **4** (`C1×2, P1×2`) | 87.9% | `2379 mm` *(+61 mm spare)* | `1152 mm` *(+68 mm spare)* |
| **Sheet 2** | 16 mm | **8** | 13 pcs | **4** (`C2×2, DF1×2`) | 90.8% | `2425 mm` *(+15 mm spare)* | `1182 mm` *(+38 mm spare)* |
| **Sheet 3** | 16 mm | **8** | 9 pcs | **5** (`C3, C4, DR1×2, N1`) | 87.2% | `2421 mm` *(+19 mm spare)* | `1214 mm` *(+6 mm spare)* |
| **Sheet 4** | 16 mm | **8** | 18 pcs | **4** (`D1, D2, P2-2/3`) | 93.4% | `2422 mm` *(+18 mm spare)* | `1199 mm` *(+21 mm spare)* |
| **Sheet 5** | 4 mm | **2** | 2 pcs | **1** (`B1b`) | 63.4% | `1902 mm` *(+538 mm spare)* | `996 mm` *(+224 mm spare)* |
| **TOTAL** | **4×16 + 1×4** | **32 + 2** | **48 pcs** | **17/46 `16 mm` + `B1b`** | **89.8%** *(16 mm)* | **All `≥ +15 mm`** | **All `≥ +6 mm`** |

---

## 3. Complete Verified Cutlist (48 Wooden Parts, 21 Part Codes)

All dimensions are in **mm** (`Length × Width`), where **Length** is the nominal grain-axis dimension.

> **CRITICAL "CUT LAST" RULE (Real Birch Ply `15.5–15.8 mm` & `13 mm` Rails):**  
> Do **NOT** cut **`DB1`, `DB2`, `DM1`, `S1`**, or **`B1a`** until the main carcass (`C1–C4`, `D1–D2`, `N1–N2` — which arrives 100% finished off the Egoz Wood truck!) is assembled, squared, and wall-anchored! Measure each finished bay (front & back, at both slide heights) and your actual plywood thickness `t_measured` with calipers:
> - **Drawer ends & bottom width (`DB1`, `DB2`, `DM1` width):** `W_bay_min − 26.5 − 2 × t_measured` *(nominal **`417 mm`** at `16.0 mm` ply; `~418.5 mm` at `15.6 mm` ply — guarantees `0.5 mm` running clearance on `13 mm` rails instead of zero-clearance binding!)*
> - **Drawer bottom length (`DM1` length):** `DS_length − 2 × t_measured` *(nominal `458 mm`)*
> - **Removable shelves (`S1` length):** Buy your `Ø5 mm` locking pins FIRST! Cut `W_bay_min − 3 mm` (`~473 mm`) for spoon / underside-peg locking pins, or `W_bay_min − 4..6 mm` per datasheet for wrap-around spring clips.
> - **Lower back (`B1a` height):** Measure actual `C3` top face height minus `102 mm` *(nominal **`711 mm`**)*.

### 16 mm Birch Plywood (46 Parts across Sheets 1–4)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet | Arrival Status | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`C1`** | Outer Side Panel (L / R) | 2 | `1900` | `520` | Locked (Vert.) | Sh 1 | **FINISHED** | Direct kerf-independent `52.0 cm` rips; ready to drill & assemble! |
| **`C2`** | Top / Bottom Carcass Panel | 2 | `968` | `520` | Locked (Horiz.) | Sh 2 | **FINISHED** | Fixed top (`y=1984..2000`) & bottom (`y=100..116`) |
| **`C3`** | Fixed Mid Shelf (Zone Divider) | 1 | `968` | `520` | Locked (Horiz.) | Sh 3 | **FINISHED** | Separates drawers & doors (`y=797..813`); top face = `B1a/B1b` seam |
| **`C4`** | Fixed Top Shelf (Penthouse Floor) | 1 | `968` | `520` | Locked (Horiz.) | Sh 3 | **FINISHED** | Center-supported by `D2`; forms `968×320 mm` top bay |
| **`D1`** | Lower Center Divider | 1 | `681` | `520` | Locked (Vert.) | Sh 4 | **FINISHED** | Splits lower drawer zone into two `476 mm` bays |
| **`D2`** | Upper Center Divider | 1 | `835` | `520` | Locked (Vert.) | Sh 4 | **FINISHED** | Supports `C4`; eliminates upper shelf sag (`y=813..1648`) |
| **`S1`** | Removable Shelf *(CUT LAST)* | 4 | `473`* | `465` | Locked (Span) | Sh 1–3 | Home Strip | **CUT LAST** (`W_bay − 3` nom.); `S1-1` pre-ripped `465`; `S1-2..4` short `49–53 cm` rip |
| **`N1`** | Top Wall Nailer | 1 | `968` | `80` | Locked | Sh 3 | **FINISHED** | Flush rear under `C2` (`y=1904..1984`); anchors within `~100 mm` of `C1` |
| **`N2`** | Mid Wall Nailer | 2 | `476` | `70` | Locked | Sh 3 | Home Strip | From `146.6×8.0 cm` strip; flush rear above `C3` (`y=813..883`); carries `B1b` screws |
| **`P1`** | Plinth Front / Back Rail | 2 | `1000` | `100` | Locked | Sh 1 | **FINISHED** | `100 mm` tall plinth; front recessed `50 mm` (`42.8×10 cm` leftover = hinge test scrap!) |
| **`P2`** | Plinth Side / Center Brace | 3 | `438` | `100` | Flexible | Sh 3, Sh 4 | **2 FIN.** / 1 Strip | `P2-2/3` finished on Sh 4; `P2-1` from Sh 3 top `244×10.6 cm` strip (`43.8 cm` shave) |
| **`DR1`** | Upper Door (Full Overlay) | 2 | `1191` | `496` | Locked (Vert.) | Sh 3 | **FINISHED** | Matched vertical grain pair off Sh 3; 3 hinges/door + mandatory magnetic child locks |
| **`DF1`** | Bottom Drawer Front (`370 mm`) | 2 | `496` | `370` | Locked (Horiz.) | Sh 2 | **FINISHED** | Matched horizontal grain pair off Sh 2 (`y=100..470`); attach w/ `Ø4×25` screws |
| **`DF2`** | Upper Drawer Front (`330 mm`) | 2 | `496` | `330` | Locked (Horiz.) | Sh 2 | Home Strip | Pre-ripped exact `330 mm` strip (`143.6×33.0 cm`); 2 short `33 cm` crosscuts (grain-matched!) |
| **`DS1`** | Bottom Drawer Side (`280 mm`) | 4 | `490` | `280` | Locked | Sh 2 | Home Strip | Pre-ripped exact `280 mm` strip (`244×28.0 cm`); 4 short `28 cm` crosscuts (`≤475 mm` rear rail hole!) |
| **`DB1`** | Bottom Drawer End *(CUT LAST)* | 4 | `417`* | `280` | Flexible | Sh 2, Sh 4 | Home Strip | **CUT LAST**: `W_bay_min − 26.5 − 2×t_measured` (`DB1-1/2` on Sh 2 tails; `DB1-3/4` on Sh 4 `4D`) |
| **`DS2`** | Upper Drawer Side (`250 mm`) | 4 | `490` | `250` | Locked | Sh 4 | Home Strip | Pre-ripped exact `250 mm` strip (`244×25.0 cm`); 4 short `25 cm` crosscuts (`≤475 mm` rear rail hole!) |
| **`DB2`** | Upper Drawer End *(CUT LAST)* | 4 | `417`* | `250` | Flexible | Sh 4 | Home Strip | **CUT LAST**: `W_bay_min − 26.5 − 2×t_measured` (`DB2-1/2` pre-ripped `250`; `DB2-3` blank; `DB2-4` tail) |
| **`DM1`** | Drawer Bottom *(CUT LAST)* | 4 | `458`* | `417`* | Flexible | Sh 4 | Home Strip | **CUT LAST** from `244×43.8 cm` strip `4D`: crosscut `45.8 cm` first, then short `41.7 cm` width trims! |

### 4 mm Birch Plywood (2 Parts on Sheet 5 — Seam at Fixed Mid-Shelf `C3` Top Face `y = 813 mm`)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet | Arrival Status | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`B1b`** | Upper Back Panel (`4 mm`) | 1 | `1185` | `996` | Locked (Vert.) | Sh 5 | **FINISHED** | Covers `y = 813..1998 mm`; screws into `N2` (`y ≈ 845`) + `D2` + perimeter! |
| **`B1a`** | Lower Back Panel (`4 mm`, *CUT LAST*) | 1 | `711`* | `996` | Locked (Vert.) | Sh 5 | Home Strip | From `124.9×99.6 cm` blank; cut to measured `C3_top − 102` (`~711 mm`); screws into `C3` center (`y ≈ 805`)! |

*(Note: With Egoz Wood's `100 ₪` truck delivery, you may optionally ask for a **single uncut `189.6 × 99.6 cm` 1-piece `4 mm` back** instead of splitting `B1a`/`B1b` — or keep the 2-piece split if easier to carry through doorways and square solo!)*

---

## 4. Short Home-Cutting Sequence (ZERO Long Rips — Max Home Cut `53.4 cm`!)

Before cutting `DB1`, `DB2`, and `DM1`, **complete the `500 mm × 13 mm/side` rail pre-cut check** in `02-hardware-and-mechanisms.md` §1.3 (confirm real thickness, rear screw hole `≤475 mm`, and `D1` hole stagger pattern!).

- **Stage A — Check Finished Truck Delivery & Make ONLY Pre-Assembly Short Cuts (`≤ 49.6 cm`):**
  1. **Verify & label all 18 finished pieces off the truck:** `C1-1/2`, `C2-1/2`, `C3`, `C4`, `D1`, `D2`, `DR1-1/2`, `DF1-1/2`, `P1-1/2`, `P2-2/3`, `N1`, and `B1b` (save Sheet 1's `42.8 × 10.0 cm` offcut for your `Ø35 mm` hinge-cup depth test bore!).
  2. **Sheet 3 (`3D`, `3E`):**
     - `3E` (`244.0 × 10.6 cm` top strip): Crosscut **`P2-1`** (`438 mm`) and make 1 short `43.8 cm` shave (`106 → 100 mm`). *(The remaining `~199 × 10.6 cm` strip is bonus jig/spacer stock!)*
     - `3D` (`146.6 × 8.0 cm`): Crosscut **`N2-1` & `N2-2`** (`476 mm` × 2) and shave `10 mm` off width (`80 → 70 mm`, or leave at `80 mm` — still clears `S1`!).
  3. **Optional now (or with Stage B):**
     - Sheet 2 `2C` (`244.0 × 28.0 cm`): 4 short `28 cm` crosscuts at `490 mm` for **`DS1-1..4`** — **STOP and hold the `~460 × 280 mm` tail uncut for Cut-Last `DB1-1`!**
     - Sheet 2 `2D` (`143.6 × 33.0 cm`): 2 short `33 cm` crosscuts at `496 mm` for grain-matched **`DF2-1` & `DF2-2`** — **STOP and hold the `~432 × 330 mm` tail uncut for Cut-Last `DB1-2`!**
     - Sheet 4 `4C` (`244.0 × 25.0 cm`): 4 short `25 cm` crosscuts at `490 mm` for **`DS2-1..4`** — **STOP and hold the `~460 × 250 mm` tail uncut for Cut-Last `DB2-4`!**
  4. **Assemble plinth, carcass (`C1–C4`, `D1–D2`, `N1–N2`), square & fasten `B1a`/`B1b` (cut `B1a` to measured `C3_top − 102` from Sheet 5 `5B`), and WALL-ANCHOR IN PHASE 4!**

- **Stage B — CUT LAST (After Carcass Is Assembled, Squared & Wall-Anchored!):**
  - **Drawer Ends & Bottoms (`DB1`, `DB2`, `DM1`) — Measure `W_bay_min` & `t_measured` first (`~417 mm` @ `16.0` / `~418.5 mm` @ `15.6`):**
    1. **Sheet 2 tails (`DB1-1`, `DB1-2`):** Crosscut `DB1-1` from `2C` tail (`280 mm` width already exact!); crosscut & rip `DB1-2` (`280 mm` wide) from `2D` tail (`+15 mm` spare at `6 mm` kerf!).
    2. **Sheet 4 `4E` & `4C` tail (`DB2-1..4`):** Crosscut `DB2-1` & `DB2-2` from `91.2 × 25.0 cm` strip (`250 mm` exact!); crosscut `DB2-4` from `4C` tail (`250 mm` exact!); trim `DB2-3` from `46.8 × 26.4 cm` blank (`1 short shave + crosscut`).
    3. **Sheet 4 `4D` (`244.0 × 43.8 cm` — ZERO long rips!):** Crosscut into **4 pieces at `45.8 cm` (`DM1-1..4`)** + **2 pieces at `28.0 cm` (`DB1-3/4`)** FIRST (`+18 mm` length spare!), then trim each short piece (`≤ 45.8 cm`!) to your exact measured Cut-Last width (`W_bay_min − 26.5 − 2×t_measured ≈ 417–418.5 mm`, `+21 mm` width spare!).
  - **All 4 Removable Shelves (`S1-1..4`):** Buy your `Ø5 mm` locking pins first, measure actual upper bays, and finish:
    - `S1-1` (`53.4 × 46.5 cm`, Sh 1): **1 short crosscut** to `W_bay − 3` (`~473 mm`; width `465 mm` already finished by Egoz Wood!).
    - `S1-2` (`53.4 × 52.0 cm`, Sh 1): **1 short `53.4 cm` rip** to `465 mm` (longest home cut in the entire build!) + **1 crosscut** to `~473 mm`.
    - `S1-3` (Sh 2) & `S1-4` (Sh 3) (`49.2 × 52.0 cm` each): **1 short `49.2 cm` rip** to `465 mm` + **1 crosscut** to `~473 mm`.

---

## 5. Edge Prep Note (Edge Banding Skipped by Choice)

The user chose to **skip edge banding and lacquer**, letting the natural multi-ply birch edges show — simply ease and round all exposed toddler-zone edges (`DF1–DF2`, `DR1`, `C1–C4`, `S1`) to a smooth **`R2–3 mm` radius** with `180–220 grit` sandpaper. *(For reference, if edge banding is ever added later: exposed front/door/drawer edges total **`24.60 m`**, plus **`7.26 m`** optional drawer-box top edges = **`31.85 m`** net.)*

---

## 6. Sensitivity Analysis — Cut Budget, Squaring Shave, Rail Type & Shelf Count (`2440 × 1220 mm`)

| Scenario (`2440 × 1220 mm` sheets) | `16 mm` Sheets | Gross Util. | Shop / Rail Notes |
| :--- | :---: | :---: | :--- |
| **LOCKED v4 (Egoz Wood 32+2 cuts, `6 mm` kerf, direct square edges)** | **4 sheets** | **89.8%** | **18 / 48 parts finished off truck**; every sheet has **`≥ +15 mm` X & `≥ +6 mm` Y** spare! |
| Same @ **`6 mm` kerf + free `5 mm` squaring shave** on `x=0`/`y=0` (`2435 × 1215`) | **4 sheets** | **90.4%** | **100% still fits** exact 32-cut layout (Sheet 3 `P2-1` lands at `1214 ≤ 1215 mm`)! |
| Same @ **`5 mm` kerf** *(3 mm blade + 2 mm safety)* | **4 sheets** | **89.8%** | Adds `+2..5 mm` extra margin on every strip (Sheet 3 Y spare grows to `+9 mm`) |
| Same @ **`4 mm` kerf** *(3 mm blade + 1 mm safety)* | **4 sheets** | **89.8%** | Adds `+4..10 mm` extra margin on every strip (Sheet 2 `DB1-2` spare grows to `+23 mm`) |
| **Concealed undermount `500 mm` rails** (`434 mm` inner W), `5 mm` kerf | **4 sheets** | **90.4%** | Still fits exact 32-cut 4-sheet layout at `5 mm` kerf (`DB1-2` X=`2438`, `DM1` Y=`1214`)! |
| **6 removable `S1` shelves** (instead of 4), `6 mm` kerf | 5 sheets | 74.8% | Adding 2× `S1` pushes net area over the 4-sheet packable ceiling (`+212 ₪` + `80 ₪` cutting) |
