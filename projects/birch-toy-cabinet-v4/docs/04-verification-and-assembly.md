# 04 — Independent Verification Report & Workshop Assembly Guide (v4 — 500 mm Rails, Full 200 × 100 cm on 4 Sheets!)

> **Audit Status:** **ALL CHECKS PASSED (100% Verified — First-Pass Clean)**  
> **Variant:** **v4 Recommended Build (`500 mm` Existing Rails)** — **Full `2000 × 1000 × 524 mm` Carcass (`542 mm` Overall)** on **ONLY `4 × 16 mm` sheets + `1 × 4 mm` back sheet = 5 sheets total** (`2440 × 1220 mm` birch plywood, **`820 ₪` ex-VAT / `968 ₪` incl. 18% VAT**), WITH **strict `5 mm` kerf + `5 mm` factory-edge trim on ALL 4 edges** and **`0 ₪` for new slides!** *(v1, v2, and v3 snapshots preserved 100% untouched)*  
> **Layout:** **4 Deep Split Drawers** (`2 cols × 2 tiers`, `450 × 490 mm` outer / `418 × 458 mm` inner, all `16 mm` birch ply) + **2 Matched-Grain `1191 × 496 mm` Full-Overlay Doors** + **Fixed `C4` Penthouse (`968 × 320 mm`)** + **4 Removable Upper Shelves (`S1 = 474 × 465 mm`)** on `Ø5 mm` anti-tip locking pins  
> **Audited Deliverables:** [`01-design-and-ergonomics.md`](./01-design-and-ergonomics.md) | [`02-hardware-and-mechanisms.md`](./02-hardware-and-mechanisms.md) | [`03-cutlist-and-nesting.md`](./03-cutlist-and-nesting.md) | [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## Part A — Independent Verification Checklist & Audit Results

All dimensional math, part tables, `2440 × 1220 mm` sheet bounds (with `5 mm` factory-edge trim all around), strict `5 mm` kerf pairwise gaps, recursive guillotine cuttability, structural deflections, hardware capacities, SVG diagrams, and 3D `project.json` geometry/kinematics were audited independently in Python across every v4 file.

### 1. Cross-Document Consistency & Snapshot Preservation Audit

| Audit Item | Verified Locked v4 Value | Files Checked | Status |
| :--- | :--- | :--- | :---: |
| **Outer Dimensions (`H × W × D`)** | **`2000 × 1000 × 524 mm`** carcass (**`542 mm`** overall w/ `16 mm` fronts + `2 mm` bumpers) | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Internal Carcass Depth (`D_int`)** | **`520 mm`** unobstructed (**`30 mm`** clear behind `490 mm` drawer boxes — fits ALL standard `500 mm` rail families!) | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Sheet Stock & Cost** | Actual **`2440 × 1220 mm`** birch ply: **4 × `16 mm`** (`180 ₪` ea) + **1 × `4 mm`** (`100 ₪`) = **`820 ₪` ex-VAT / `968 ₪` incl. 18% VAT** (strict `5 mm` kerf + `5 mm` trim on all 4 edges!) | `01`, `02`, `03`, `.py`, `project.json` | **PASS** |
| **Back Panel (`B1a` + `B1b`)** | 2-piece horizontal split `4 mm` plywood (`B1a = 703 × 996 mm`, `y = 102..805` + `B1b = 1193 × 996 mm`, `y = 805..1998`; `703 + 1193 = 1896 mm`), surface-mounted (`2 mm` perimeter inset), seam hidden on fixed mid-shelf `C3` centerline (`y = 805 mm`, `8 mm` glue+fastener bearing per half), backed by `16 mm` wall nailers `N1` & `N2` | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Bay Count & Widths** | 2 equal **`476 mm`** bays (`16 + 476 + 16 + 476 + 16 = 1000 mm`); `968 mm` full-width penthouse bay | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Complete Bill of Parts Match** | **21 unique part codes / 48 total wooden parts** (`46 × 16 mm` + `2 × 4 mm`) — 100% exact qty, thickness, `L × W`, and grain match | `01` == `03` == `.py` == `project.json` | **PASS** |
| **14-Cut Kia Sportage 2021 Rough Breakdown** | **14 straight guillotine rough cuts** (`3+3+3+3+2` per sheet), **0 part intersections**, `≥5 mm` kerf corridors (`9–30 mm` clearance); 13×16 mm + 2×4 mm chunks (`≤154.5 × 100.5 cm`) lie **100% flat** behind front seats; only 3 narrow strips (`≤193 × 53 cm`, `4.8 cm` stack) ride on passenger side | `01`, `03`, `.py`, `sheet-layouts.svg`, `project.json` | **PASS** |
| **v1, v2 & v3 Preservation** | All 3 earlier snapshots (`birch-cabinet-plan{,-v2,-v3}/` & `projects/birch-toy-cabinet{,-v2,-v3}/`) verified **100% untouched** | `git status` + byte-for-byte check | **PASS** |

### 2. Dimensional, Tolerance & Hardware Math Audit

| Calculation | Exact Formula & Verified Result | Status |
| :--- | :--- | :---: |
| **Carcass Outer Width** | `16 (C1 L) + 476 (Bay L) + 16 (D1/D2) + 476 (Bay R) + 16 (C1 R) = 1000 mm` | **PASS** |
| **Front Elevation Width** | `2 (L rev) + 496 (L front) + 4 (center gap) + 496 (R front) + 2 (R rev) = 1000 mm` | **PASS** |
| **Carcass Structural Height** | `100 (plinth) + 16 (C2) + 681 (D1) + 16 (C3) + 835 (D2) + 16 (C4) + 320 (top bay) + 16 (C2) = 2000 mm` | **PASS** |
| **Front Elevation Height** | `100 (plinth) + 370 (DF1) + 3 + 330 (DF2) + 4 + 1191 (DR1) + 2 (top rev) = 2000 mm` | **PASS** |
| **Plinth Depth & Recess** | `50 mm` toe-kick recess + `16 (P1 front) + 438 (P2) + 16 (P1 back) = 520 mm` (flush at rear) | **PASS** |
| **Dual `520 mm` Rip Advantage** | On `2440 × 1220 mm` with `5 mm` trim (`1210 mm` usable width): `520 + 5 + 520 = 1045 mm` → leaves a clean **`160 mm` Strip C** alongside TWO full-depth carcass strips on the same sheet, AND all 4 `16 mm` sheets start with the **exact same `520 mm` primary rip**! | **PASS** |
| **Drawer Box Width (Side-Mount)** | `476 (bay) − 26 (2 × 13 mm slide gap) = 450 mm` outer → `450 − 32 = 418 mm` inner (`DB*`, `DM1`) | **PASS** |
| **Drawer Box Depth (`500 mm` Rails)** | **`490 mm`** outer box (`458 mm` inner `DM1`) inside **`520 mm` `D_int`** = **`30 mm` rear clearance**; fits ALL `500 mm` rail families (side-mount `505–515`, Blum Tandem/Movento `NL − 10 = 490 mm` exact!, Hettich Quadro `513`, Euro roller `505`, imperial 20" `508`); `0.92:1` anti-rack ratio. | **PASS** |
| **Drawer Vertical Envelopes** | `DS1` (`136..416`, `280 H`, `CL y=276` / `Δy=160`, **`9.61–9.89 kg`**), `DS2` (`493..743`, `250 H`, `CL y=618` / `Δy=502`, **`8.80–9.06 kg`**) → `20 mm` floor gap, `77 mm` inter-box gap, **`54 mm` clearance under `C3`** (`797`), top box rim at **`74.3 cm`** | **PASS** |
| **Asymmetric Drawer Overhangs** | Outer edge (`C1`): `14 (overlay) + 13 (slide) = 27 mm`; Inner edge (`D1`): `6 (overlay) + 13 (slide) = 19 mm`; `27 + 450 + 19 = 496 mm` | **PASS** |
| **Door Weight & 35 mm Cup Hinges** | `DR1 = 1191 × 496 mm = 0.5907 m²` → **`6.62 kg`** bare (`~6.9 kg` w/ hardware) → **3 hinges/door (6 total)** (`110°`, `0 mm` crank, `0 mm` plate, `TB = 3 mm` → `14 mm` overlay). Both doors fit end-to-end on one strip (`2×1191 + 5 = 2387 ≤ 2430 mm`). Preferred `11.5–12.0 mm` cup depth + low-spur `≤0.8 mm` Forstner bit mandatory. | **PASS** |
| **Hinge & Shelf-Pin Clash Check** | Hinges at `y = 907` (`100` from `DR1` bot), `1580` (`42 mm` below `C4` at `1648`), `1898 mm`; 18 shelf-pin holes (`Ø5 mm`) span `y = 963..1507 mm` (`30 mm` above bot hinge plate `881..933`, `80 mm` above `N2`, `47 mm` below mid hinge plate `1554..1606`) with staggered `z` columns on `D2` (`60/430` vs `92/450 mm`) → **zero clash, zero blow-through** | **PASS** |

### 3. Cutlist (`2440 × 1220 mm`), Strict `5 mm` Kerf + `5 mm` Trim, 14-Cut Rough Breakdown, SVG & 3D Verification

| Sheet | Stock (`2440×1220`, `5 mm` Trim) | Parts | Max X (`/2435`) | Max Y (`/1215`) | Rough Cuts (Guillotine) | Min Pairwise Gap | Gross / Usable Util. | Status |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Sheet 1** | 16 mm | 8 pcs | `2411` *(24 spare)* | `1170` *(45 spare)* | **3 cuts** (`0` hits) | `5 mm` | `87.5%` / `88.6%` | **PASS** |
| **Sheet 2** | 16 mm | 13 pcs | `2431` *(4 spare)* | `1190` *(25 spare)* | **3 cuts** (`0` hits) | `5 mm` | `90.8%` / `92.0%` | **PASS** |
| **Sheet 3** | 16 mm | 7 pcs | `2430` *(5 spare)* | `1136` *(79 spare)* | **3 cuts** (`0` hits) | `5 mm` | `87.6%` / `88.7%` | **PASS** |
| **Sheet 4** | 16 mm | 18 pcs | `2428` *(7 spare)* | `1208` *(7 spare)* | **3 cuts** (`0` hits) | `5 mm` | `93.5%` / `94.7%` | **PASS** |
| **Sheet 5** | 4 mm | 2 pcs (`B1a`/`B1b`) | `1918` *(517 spare)* | `1001` *(214 spare)* | **2 cuts** (`0` hits) | `5 mm` | `63.4%` / `64.2%` | **PASS** |
| **TOTAL** | **4×16 + 1×4** | **48 pcs** | **All strictly inside `2430×1210` usable** | **Zero overlaps** | **14 cuts total** | **≥ 5 mm** | **`89.9%` / `91.0%` (16 mm)** | **PASS** |

- **`cabinet-elevation.svg` (`1280 × 780`):** Valid XML, 73 text labels, **0 OOB, 0 text overlaps**, explicit human-readable part names, hidden `C3` centerline back-panel seam (`B1a 703` + `B1b 1193 × 996 mm`), door pulls at `y = 1250–1378 mm`, `500 mm` rails + `30 mm` rear gap clearly dimensioned.
- **`sheet-layouts.svg` (`1433 × 1335`):** Valid XML, 177 text labels, **0 OOB, 0 text overlaps, 0 rect overflows**, `2440 × 1220 mm` sheets with `5 mm` trim border, red kerf bands, explicit human-readable piece names, and all **14 bold dashed amber lumberyard rough-cut lines (`Cut 1..3`)** cleanly labeled.
- **3D Model (`projects/birch-toy-cabinet-v4/project.json`):** 96 total parts (`48` wood + `48` hardware, including `B1a` `y = 102..805` & `B1b` `y = 805..1998` meeting on `C3` centerline `y = 805`), **0 closed-state 3D collisions**, **0 door swing clips** (`0..110°`), **0 drawer slide clips** (`0..490 mm`, `maxTravel: 490`, telescoping middle rails), plus verified `roughCuts`, `transportSummary`, and `transportChunks` on all 5 sheets.

### 4. Structural & 3-Year-Old Safety Audit

| Safety / Structural Check | Engineering Verification | Status |
| :--- | :--- | :---: |
| **Shelf Sag (`S1 × 4`, `C3`, `C4`)** | `474 mm` half-bay span cuts 16 mm birch deflection by **17.4×** (`~0.14 mm` immediate under heavy game stacks; `~0.30 mm` under `30 kg` books). `C4` rests on `D2`; `C3` rests on `D1`. All 4 `S1` shelves lock onto **16× `Ø5 mm` anti-tip locking pins**. | **PASS** |
| **Drawer Bottom & Toddler Ergonomics** | `16 mm` inset `DM1` (`418 × 458 mm`, `<0.09 mm` sag under `25 kg` blocks). Lighter empty drawers (`8.80–9.89 kg`) leave `~30 kg` payload on `40 kg` slides; top drawer rim sits at **`74.3 cm`** (3-year-old chest level — effortless reach with zero climbing temptation!); slimmer `54.2 cm` overall projection saves `10 cm` of floor space vs 60 cm builds. | **PASS** |
| **Anti-Tip Wall Anchoring** | Minimum **4 primary wall anchors** drive through `16 mm` birch nailers `N1` (`968 × 80`, `y = 1904..1984`, `z = 504..520`) and `2 × N2` (`476 × 70`, `y = 813..883`, `z = 504..520`) + `4 mm` `B1b` into studs (`Ø6×80 mm`) or masonry (`Fischer DuoPower 8×65` + `Ø6×85`), plus 2 hidden top steel L-brackets on `C2`. | **PASS** |
| **Raw Birch Safety (Skipping Lacquer & Edge Banding)** | Sand all exposed plywood edges, corners, and drawer rims smoothly to a **`2–3 mm` radius (`120 → 180 → 220 grit`)** to eliminate sharp corners and birch veneer splinters at toddler face/hand height! Soft-close hinges, `4 mm` center gap, `12× 2 mm` silicone bumpers, `4` rounded kid pulls, `2` high adult door pulls (`y = 125–138 cm`), and optional hidden magnetic door locks. | **PASS** |

---

## Part B — Step-by-Step Workshop Build & Assembly Sequence (v4)

### Phase 0 — Pre-Cut 50 cm Rail Check & Materials Prep
1. **Run the 4 remaining quick checks on your existing `50 cm` rails** (see **Part C** below) before cutting drawer-box width parts (`DB1`, `DB2`, `DM1`). *(Because `D_int = 520 mm` gives a generous `30 mm` rear margin behind `490 mm` boxes, you can safely cut ALL carcass, plinth, shelf, nailer, door, drawer front, and back panels right away — they stay 100% identical for all standard `500 mm` rail families!)*
2. **Verify shopping vs. already owned:**
   - **Buy:** `4 × 16 mm` + `1 × 4 mm` birch ply (`2440 × 1220 mm`, **`968 ₪` incl. 18% VAT**), `6×` 35 mm 110° soft-close cup hinges + `0 mm` plates, `20-pack` `Ø5 mm` anti-tip locking shelf pins (`16` used), `4×` rounded kid pulls + `2×` adult door pulls, `24-pack` `2 mm` silicone bumpers (`12` used), `4×` wall anchors + `2×` hidden top L-brackets, optional `2×` hidden magnetic door locks, conditional `4×` add-on drawer dampers if existing rails lack soft-close.
   - **Already Owned / Skipped:** 4 pairs `500 mm` rails (`0 ₪`), wood screws (`Ø4.5×45–50`, `Ø4×35–40`, `Ø4×28–30`, **`Ø4×13–14 mm` STRICT MAX 14 mm for slides**, `Ø3.5×13` for hinges, `Ø3.5×20` for back), PVA wood glue, `Ø35 mm` low-spur (`≤0.8 mm`) carbide hinge bit, `Ø5 mm` brad-point bit w/ depth collar. *(Lacquer & edge banding skipped — sand edges to R2–3 mm!)*

### Phase 1 — Lumberyard 14-Cut Rough Breakdown (Kia Sportage 2021) & Home Precision Cutting
Refer to [`03-cutlist-and-nesting.md`](./03-cutlist-and-nesting.md) and [`sheet-layouts.svg`](./sheet-layouts.svg) (amber dashed `Cut 1..3` lines). Label every rough chunk (`1A..5B`) at the lumberyard and every finished part (`C1-1`, `DR1-1`, etc.) with painter's tape as it comes off your saw.

#### Step 1A — Lumberyard 14-Cut Rough Breakdown Checklist (`2440 × 1220 mm`, `5 mm` Kerf)
> **Pro Tip (Panel-Saw Accuracy):** Ask the lumberyard for **`53.0 cm` rough rips** if you want `+5–10 mm` of home-trim margin on all `520 mm` carcass panels — **OR** ask for an **exact `52.0 cm` finish rip** on their beam/panel saw (after a `5 mm` clean-up trim) to lock laser-straight carcass depth AND gain `+10 mm` extra Strip B width!
- [ ] **Sheet 1 (`16 mm`, 3 cuts):** (1) Full-width crosscut @ **`193.0 cm`** → flat trunk chunk `1D` (`122.0 × 50.5 cm`: `S1-1`, `S1-2`, `N2-2`); (2) Rip `193.0 × 122.0` @ **`53.0 cm`** → `1A` (`193.0 × 53.0 cm`: `C1-1`); (3) Rip remainder @ **`53.0 cm`** → `1B` (`193.0 × 53.0 cm`: `C1-2`) + `1C` (`193.0 × 15.0 cm`: `N1`, `N2-1`, `P2-1`).
- [ ] **Sheet 2 (`16 mm`, 3 cuts):** (1) Full-length rip @ **`53.0 cm`**; (2) Crosscut Strip A @ **`97.8 cm`** → `2A` (`97.8 × 53.0 cm`: `C2-1`) + `2B` (`145.7 × 53.0 cm`: `C2-2`, `S1-3`); (3) Crosscut Strip B @ **`100.6 cm`** → `2C` (`100.6 × 68.5 cm`: `DS1-1/2`, `DF1-1/2`) + `2D` (`142.9 × 68.5 cm`: `DS1-3/4`, `DB1-1/2`, `DF2-1/2`).
- [ ] **Sheet 3 (`16 mm`, 3 cuts):** (1) Full-length rip @ **`53.0 cm`**; (2) Crosscut Strip A @ **`97.8 cm`** → `3A` (`97.8 × 53.0 cm`: `C3`) + `3B` (`145.7 × 53.0 cm`: `C4`, `S1-4`); (3) Crosscut Strip B @ **`121.7 cm`** → `3C` (`121.7 × 68.5 cm`: `DR1-1`, `P1-1`) + `3D` (`121.8 × 68.5 cm`: `DR1-2`, `P1-2`, doors stay grain-matched!).
- [ ] **Sheet 4 (`16 mm`, 3 cuts):** (1) Full-length rip @ **`53.0 cm`**; (2) Crosscut Strip A @ **`154.5 cm`** → `4A` (`154.5 × 53.0 cm`: `D1`, `D2`) + `4B` (`89.0 × 53.0 cm`: `DB2-1/2/3`, `P2-2/3`); (3) Crosscut Strip B @ **`93.2 cm`** → `4C` (`93.2 × 68.5 cm`: `DS2-1`, `DB2-4`, `DM1-1/2`) + `4D` (`150.3 × 68.5 cm`: `DS2-2/3/4`, `DM1-3/4`, `DB1-3/4` rot.).
- [ ] **Sheet 5 (`4 mm` back, 2 cuts):** (1) Full-length rip @ **`100.5 cm`** (or exact `99.6 cm`; discard `21 cm` scrap strip); (2) Crosscut @ **`121.0 cm`** → `5A` (`121.0 × 100.5 cm`: `B1b`) + `5B` (`122.5 × 100.5 cm`: `B1a`).
- [ ] **Kia Sportage 2021 Loading:** Fold rear seats flat → stack all **13 × `16 mm` + 2 × `4 mm` flat chunks** (`≤154.5 × 100.5 cm`, max stack only **`21.6 cm`** tall!) behind the front seats; slide/tilt the front passenger seat forward for the **3 narrow Sheet 1 strips** (`1A`, `1B`, `1C`, max `53.0 cm` wide, **`4.8 cm`** stack).

#### Step 1B — Home Precision Finish-Cutting (`5 mm` Reference Edge Trim + Exact Lengths)
1. **Batch all `520 mm` carcass parts first** (`1A/1B`, `2A/2B`, `3A/3B`, `4A`) so every side, top/bottom, fixed shelf, and center divider shares identical depth to `±0.2 mm`.
2. **Finish-cut all 46 × `16 mm` parts** from chunks `1A–4D` following Section 3 of [`03-cutlist-and-nesting.md`](./03-cutlist-and-nesting.md), keeping grain-matched pairs (`DR1-1/2`, `DF1-1/2`, `DF2-1/2`) oriented in exact sequence.
3. **Finish-cut `4 mm` back halves from `5A` & `5B`:** Trim to **`B1a = 703 × 996 mm`** (lower back) and **`B1b = 1193 × 996 mm`** (upper back), keeping the `703` / `1193` vertical grain aligned.

### Phase 2 — Raw-Edge Sanding, Pre-Drilling & Hinge Boring (Before Assembly!)
1. **Raw birch edge prep (since edge banding & lacquer are skipped):** Sand all exposed plywood edges (`C1–C4`, `D1–D2`, `S1`, `DR1`, `DF1–DF2`, drawer rims) through `120 → 180 → 220 grit`, breaking every arris and corner to a smooth **`2–3 mm` toddler-safe radius**.
2. **Drill `Ø5 mm` removable shelf-pin holes (`10 mm` deep with depth collar):**
   - Vertical 32 mm grid: **18 holes per column** starting at **`y = 963 mm`** (`150 mm` above `C3` top at `813`) up to **`y = 1507 mm`** (`17 × 32 mm` steps — clears `N2` nailers, bottom hinge plate `881..933`, and middle hinge plate `1554..1606`!).
   - **CRITICAL — Stagger columns on `D2` (`16 mm` thick) to prevent blow-through:**
     - **Left Bay (`C1-1` inner + `D2` left face):** **`z = 60 mm`** and **`z = 430 mm`** from front edge.
     - **Right Bay (`D2` right face + `C1-2` inner):** **`z = 92 mm`** and **`z = 450 mm`** from front edge.
3. **Pre-mark drawer slide centerlines on `C1-1`, `C1-2`, and both faces of `D1`:**
   - Measure up from the bottom edge of `D1` (top face of `C2` at `y = 116 mm`): strike crisp lines at **`Δy = 160 mm`** (Tier 1 bottom drawer, `y = 276`) and **`Δy = 502 mm`** (Tier 2 upper kid drawer, `y = 618`), plus a `z = 2 mm` front setback line.
4. **Bore `Ø35 mm` hinge cups on `DR1-1` & `DR1-2` (`1191 × 496 mm`):**
   - **Test bore ONE cup on a `16 mm` scrap offcut first** and inspect the show face under raking light!
   - Bore 3 cups per door along the **outer vertical edge** (`20.5 mm` center = `3.0 mm` tab `TB`), measured from the **bottom edge of `DR1`**: **`100 mm`** (`y = 907`), **`773 mm`** (`y = 1580`, anti-clash offset below `C4`), and **`1091 mm`** (`100 mm` from top, `y = 1898`).
   - Bore to exact hinge cup depth (`11.5–12.0 mm` preferred; max `13.0 mm` ONLY with `≤0.8 mm` low-spur bit + locked stop).
5. **Pre-drill hinge plate positions on `C1-1` & `C1-2` inner faces:**
   - Setback **`z = 37 mm`** from front edge; screw centers at `±16 mm` vertically around `y = 907`, `1580`, and `1898 mm` (i.e., `807`, `1480`, and `1798 mm` up from the **bottom edge of `C1`**).

### Phase 3 — Plinth Base Assembly & Floor Leveling
1. Glue and screw front/back rails `P1` (`1000 × 100`) into the ends of the three `P2` stretchers (`438 × 100`) at **left flush (`x = 0..16`)**, **right flush (`x = 984..1000`)**, and **center (`x = 492..508`, directly under `D1`)**.
2. *Baseboard clearance:* If your room has a rear baseboard, notch the rear bottom corners of `P2` **and** move the rear `P1` rail forward by the baseboard thickness before gluing (or use solid rear spacer blocks behind `N1`/`N2` in Phase 6).
3. Place the plinth in its final room spot and level it front-to-back and side-to-side with shims if needed.

### Phase 4 — Main Carcass Assembly, Wall Nailers & Squaring with 2-Piece `4 mm` Back (`B1a` + `B1b`)
Assemble face-down on a flat floor/sawhorses:
1. **Build the center spine (`C2` → `D1` → `C3` → `D2` → `C4`):** Glue and screw `D1` (`681 × 520`) and `D2` (`835 × 520`) centered at `x = 492..508 mm` (`476 mm` from ends of `C2`/`C3`/`C4`) using 4× `Ø4.5×50 mm` screws per joint.
2. **Attach outer sides `C1-1` and `C1-2`:** Glue, clamp, and drive 4–5× `Ø4.5×50 mm` screws per `520 mm` joint into `C2` (bottom), `C3`, `C4`, and `C2` (top). Verify both internal bay widths measure **`476 mm ± 0.5 mm`** top to bottom.
3. **Install anti-tip wall nailers (`N1`, `N2 × 2`) strictly flush at the rear (`z = 504..520 mm`):**
   - **`N1` (`968 × 80`):** tight under top panel `C2` (`y = 1904..1984`).
   - **`2 × N2` (`476 × 70`):** tight on top of fixed mid-shelf `C3` (`y = 813..883`), one per upper bay.
4. **Square diagonals & fasten 2-piece `4 mm` back (`B1a` + `B1b`) on `C3` centerline (`y = 805 mm`):**
   - Check outer carcass diagonals equal within `≤ 1 mm` (`2147.1 mm`) and strike a crisp pencil centerline along the rear edge of fixed mid-shelf `C3` (`y = 805 mm`, `8 mm` from top/bottom faces of `C3`).
   - Apply PVA glue along all rear edges (`C1–C4`, `D1–D2`, `N1–N2`). Position **`B1a` (`703 × 996 mm`)** with a uniform `2 mm` side/bottom inset (`y = 102..805`) so its top edge lands **dead on the `C3` centerline (`8 mm` bearing)**, and butt **`B1b` (`1193 × 996 mm`, `y = 805..1998`)** tight against `B1a` (`8 mm` bearing on `C3`, `2 mm` side/top inset).
   - Fasten every `120–150 mm` around all perimeters and dividers with `Ø3.5×20 mm` washer-head screws (or `18 ga × 20 mm` staples). Along `C3`, **stagger fasteners along two rows (`y = 801 mm` for `B1a` and `y = 809 mm` for `B1b`)** — the seam is 100% invisible from inside the cabinet and retains full anti-racking shear strength!
5. **Mount carcass onto plinth:** Lift onto leveled plinth (flush sides/rear, `50 mm` front toe recess) and drive `6–8 × Ø4.5×35 mm` screws down through `C2` bottom panel into `P1`/`P2`.

### Phase 5 — Drawer Slide Installation & Drawer Box Assembly (4 Split Drawers, `500 mm` Rails)
1. **Mount cabinet-side slides (`4 pairs`):** Set outer rails back **`2 mm`** from front edge along `Δy = 160 mm` and `502 mm`, using **`Ø4 × 13–14 mm` screws (STRICT MAX 14 mm!)**.
   - **CRITICAL — Stagger holes on `D1` (`16 mm` center divider, sized for `500 mm` rails):** Left face at `z ≈ 37, 133, 229, 325, 453 mm`; Right face at `z ≈ 69, 165, 261, 357, 485 mm` (5 screws/rail).
2. **Assemble all 4 drawer boxes (`DS*`, `DB*`, `DM1`):**
   - Butt-joint `DS*` (`490 mm`) overlapping `DB*` (`418 mm`) ends (**`450 × 490 mm` outer**) with glue + countersunk `Ø4×35–40 mm` screws (heads `0.5 mm` below outer `DS*` face).
   - Inset **`DM1` (`458 × 418 × 16 mm`)** **flush with bottom edge** *(or **13 mm recessed up** for concealed undermount slides)*, glue and screw horizontally through all 4 walls.
3. **Mount drawer-side rails:** Center vertically on `DS1` (`140 mm` from bottom) and `DS2` (`125 mm` from bottom), flush with box front, fasten with `Ø4×13–14 mm` screws. Click all 4 drawers in and test smooth `490 mm` glide.
4. **Attach drawer fronts (`DF1`, `DF2`) with asymmetric overhang:**
   - Drill 4× `Ø6 mm` adjustment holes per `DB*` front wall; stick `2 mm` silicone bumpers to back corners of `DF*`.
   - Align **`DF1` (`496 × 370 mm`)** flush with bottom of `C2` (`y = 100 mm`, `36 mm` below `DS1` box bottom), **`27 mm` outer overhang** (`2 mm` reveal) and **`19 mm` center overhang** (`4 mm` center gap).
   - Place **`3 mm` spacers** on top of `DF1` to position **`DF2` (`496 × 330 mm`)** (`20 mm` below `DS2` box bottom, `60 mm` above box rim). Fasten from inside with `4× Ø4×28–30 mm` washer-head screws per front; install the **4 toddler-safe wooden/recessed pulls**.

### Phase 6 — Door Hanging, Mandatory Wall Anchoring & Removable Shelves
1. **Hang `DR1-1` & `DR1-2` (`1191 × 496 mm`):** Mount the `6 × 0 mm` plates (`z = 37 mm`, `y = 907, 1580, 1898`), fit the `6 × 35 mm` soft-close hinges (`Ø3.5×12–13 mm` screws), snap doors on, and adjust cams for crisp **`2 mm` outer/top reveals**, **`4 mm` center gap**, and **`4 mm` gap above `DF2`**. Apply `2 mm` bumpers, install **2 adult wooden pulls high at `y = 1250–1378 mm`**, and optionally add `2×` hidden magnetic child locks.
2. **MANDATORY ANTI-TIP WALL ANCHORING (Before Loading!):** Drive at least **4 primary wall anchors** (**2 through `N1` + 2 through `N2`** + `B1b` into studs via `Ø6×80 mm` structural screws, or masonry via `Fischer DuoPower 8×65` + `Ø6×85` + `M6` fender washers, plus solid baseboard spacers if needed), and install the **2 hidden `40×40×3 mm` steel L-brackets** on top of `C2` (`y = 2000 mm`).
3. **Install all 4 removable shelves (`S1 × 4`):** Insert the **`16× Ø5 mm` anti-tip locking shelf pins** at your preferred 32 mm grid heights (e.g., `y = 1091, 1379 mm` for 3 spacious `~260–272 mm` cubbies per bay — or remove any shelf anytime!) and snap all four `S1` (`474 × 465 mm`) shelves securely onto the locking tabs.

---

## Part C — Quick-Reference Card: "4 Remaining Checks on Your Existing `50 cm` Rails"

> **Workshop Rule:** Because `D_int = 520 mm` leaves a generous **`30 mm` rear margin** behind `490 mm` boxes, you can safely cut **ALL carcass, plinth, shelf, nailer, door, drawer front, and back panels right away**! Verify these 4 quick items before cutting drawer box widths (`DB1`, `DB2`, `DM1`):

| # | Check to Make | How to Measure | Locked v4 Default | What Changes If Yours Differ? |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Pair Count** | Total individual rails ÷ 2 | **4 pairs** (8 rails) | Need 4 matching pairs for v4. |
| **2** | **Rail Family** | • Telescopic side track w/ steel balls + black lever = **Side-Mount**<br>• Hidden under-drawer runner + front plastic clips = **Undermount**<br>• Painted steel L-channel w/ wheels = **Euro Roller** | **45 mm Side-Mount Ball-Bearing (`500 mm`)** | • **Euro Roller (`12.5 mm/side`):** Zero cutlist changes (`418 mm` + 0.5 mm shim, or `419 mm`).<br>• **Undermount (Blum `560H`/`760H` or Hettich Quadro `500 mm`):** Verify ply `≤16.0 mm`, widen `DB*`/`DM1` `418 → 434 mm` (**STILL fits on 4 × 16 mm sheets at `0 mm` trim!**), keep `DS* = 490 mm` (`NL − 10` exact!), recess `DM1` **13 mm up**, notch rear of `DB*`. |
| **3** | **Side Clearance (`t_rail`) & `L_closed`** | Measure closed thickness of stacked rail AND tip-to-tip retracted length | **`12.7 mm`/side** (`26 mm` total → `450` box / `418` `DB*`); `L_closed ≤ 518 mm` | Formula: `W_box_outer = 476 − (2 × t_rail rounded up to mm)`; `DB* = W_box_outer − 32 mm`. *(Slim `9.5 mm` rail → `20 mm` total → `DB* = 424 mm`.)* |
| **4** | **Soft-Close Check** | Pull open ~100 mm & push shut — does a piston catch & slow it in the last 30–50 mm? | **Soft-Close** | If **NO**: add **4× universal screw-on drawer dampers** (e.g., Blum `970A`) to prevent pinched toddler fingers! |
