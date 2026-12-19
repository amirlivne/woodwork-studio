# 03 — Cutlist, Plywood Nesting & Unified Sequential 8-Cut Order Sheet (v4 — Full-Size 200×100 cm, 500 mm Rails, Zero-`244 cm` Strips)

> **Locked v4 Specification:** `2000 mm H × 1000 mm W × 524 mm carcass D` (`542 mm` overall depth incl. 16 mm overlay fronts + 2 mm reveal, **excluding pulls**)  
> **v4 Layout:** **4 split drawers** (2 per side, all 16 mm birch ply, `y = 100..803 mm`, sized for your existing **`500 mm × 13 mm/side` drawer rails** with `30–32 mm` rear box clearance inside `D_int = 520 mm`; **`DB1`, `DB2`, `DM1` cut LAST** to measured bay width!) + **2 matched-grain upper doors** (`1191 × 496 mm`, mandatory magnetic child locks) + **4 removable upper shelves** (`S1 = 473 × 465 mm` nominal, **buy pins first & cut LAST**, default bottoms **`y = 1091 / 1379 mm`** on the 32 mm grid) + **fixed `C4` top penthouse bay** (`968 × 320 mm`) + **2-piece split `4 mm` back** (`B1a = 711 × 996 mm` + `B1b = 1185 × 996 mm` meeting cleanly on **fixed mid-shelf `C3` top face `y = 813 mm`** — or keep 1-piece `1896 × 996 mm` with delivery!)  
> **Actual Sheet Stock:** **`2440 × 1220 mm`** birch plywood (`2.977 m²`/sheet; face grain along `2440 mm` length)  
> **Unified Carcass-First, Zero-`244 cm` Sequential 8-Cut Plan (`32 + 2` Cuts):** Every sheet executes **strict sequential edge-to-edge guillotine cuts `1 → 8`** (`1 → 2` on Sheet 5), leaving **ZERO `244 cm` strips on ANY sheet** (every non-`C1` piece/strip is **`≤ 150.6 cm`**!). **15 / 46 `16 mm` parts (`16 / 48` incl. `B1b`) arrive 100% FINISHED** — all 8 carcass & divider panels (`C1–C4`, `D1–D2`), both matched upper doors (`DR1`), both bottom drawer fronts (`DF1`), `P1-1/2`, and `N1` — while **Sheet 3 (`D1`, `D2`, `P2-2/3`, `DS2×4`, `DB2×4`, `DM1×4`, `DB1-1/2`)** has **every piece `≤ 83.5 cm`** and doubles as an **ideal optional DIY-from-0 home sheet** (`1` single `122 cm` crosscut at `X = 152.0 cm` = zero `244 cm` rips at home, saving **`80 ₪`**!).  
> **Cut Allowance & Square-Edge Rule (Explicit):** Every cut budgets **`6.0 mm` per cut (`3 mm` blade + `3 mm` safety)**. Direct fence cuts start off square `2440 × 1220` edges (`edge_trim = 0` so zero trim cuts are burned out of the 8-cut quota), AND every sheet STILL leaves **`≥ +12 mm` X** and **`≥ +21 mm` Y** spare, so even a free `5 mm` squaring shave on `x=0`/`y=0` (`2435 × 1215`) fits with huge headroom!  
> **Generated Assets:** [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## 1. Egoz Wood Material, Cutting & Delivery Cost Summary (4-Sheet Yard vs 3-Sheet Yard + Sheet 3 DIY)

| Line Item (`2440 × 1220 mm` Birch Ply) | Option 1: All 4 Sheets Cut @ Egoz Wood (`32` cuts) | Option 2: Sheets 1, 2 & 4 @ Egoz Wood + **Sheet 3 DIY** (`24` cuts, **saves `80 ₪`**) | Notes |
| :--- | :---: | :---: | :--- |
| **16 mm Birch Plywood (`4` sheets)** | `720 ₪` ex-VAT / `849.6 ₪` incl. VAT | `720 ₪` ex-VAT / `849.6 ₪` incl. VAT | 46 parts (`10.696 / 11.907 m²` = **89.8% gross**) |
| **Egoz Wood Panel-Saw Cutting (`80 ₪`/sh, `≤ 8` cuts)** | `320 ₪` ex-VAT / `377.6 ₪` *(if +VAT)* | **`240 ₪`** ex-VAT / `283.2 ₪` *(if +VAT)* | Option 1: **15/46 finished**; Option 2: **13/46 finished** + Sh 3 cut at home |
| **Truck Delivery** | `100 ₪` ex-VAT / `118.0 ₪` *(if +VAT)* | `100 ₪` ex-VAT / `118.0 ₪` *(if +VAT)* | All non-`C1` pieces `≤ 150.6 cm` (zero `244 cm` strips!) |
| **Subtotal (`16 mm` + Cutting + Delivery)** | **`1,140 ₪`** ex-VAT / **`1,345 ₪`** incl. VAT *(or `1,270 ₪`)* | **`1,060 ₪`** ex-VAT / **`1,251 ₪`** incl. VAT *(or `1,190 ₪`)* | *(`1,270 / 1,190 ₪` if cutting & delivery are quoted incl. VAT!)* |
| **4 mm Birch Plywood *(Back Sheet 5)*** | `+100 ₪` ex-VAT / `+118.0 ₪` incl. VAT | `+100 ₪` ex-VAT / `+118.0 ₪` incl. VAT | 2 pcs (`B1a/B1b`, 2 optional cuts; or 1-pc `189.6×99.6` w/ delivery) |
| **Total All Wood + Cutting + Delivery** | **`1,240 ₪`** ex-VAT / **`1,463 ₪`** incl. VAT *(or `1,388 ₪`)* | **`1,160 ₪`** ex-VAT / **`1,369 ₪`** incl. VAT *(or `1,308 ₪`)* | Plus `0 ₪` drawer slides (reusing your existing `500 × 13 mm` rails!) |

---

## 2. Unified Sequential 8-Cut Panel-Saw Order Sheet (`1 → 8`, ZERO `244 cm` Strips!)

Hand this exact table (and [`sheet-layouts.svg`](./sheet-layouts.svg) with circled step badges **`(1)`–`(8)`**) directly to the panel-saw operator. Every cut is numbered in **strict sequential guillotine execution order `1 → 8`**, splitting an existing sub-panel edge-to-edge. **BOTH Sheet 1 and Sheet 2 use kerf-independent `52.0 cm` direct rips!**

> **Operator Note:** Zero trim cuts are burned out of the 8-cut budget. If the operator takes a free `3–5 mm` squaring shave on `x=0` and `y=0` before measuring, **every single sheet still fits with room to spare** (minimum spare across all 4 `16 mm` sheets is **`+12 mm` in X** and **`+21 mm` in Y**!).

| Sheet | Stock | Cuts | Strict Sequential Execution Order (`1 → 8`, Fence Settings in `cm`) | 100% FINISHED (`16 / 48` pcs!) | Resulting Short Strips (`0× 244 cm`! Max Non-`C1` `≤ 150.6 cm`) |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **Sh 1** | 16 mm | **8** | **(1)** Full rip **`52.0`** → Strip 1<br>**(2)** Full rip **`52.0`** → Strip 2 *(direct fence — kerf-independent!)*<br>**(3)** Crosscut Strip 1 @ **`190.0`** → `C1-1` + `S1-1` blank<br>**(4)** Crosscut Strip 2 @ **`190.0`** → `C1-2` + `S1-2` blank<br>**(5)** Full rip top @ **`10.0`** → Plinth strip<br>**(6)** Crosscut plinth @ **`100.0`** → `P1-1`<br>**(7)** Crosscut plinth @ **`100.0`** → `P1-2` *(+ `42.8×10` test scrap)*<br>**(8)** Rip `S1-1` blank @ **`46.5`** → `S1-1` strip | **`C1-1`** (`190.0×52.0`)<br>**`C1-2`** (`190.0×52.0`)<br>**`P1-1`** (`100.0×10.0`)<br>**`P1-2`** (`100.0×10.0`)<br>*(4 / 6 finished!)* | `1D`: **`53.4 × 46.5`** (`S1-1`, 1 Cut-Last crosscut)<br>`1E`: **`53.4 × 52.0`** (`S1-2`, 1 short `53.4 cm` rip + Cut-Last crosscut)<br>*Max non-`C1`: **`100.0 cm`*** |
| **Sh 2** | 16 mm | **8** | **(1)** Full rip **`52.0`** → Strip 1<br>**(2)** Full rip **`52.0`** → Strip 2 *(direct fence — kerf-independent!)*<br>**(3)** Crosscut Strip 1 @ **`96.8`** → `C2-1`<br>**(4)** Crosscut Strip 1 @ **`96.8`** → `C2-2` + `S1-3` blank<br>**(5)** Crosscut Strip 2 @ **`96.8`** → `C3`<br>**(6)** Crosscut Strip 2 @ **`96.8`** → `C4` + `S1-4` blank<br>**(7)** Crosscut top `16.8` strip @ **`96.8`** → breaks `244 cm`!<br>**(8)** Rip left `96.8×16.8` piece @ **`8.0`** → `N1` | **`C2-1`** (`96.8×52.0`)<br>**`C2-2`** (`96.8×52.0`)<br>**`C3`** (`96.8×52.0`)<br>**`C4`** (`96.8×52.0`)<br>**`N1`** (`96.8×8.0`)<br>*(5 / 10 finished!)* | `2D`: **`146.6 × 16.8`** (`N2-1/2`, `P2-1` + spacer/jig offcuts)<br>`2E`: **`49.2 × 52.0` (×2)** (`S1-3`, `S1-4` — Cut-Last)<br>*Max piece: **`146.6 cm`*** |
| **Sh 3**<br>*(Opt. DIY!)* | 16 mm | **8**<br>*(or `0` DIY)* | **(1)** Full rip **`52.0`** → Strip A + Strip B (`244×69.4`)<br>**(2)** Crosscut Strip A @ **`68.1`** → `D1`<br>**(3)** Crosscut Strip A @ **`83.5`** → `D2` + `91.2×52` block<br>**(4)** Crosscut Strip B @ **`92.8`** → `92.8×69.4` + `150.6×69.4` *(breaks `244 cm`!)*<br>**(5)** Rip left `92.8×69.4` @ **`25.0`** → `DS2-1/DB2-4` + `DM1-1/2`<br>**(6)** Rip right `150.6×69.4` @ **`25.0`** → `DS2-2..4` + `DM1-3/4, DB1-1/2`<br>**(7)** Rip `91.2×52` block @ **`25.0`** → `DB2-1/2` (`91.2×25.0`)<br>**(8)** Crosscut upper `91.2×26.4` @ **`43.8`** → `P2-2/3` (`43.8×26.4`) + `DB2-3` | **`D1`** (`68.1×52.0`)<br>**`D2`** (`83.5×52.0`)<br>*(2 / 18 finished!)* | `3B`: **`43.8×26.4`** (`P2-2/3`), **`91.2×25.0`** (`DB2-1/2`)<br>`3C`: **`92.8×25.0`** & **`150.6×25.0`** (`DS2×4`, `DB2-4`)<br>`3D`: **`92.8×43.8`** & **`150.6×43.8`** (`DM1×4`, `DB1-1/2`)<br>`3E`: **`46.8×26.4`** (`DB2-3`)<br>*Max strip: **`150.6 cm`*** |
| **Sh 4** | 16 mm | **8** | **(1)** Full rip **`49.6`** → Door strip + Upper `244×71.8`<br>**(2)** Crosscut door strip @ **`119.1`** → `DR1-1`<br>**(3)** Crosscut door strip @ **`119.1`** → `DR1-2` *(matched grain!)*<br>**(4)** Crosscut upper `71.8` @ **`99.8`** → `99.8×71.8` + `143.6×71.8` *(breaks `244 cm`!)*<br>**(5)** Rip left `99.8×71.8` @ **`28.0`** → `DS1-1/2` (`99.8×28.0`)<br>**(6)** Rip left remainder @ **`37.0`** → `DF1` pair (`99.8×37.0`)<br>**(7)** Crosscut `DF1` pair @ **`49.6`** → `DF1-1` + `DF1-2` *(matched grain!)*<br>**(8)** Rip right `143.6×71.8` @ **`28.0`** → `DS1-3/4, DB1-3` (`143.6×28`) + `DF2, DB1-4` (`143.6×43.2`) | **`DR1-1`** (`119.1×49.6`)<br>**`DR1-2`** (`119.1×49.6`)<br>**`DF1-1`** (`49.6×37.0`)<br>**`DF1-2`** (`49.6×37.0`)<br>*(4 / 12 finished!)* | `4C`: **`99.8 × 28.0`** (`DS1-1/2`)<br>`4D`: **`143.6 × 28.0`** (`DS1-3/4`, `DB1-3`)<br>`4E`: **`143.6 × 43.2`** (`DF2-1/2`, `DB1-4`)<br>*Max strip: **`143.6 cm`*** |
| **Sh 5** | 4 mm | **2** *(opt.)* | **(1)** Full rip **`99.6`** → Back strip (`244×99.6`)<br>**(2)** Crosscut @ **`118.5`** → `B1b` + `B1a` blank (`124.9×99.6`)<br>*(Optional with delivery: cut 1-piece **`189.6 × 99.6 cm`** instead if preferred!)* | **`B1b`** (`118.5×99.6`)<br>*(1 / 2 finished!)* | `5B`: **`124.9 × 99.6`** (`B1a`, 1 Cut-Last crosscut to `C3_top − 102`)<br>*Max piece: **`124.9 cm`*** |

### Optional DIY-from-0 Home Sheet Strategy (Save `80 ₪` & Start Immediately!)
- **Recommended DIY Sheet = Sheet 3** (`D1`, `D2`, `P2-2/3`, `DS2×4`, `DB2×4`, `DM1×4`, `DB1-1/2`):
  - **Sheets 1, 2 & 4 (`24` Egoz Wood cuts = `240 ₪`, saving `80 ₪`)** deliver ALL large carcass panels (`C1×2`, `C2×2`, `C3`, `C4`), BOTH doors (`DR1×2`), BOTH bottom fronts (`DF1×2`), `P1×2`, and `N1` dead square off the panel saw!
  - **Every single part on Sheet 3 is `≤ 83.5 cm` long.** Using your `3 mm` home blade (`4 mm` kerf), make **1 single `122 cm` crosscut at `X = 152.0 cm`** right off the start → `152.0 × 122.0 cm` (holds `D1`, `D2`, `DS2-1..3`, `DM1-1..3`, `P2-2`) + `91.6 × 122.0 cm` (holds `DS2-4`, `DB2-1..4`, `DB1-1/2`, `DM1-4`, `P2-3`) — **ZERO `244 cm` rips at home**, and you can cut `D1`, `D2`, `P2-2/3`, and `DS2×4` immediately before the truck even arrives (leaving `DB`/`DM1` for Cut-Last)!

### Per-Sheet Verification & Margin Summary (`2440 × 1220 mm`, Strict `6.0 mm` Kerf, `0` Overlaps, `0` Cut Hits)

| Sheet | Stock | Sequential Cuts | Parts Count | Finished | Max Non-`C1` Strip | Gross Util. | Max X Used (`/ 2440`) | Max Y Used (`/ 1220`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Sheet 1** | 16 mm | **8** (`1→8`) | 6 pcs | **4** (`C1×2, P1×2`) | **`100.0 cm`** | 87.9% | `2379 mm` *(+61 mm spare)* | `1152 mm` *(+68 mm spare)* |
| **Sheet 2** | 16 mm | **8** (`1→8`) | 10 pcs | **5** (`C2×2, C3, C4, N1`) | **`146.6 cm`** | 88.7% | `2421 mm` *(+19 mm spare)* | `1152 mm` *(+68 mm spare)* |
| **Sheet 3** | 16 mm | **8** (`1→8`) | 18 pcs | **2** (`D1, D2`) | **`150.6 cm`** | 93.4% | `2428 mm` *(+12 mm spare)* | `1199 mm` *(+21 mm spare)* |
| **Sheet 4** | 16 mm | **8** (`1→8`) | 12 pcs | **4** (`DR1×2, DF1×2`) | **`143.6 cm`** | 89.3% | `2425 mm` *(+15 mm spare)* | `1158 mm` *(+62 mm spare)* |
| **Sheet 5** | 4 mm | **2** (`1→2`) | 2 pcs | **1** (`B1b`) | **`124.9 cm`** | 63.4% | `1902 mm` *(+538 mm spare)* | `996 mm` *(+224 mm spare)* |
| **TOTAL** | **4×16 + 1×4** | **32 + 2** | **48 pcs** | **15/46 `16 mm` + `B1b`** | **All `≤ 150.6 cm`** | **89.8%** *(16 mm)* | **All `≥ +12 mm`** | **All `≥ +21 mm`** |

---

## 3. Complete Verified Cutlist (48 Wooden Parts, 21 Part Codes)

All dimensions are in **mm** (`Length × Width`), where **Length** is the nominal grain-axis dimension.

> **CRITICAL "CUT LAST" RULE (Real Birch Ply `15.5–15.8 mm` & `13 mm` Rails):**  
> Do **NOT** cut **`DB1`, `DB2`, `DM1`, `S1`**, or **`B1a`** until the main carcass (`C1–C4`, `D1–D2`, `N1–N2`) is assembled, squared, and wall-anchored! Measure each finished bay (front & back, at both slide heights) and your actual plywood thickness `t_measured` with calipers:
> - **Drawer ends & bottom width (`DB1`, `DB2`, `DM1` width):** `W_bay_min − 26.5 − 2 × t_measured` *(nominal **`417 mm`** at `16.0 mm` ply; `~418.5 mm` at `15.6 mm` ply — guarantees `0.5 mm` running clearance on `13 mm` rails instead of zero-clearance binding!)*
> - **Drawer bottom length (`DM1` length):** `DS_length − 2 × t_measured` *(nominal `458 mm`)*
> - **Removable shelves (`S1` length):** Buy your `Ø5 mm` locking pins FIRST! Cut `W_bay_min − 3 mm` (`~473 mm`) for spoon / underside-peg locking pins, or `W_bay_min − 4..6 mm` per datasheet for wrap-around spring clips.
> - **Lower back (`B1a` height):** Measure actual `C3` top face height minus `102 mm` *(nominal **`711 mm`**)*.

### 16 mm Birch Plywood (46 Parts across Sheets 1–4 — Canonical PDF Part Names)

| Code | Part Name (Exact PDF Match) | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet | Arrival Status | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`C1`** | **Outer Side** | 2 | `1900` | `520` | Locked (Vert.) | Sh 1 (`C1-1/2`) | **FINISHED** | Kerf-independent `52.0 cm` direct rips; ready to drill & assemble! |
| **`C2`** | **Top/Bot Panel** | 2 | `968` | `520` | Locked (Horiz.) | Sh 2 (`C2-1/2`) | **FINISHED** | Kerf-independent `52.0 cm` direct rips (`y=1984..2000`, `100..116`) |
| **`C3`** | **Fixed Mid Shelf** | 1 | `968` | `520` | Locked (Horiz.) | Sh 2 (`C3`) | **FINISHED** | Separates drawers & doors (`y=797..813`); top face = `B1a/B1b` seam |
| **`C4`** | **Fixed Top Shelf** | 1 | `968` | `520` | Locked (Horiz.) | Sh 2 (`C4`) | **FINISHED** | Center-supported by `D2`; forms `968×320 mm` top bay |
| **`D1`** | **Lower Divider** | 1 | `681` | `520` | Locked (Vert.) | Sh 3 (`D1`) | **FINISHED** | Splits lower drawer zone into two `476 mm` bays *(or DIY on Sh 3)* |
| **`D2`** | **Upper Divider** | 1 | `835` | `520` | Locked (Vert.) | Sh 3 (`D2`) | **FINISHED** | Supports `C4`; eliminates upper shelf sag (`y=813..1648`) *(or DIY on Sh 3)* |
| **`S1`** | **Removable Shelf** *(CUT LAST)* | 4 | `473`* | `465` | Locked (Span) | Sh 1 (`S1-1/2`), Sh 2 (`S1-3/4`) | Home Strip | **CUT LAST** (`W_bay − 3` nom.); `S1-1` pre-ripped `465`; `S1-2..4` short `49–53 cm` rip |
| **`N1`** | **Top Wall Nailer** | 1 | `968` | `80` | Locked | Sh 2 (`N1`) | **FINISHED** | Flush rear under `C2` (`y=1904..1984`); anchors within `~100 mm` of `C1` |
| **`N2`** | **Wall Nailer** | 2 | `476` | `70` | Locked | Sh 2 (`N2-1/2`) | Home Strip | From `146.6×16.8 cm` strip `2D`; flush rear above `C3` (`y=813..883`) |
| **`P1`** | **Plinth Rail** | 2 | `1000` | `100` | Locked | Sh 1 (`P1-1/2`) | **FINISHED** | `100 mm` tall plinth; front recessed `50 mm` (`42.8×10 cm` = hinge test scrap!) |
| **`P2`** | **Plinth Brace** | 3 | `438` | `100` | Flexible | Sh 2 (`P2-1`), Sh 3 (`P2-2/3`) | Home Strip | `P2-1` from Sh 2 `2D` (`146.6×16.8`); `P2-2/3` from Sh 3 `3B` (`43.8×26.4` — 2 short cuts!) |
| **`DR1`** | **Upper Door** | 2 | `1191` | `496` | Locked (Vert.) | Sh 4 (`DR1-1/2`) | **FINISHED** | Matched vertical grain pair off Sh 4; 3 hinges/door + mandatory magnetic child locks |
| **`DF1`** | **Bot Drawer Front** | 2 | `496` | `370` | Locked (Horiz.) | Sh 4 (`DF1-1/2`) | **FINISHED** | Matched horizontal grain pair off Sh 4 (`370 mm` H, `y=100..470`); `Ø4×25` screws |
| **`DF2`** | **Top Drawer Front** | 2 | `496` | `330` | Locked (Horiz.) | Sh 4 (`DF2-1/2`) | Home Strip | From `143.6×43.2 cm` strip `4E` (`330 mm` H); 2 short `49.6 cm` crosscuts + `33.0 cm` trims |
| **`DS1`** | **Bot Drawer Side** | 4 | `490` | `280` | Locked | Sh 4 (`DS1-1..4`) | Home Strip | Exact `280 mm` strips `4C` (`99.8×28`) & `4D` (`143.6×28`); 4 short `28 cm` crosscuts |
| **`DB1`** | **Bot Drawer End** *(CUT LAST)* | 4 | `417`* | `280` | Flexible | **Sh 3 (`DB1-1/2` rot), Sh 4 (`DB1-3/4`)** | Home Strip | **CUT LAST** (`Sub-Front / Back`, `280 mm` H): `W_bay_min − 26.5 − 2×t_measured` |
| **`DS2`** | **Top Drawer Side** | 4 | `490` | `250` | Locked | Sh 3 (`DS2-1..4`) | Home Strip | Exact `250 mm` strips `3C` (`92.8×25` & `150.6×25`); 4 short `25 cm` crosscuts |
| **`DB2`** | **Top Drawer End** *(CUT LAST)* | 4 | `417`* | `250` | Flexible | Sh 3 (`DB2-1..4`) | Home Strip | **CUT LAST** (`Sub-Front / Back`, `250 mm` H): `W_bay_min − 26.5 − 2×t_measured` |
| **`DM1`** | **Drawer Bottom** *(CUT LAST)* | 4 | `458`* | `417`* | Flexible | Sh 3 (`DM1-1..4`) | Home Strip | **CUT LAST** from Sh 3 `3D` (`92.8×43.8` & `150.6×43.8`): crosscut `45.8 cm` first, then `41.7 cm` trims! |

### 4 mm Birch Plywood (2 Parts on Sheet 5 — Seam at Fixed Mid-Shelf `C3` Top Face `y = 813 mm`)

| Code | Part Name (Exact PDF Match) | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet | Arrival Status | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`B1b`** | **Upper Back (4 mm)** | 1 | `1185` | `996` | Locked (Vert.) | Sh 5 (`B1b`) | **FINISHED** | Covers `y = 813..1998 mm`; screws into `N2` (`y ≈ 845`) + `D2` + perimeter! |
| **`B1a`** | **Lower Back (4 mm)** *(CUT LAST)* | 1 | `711`* | `996` | Locked (Vert.) | Sh 5 (`B1a`) | Home Strip | From `124.9×99.6 cm` blank; cut to measured `C3_top − 102` (`~711 mm`); screws into `C3` center (`y ≈ 805`)! |

*(Note: With truck delivery, you may optionally ask for a **single uncut `189.6 × 99.6 cm` 1-piece `4 mm` back** instead of splitting `B1a`/`B1b` — or keep the 2-piece split if easier to carry through doorways and square solo!)*

---

## 4. Short Home-Cutting Sequence (ZERO `244 cm` Strips & ZERO Long Rips — Max Home Cut `53.4 cm`!)

Before cutting `DB1`, `DB2`, and `DM1`, **complete the `500 mm × 13 mm/side` rail pre-cut check** in `02-hardware-and-mechanisms.md` §1.3 (confirm real thickness, rear screw hole `≤475 mm`, and `D1` hole stagger pattern!).

- **Stage A — Check Finished Pieces & Make ONLY Pre-Assembly Short Cuts (`≤ 49.6 cm`):**
  1. **Verify & label all 16 finished pieces:** `C1-1/2`, `C2-1/2`, `C3`, `C4`, `D1`, `D2`, `DR1-1/2`, `DF1-1/2`, `P1-1/2`, `N1`, and `B1b` (save Sheet 1's `42.8 × 10.0 cm` offcut for your `Ø35 mm` hinge-cup depth test bore!).
  2. **Sheet 2 `2D` (`146.6 × 16.8 cm`):** Crosscut 2× **`N2`** (`476 mm`, rip to `70 mm`) and 1× **`P2-1`** (`438 mm`, rip to `100 mm`) — bonus spacer/jig offcuts!
  3. **Sheet 3 `3B` (`43.8 × 26.4 cm`):** Rip 2× **`P2-2` & `P2-3`** (`438 × 100 mm` — 2 quick `43.8 cm` cuts!).
  4. **Optional now (or with Stage B):**
     - Sheet 4 `4C` (`99.8 × 28.0 cm`) & `4D` (`143.6 × 28.0 cm`): 4 short `28 cm` crosscuts at `490 mm` for **`DS1-1..4`** — **STOP and hold the `4D` tail uncut for Cut-Last `DB1-3`!**
     - Sheet 4 `4E` (`143.6 × 43.2 cm`): 2 short `49.6 cm` crosscuts + `33.0 cm` trims for grain-matched **`DF2-1` & `DF2-2`** — **STOP and hold the tail uncut for Cut-Last `DB1-4`!**
     - Sheet 3 `3C` (`92.8 × 25.0 cm` & `150.6 × 25.0 cm`): 4 short `25 cm` crosscuts at `490 mm` for **`DS2-1..4`** — **STOP and hold the `92.8 cm` tail uncut for Cut-Last `DB2-4`!**
  5. **Assemble plinth, carcass (`C1–C4`, `D1–D2`, `N1–N2`), square & fasten `B1a`/`B1b` (cut `B1a` to measured `C3_top − 102` from Sheet 5 `5B`), and WALL-ANCHOR IN PHASE 4!**

- **Stage B — CUT LAST (After Carcass Is Assembled, Squared & Wall-Anchored!):**
  - **Drawer Ends & Bottoms (`DB1`, `DB2`, `DM1`) — Measure `W_bay_min` & `t_measured` first (`~417 mm` @ `16.0` / `~418.5 mm` @ `15.6`):**
    1. **Sheet 4 tails (`DB1-3`, `DB1-4`):** Crosscut `DB1-3` from `4D` tail (`280 mm` width already exact!); crosscut & trim `DB1-4` (`280 mm` wide) from `4E` tail (`+15 mm` spare at `6 mm` kerf!).
    2. **Sheet 3 `3B`, `3C` tail & `3E` (`DB2-1..4`):** Crosscut `DB2-1` & `DB2-2` from `91.2 × 25.0 cm` strip (`250 mm` exact!); crosscut `DB2-4` from `92.8 × 25.0 cm` tail (`250 mm` exact!); trim `DB2-3` from `46.8 × 26.4 cm` blank (`3E`).
    3. **Sheet 3 `3D` (`92.8 × 43.8 cm` & `150.6 × 43.8 cm` — ZERO long rips!):** Crosscut into **4 pieces at `45.8 cm` (`DM1-1..4`)** + **2 pieces at `28.0 cm` (`DB1-1/2`)** FIRST (`+12 mm` length spare!), then trim each short piece (`≤ 45.8 cm`!) to your exact measured Cut-Last width (`W_bay_min − 26.5 − 2×t_measured ≈ 417–418.5 mm`, `+21 mm` width spare!).
  - **All 4 Removable Shelves (`S1-1..4`):** Buy your `Ø5 mm` locking pins first, measure actual upper bays, and finish:
    - `S1-1` (`53.4 × 46.5 cm`, Sh 1): **1 short crosscut** to `W_bay − 3` (`~473 mm`; width `465 mm` already finished!).
    - `S1-2` (`53.4 × 52.0 cm`, Sh 1): **1 short `53.4 cm` rip** to `465 mm` (longest home cut in the entire build!) + **1 crosscut** to `~473 mm`.
    - `S1-3` & `S1-4` (`49.2 × 52.0 cm` each, Sh 2): **1 short `49.2 cm` rip** to `465 mm` + **1 crosscut** to `~473 mm`.

---

## 5. Edge Prep Note (Edge Banding Skipped by Choice)

The user chose to **skip edge banding and lacquer**, letting the natural multi-ply birch edges show — simply ease and round all exposed toddler-zone edges (`DF1–DF2`, `DR1`, `C1–C4`, `S1`) to a smooth **`R2–3 mm` radius** with `180–220 grit` sandpaper. *(For reference, if edge banding is ever added later: exposed front/door/drawer edges total **`24.60 m`**, plus **`7.26 m`** optional drawer-box top edges = **`31.85 m`** net.)*

---

## 6. Sensitivity Analysis — Cut Budget, Squaring Shave, Rail Type & Shelf Count (`2440 × 1220 mm`)

| Scenario (`2440 × 1220 mm` sheets) | `16 mm` Sheets | Gross Util. | Shop / Rail Notes |
| :--- | :---: | :---: | :--- |
| **LOCKED v4 (Unified Carcass-First 32+2 seq cuts, `6 mm` kerf)** | **4 sheets** | **89.8%** | **16 / 48 finished**, **0× `244 cm` strips (`≤ 150.6 cm`)**, **`≥ +12 mm` X & `≥ +21 mm` Y** spare! |
| Same @ **`6 mm` kerf + free `5 mm` squaring shave** on `x=0`/`y=0` (`2435 × 1215`) | **4 sheets** | **90.4%** | **100% still fits** exact 32-cut layout with **`+16 mm` Y spare** even on tightest Sheet 3! |
| Same @ **`5 mm` kerf** *(3 mm blade + 2 mm safety)* | **4 sheets** | **89.8%** | Adds `+2..6 mm` extra margin on every strip |
| Same @ **`4 mm` kerf** *(3 mm blade + 1 mm safety)* | **4 sheets** | **89.8%** | Unlocks **1-cut `X = 152.0 cm` zero-long-rip DIY layout on Sheet 3**! |
| **Concealed undermount `500 mm` rails** (`434 mm` inner W), `5 mm` kerf | **4 sheets** | **90.4%** | Still fits exact 32-cut 4-sheet layout at `5 mm` kerf! |
| **6 removable `S1` shelves** (instead of 4), `6 mm` kerf | 5 sheets | 74.8% | Adding 2× `S1` pushes net area over the 4-sheet packable ceiling (`+212 ₪` + `80 ₪` cutting) |
