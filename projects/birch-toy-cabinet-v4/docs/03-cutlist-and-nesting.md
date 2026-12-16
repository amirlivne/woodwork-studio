# 03 — Cutlist, Plywood Nesting & Shop Cutting Guide (v4 — Full-Size 200×100 cm, 500 mm Rails, Kia Sportage 14-Cut Build)

> **Locked v4 Specification:** `2000 mm H × 1000 mm W × 524 mm carcass D` (`542 mm` overall depth incl. 16 mm overlay fronts + 2 mm bumpers)  
> **v4 Layout:** **4 split drawers** (2 per side, all 16 mm birch ply, `y = 100..803 mm`, sized for your existing **`500 mm` drawer rails** with `30 mm` rear margin inside `D_int = 520 mm`!) + **2 matched-grain upper doors** (`1191 × 496 mm`) + **4 removable upper shelves** (`S1 = 474 × 465 mm`, 2 per bay on `16× Ø5 mm` anti-tip locking pins) + **fixed `C4` top penthouse bay** (`968 × 320 mm`) + **2-piece split `4 mm` back** (`B1a` `703×996` + `B1b` `1193×996` meeting invisibly on fixed shelf `C3` centerline `y = 805 mm`)  
> **Actual Sheet Stock:** **`2440 × 1220 mm`** birch plywood (`2.977 m²`/sheet; face grain along `2440 mm` length)  
> **Saw Kerf & Factory-Edge Trim:** Verified strictly for **worst-case `5 mm` kerf** AND **`5 mm` factory-edge trim on ALL 4 edges** (usable area `2430 × 1210 mm`).  
> **Transport-Ready Breakdown:** Every sheet breaks down at the lumberyard with **ONLY 2–3 straight cuts (`14` cuts total across all 5 sheets)** so ALL resulting chunks fit cleanly inside a **2021 Kia Sportage (rear seats folded)**!  
> **Generated Assets:** [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## 1. Material Order, Cost & Nesting Summary

| Sheet Stock (`2440 × 1220 mm`) | Qty to Order | Unit Price (ex-VAT / incl. 18% VAT) | Subtotal (incl. VAT) | Parts Cut | Net Part Area | Gross Sheet Area | Gross / Usable Util. |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **16 mm Birch Plywood** | **4 sheets** | `180 ₪` / `212.4 ₪` | **`849.6 ₪`** | 46 pcs | `10.701 m²` | `11.907 m²` | **89.9% / 91.0%** |
| **4 mm Birch Plywood** *(2-pc Back)* | **1 sheet** | `100 ₪` / `118.0 ₪` | **`118.0 ₪`** | 2 pcs (`B1a/B1b`) | `1.888 m²` | `2.977 m²` | **63.4% / 64.2%** |
| **Total Plywood** | **5 sheets** | — | **`967.6 ₪`** *(~`968 ₪`)* | **48 pcs** | `12.589 m²` | `14.884 m²` | **84.6% / 85.7%** |

*(Restores the full **`200 × 100 cm`** target height & width of v1/v2 at the **`968 ₪`** 4-sheet price of v3 — saving **1 full `16 mm` sheet** = `212.4 ₪` wood + cutting vs v1/v2, while reusing your existing **`500 mm` rails** at `0 ₪` new slide cost!)*

---

## 2. Lumberyard 14-Cut Rough Breakdown Card (Kia Sportage 2021 Transport)

Hand this table directly to the lumberyard panel-saw operator (**only 2–3 straight cuts per sheet = 14 cuts total**, verified for `5 mm` kerf). Dashed amber lines on [`sheet-layouts.svg`](./sheet-layouts.svg) show each cut visually.

> **Panel-Saw Pro Tip (`53.0 cm` Rough vs `52.0 cm` Exact):**  
> - **Default (`53.0 cm` rough rip):** Leaves `+5..10 mm` trim margin on every carcass panel so you finish every edge cleanly at home on your own saw.  
> - **Optional Time-Saver (`52.0 cm` exact rip):** If the lumberyard uses a precision sliding panel saw, ask them to trim `5 mm` off the factory bottom edge and rip all 4 structural `16 mm` sheets to **exact `52.0 cm`** in one batch — giving you dead-straight, matched `520 mm` carcass depth across every side/shelf/divider AND `+10 mm` extra breathing room on Strip B!

| Sheet | Stock | Cuts | Lumberyard Cut Sequence (5 mm Kerf) | Resulting Chunks (`cm`) | Kia Sportage 2021 Fit |
| :---: | :---: | :---: | :--- | :--- | :--- |
| **Sh 1** | 16 mm | **3** | **1.** Full crosscut @ **`193.0 cm`** → `1D`<br>**2.** Rip `193 cm` block @ **`53.0 cm`** → `1A`<br>**3.** Rip remainder @ **`53.0 cm`** *(y=`106.5 cm`)* → `1B`, `1C` | `1A`: `193.0 × 53.0` (`C1-1`)<br>`1B`: `193.0 × 53.0` (`C1-2`)<br>`1C`: `193.0 × 15.0` (`N1, N2-1, P2-1`)<br>`1D`: `122.0 × 50.5` (`S1-1/2, N2-2`) | `1A/1B/1C`: **Passenger side** (`4.8 cm` thick stack!)<br>`1D`: **FLAT in trunk** |
| **Sh 2** | 16 mm | **3** | **1.** Full rip @ **`53.0 cm`** → Strip A + Strip B<br>**2.** Crosscut Strip A @ **`97.8 cm`** → `2A`, `2B`<br>**3.** Crosscut Strip B @ **`100.6 cm`** → `2C`, `2D` | `2A`: `97.8 × 53.0` (`C2-1`)<br>`2B`: `145.7 × 53.0` (`C2-2, S1-3`)<br>`2C`: `100.6 × 68.5` (`DS1-1/2, DF1-1/2`)<br>`2D`: `142.9 × 68.5` (`DS1-3/4, DB1-1/2, DF2-1/2`) | **All 4 FLAT in trunk** (`≤ 145.7 × 68.5 cm`) |
| **Sh 3** | 16 mm | **3** | **1.** Full rip @ **`53.0 cm`** → Strip A + Strip B<br>**2.** Crosscut Strip A @ **`97.8 cm`** → `3A`, `3B`<br>**3.** Crosscut Strip B @ **`121.7 cm`** → `3C`, `3D` | `3A`: `97.8 × 53.0` (`C3`)<br>`3B`: `145.7 × 53.0` (`C4, S1-4`)<br>`3C`: `121.7 × 68.5` (`DR1-1, P1-1`)<br>`3D`: `121.8 × 68.5` (`DR1-2, P1-2`) | **All 4 FLAT in trunk** (`≤ 145.7 × 68.5 cm`, `+21 mm` door margin!) |
| **Sh 4** | 16 mm | **3** | **1.** Full rip @ **`53.0 cm`** → Strip A + Strip B<br>**2.** Crosscut Strip A @ **`154.5 cm`** → `4A`, `4B`<br>**3.** Crosscut Strip B @ **`93.2 cm`** → `4C`, `4D` | `4A`: `154.5 × 53.0` (`D1, D2`)<br>`4B`: `89.0 × 53.0` (`DB2-1..3, P2-2/3`)<br>`4C`: `93.2 × 68.5` (`DS2-1, DB2-4, DM1-1/2`)<br>`4D`: `150.3 × 68.5` (`DS2-2..4, DM1-3/4, DB1-3/4`) | **All 4 FLAT in trunk** (`≤ 154.5 × 68.5 cm`) |
| **Sh 5** | 4 mm | **2** | **1.** Full rip @ **`100.5 cm`** *(or exact `99.6 cm`; discard `21 cm` scrap)*<br>**2.** Crosscut @ **`121.0 cm`** → `5A`, `5B` | `5A`: `121.0 × 100.5` (`B1b` `1193×996`)<br>`5B`: `122.5 × 100.5` (`B1a` `703×996`) | **Both FLAT in trunk** (`≤ 122.5 × 100.5 cm`) |

**Total Cargo Load:** **15 flat chunks** behind the normal front seats (`≤ 154.5 × 100.5 cm`, single-stack height only **`21.6 cm`** vs `73 cm` tailgate!) + **only 3 narrow strips** (`193 × 53/15 cm`, **`4.8 cm`** thick) riding safely along the passenger side with the front passenger seat slid forward.

### Per-Sheet Utilization Summary (`2440 × 1220 mm`, Strict `5 mm` Kerf + `5 mm` Edge Trim)

| Sheet | Stock | Rough Cuts | Parts Count | Gross / Usable Util. | Max X Used (`/ 2435`) | Max Y Used (`/ 1215`) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Sheet 1** | 16 mm | 3 | 8 pcs | 87.5% / 88.6% | `2411 mm` *(24 mm spare)* | `1170 mm` *(45 mm spare)* |
| **Sheet 2** | 16 mm | 3 | 13 pcs | 90.8% / 92.0% | `2431 mm` *(4 mm spare)* | `1190 mm` *(25 mm spare)* |
| **Sheet 3** | 16 mm | 3 | 7 pcs | 87.6% / 88.7% | `2430 mm` *(5 mm spare)* | `1136 mm` *(79 mm spare)* |
| **Sheet 4** | 16 mm | 3 | 18 pcs | 93.5% / 94.7% | `2428 mm` *(7 mm spare)* | `1208 mm` *(7 mm spare)* |
| **Sheet 5** | 4 mm | 2 | 2 pcs | 63.4% / 64.2% | `1918 mm` *(517 mm spare)* | `1001 mm` *(214 mm spare)* |

---

## 3. Complete Verified Cutlist (48 Wooden Parts, 21 Part Codes)

All dimensions are in **mm** (`Length × Width`), where **Length** is the nominal grain-axis dimension.

### 16 mm Birch Plywood (46 Parts across Sheets 1–4)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet(s) / Chunk | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`C1`** | Outer Side Panel (L / R) | 2 | `1900` | `520` | Locked (Vert.) | Sh 1 (`1A`, `1B`) | Both outer sides on Sheet 1 (`+25 mm` length margin!) |
| **`C2`** | Top / Bottom Carcass Panel | 2 | `968` | `520` | Locked (Horiz.) | Sh 2 (`2A`, `2B`) | Fixed top (`y=1984..2000`) & bottom (`y=100..116`) |
| **`C3`** | Fixed Mid Shelf (Zone Divider) | 1 | `968` | `520` | Locked (Horiz.) | Sh 3 (`3A`) | Separates drawers & doors (`y=797..813`); carries `B1a/B1b` back seam |
| **`C4`** | Fixed Top Shelf (Penthouse Floor) | 1 | `968` | `520` | Locked (Horiz.) | Sh 3 (`3B`) | Center-supported by `D2`; forms `968×320 mm` top bay |
| **`D1`** | Lower Center Divider | 1 | `681` | `520` | Locked (Vert.) | Sh 4 (`4A`) | Splits lower drawer zone into two `476 mm` bays |
| **`D2`** | Upper Center Divider | 1 | `835` | `520` | Locked (Vert.) | Sh 4 (`4A`) | Supports `C4`; eliminates upper shelf sag (`y=813..1648`) |
| **`S1`** | Removable Shelf | 4 | `474` | `465` | Locked (Span) | Sh 1 (`1D`), Sh 2 (`2B`), Sh 3 (`3B`) | 2 removable shelves per bay on `16× Ø5 mm` anti-tip pins |
| **`N1`** | Top Wall Nailer | 1 | `968` | `80` | Locked | Sh 1 (`1C`) | Flush rear under `C2` (`y=1904..1984`) |
| **`N2`** | Mid Wall Nailer | 2 | `476` | `70` | Locked | Sh 1 (`1C`, `1D`) | Flush rear above `C3` (`y=813..883`) |
| **`P1`** | Plinth Front / Back Rail | 2 | `1000` | `100` | Locked | Sh 3 (`3C`, `3D`) | `100 mm` tall plinth; front recessed `50 mm` |
| **`P2`** | Plinth Side / Center Brace | 3 | `438` | `100` | Flexible | Sh 1 (`1C`), Sh 4 (`4B`) | Flush with `C1` outer sides & centered under `D1` (`470−32`) |
| **`DR1`** | Upper Door (Full Overlay) | 2 | `1191` | `496` | Locked (Vert.) | Sh 3 (`3C`, `3D`) | Vertical grain matched across Sheet 3 center seam (`+21 mm` margin!) |
| **`DF1`** | Bottom Drawer Front (`370 mm`) | 2 | `496` | `370` | Locked (Horiz.) | Sh 2 (`2C`) | Continuous horizontal grain across L/R pair (`y=100..470`) |
| **`DF2`** | Upper Drawer Front (`330 mm`) | 2 | `496` | `330` | Locked (Horiz.) | Sh 2 (`2D`) | Continuous horizontal grain across L/R pair (`y=473..803`) |
| **`DS1`** | Bottom Drawer Side (`280 mm`) | 4 | `490` | `280` | Locked | Sh 2 (`2C`, `2D`) | `490 mm` box length for `500 mm` rails (`30 mm` rear gap) |
| **`DB1`** | Bottom Drawer End (`280 mm`) | 4 | `418` | `280` | Flexible | Sh 2 (`2D`), Sh 4 (`4D`, `R`) | Fits between `DS1` (`450 − 32 = 418 mm`) |
| **`DS2`** | Upper Drawer Side (`250 mm`) | 4 | `490` | `250` | Locked | Sh 4 (`4C`, `4D`) | `490 mm` box length for `500 mm` rails (`30 mm` rear gap) |
| **`DB2`** | Upper Drawer End (`250 mm`) | 4 | `418` | `250` | Flexible | Sh 4 (`4B`, `4C`) | Fits between `DS2` (`450 − 32 = 418 mm`) |
| **`DM1`** | Drawer Bottom (`16 mm` Inset) | 4 | `458` | `418` | Flexible | Sh 4 (`4C`, `4D`) | Structural 16 mm inset bottom (`490 − 32 = 458 mm`); zero sag |

### 4 mm Birch Plywood (2 Parts on Sheet 5 — Hidden Seam on `C3` Centerline `y = 805 mm`)

| Code | Part Description | Qty | Length (mm) | Width (mm) | Grain Lock | Sheet / Chunk | Notes |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **`B1a`** | Lower Back Panel (`4 mm`) | 1 | `703` | `996` | Locked (Vert.) | Sh 5 (`5B`) | Covers `y = 102..805 mm`; `8 mm` glue+screw bearing on `C3` |
| **`B1b`** | Upper Back Panel (`4 mm`) | 1 | `1193` | `996` | Locked (Vert.) | Sh 5 (`5A`) | Covers `y = 805..1998 mm`; `8 mm` glue+screw bearing on `C3` (`703+1193=1896 mm`) |

---

## 4. Home Finish-Cutting Sequence (From Your 17 Transport Chunks)

Before cutting `DB1`, `DB2`, and `DM1`, **complete the 4-point `500 mm` rail pre-cut check** in `02-hardware-and-mechanisms.md` §1.2 (confirm side-mount thickness `12.7 mm`/side vs concealed undermount — see §6 below!).

- **Sheet 1 Chunks (`1A–1D`):**
  1. `1A` & `1B` (`193.0 × 53.0 cm`): Trim factory edges (`5 mm`) and finish-cut **`C1-1` & `C1-2`** (`1900 × 520 mm`).
  2. `1C` (`193.0 × 15.0 cm`): Crosscut & rip **`N1`** (`968 × 80`), **`N2-1`** (`476 × 70`), and **`P2-1`** (`438 × 100`).
  3. `1D` (`50.5 × 122.0 cm`): Crosscut **`S1-1` & `S1-2`** (`474 × 465 mm`) and **`N2-2`** (`476 × 70 mm`); save the `500 × 195 mm` spare offcut for Ø35 mm hinge-cup depth test bores!
- **Sheet 2 Chunks (`2A–2D`):**
  1. `2A` (`97.8 × 53.0 cm`) & `2B` (`145.7 × 53.0 cm`): Trim to `520 mm` wide and crosscut **`C2-1`** (`968`), **`C2-2`** (`968`), and **`S1-3`** (`474 × 465 mm`).
  2. `2C` (`100.6 × 68.5 cm`): Sub-rip `280 mm` (**`DS1-1/2`** `490×280`) and `370 mm` (**`DF1-1/2`** `496×370`, continuous horizontal grain!). *(Tip: with a 3 mm home blade you get `+10 mm` length spare here!)*
  3. `2D` (`142.9 × 68.5 cm`): Sub-rip `280 mm` (**`DS1-3/4`** `490×280` + **`DB1-1`** `418×280`) and `330 mm` (**`DF2-1/2`** `496×330` grain-matched + **`DB1-2`** `418×280`).
- **Sheet 3 Chunks (`3A–3D`):**
  1. `3A` (`97.8 × 53.0 cm`) & `3B` (`145.7 × 53.0 cm`): Trim to `520 mm` wide and crosscut **`C3`** (`968`), **`C4`** (`968`), and **`S1-4`** (`474 × 465 mm`).
  2. `3C` & `3D` (`121.7 × 68.5 cm` each): Sub-rip `496 mm` → **`DR1-1` & `DR1-2`** (`1191 × 496 mm`, vertical grain matched across the center rough cut, `+21 mm` margin!), and rip `100 mm` from the top strip → **`P1-1` & `P1-2`** (`1000 × 100 mm`).
- **Sheet 4 Chunks (`4A–4D`):**
  1. `4A` (`154.5 × 53.0 cm`): Trim to `520 mm` wide and crosscut **`D1`** (`681`) & **`D2`** (`835`).
  2. `4B` (`89.0 × 53.0 cm`): Sub-rip `250 mm` → **`DB2-1` & `DB2-2`** (`418×250`), then from the upper half cut **`DB2-3`** (`418×250`) + **`P2-2` & `P2-3`** (`438×100` stacked).
  3. `4C` (`93.2 × 68.5 cm`): Sub-rip `250 mm` (**`DS2-1`** `490×250` + **`DB2-4`** `418×250`) and `418 mm` (**`DM1-1/2`** `458×418`).
  4. `4D` (`150.3 × 68.5 cm`): Sub-rip `250 mm` (**`DS2-2/3/4`** `490×250`) and `418 mm` (**`DM1-3/4`** `458×418` + **`DB1-3/4`** rotated `280×418`).
- **Sheet 5 Chunks (`5A–5B`, 4 mm Back):**
  1. `5A` (`121.0 × 100.5 cm`): Trim to **`B1b`** (`1193 × 996 × 4 mm`).
  2. `5B` (`122.5 × 100.5 cm`): Trim to **`B1a`** (`703 × 996 × 4 mm`), leaving a `512 × 1000 mm` spare 4 mm sheet.

---

## 5. Edge Prep Note (Edge Banding Skipped by Choice)

The user chose to **skip edge banding and lacquer**, letting the natural multi-ply birch edges show — simply ease and round all exposed toddler-zone edges (`DF1–DF2`, `DR1`, `C1–C4`, `S1`) to a smooth **`R2–3 mm` radius** with `180–220 grit` sandpaper. *(For reference, if edge banding is ever added later: exposed front/door/drawer edges total **`24.60 m`**, plus **`7.26 m`** optional drawer-box top edges = **`31.86 m`** net.)*

---

## 6. Sensitivity Analysis — Kerf, Trim, Rail Type & Shelf Count (`2440 × 1220 mm`)

| Scenario (`2440 × 1220 mm` sheets) | `16 mm` Sheets | Gross Util. | Shop / Rail Notes |
| :--- | :---: | :---: | :--- |
| **LOCKED v4 (`2000×1000×524`, `500 mm` rails, `4 S1`, 14-cut Sportage, `5 mm` kerf + `5 mm` trim)** | **4 sheets** | **89.9%** | `968 ₪` total; uniform `53.0 cm` rough rip (`52.0 cm` exact option) on all 4 sheets! |
| Same @ **`3 mm` kerf**, `5 mm` trim | **4 sheets** | 89.9% | Adds `+6..12 mm` extra length margin on Sheets 2 & 4 home chunks |
| Same @ **`5 mm` kerf**, `0 mm` trim (square factory edges) | **4 sheets** | 89.9% | Adds `+10 mm` extra length & width margin on every sheet |
| **Concealed undermount `500 mm` rails** (`434 mm` inner W), `5 mm` kerf, **`0 mm` trim** | **4 sheets** | **90.4%** | **STILL fits on 4 sheets** with Sportage rough cuts when factory edges are kept square! |
| Concealed undermount `500 mm` rails (`434 mm` inner W), `5 mm` kerf + `5 mm` trim | 5 sheets | 72.3% | Exceeds `2430 × 1210` trimmed envelope by `8 mm` X / `4 mm` Y (use `0 mm` trim or `3 mm` kerf to stay on 4 sheets!) |
| **6 removable `S1` shelves** (instead of 4), `5 mm` kerf + `5 mm` trim | 5 sheets | 74.9% | Adding 2× `S1` pushes net area to `11.142 m²` > `~11.06 m²` 4-sheet packable ceiling (`+212 ₪`) |
