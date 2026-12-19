# 04 — Independent Verification Report & Workshop Assembly Guide (v4 — 500 mm Rails, Full 200 × 100 cm on 4 Sheets, 6 mm Cut Budget)

> **Audit Status:** **ALL PRE-BUILD AUDIT FIXES APPLIED (`#135` build-audit + `#136` geo-audit + `#137` / `#139` locked decisions)**  
> **Variant:** **v4 Recommended Build (`500 mm × 13 mm/side` Existing Rails)** — **Full `2000 × 1000 × 524 mm` Carcass (`542 mm` Overall, excluding pulls)** on **ONLY `4 × 16 mm` sheets + `1 × 4 mm` back sheet = 5 sheets total** (`2440 × 1220 mm` birch plywood; **Unified Carcass-First, Zero-`244 cm` Sequential 8-Cut Layout**: Egoz Wood `4 × 16 mm` + `32` cuts + delivery = **`1,140 ₪` ex-VAT / `1,345 ₪` incl. 18% VAT**, OR `3` yard sheets + DIY Sheet 3 = **`1,060 ₪` ex-VAT / `1,251 ₪` incl. VAT** saving `80 ₪`, + `1 × 4 mm` back `+100 / +118 ₪`), WITH **`6.0 mm` per cut (`3 mm` blade + `3 mm` safety)** on direct square edges (`edge_trim = 0`, `Y spare ≥ +21 mm` on every sheet!), **15 / 46 `16 mm` parts (+ `B1b`) arriving 100% finished**, **ZERO `244 cm` strips left over (`max non-C1 ≤ 150.6 cm`)**, and **`0 ₪` for new slides!** *(v1, v2, and v3 snapshots preserved 100% untouched)*  
> **Layout:** **4 Deep Split Drawers** (`2 cols × 2 tiers`, nominal `449 × 490 mm` outer / **`417 × 458 mm` inner — CUT `DB1`/`DB2`/`DM1` LAST after measuring assembled carcass!**) + **2 Matched-Grain `1191 × 496 mm` Full-Overlay Doors** (w/ **required** magnetic child locks) + **Fixed `C4` Penthouse (`968 × 320 mm`)** + **4 Removable Upper Shelves (nominal `S1 = 473 × 465 mm` — BUY PINS FIRST & CUT LAST!)** on `Ø5 mm` anti-tip locking pins (`y = 1091 / 1379 mm` default 32 mm grid) + **2-Piece Split `4 mm` Back (`B1a` + `B1b`, seam at `C3` top `y = 813 mm`)**  
> **Audited Deliverables:** [`01-design-and-ergonomics.md`](./01-design-and-ergonomics.md) | [`02-hardware-and-mechanisms.md`](./02-hardware-and-mechanisms.md) | [`03-cutlist-and-nesting.md`](./03-cutlist-and-nesting.md) | [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## Part A — Independent Verification Checklist & Audit Results

All dimensional math, part tables, `2440 × 1220 mm` sheet bounds (`edge_trim = 0` direct square-edge cuts with `X spare ≥ +12 mm` and `Y spare ≥ +21 mm` on every sheet — comfortably passing even a `5 mm` 2-edge or 4-edge trim!), **`6.0 mm` per cut (`3 mm` saw blade + `3 mm` safety allowance)**, the **Unified Carcass-First, Zero-`244 cm` Sequential 8-Cut Layout (`1 → 8` × 4 + `1 → 2` on Sheet 5)**, real-ply (`15.5–15.8 mm`) fit tolerances, structural deflections, hardware capacities, SVG diagrams, and 3D `project.json` geometry/kinematics are synchronized across all v4 files.

### 1. Cross-Document Consistency & Snapshot Preservation Audit

| Audit Item | Verified Locked v4 Value | Files Checked | Status |
| :--- | :--- | :--- | :---: |
| **Outer Dimensions (`H × W × D`)** | **`2000 × 1000 × 524 mm`** carcass (**`542 mm`** overall w/ `16 mm` fronts + `2 mm` bumpers, **excluding pulls**) | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Internal Carcass Depth (`D_int`)** | **`520 mm`** unobstructed (**`30–32 mm`** rear clearance behind `490 mm` drawer boxes — fits ALL standard `500 mm` rail families!) | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Sheet Stock, Cut Budget & Cost** | **`2440 × 1220 mm`** birch ply: **4 × `16 mm`** (`180 ₪` ea) + **4 × `8` cuts** (`80 ₪/sheet`) + **delivery** (`100 ₪`) = **`1,140 ₪` ex-VAT / `1,345 ₪` incl. 18% VAT** *(OR **3 yard sheets + DIY Sheet 3** = **`1,060 ₪` ex-VAT / `1,251 ₪` incl. VAT**, saving `80 ₪`!)* + **1 × `4 mm` back** (`+100 / +118 ₪`); **`6.0 mm` per cut (`3 mm` blade + `3 mm` safety)**, `X spare ≥ +12 mm`, **`Y spare ≥ +21 mm`** | `01`, `02`, `03`, `.py`, `project.json` | **PASS** |
| **Back Panel (`B1a` + `B1b`)** | 2-piece horizontal split `4 mm` plywood meeting at **`C3` top face (`y = 813 mm`)**: **`B1a = 711 × 996 mm`** (`y = 102..813`, cut to measured `C3_top − 102`, fastened into `C3` center `y ≈ 805` w/ full `16 mm` bearing) + **`B1b = 1185 × 996 mm`** (`y = 813..1998`, fastened into `N2` at `y ≈ 845` + `D2`); `711 + 1185 = 1896 mm` *(with truck delivery, keeping a single `1896 × 996 mm` back panel is also fine if preferred!)* | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Bay Count & Widths** | 2 equal **`476 mm`** nominal bays (`16 + 476 + 16 + 476 + 16 = 1000 mm`; `~476.2 mm` at `t = 15.6 mm`); `968 mm` full-width penthouse bay | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Complete Bill of Parts Match** | **21 unique part codes / 48 total wooden parts** (`46 × 16 mm` + `2 × 4 mm`) — 100% exact qty, thickness, nominal `L × W`, and grain match | `01` == `03` == `.py` == `project.json` | **PASS** |
| **Unified Carcass-First Zero-`244 cm` Sequential 8-Cut Layout** | **32 strict sequential guillotine cuts (`1 → 8` × 4)** on `16 mm` + **2 cuts (`1 → 2`)** on `4 mm` Sh 5; **0 part intersections**, `≥6.0 mm` kerf; kerf-independent `52.0 cm` direct rips on **both Sh 1 & Sh 2**; **15 / 46 `16 mm` parts (+ `B1b`) arrive 100% FINISHED** (all 8 carcass panels, both doors `DR1`, both `DF1` fronts, `P1-1/2`, `N1`); **ZERO `244 cm` strips (`max non-C1 = 150.6 cm`)**; **Sheet 3** is ideal optional DIY-from-0 sheet (max piece `83.5 cm`, 1 crosscut @ `152.0 cm`, zero long rips!) | `01`, `03`, `.py`, `sheet-layouts.svg`, `project.json` | **PASS** |
| **v1, v2 & v3 Preservation** | All 3 earlier snapshots (`birch-cabinet-plan{,-v2,-v3}/` & `projects/birch-toy-cabinet{,-v2,-v3}/`) verified **100% untouched** | `git status` + byte-for-byte check | **PASS** |

### 2. Dimensional, Tolerance & Hardware Math Audit (Including Real `15.5–15.8 mm` Birch Ply)

| Calculation | Exact Formula & Verified Result | Status |
| :--- | :--- | :---: |
| **Carcass Outer Width** | `16 (C1 L) + 476 (Bay L) + 16 (D1/D2) + 476 (Bay R) + 16 (C1 R) = 1000 mm` *(at real `t = 15.6 mm`: carcass is `999.2 mm` wide, `P1` overhangs `0.4 mm`/side, outer reveals `1.6 mm` — or trim `DR1`/`DF*` after measuring carcass)* | **PASS** |
| **Front Elevation Width** | `2 (L rev) + 496 (L front) + 4 (center gap) + 496 (R front) + 2 (R rev) = 1000 mm` | **PASS** |
| **Carcass Structural Height** | `100 (plinth) + 16 (C2) + 681 (D1) + 16 (C3) + 835 (D2) + 16 (C4) + 320 (top bay) + 16 (C2) = 2000 mm` *(penthouse grows `+1.6 mm` to `321.6 mm` at `t = 15.6 mm`)* | **PASS** |
| **Front Elevation Height** | `100 (plinth) + 370 (DF1) + 3 + 330 (DF2) + 4 + 1191 (DR1) + 2 (top rev) = 2000 mm` | **PASS** |
| **Plinth Depth & Recess** | `50 mm` toe-kick recess + `16 (P1 front) + 438 (P2) + 16 (P1 back) = 520 mm` (flush at rear; `68 mm` recess behind drawer fronts) | **PASS** |
| **Drawer Box Width — CUT LAST (`13.0 mm/side` Rails)** | Nominal **`DB1`/`DB2`/`DM1` width = `417 mm`** → `449 mm` outer box (`1.0 mm` total running clearance in `476 mm` bay with `2 × 13.0 mm` rails!). **CRITICAL:** Real ply (`15.5–15.8 mm`) shifts both bay width and box width (`40 − 2.5t` sensitivity). **Cut `DB1`, `DB2`, `DM1` LAST** after carcass is assembled, squared, and wall-anchored: **`DB = DM1_width = W_bay_min − 26.5 − 2 × t_measured`** (`417.5 mm` at `t = 16.0` / `418.5 mm` at `t = 15.6`, or `417.0 / 418.0 mm` w/ `1.0 mm` total clearance; `DM1_length = DS_length − 2 × t_measured`, nom. `458 mm`). | **PASS** |
| **Drawer Box Depth (`500 mm` Rails)** | **`490 mm`** outer box (`458 mm` inner `DM1`) inside **`520 mm` `D_int`** = **`30–32 mm` rear clearance** (`≥28 mm` after setback); fits all standard `500 mm` rail families. **Check rail holes before cutting `DS*`:** rearmost drawer-member screw must land **`≤475 mm` from box front (`≥15 mm` from rear end of `DS*`)**! Cabinet rail setback **`z = 0–1 mm`** (drawer member flush with `DB*` front). | **PASS** |
| **Drawer Vertical Envelopes & Part-Relative Marks** | `DS1` (`136..416`, `280 H`, `CL y = 276`, **`9.60–9.88 kg`**, `50.4 L`), `DS2` (`493..743`, `250 H`, `CL y = 618`, **`8.79–9.05 kg`**, `44.7 L`) → `20 mm` floor gap, `77 mm` inter-box gap, **`54 mm` clearance under `C3`** (`797`), top box rim at **`74.3 cm`**. **Part-relative slide marks:** **`C1`: `176 / 518 mm` from `C1` bottom** (`160 + t / 502 + t`); **`D1`: `160 / 502 mm` from `D1` bottom**! | **PASS** |
| **Asymmetric Drawer Overhangs** | Outer edge (`C1`): `14 (overlay) + 13.5 (slide+clear) = 27.5 mm`; Inner edge (`D1`): `6 (overlay) + 13.5 = 19.5 mm`; `27.5 + 449 + 19.5 = 496 mm`. Attach `DF*` directly to `DB*` with **`Ø4 × 25 mm` washer-head screws** (`Ø2.5 mm` pilot + stop → `≥6 mm` cover in `15.5 mm` ply!). | **PASS** |
| **Door Weight & 35 mm Cup Hinges** | `DR1 = 1191 × 496 mm = 0.5907 m²` → **`6.62 kg`** bare (`~6.9 kg` w/ hardware) → **3 hinges/door (6 total)** (`110°`, `0 mm` crank, `0 mm` plate, `TB = 3 mm` → `14 mm` overlay; **`≥30 mm` side-wall clearance** for `110°` open swing). **Cup depth from bought hinge datasheet** (note Blum Clip Top `71T3550` = **`13.0 mm`**; prefer `11.0–12.0 mm` cup depth keeping **`≥3.0 mm` remaining cover** in measured `15.5–15.8 mm` ply!). Mount Euro-screw plates w/ **`Ø6.3 × 13 mm` Euro screws** (`Ø5 mm` pilots **`≤11 mm` total incl. tip/spur**), OR use **`Ø4 × 13 mm` screws** (`Ø2.5 mm` pilots `≤11 mm`) in standard retail slotted plates. | **PASS** |
| **Removable Shelves (`S1`) — BUY PINS FIRST & CUT LAST** | Nominal **`S1 = 473 × 465 mm`** (`W_bay − 3 mm` for spoon/underside-peg locking pins, or `−4..6 mm` per spec for wrap-around clip pins!). **Default shelf bottoms strictly on 32 mm grid: `y = 1091 & 1379 mm`** (`278 / 272 / 253 mm` cubbies). Hinges at `y = 907, 1580, 1898` (`807, 1480, 1798` from `C1` bottom); 18 pin holes span `y = 963..1507` (**`C1`: `863..1407` from `C1` bottom; `D2`: `150..694` from `D2` bottom**) with staggered `z` columns on `D2` (`60/430` vs `92/450 mm`) and total hole depth **`≤10 mm` incl. brad spur** → **zero clash, zero blow-through**! | **PASS** |

### 3. Cutlist (`2440 × 1220 mm`), `6.0 mm` Per Cut, Unified Carcass-First Zero-`244 cm` Sequential 8-Cut Plan, SVG & 3D Verification

> **Explicit Cut Allowance & Sequential Guillotine Rule:** Every cut — **all 32 + 2 sequential cuts (`1 → 8` on Sheets 1–4, `1 → 2` on Sheet 5) AND every short home cut** — budgets **`6.0 mm` per cut (`3 mm` saw blade + `3 mm` safety)** on direct square factory edges (`edge_trim = 0`), with **`X spare ≥ +12 mm` and `Y spare ≥ +21 mm`** on every single sheet! Every cut `1 → 8` splits one existing piece edge-to-edge in strict execution order, leaving **ZERO `244 cm` strips** (`max non-C1 leaf ≤ 150.6 cm`)!

| Sheet | Stock (`2440×1220`) | Parts | Sequential Cuts (`6 mm` Kerf) | Finished Off Saw | Max Non-`C1` Strip (0× `244 cm`!) | Spare (`X / Y`) | Gross Util. | Status |
| :---: | :---: | :---: | :---: | :--- | :---: | :---: | :---: | :---: |
| **Sheet 1** | 16 mm | 6 pcs | **8 seq (`1..8`)** | **`C1-1`, `C1-2`, `P1-1`, `P1-2`** (`4`) | **`100.0 cm`** | `+61 / +68 mm` | `87.9%` | **PASS** |
| **Sheet 2** | 16 mm | 10 pcs | **8 seq (`1..8`)** | **`C2-1`, `C2-2`, `C3`, `C4`, `N1`** (`5`) | **`146.6 cm`** | `+19 / +68 mm` | `88.7%` | **PASS** |
| **Sheet 3** | 16 mm | 18 pcs | **8 seq (`1..8`)** *(or DIY!)* | **`D1`, `D2`** (`2`) | **`150.6 cm`** | `+12 / +21 mm` | `93.4%` | **PASS** |
| **Sheet 4** | 16 mm | 12 pcs | **8 seq (`1..8`)** | **`DR1-1`, `DR1-2`, `DF1-1`, `DF1-2`** (`4`) | **`143.6 cm`** | `+15 / +62 mm` | `89.3%` | **PASS** |
| **Sheet 5** | 4 mm | 2 pcs (`B1a`/`B1b`) | **2 seq (`1..2`)** | **`B1b`** (`1185×996`) *(or whole `1896×996`!)* | **`124.9 cm`** | `+538 / +224 mm` | `63.4%` | **PASS** |
| **TOTAL** | **4×16 + 1×4** | **48 pcs** | **32 + 2 seq cuts** | **15 / 46 `16 mm` + `B1b` FINISHED** | **`≤ 150.6 cm`** | **`≥ +12 / +21 mm`** | **`89.8%` (`10.70 m²`, 16 mm)** | **PASS** |

- **`cabinet-elevation.svg` (`1280 × 780`):** Valid XML, **0 OOB, 0 text overlaps**, explicit human-readable part names, default `S1` shelves at `y = 1091 / 1379 mm`, split `4 mm` back at `C3` top face (`B1a 711` + `B1b 1185 × 996 mm`), door pulls at `y = 1250–1378 mm`, `500 mm` rails + `30–32 mm` rear gap clearly dimensioned.
- **`sheet-layouts.svg` (`1433 × 1335`):** Valid XML, **0 OOB, 0 text overlaps, 0 rect overflows**, `2440 × 1220 mm` sheets (`edge_trim = 0`, `6.0 mm` kerf corridors), explicit human-readable piece names, and all **34 circled sequential cut badges `(1)`–`(8)` (`(1)`–`(2)` on Sheet 5)** cleanly placed along their dashed amber cut lines.
- **3D Model (`projects/birch-toy-cabinet-v4/project.json`):** 88 total parts (`48` wood + `40` hardware — 8 stick-on drawer bumpers removed; 4 press-in door bumpers strictly on the **latch** corners on `C2` top `x = 480/520, y = 1988` & `C3` front edge `x = 480/520, y = 809`, zero bumpers on hinge stile `C1`; drawer pulls centered cleanly in the upper `DF` overhang above `DB` at `y = 440` & `773 mm`; `B1a` `y = 102..813` & `B1b` `y = 813..1998`, `S1 = 473 × 465` at `y = 1091 / 1379`, `DB1`/`DB2`/`DM1` `417 mm` nominal, `DB` flush against `DF`), **0 closed-state 3D collisions**, **0 door swing clips** (`0..110°`), **0 drawer slide clips** (`0..490 mm`), plus verified `roughCuts`, `transportSummary`, and `transportChunks` on all 5 sheets.

### 4. Structural & 3-Year-Old Safety Audit

| Safety / Structural Check | Engineering Verification | Status |
| :--- | :--- | :---: |
| **Shelf Sag (`S1 × 4`, `C3`, `C4`)** | `473 mm` half-bay span cuts 16 mm birch deflection by **17.4×** (`~0.15 mm` immediate under heavy game stacks; `~0.30 mm` under `30 kg` books). `C4` rests on `D2`; `C3` rests on `D1`. All 4 `S1` shelves lock onto **16× `Ø5 mm` anti-tip locking pins**. | **PASS** |
| **Drawer Bottom & Toddler Ergonomics** | `16 mm` inset `DM1` (`458 × 417 mm` nom., **`0.07–0.11 mm`** sag under `25 kg` blocks). Lighter empty drawers (`8.79–9.88 kg`) leave `~30 kg` payload on `40 kg` slides; top drawer rim sits at **`74.3 cm`** (3-year-old chest level — zero climbing temptation!). | **PASS** |
| **Anti-Tip Wall Anchoring (MOVED TO PHASE 4!)** | **Anchor BEFORE installing any slides, drawers, or doors!** Minimum **4 primary wall anchors** drive push-through via `16 mm` birch nailers `N1` (`968 × 80`, anchors within `~100 mm` of each `C1` side) and `2 × N2` (`476 × 70`) + `4 mm` `B1b` into studs (`Ø6 × 80 mm`) or masonry (**`Fischer DuoPower 8×65` + `Ø6 × 100 mm` min**, **`110–120 mm`** w/ plaster or baseboard spacer + `M6` fender washers), plus 2 hidden top `40×40×3 mm` steel L-brackets on `C2`. | **PASS** |
| **Magnetic Door Locks & Choking/Pinch Safety** | **2× hidden magnetic child door locks REQUIRED** (1 per door, catch high near `y ≈ 1600 mm` or on `C4` underside — door bottom is at `807 mm` toddler chest height, so high pulls alone do NOT prevent opening!). **NO stick-on bumpers on toddler drawer fronts** (choking hazard; slides are soft-close — place press-in door bumpers on **latch** corners only: `2× Ø6–8 × 2 mm` on `C2` top `x = 480/520, y = 1988` + `2× Ø5 × 2 mm` on `C3` front edge `x = 480/520, y = 809`, or omit bottom pair; zero bumpers on hinge stile `C1`). Sand all raw birch edges/corners smooth to **`2–3 mm` radius (`120 → 180 → 220 grit`)**. | **PASS** |

---

## Part B — Step-by-Step Workshop Build & Assembly Sequence (v4)

### Phase 0 — Pre-Cut 500 mm Rail & Hardware Prep
1. **Run the 4 checks on your existing `500 mm × 13 mm/side` rails** (see **Part C** below), including checking the **actual hole positions on the drawer member** (confirm a rear screw lands `≤475 mm` from the front, `≥15 mm` from the rear end of `490 mm` `DS*`, and map real left/right `D1` stagger!).
2. **Buy shelf pins and hinges BEFORE boring or cutting shelves:**
   - **Buy:** `4 × 16 mm` birch ply (`2440 × 1220 mm`) + `4 × 8` Egoz Wood panel-saw cuts + delivery (**`1,140 ₪` ex-VAT / `1,345 ₪` incl. 18% VAT**, or `1,270 ₪` if cutting/delivery quoted incl. VAT) + `1 × 4 mm` birch back (`+100 / +118 ₪`), `6×` 35 mm 110° soft-close cup hinges + `0 mm` plates (**Euro-screw plates + `12× Ø6.3 × 13 mm` Euro screws**, OR standard retail slotted plates + `12× Ø4 × 13 mm` wood screws), `20-pack` `Ø5 mm` anti-tip locking shelf pins (`16` used — measure their side clearance before cutting `S1`!), **`2×` hidden magnetic child door locks (REQUIRED)**, `4×` rounded kid pulls (**`M4 × 22–25 mm` bolts** in upper `DF` overhang, or `M4 × 40–45 mm` if through-bolting `DF+DB` at `y ≤ 390 / 715`) + `2×` adult door pulls (`M4 × 22–25 mm`), `2–4×` press-in `2 mm` latch-edge door bumpers (`2× Ø6–8` top on `C2` + optional `2× Ø5` bottom on `C3`; NO stick-on drawer bumpers, NO bumpers on hinge stile `C1`!), `4×` wall anchors (**`Ø6 × 100 mm` min** masonry / `110–120 mm` w/ plaster or spacer + `Fischer DuoPower 8×65` + `M6` fender washers) + `2×` hidden top L-brackets, conditional `4×` add-on drawer dampers if existing rails lack soft-close.
   - **Already Owned / Skipped:** 4 pairs `500 mm × 13 mm` rails (`0 ₪`), wood screws (`7 × 50 mm` Confirmat w/ stepped bit OR `Ø4.5 × 50` w/ `5 mm` clearance + `3 × 45` pilot; `Ø4 × 35–40` drawer boxes; **`Ø4 × 25 mm` washer-head for `DF*` fronts**; **`Ø4 × 13–14 mm` STRICT MAX 14 mm for slides**; `Ø3.5 × 20` or `18 ga × 20` staples for back), PVA wood glue, `Ø35 mm` low-spur (`≤0.8 mm`) carbide hinge bit, `Ø5 mm` brad-point bit w/ depth collar. *(Lacquer & edge banding skipped — sand all raw edges to R2–3 mm!)*

### Phase 1 — Unified Carcass-First Sequential 8-Cut Breakdown (`Zero 244 cm Strips!`) & Short Home Cuts
Refer to [`03-cutlist-and-nesting.md`](./03-cutlist-and-nesting.md) and [`sheet-layouts.svg`](./sheet-layouts.svg) (circled sequential `(1)`–`(8)` amber cut lines). **Budget `6.0 mm` per cut (`3 mm` blade + `3 mm` safety)** on ALL cuts. Every cut `1 → 8` runs in strict guillotine execution order, leaving **ZERO `244 cm` strips** (`max non-C1 strip = 150.6 cm`, `Y spare ≥ +21 mm`), while finishing **ALL 8 carcass panels (`C1–C4`, `D1–D2`), BOTH doors (`DR1`), BOTH `DF1` fronts, `P1-1/2`, and `N1` (`15 / 46` `16 mm` parts + `B1b`)** cleanly!
> **Optional DIY-from-0 Sheet 3 Tip (Saves `80 ₪`!):** Because **Sheet 3** has **every piece `≤ 83.5 cm` long**, you can either have Egoz Wood cut all 4 sheets (`1,140 ₪` ex-VAT) **OR** order Sheets 1, 2 & 4 cut at Egoz Wood (`1,060 ₪` ex-VAT) and cut **Sheet 3 from scratch at home** — a single `122 cm` crosscut at `X = 152.0 cm` splits Sheet 3 into `152 × 122` & `91.6 × 122 cm` (**zero `244 cm` rips at home!**) so you can start cutting `D1`, `D2`, `P2-2/3`, and `DS2×4` right away!

#### Step 1A — Exact Sequential `1 → 8` Cut Checklist (`2440 × 1220 mm`, `6.0 mm` Kerf Safe)
- [ ] **Sheet 1 (`16 mm`, 8 seq cuts — kerf-independent `52.0 cm` direct rips; max non-`C1` = `100.0 cm`):**
  1. RIP **`52.0 cm`** (`y = 520`, `0..2440`).
  2. RIP **`52.0 cm`** (`y = 1046`, `0..2440`).
  3. CROSSCUT Strip A @ **`190.0 cm`** (`x = 1900`, `0..520`) → **`C1-1` (`1900×520` FINISHED)** + `S1-1` blank (`534×520`).
  4. CROSSCUT Strip B @ **`190.0 cm`** (`x = 1900`, `526..1046`) → **`C1-2` (`1900×520` FINISHED)** + `S1-2` blank (`534×520`).
  5. RIP Strip C @ **`10.0 cm`** (`y = 1152`, `0..2440`).
  6. CROSSCUT `Strip P1` @ **`100.0 cm`** (`x = 1000`, `1052..1152`) → **`P1-1` (`1000×100` FINISHED)**.
  7. CROSSCUT remainder @ **`100.0 cm`** (`x = 2006`, `1052..1152`) → **`P1-2` (`1000×100` FINISHED)** + `428×100` hinge test scrap.
  8. RIP `S1-1` blank @ **`46.5 cm`** (`y = 465`, `1906..2440`) → `S1-1` Cut-Last strip (`534×465`).
- [ ] **Sheet 2 (`16 mm`, 8 seq cuts — kerf-independent `52.0 cm` direct rips; max strip = `146.6 cm`):**
  1. RIP **`52.0 cm`** (`y = 520`, `0..2440`).
  2. RIP **`52.0 cm`** (`y = 1046`, `0..2440`).
  3. CROSSCUT Strip A @ **`96.8 cm`** (`x = 968`, `0..520`) → **`C2-1` (`968×520` FINISHED)**.
  4. CROSSCUT rem Strip A @ **`96.8 cm`** (`x = 1942`, `0..520`) → **`C2-2` (`968×520` FINISHED)** + `S1-3` Cut-Last blank (`492×520`).
  5. CROSSCUT Strip B @ **`96.8 cm`** (`x = 968`, `526..1046`) → **`C3` (`968×520` FINISHED)**.
  6. CROSSCUT rem Strip B @ **`96.8 cm`** (`x = 1942`, `526..1046`) → **`C4` (`968×520` FINISHED)** + `S1-4` Cut-Last blank (`492×520`).
  7. CROSSCUT Strip C @ **`96.8 cm`** (`x = 968`, `1052..1220`) → `N1` block (`968×168`) + `Strip 2D` (`1466×168` for `N2-1/2` & `P2-1`).
  8. RIP `N1` block @ **`8.0 cm`** (`y = 1132`, `0..968`) → **`N1` (`968×80` FINISHED)** + `968×82` spacer/jig scrap!
- [ ] **Sheet 3 (`16 mm`, 8 seq cuts — OR optional DIY-from-0 sheet!; max strip = `150.6 cm`):**
  1. RIP **`52.0 cm`** (`y = 520`, `0..2440`).
  2. CROSSCUT Strip A @ **`68.1 cm`** (`x = 681`, `0..520`) → **`D1` (`681×520` FINISHED)**.
  3. CROSSCUT rem Strip A @ **`83.5 cm`** (`x = 1522`, `0..520`) → **`D2` (`835×520` FINISHED)** + `Block 3B` (`912×520`).
  4. CROSSCUT Strip B @ **`92.8 cm`** (`x = 928`, `526..1220`) → Left (`928×694`) + Right (`1506×694`) *(breaks the `244 cm` strip!)*.
  5. RIP Left Strip B @ **`25.0 cm`** (`y = 776`, `0..928`) → `928×250` (`DS2-1` + Cut-Last `DB2-4`) + `928×438` (Cut-Last `DM1-1/2`).
  6. RIP Right Strip B @ **`25.0 cm`** (`y = 776`, `934..2440`) → `1506×250` (`DS2-2..4`, Top Drawer Side) + `1506×438` (Cut-Last `DM1-3/4` Drawer Bottom + `DB1-1/2` Bot Drawer End, rotated).
  7. RIP `Block 3B` @ **`25.0 cm`** (`y = 250`, `1528..2440`) → `912×250` (Cut-Last `DB2-1/2`, Top Drawer End) + `912×264`.
  8. CROSSCUT `912×264` @ **`43.8 cm`** (`x = 1966`, `256..520`) → `438×264` (`P2-2/3`, Plinth Brace) + `468×264` (Cut-Last `DB2-3`, Top Drawer End).
- [ ] **Sheet 4 (`16 mm`, 8 seq cuts — Upper Doors, Drawer Fronts & Bot Drawer Sides/Ends; max strip = `143.6 cm`):**
  1. RIP **`49.6 cm`** (`y = 496`, `0..2440`).
  2. CROSSCUT Strip A @ **`119.1 cm`** (`x = 1191`, `0..496`) → **`DR1-1` (`1191×496` Upper Door FINISHED)**.
  3. CROSSCUT rem Strip A @ **`119.1 cm`** (`x = 2388`, `0..496`) → **`DR1-2` (`1191×496` Upper Door FINISHED, grain matched)**.
  4. CROSSCUT Strip B @ **`99.8 cm`** (`x = 998`, `502..1220`) → Left (`998×718`) + Right (`1436×718`) *(breaks the `244 cm` strip!)*.
  5. RIP Left Strip B @ **`28.0 cm`** (`y = 782`, `0..998`) → `998×280` (`DS1-1/2`, Bot Drawer Side).
  6. RIP Left rem @ **`37.0 cm`** (`y = 1158`, `0..998`) → `998×370` (`DF1-1/2`, Bot Drawer Front).
  7. CROSSCUT `998×370` @ **`49.6 cm`** (`x = 496`, `788..1158`) → **`DF1-1` & `DF1-2` (`496×370` Bot Drawer Front FINISHED, grain matched)**.
  8. RIP Right Strip B @ **`28.0 cm`** (`y = 782`, `1004..2440`) → `1436×280` (`DS1-3/4` Bot Drawer Side + Cut-Last `DB1-3` Bot Drawer End) + `1436×432` (matched `DF2-1/2` Top Drawer Front + Cut-Last `DB1-4` Bot Drawer End).
- [ ] **Sheet 5 (`4 mm` back, 2 seq cuts — optional at yard or home):**
  1. RIP **`99.6 cm`** (`y = 996`, `0..2440`).
  2. CROSSCUT @ **`118.5 cm`** (`x = 1185`, `0..996`) → **`B1b`** Upper Back (4 mm) (`1185 × 996 mm` FINISHED) + `B1a` Lower Back (4 mm) blank (`1249 × 996 mm`, Cut-Last to measured `C3_top − 102`!). *(With truck delivery, keeping a single uncut `1896 × 996 mm` back panel is also completely fine if preferred!)*

#### Step 1B — Short Home Cuts BEFORE Assembly (**SET ASIDE "CUT LAST" BLANKS!**)
1. **Verify all 15 finished `16 mm` pieces (+ `B1b`)** (`C1-1/2` Outer Side, `C2-1/2` Top/Bot Panel, `C3` Fixed Mid Shelf, `C4` Fixed Top Shelf, `D1` Lower Divider, `D2` Upper Divider, `DR1-1/2` Upper Door, `DF1-1/2` Bot Drawer Front, `P1-1/2` Plinth Rail, `N1` Top Wall Nailer) and label every piece with painter's tape.
2. **Make ONLY the short pre-assembly strip cuts (`≤ 49.6 cm` long):**
   - `N2-1`, `N2-2` Wall Nailer (`476 × 70 mm`) & `P2-1` Plinth Brace (`438 × 100 mm`) from Sheet 2's `146.6 × 16.8 cm` strip `2D`.
   - `P2-2` & `P2-3` Plinth Brace (`438 × 100 mm`) from Sheet 3's `43.8 × 26.4 cm` block `3B`.
   - `DS2-1..4` Top Drawer Side (`490 × 250 mm`) from Sheet 3's `92.8 × 25.0` & `150.6 × 25.0 cm` strips (**leave `DB2-4` Top Drawer End tail uncut for Cut-Last!**).
   - `DS1-1..4` Bot Drawer Side (`490 × 280 mm`) from Sheet 4's `99.8 × 28.0` & `143.6 × 28.0 cm` strips (**leave `DB1-3` Bot Drawer End tail uncut for Cut-Last!**).
   - `DF2-1` & `DF2-2` Top Drawer Front (`496 × 330 mm`, grain-matched) from Sheet 4's `143.6 × 43.2 cm` strip (**leave `DB1-4` Bot Drawer End tail uncut for Cut-Last!**).
3. **STOP — DO NOT CUT THESE PARTS YET (CUT LAST IN PHASE 5/6 AFTER CARCASS IS ASSEMBLED, SQUARED & WALL-ANCHORED!):**
   - **Drawer width blanks (`DB1` Bot Drawer End, `DB2` Top Drawer End, `DM1` Drawer Bottom)** on Sheet 3 (`91.2×25.0` `DB2-1/2`, `46.8×26.4` `DB2-3`, `92.8×25.0` `DB2-4` tail, `92.8×43.8` `DM1-1/2`, `150.6×43.8` `DM1-3/4` & `DB1-1/2`) and Sheet 4 tails (`DB1-3/4`) → cut after measuring real bay widths & ply thickness `t`! *(On the `43.8 cm` `DM1` strips, crosscut into `45.8` & `28.0 cm` pieces first, then short-shave width to measured `DB` — zero long rips!)*
   - **Removable Shelf blanks (`S1-1..4`)** from Sheet 1 (`S1-1` `53.4×46.5`, `S1-2` `53.4×52.0`) and Sheet 2 (`S1-3/4` `49.2×52.0`) → buy pins first, cut after measuring real upper bay widths!
   - **Lower Back (4 mm) (`B1a`)** → cut height from Sheet 5's `124.9 × 99.6 cm` blank to exact measured **`C3_top − 102 mm`** (nominally `711 × 996 mm`)!

### Phase 2 — Raw-Edge Sanding, Part-Relative Pre-Drilling & Hinge Boring (Before Assembly!)
1. **Raw birch edge prep (lacquer & edge banding skipped):** Sand all exposed plywood edges (`C1–C4`, `D1–D2`, `S1`, `DR1`, `DF1–DF2`, drawer rims) through `120 → 180 → 220 grit`, easing every corner and edge to a smooth **`2–3 mm` toddler-safe radius**.
2. **Drill `Ø5 mm` removable shelf-pin holes using PART-RELATIVE marks (depth `≤10 mm` INCLUDING brad-point spur!):**
   - Test your depth collar on `16 mm` scrap first so total depth including the brad spur is **`≤10 mm`** (`C1` outer face is a show face!).
   - **18 holes per column on 32 mm pitch** (`y = 963..1507 mm`, clearing `N2` and hinge plates):
     - **`C1-1` & `C1-2` inner faces:** **`863 mm` to `1407 mm` measured up from `C1` BOTTOM edge**!
     - **`D2` both faces:** **`150 mm` to `694 mm` measured up from `D2` BOTTOM edge**!
     - *Best practice:* Drill both `C1` and `D2` using ONE pegboard jig indexed directly to the **`C3` top-face reference line** so left and right pins are guaranteed dead level!
   - **CRITICAL — Stagger `z` columns on `16 mm` `D2` (zero blow-through):** Left bay (`C1-1` inner + `D2` left face) at **`z = 60 & 430 mm`** from front; Right bay (`D2` right face + `C1-2` inner) at **`z = 92 & 450 mm`** (`≥15 mm` solid wood between opposing holes!).
3. **Pre-mark PART-RELATIVE drawer slide centerlines (CRITICAL — DO NOT MIX `C1` AND `D1` DATUMS!):**
   - Measure your real ply thickness `t` (e.g., `15.6–16.0 mm`). `C1` starts at floor `y = 100`, while `D1` sits on top of `C2` (`y = 100 + t`)!
   - **`C1-1` & `C1-2` inner faces:** Strike centerlines at **`176 mm` and `518 mm` from `C1` BOTTOM edge** (`160 + t` and `502 + t` → `175.6 / 517.6 mm` at `t = 15.6 mm`; slide bottom edge `153.5 / 495.5 mm`).
   - **`D1` both faces:** Strike centerlines at **`160 mm` and `502 mm` from `D1` BOTTOM edge** (slide bottom edge `137.5 / 479.5 mm`).
   - *Best practice:* Even better than pencil marks, cut two scrap spacer boards using **`160 − (slide_height / 2)`** and **`502 − (slide_height / 2)`** (for a standard `45 mm` rail: **`137.5 mm`** and **`479.5 mm`** tall) and rest each cabinet slide on top of them directly off `C2` during Phase 5!
4. **Bore `Ø35 mm` hinge cups on `DR1-1` & `DR1-2` (`1191 × 496 mm`) using your BOUGHT hinge datasheet:**
   - **Check datasheet cup depth** (generic soft-close is often `11–12 mm`; Blum Clip Top `71T3550` requires **`13.0 mm`**, leaving only `2.5 mm` in `15.5 mm` ply — keep **`≥3.0 mm` cover** in your measured ply!). **Test-bore ONE cup on a `16 mm` scrap offcut first** and check the show face under raking light!
   - Bore 3 cups per door along the **outer vertical edge** (`20.5 mm` center = `3.0 mm` tab `TB`), measured from the **bottom edge of `DR1`**: **`100 mm`** (`y = 907`), **`773 mm`** (`y = 1580`, anti-clash below `C4`), and **`1091 mm`** (`100 mm` from top, `y = 1898`).
5. **Pre-drill hinge-plate pilots on `C1-1` & `C1-2` inner faces (depth `≤11 mm` TOTAL incl. tip/spur!):**
   - Setback **`z = 37 mm`** from front edge; holes at `±16 mm` vertically around **`807`, `1480`, and `1798 mm` up from `C1` BOTTOM edge** (`y = 907, 1580, 1898`).
   - Drill **`Ø5 mm` pilots (`≤11 mm` total depth incl. tip/spur)** ONLY if you bought **Euro-screw mounting plates** (`Ø6.3 × 13 mm` Euro screws); for standard retail slotted plates, drill **`Ø2.5 mm` pilots (`≤11 mm` total)** for `Ø4 × 13 mm` wood screws!

### Phase 3 — Plinth Base Assembly & Floor Leveling
1. Glue and screw front/back rails `P1` (`1000 × 100`) into the ends of the three `P2` braces (`438 × 100`) at **left flush (`x = 0..16`)**, **right flush (`x = 984..1000`)**, and **center (`x = 492..508`, directly under `D1`)**.
2. *Baseboard clearance:* If clearing a rear wall baseboard, notch the rear bottom corners of `P2`, **shorten `P2` by the baseboard thickness** so rear `P1` shifts forward without colliding with `P2`, and shift the rear `C2`→`P1` screw line forward to match (OR keep plinth full depth and use solid full-width rear spacer blocks behind `N1`/`N2` in Phase 4 Step 6).
3. Place the plinth in its final room spot and level it front-to-back and side-to-side with shims.

### Phase 4 — Main Carcass, Wall Nailers, 2-Piece Back (`B1a`/`B1b`) & **MANDATORY WALL ANCHORING (BEFORE DRAWERS!)**
Assemble face-down on a flat floor/sawhorses using **`7 × 50 mm` Confirmat screws** (stepped bit) OR **`Ø4.5 × 50 mm` screws** (`5 mm` clearance hole + centered `3 × 45 mm` pilot while clamped):
1. **Build the center spine (`C2` → `D1` → `C3` → `D2` → `C4`) — CORRECT SCREW ORDER (AVOID BLOCKED `C3` PATH!):**
   - Glue and screw **`D1` (`681 × 520`)** centered between bottom **`C2`** and **`C3`** first — drive screws **down through `C3` into `D1`'s top end** BEFORE placing `D2`!
   - Place **`D2` (`835 × 520`)** directly above `C3` (`x = 492..508`): because `D1` blocks screwing up through `C3`, fasten `D2`'s bottom to `C3` with **3–4 pocket screws into `D2`'s side faces near the rear (below `y = 963` pin holes), `Ø8 mm` dowels, or 2 small rear steel angle brackets** (plus glue). Fasten `D2`'s top end normally down through `C4`.
2. **Attach outer sides `C1-1` and `C1-2`:** Glue, clamp, and drive 4–5 screws per `520 mm` joint into `C2` (bottom), `C3`, `C4`, and `C2` (top).
3. **Install anti-tip wall nailers (`N1`, `N2 × 2`) strictly flush at the rear (`z = 504..520 mm`):**
   - **`N1` (`968 × 80`):** tight under top panel `C2` (`y = 1904..1984`); screw through `C1` sides and down through `C2`.
   - **`2 × N2` (`476 × 70`):** tight on top of fixed mid-shelf `C3` (`y = 813..883`), one per upper bay. Fasten **both `N2`s up through `C3` (3 screws each from the open back before `B1a`/`B1b` go on) + through outer `C1`** (plus glue; do not try to screw face-to-face through `D2`).
4. **Square diagonals & fasten 2-piece `4 mm` back (`B1a` + `B1b`) with seam at `C3` TOP FACE (`y = 813 mm`):**
   - Check outer rear diagonals equal within `≤1 mm` (`2147.1 mm`).
   - Measure actual `C3_top − 102 mm` (nominally `711 mm`) and cut **`B1a` (`~711 × 996 mm`)** from Sheet 5's `B1a` blank (`1249 × 996 mm`).
   - Apply PVA glue along all rear carcass edges (`C1–C4`, `D1–D2`, `N1–N2`). Position **`B1a`** (`2 mm` side/bottom inset) so its top edge aligns cleanly with **`C3`'s top face (`y = 813`)**, and drive `Ø3.5 × 20 mm` washer-head screws (or `18 ga × 20 mm` staples) squarely into **`C3`'s center (`y ≈ 805 mm` — full `16 mm` bearing, zero edge splitting!)** + perimeter and `D1`.
   - Butt **`B1b` (`1185 × 996 mm`)** tight on top of `B1a` (`y = 813..1998`, `2 mm` side/top inset) and fasten its bottom edge directly into the **`70 mm`-tall `N2` nailers (`y ≈ 845 mm`)** + `D2`, `C4`, `N1`, `C1`, and top `C2` every `120–150 mm`!
5. **Mount carcass onto leveled plinth:** Lift onto plinth (flush sides/rear, `50 mm` front toe-kick) and drive `3–4 × Ø4.5 × 35 mm` screws per rail down through `C2` into **front `P1` (`z = 58`) and rear `P1` (`z = 512`) ONLY** (avoiding `x = 492..508` under `D1`; *left/right `P2` sit under `C1`, not `C2` — add optional internal corner brackets from inside the plinth into `C1` if desired*).
6. **MANDATORY ANTI-TIP WALL ANCHORING (DO THIS NOW — BEFORE ANY SLIDES, DRAWERS OR DOORS!):**
   - Never test full-extension drawers on an unanchored 2 m carcass (~60 kg, top-heavy, recessed plinth) with a toddler in the home!
   - Use **push-through installation**: drill `Ø8 mm` straight through `N1` (within **`~100 mm` of each `C1` side**) and both `N2` nailers + `B1b` into the wall in one pass.
   - Fasten with minimum **4 primary structural anchors** — studs: `Ø6 × 80 mm` structural washer-head screws; **masonry: `Fischer DuoPower 8×65` + `Ø6 × 100 mm` min** (**`Ø6 × 110–120 mm`** with `10–15 mm` plaster or baseboard spacer!) + `M6` fender washers — plus **2 hidden `40 × 40 × 3 mm` steel L-brackets** on top of `C2` (`y = 2000 mm`).

### Phase 5 — Measure Bays, CUT DRAWER WIDTHS LAST, Slides & 4 Split Drawers (`500 mm × 13 mm` Rails)
1. **Measure assembled, wall-anchored bays & CUT `DB1`, `DB2`, `DM1` LAST:**
   - Measure BOTH lower bays at BOTH slide heights (`y = 276` & `618`), **front and back**; record `W_bay_min`, actual rail thickness `t_rail` (`13.0 mm`), and actual ply thickness `t_measured` (`15.5–15.8 mm`).
   - Compute exact drawer end & bottom width: **`DB = DM1_width = W_bay_min − (2 × t_rail) − 0.5 − 2 × t_measured`** (for `13.0 mm` rails: `W_bay_min − 26.5 − 2 × t_measured` → `417.5 mm` at `t = 16.0` / `418.5 mm` at `t = 15.6`, or `417.0 / 418.0 mm` with `1.0 mm` total clearance). Cut **`DM1_length = DS_length − 2 × t_measured`** (`~458 mm`). *(All Cut-Last strips carry `+15–72 mm` spare length even at `6.0 mm` kerf; on Sheet 3's `92.8×43.8` & `150.6×43.8 cm` `DM1`/`DB1-1/2` strips, crosscut into `45.8` & `28.0 cm` blanks first, then short-shave width to measured `DB`. Shim with cardstock if a hair loose; never force a tight slide!)*
2. **Mount cabinet-side `500 mm` slides (`4 pairs`) — FIT LOWER TIER FIRST w/ `150–300 mm` bit extension:**
   - Set cabinet rail front setback to **`z = 0–1 mm`** (test-fit ONE drawer first for crisp soft-close action!). Rest rails on spacer boards (`160 − slide_height / 2` & `502 − slide_height / 2` → `137.5` & `479.5 mm` off `C2` top for a `45 mm` rail) or align to part-relative marks (`C1: 176 / 518`; `D1: 160 / 502`). Fasten with **`Ø4 × 13–14 mm` screws (STRICT MAX 14 mm!)**.
   - **CRITICAL — REAL `D1` SCREW STAGGER:** Lay both rails on opposite faces of `D1` and mark their **actual punched holes**! Choose holes so left and right screws are **`≥10 mm` center-to-center** (if your rail pattern makes opposing holes collide, raise BOTH right-bay cabinet & drawer rails by `10 mm`).
3. **Assemble all 4 drawer boxes (`DS*`, `DB*`, `DM1`):**
   - Butt-joint `DS*` (`490 mm`) overlapping `DB*` ends with glue + `2.5–2.8 mm` piloted countersunk `Ø4 × 35–40 mm` screws (heads `0.5 mm` below outer `DS*` face; **keep ALL `DS–DB` screws outside the slide band `CL ± 25 mm`**!).
   - Inset **`DM1`** flush with the bottom edge, glue, and drive `2.5–2.8 mm` piloted `Ø4 × 35–40 mm` screws horizontally through all 4 walls.
4. **Mount drawer-side rails:** Center vertically on `DS1` (`140 mm` from bottom) and `DS2` (`125 mm` from bottom), **flush with box front**, using `Ø4 × 13–14 mm` screws. **Keep the rearmost screw `≤475 mm` from the front (`≥15 mm` from rear end of `490 mm` `DS*`)** so the end doesn't split! Click drawers in and test smooth glide.
5. **Attach drawer fronts (`DF1`, `DF2`) — NO STICK-ON BUMPERS:**
   - Drill 4× `Ø6 mm` adjustment holes per `DB*` front wall. Align **`DF1` (`496 × 370 mm`)** flush with `C2` bottom (`y = 100 mm`), **`27.5 mm` outer overhang** (`2 mm` reveal) and **`19.5 mm` center overhang** (`4 mm` center gap).
   - Place **`3 mm` spacers** on top of `DF1` for **`DF2` (`496 × 330 mm`)**. Fasten directly to `DB*` with **`4× Ø4 × 25 mm` washer-head screws/front** (`Ø2.5 mm` pilot + depth stop — **NEVER `28–30 mm`**, which can pierce `15.5 mm` fronts!).
   - **Mount the 4 rounded toddler wood pulls cleanly in the upper `DF` overhang ABOVE `DB`:** center at **`y = 440 mm` on `DF1`** (`24 mm` above `DB1` top `416`, `30 mm` below `DF1` top `470`) and **`y = 773 mm` on `DF2`** (`30 mm` above `DB2` top `743`, `30 mm` below `DF2` top `803`) using standard **`M4 × 22–25 mm` bolts** through `16 mm` `DF` alone! *(Alternative: if through-bolting `DF + DB`, mount at `y ≤ 390` on `DF1` / `y ≤ 715` on `DF2` with `M4 × 40–45 mm` bolts.)* Leave stick-on bumpers OFF toddler drawer fronts (soft-close slides cushion closure).

### Phase 6 — Door Hanging, **REQUIRED** Magnetic Child Locks & CUT `S1` SHELVES LAST
1. **Hang `DR1-1` & `DR1-2` (`1191 × 496 mm`):** Mount the `6 × 0 mm` plates on `C1` (`z = 37 mm`; `807, 1480, 1798 mm` from `C1` bottom) using **`Ø6.3 × 13 mm` Euro screws** in Euro-screw plates (`Ø5 mm` pilots **`≤11 mm` total incl. tip/spur**) OR **`Ø4 × 13 mm` screws** (`Ø2.5 mm` pilots `≤11 mm`) in standard retail slotted plates. Fit the `6 × 35 mm` soft-close hinges, snap doors on, and adjust cams for crisp **`2 mm` outer/top reveals**, **`4 mm` center gap**, and **`4 mm` gap above `DF2`** *(if 3 integrated dampers feel over-damped on a `6.6 kg` door, switch off the middle damper; keep `≥30 mm` clearance to any adjacent wall for `110°` swing)*.
2. **Press-in latch-edge door bumpers, high adult pulls & REQUIRED magnetic child locks:**
   - Install press-in `2 mm` bumpers on the **latch** corners ONLY (NEVER on hinge stile `C1`!): **`2× Ø6–8 × 2 mm` press-in bumpers at top-latch corners on `C2` (`x = 480 / 520, y = 1988`)** + **`2× Ø5 × 2 mm` press-in bumpers at bottom-latch corners on `C3` front edge (`x = 480 / 520, y = 809`)** *(or omit bottom pair since soft-close cushions closure)*.
   - Mount **2 adult wood pulls high at `y = 1250–1378 mm`** and install **2× hidden magnetic child door locks (REQUIRED — 1 per door, catch high near `y ≈ 1600 mm` or on `C4` underside)** so a 3-year-old cannot pull doors open from the `807 mm` bottom edge or climb open shelves!
3. **Measure upper bays & CUT `S1-1..4` LAST:**
   - Measure actual upper bay widths and verify your bought `Ø5 mm` locking pin clearance. Cut all four **`S1` shelves (`465 mm` deep)** to **`W_bay_measured − 3 mm`** (nominally **`473 × 465 mm`**) for spoon/underside-peg locking pins, or **`−4..6 mm`** per datasheet for wrap-around clip pins.
   - Snap in the **`16× Ø5 mm` anti-tip locking pins** at default 32 mm grid heights **`y = 1091 & 1379 mm`** (`278 / 272 / 253 mm` cubbies — or any 32 mm slot from `y = 963..1507 mm`) and lock all four `S1` shelves in place!

---

## Part C — Quick-Reference Card: "4 Checks on Your Existing `500 mm × 13 mm` Rails"

> **Workshop Rule:** Cut carcass, plinth, nailer, door, drawer-side, and upper-back (`B1b`) parts first — **NEVER cut `DB1`, `DB2`, `DM1`, `S1`, or `B1a` until the carcass is assembled, squared, and wall-anchored!** Verify these 4 items on your rails right away:

| # | Check to Make | How to Measure | Confirmed v4 Default | What Changes If Yours Differ? |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Pair Count** | Total individual rails ÷ 2 | **4 pairs** (8 rails) | Need 4 matching pairs for v4. |
| **2** | **Rail Family & Rear Hole** | • Telescopic side track w/ steel balls + black lever = **Side-Mount**<br>• Check rearmost drawer-member hole distance from front! | **45 mm Side-Mount Ball-Bearing (`500 mm × 13.0 mm/side`)** | • Rearmost screw on `490 mm` `DS*` **must be `≤475 mm` from front (`≥15 mm` from rear end)**.<br>• **Undermount (`500 mm`):** Verify ply `≤16.0 mm`, widen `DB*`/`DM1` to `~434 mm`, recess `DM1` `13 mm` up + rear notch (re-check 6 mm kerf sheet nest!). |
| **3** | **Exact Side Thickness (`t_rail`) & `L_closed`** | Measure stacked rail thickness w/ calipers AND retracted tip-to-tip length | **`13.0 mm`/side** (`26.5 mm` deduction incl. `0.5 mm` running clear → nom. **`417 mm`** `DB*`/`DM1`); `L_closed ≤ 518 mm` | **CUT LAST formula (mandatory for real `15.5–15.8 mm` ply):** `DB = DM1_width = W_bay_min − (2 × t_rail) − 0.5 − 2 × t_measured`. |
| **4** | **Soft-Close & `D1` Hole Pattern** | Push shut from `100 mm` (does piston slow last `30–50 mm`?) AND lay 2 rails on `D1` to verify `≥10 mm` staggered hole pairs! | **Soft-Close + staggered `D1` holes** | If non-soft-close: add **4× screw-on dampers** (Blum `970A`) for 3yo finger safety. If `D1` holes align coaxially: raise right-bay cabinet + drawer rails `10 mm`! |
