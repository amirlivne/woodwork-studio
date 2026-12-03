# 04 — Independent Verification Report & Workshop Assembly Guide (v2)

> **Audit Status:** **ALL CHECKS PASSED (100% Verified — First-Pass Clean)**  
> **Variant:** **v2 Snapshot** — **4 Split Drawers** (2 deep tiers, all `16 mm` birch ply) + **6 Removable Upper Shelves** (`3/bay` on `Ø5 mm` anti-tip locking pins) + **Fixed `C4` Top Penthouse Bay** + **2 Full-Overlay `1191 mm` Doors** *(v1 6-drawer snapshot preserved untouched)*  
> **Locked Cabinet Specification:** `2000 mm H × 1000 mm W × 624 mm Carcass D` (`642 mm` overall depth incl. `16 mm` overlay fronts + `2 mm` bumpers)  
> **Verified Material Order:** **5 sheets** `2400 × 1200 × 16 mm` birch plywood (`88.6%` gross / `89.7%` usable at strict `5 mm` kerf + `5 mm` edge trim) + **1 sheet** `2400 × 1200 × 4 mm` plywood (`B1` surface-mounted back panel)  
> **Audited Deliverables:** [`01-design-and-ergonomics.md`](./01-design-and-ergonomics.md) | [`02-hardware-and-mechanisms.md`](./02-hardware-and-mechanisms.md) | [`03-cutlist-and-nesting.md`](./03-cutlist-and-nesting.md) | [`optimize_cutlist.py`](./optimize_cutlist.py) | [`cabinet-elevation.svg`](./cabinet-elevation.svg) | [`sheet-layouts.svg`](./sheet-layouts.svg)

---

## Part A — Independent Verification Checklist & Audit Results

All dimensional math, part tables, sheet bounds, pairwise kerf gaps, recursive guillotine cuttability, structural deflections, hardware capacities, SVG diagrams, and 3D `project.json` geometry/kinematics were audited independently in Python across every v2 file.

### 1. Cross-Document Consistency Audit

| Audit Item | Verified Locked v2 Value | Files Checked | Status |
| :--- | :--- | :--- | :---: |
| **Outer Dimensions (`H × W × D`)** | `2000 × 1000 × 624 mm` carcass (`642 mm` overall w/ fronts + `2 mm` bumpers) | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Internal Carcass Depth (`D_int`)** | `620 mm` unobstructed (`30 mm` clear behind `590 mm` drawer boxes) | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Back Panel (`B1`)** | `4 mm` plywood (`1896 × 996 mm`), surface-mounted (`2 mm` perimeter inset), reinforced with `16 mm` wall nailers `N1` & `N2` | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Bay Count & Widths** | 2 equal `476 mm` bays (`16 + 476 + 16 + 476 + 16 = 1000 mm`); `968 mm` full-width penthouse bay | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Drawers / Doors / Shelves** | **4 split drawers** (`2 cols × 2 deep tiers`), **2 full-overlay doors** (`DR1 = 1191 × 496 mm`), **2 fixed shelves** (`C3`, `C4`), **6 removable shelves** (`S1`, 3 per bay) | `01`, `02`, `03`, `.py`, SVGs, `project.json` | **PASS** |
| **Complete Bill of Parts Match** | **20 unique part codes / 49 total wooden parts** (`48 × 16 mm` + `1 × 4 mm`) — 100% exact qty, thickness, `L × W`, and grain match | `01` == `03` == `.py` == `project.json` | **PASS** |
| **v1 Snapshot Preservation** | Original v1 (`birch-cabinet-plan/` & `woodwork-studio/projects/birch-toy-cabinet/`) verified 100% untouched alongside v2 | `git status` + byte-for-byte check | **PASS** |

### 2. Dimensional, Tolerance & Hardware Math Audit

| Calculation | Exact Formula & Verified Result | Status |
| :--- | :--- | :---: |
| **Carcass Outer Width** | `16 (C1 L) + 476 (Bay L) + 16 (D1/D2) + 476 (Bay R) + 16 (C1 R) = 1000 mm` | **PASS** |
| **Front Elevation Width** | `2 (L rev) + 496 (L front) + 4 (center gap) + 496 (R front) + 2 (R rev) = 1000 mm` | **PASS** |
| **Carcass Structural Height** | `100 (plinth) + 16 (C2) + 681 (D1) + 16 (C3) + 835 (D2) + 16 (C4) + 320 (top bay) + 16 (C2) = 2000 mm` | **PASS** |
| **Front Elevation Height** | `100 (plinth) + 370 (DF1) + 3 + 330 (DF2) + 4 + 1191 (DR1) + 2 (top rev) = 2000 mm` | **PASS** |
| **Plinth Depth & Recess** | `50 mm` toe-kick recess + `16 (P1 front) + 538 (P2) + 16 (P1 back) = 620 mm` (flush at rear) | **PASS** |
| **Drawer Box Width (Side-Mount)** | `476 (bay) − 26 (2 × 13 mm slide gap) = 450 mm` outer → `450 − 32 = 418 mm` inner (`DB*`, `DM1`) | **PASS** |
| **Drawer Box Depth (600 mm Rails)** | `590 mm` outer box (`558 mm` inner `DM1`) inside `620 mm` `D_int` = **`30 mm` rear clearance**; fits all standard 600 mm side-mount (`605–615 mm`), concealed undermount (`603–613 mm`, exact `NL − 10 = 590`), Euro roller (`605 mm`), and standard 24" (`610 mm`) rails | **PASS** |
| **Drawer Vertical Envelopes** | `DS1` (`136..416`, `280 H`, `CL y=276` / `Δy=160`, `10.99 kg`), `DS2` (`493..743`, `250 H`, `CL y=618` / `Δy=502`, `10.09 kg`) → `20 mm` floor gap, `77 mm` inter-box gap, **`54 mm` clearance under `C3`** (`797`), top box rim at **`74.3 cm`** | **PASS** |
| **Asymmetric Drawer Overhangs** | Outer edge (`C1`): `14 (overlay) + 13 (slide) = 27 mm`; Inner edge (`D1`): `6 (overlay) + 13 (slide) = 19 mm`; `27 + 450 + 19 = 496 mm` | **PASS** |
| **Door Weight & 35 mm Cup Hinges** | `DR1 = 1191 × 496 mm = 0.5907 m²` → **`6.62 kg`** bare (`~6.9 kg` w/ hardware) → **3 hinges/door (6 total)** (`110°`, `0 mm` crank, `0 mm` plate, `TB = 3 mm` → `14 mm` overlay). Both doors fit end-to-end on one strip (`2×1191 + 5 = 2387 ≤ 2390 mm`). Preferred `11.5–12.0 mm` cup depth + low-spur `≤0.8 mm` Forstner bit mandatory. | **PASS** |
| **Hinge & Shelf-Pin Clash Check** | Hinges at `y = 907` (`100` from `DR1` bot), `1580` (`42 mm` below `C4` at `1648`), `1898 mm`; 18 shelf-pin holes (`Ø5 mm`) span `y = 963..1507 mm` (`30 mm` above bottom hinge plate `881..933`, `80 mm` above `N2`, `47 mm` below mid hinge plate `1554..1606`) with staggered `z` columns on `D2` (`60/530` vs `92/550 mm`) → **zero clash, zero blow-through** | **PASS** |
| **Edge Banding Math** | `DR1` (`6.748 m`) + `DF1–2` (`6.768 m`) + Carcass fronts (`9.188 m`) + `S1 × 6` (`2.844 m`) = **`25.55 m` exposed** + `8.06 m` optional drawer tops = **`33.61 m` full** | **PASS** |
| **v2 Undermount Bonus (`434 mm`)** | Verified programmatically: unlike v1, v2's 4-drawer layout **still fits on 5 × 16 mm sheets** even if your rails turn out to be concealed undermount (`434 mm` inner width, strict `5 mm` kerf + `5 mm` trim)! | **PASS** |

### 3. Cutlist, Strict 5 mm Kerf, SVG & 3D Collision Verification

| Sheet | Stock | Parts | Max X (`/2395`) | Max Y (`/1195`) | Min Pairwise Gap | Recursive Guillotine | Grain Lock | Gross Util. | Status |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Sheet 1** | 16 mm | 4 pcs | `2392` *(3 spare)* | `1126` *(69 spare)* | `5 mm` | **100% Guillotine** | 100% Locked | `91.2%` | **PASS** |
| **Sheet 2** | 16 mm | 8 pcs | `2384` *(11 spare)* | `1195` *(0 spare)* | `5 mm` | **100% Guillotine** | 100% Locked | `95.5%` | **PASS** |
| **Sheet 3** | 16 mm | 12 pcs | `2380` *(15 spare)* | `1195` *(0 spare)* | `5 mm` | **100% Guillotine** | 100% Locked | `91.7%` | **PASS** |
| **Sheet 4** | 16 mm | 12 pcs | `2369` *(26 spare)* | `1190` *(5 spare)* | `5 mm` | **100% Guillotine** | 100% Locked | `85.8%` | **PASS** |
| **Sheet 5** | 16 mm | 12 pcs | `2380` *(15 spare)* | `1135` *(60 spare)* | `5 mm` | **100% Guillotine** | 100% Locked | `78.6%` | **PASS** |
| **Sheet 6** | 4 mm | 1 pc (`B1`) | `1901` *(494 spare)* | `1001` *(194 spare)* | N/A | **100% Guillotine** | 100% Locked | `65.6%` | **PASS** |
| **TOTAL** | **5×16 + 1×4** | **49 pcs** | **All strictly inside `2390×1190` usable** | **Zero overlaps** | **≥ 5 mm** | **All 6 PASS** | **All PASS** | **`88.6%` (16 mm)** | **PASS** |

- **`cabinet-elevation.svg` (`1280 × 780`):** Valid XML, 69 text labels, **0 OOB, 0 text overlaps**, door pulls at `y = 1250–1378 mm`, plinth flush under `C1`.
- **`sheet-layouts.svg` (`1436 × 1338`):** Valid XML, 169 text labels, **0 OOB, 0 text overlaps**, dynamic red primary-rip Y-ticks (`620` on Sh 1–5, `996` on Sh 6).
- **3D Model (`projects/birch-toy-cabinet-v2/project.json`):** 97 total parts (`49` wood + `48` hardware), **0 closed-state 3D collisions**, **0 door swing clips** (`0..110°`), **0 drawer slide clips** (`0..590 mm` across all 4 drawers + telescoping middle rails).

### 4. Structural & 3-Year-Old Safety Audit

| Safety / Structural Check | Engineering Verification | Status |
| :--- | :--- | :---: |
| **Shelf Sag (`S1 × 6`, `C3`, `C4`)** | `474 mm` half-bay span cuts 16 mm birch deflection by **17.4×** (`0.12 mm` at equal load density; `0.25 mm` under `30 kg` books). `C4` rests on `D2` center divider; `C3` rests on `D1`. All 6 `S1` shelves lock onto **24× `Ø5 mm` anti-tip locking pins** so kids cannot lift or flip a shelf off its pins. | **PASS** |
| **Drawer Bottom & Pull Safety** | `16 mm` inset `DM1` (`418 × 558 mm`, `<0.1 mm` sag under `25 kg` blocks). Empty weights (`10.09–10.99 kg`) leave `~29–30 kg` payload on `40 kg` slides; top drawer rim sits at **`74.3 cm`** (3-year-old chest level — effortless reach with zero climbing temptation!). | **PASS** |
| **Anti-Tip Wall Anchoring** | Minimum **4 primary wall anchors** drive through `16 mm` birch nailers `N1` (`968 × 80`, `y = 1904..1984`) and `2 × N2` (`476 × 70`, `y = 813..883`) + `4 mm` `B1` into studs (`Ø6×80 mm`) or masonry (`Fischer DuoPower 8×65` + `Ø6×85`), plus 2 hidden top steel L-brackets on `C2`. | **PASS** |
| **Pinch, Edge & Finish Safety** | Soft-close 35 mm cup hinges + soft-close drawer slides (or add-on dampers), `4 mm` center gap, `12× 2 mm` silicone bumpers, `4` rounded wooden/recessed kid pulls, `2` high adult door pulls (`y = 125–138 cm`), `2` optional hidden magnetic door locks, `2–3 mm` eased edges, EN 71-3 child-safe waterborne finish. | **PASS** |

---

## Part B — Step-by-Step Workshop Build & Assembly Sequence (v2)

### Phase 0 — Pre-Cut Preparation & Rail Verification
1. **Measure your existing ~60 cm rails** using the Quick-Reference Card in **Part C** before cutting drawer-box width parts (`DB1`, `DB2`, `DM1`). *(All carcass, plinth, shelf, nailer, door, drawer front, and back panels stay identical for all standard 600 mm rails!)*
2. **Stage fasteners & jigs:** `Ø4.5×45–50 mm` carcass/plinth screws (~80), `Ø4×35–40 mm` drawer box screws (~80), `Ø4×28–30 mm` washer-head drawer-front screws (16), `Ø4×13–14 mm` (**MAX 14 mm!**) slide screws (72–80 → 100-pack), `Ø3.5×13 mm` hinge screws (30–36), `Ø3.5×20 mm` back screws (~80), D3 PVA glue, a **Ø35 mm low-spur (`≤0.8 mm`) carbide hinge bit**, and a **Ø5 mm brad-point bit with depth collar**.

### Phase 1 — Sheet Breakdown (Rip First, Then Crosscut)
Refer to [`03-cutlist-and-nesting.md`](./03-cutlist-and-nesting.md) and [`sheet-layouts.svg`](./sheet-layouts.svg). Label every piece (`C1-1`, `DR1-1`, etc.), show face, and front edge with painter's tape as it comes off the saw.

1. **Optional factory-edge trim:** Trim `5 mm` off reference edges if factory edges are chipped (all 6 sheets are verified inside `2390 × 1190 mm` usable at strict `5 mm` kerf).
2. **Batch the `620 mm` primary rip across ALL FIVE `16 mm` sheets:** Lock fence/track to **`620 mm`** once and rip Sheets 1–5 → five `620 mm` carcass strips (`Strip A`) and five `565 mm` companion strips (`Strip B`).
3. **Break down Sheets 1–5** following Section 3 of `03-cutlist-and-nesting.md`:
   - Keep **`DR1-1` & `DR1-2`** (`1191 × 496 mm`) in sequence from Sheet 1 (`2×1191 + 5 = 2387 mm`) for continuous matched vertical grain!
   - Keep **`DF1`** (`496 × 370`) and **`DF2`** (`496 × 330`) pairs in sequence for matched horizontal grain.
   - Batch-cut identical stop-block parts: `968 mm` horizontals (`C2×2`, `C3`, `C4`, `N1`), `590 mm` drawer sides (`DS1×4`, `DS2×4`), `418 mm` drawer ends (`DB1×4`, `DB2×4`), and `474 mm` removable shelves (`S1×6`).
4. **Cut Sheet 6 (`4 mm` back panel):** Rip at `996 mm`, crosscut at `1896 mm` → **`B1`**.

### Phase 2 — Edge Prep, Pre-Drilling & Hinge Boring (Before Assembly!)
1. **Optional edge banding & edge easing:** Apply `19–22 mm` birch edge banding (`25.55 m` exposed / `33.61 m` full) or leave multi-ply exposed. Ease all front-visible edges and drawer rims to **`R2–3 mm`** for toddler safety.
2. **Drill `Ø5 mm` removable shelf-pin holes (`10 mm` deep with depth collar):**
   - Vertical 32 mm grid: **18 holes per column** starting at **`y = 963 mm`** (`150 mm` above `C3` top at `813`) up to **`y = 1507 mm`** (`17 × 32 mm` steps — clears `N2` nailers, bottom hinge plate `881..933`, and middle hinge plate `1554..1606`!).
   - **CRITICAL — Stagger columns on `D2` (`16 mm` thick) to prevent blow-through:**
     - **Left Bay (`C1-1` inner + `D2` left face):** **`z = 60 mm`** and **`z = 530 mm`** from front edge.
     - **Right Bay (`D2` right face + `C1-2` inner):** **`z = 92 mm`** and **`z = 550 mm`** from front edge.
3. **Pre-mark drawer slide centerlines on `C1-1`, `C1-2`, and both faces of `D1`:**
   - Measure up from the bottom edge of `D1` (top face of `C2` at `y = 116 mm`): strike crisp lines at **`Δy = 160 mm`** (Tier 1 bottom drawer, `y = 276`) and **`Δy = 502 mm`** (Tier 2 upper kid drawer, `y = 618`), plus a `z = 2 mm` front setback line.
4. **Bore `Ø35 mm` hinge cups on `DR1-1` & `DR1-2` (`1191 × 496 mm`):**
   - **Test bore ONE cup on a `16 mm` birch offcut first** and inspect the show face under raking light!
   - Bore 3 cups per door along the **outer vertical edge** (`20.5 mm` center = `3.0 mm` tab `TB`), measured from the **bottom edge of `DR1`**: **`100 mm`** (`y = 907`), **`773 mm`** (`y = 1580`, anti-clash offset below `C4`), and **`1091 mm`** (`100 mm` from top, `y = 1898`).
   - Bore to exact hinge cup depth (`11.5–12.0 mm` preferred; max `13.0 mm` ONLY with `≤0.8 mm` low-spur bit + locked stop).
5. **Pre-drill hinge plate positions on `C1-1` & `C1-2` inner faces:**
   - Setback **`z = 37 mm`** from front edge; screw centers at `±16 mm` vertically around `y = 907`, `1580`, and `1898 mm` (i.e., `807`, `1480`, and `1798 mm` up from the **bottom edge of `C1`**).

### Phase 3 — Plinth Base Assembly & Floor Leveling
1. Glue and screw front/back rails `P1` (`1000 × 100`) into the ends of the three `P2` stretchers (`538 × 100`) at **left flush (`x = 0..16`)**, **right flush (`x = 984..1000`)**, and **center (`x = 492..508`, directly under `D1`)**.
2. *Baseboard clearance:* If your room has a rear skirting/baseboard, notch the rear bottom corners of `P2` **and** move the rear `P1` rail forward by the baseboard thickness before gluing (or use solid rear spacer blocks behind `N1`/`N2` in Phase 6).
3. Set the plinth in its room spot and level it front-to-back and side-to-side with shims if needed.

### Phase 4 — Main Carcass Assembly, Wall Nailers & Squaring with `4 mm` Back (`B1`)
Assemble face-down on a flat floor/sawhorses:
1. **Build the center spine (`C2` → `D1` → `C3` → `D2` → `C4`):** Glue and screw `D1` (`681 × 620`) and `D2` (`835 × 620`) centered at `x = 492..508 mm` (`476 mm` from ends of `C2`/`C3`/`C4`) using 4× `Ø4.5×50 mm` screws per joint.
2. **Attach outer sides `C1-1` and `C1-2`:** Glue, clamp, and drive 4–5× `Ø4.5×50 mm` screws per `620 mm` joint into `C2` (bottom), `C3`, `C4`, and `C2` (top). Verify both internal bay widths measure **`476 mm ± 0.5 mm`** top to bottom.
3. **Install anti-tip wall nailers (`N1`, `N2 × 2`) strictly flush at the rear (`z = 604..620 mm`):**
   - **`N1` (`968 × 80`):** tight under top panel `C2` (`y = 1904..1984`).
   - **`2 × N2` (`476 × 70`):** tight on top of fixed mid-shelf `C3` (`y = 813..883`), one per upper bay.
4. **Square diagonals & fasten `4 mm` back (`B1`):** Check outer diagonals equal within `≤ 1 mm` (`2147.1 mm`), apply PVA glue along all rear edges (`C1–C4`, `D1–D2`, `N1–N2`), center **`B1` (`1896 × 996 mm`)** with a uniform `2 mm` inset, and fasten every `120–150 mm` with `Ø3.5×20 mm` washer-head screws (or `18 ga × 20 mm` staples).
5. **Mount carcass onto plinth:** Lift onto leveled plinth (flush sides/rear, `50 mm` front toe recess) and drive `6–8 × Ø4.5×35 mm` screws down through `C2` bottom panel into `P1`/`P2`.

### Phase 5 — Drawer Slide Installation & Drawer Box Assembly (4 Split Drawers)
1. **Mount cabinet-side slides (`4 pairs`):** Set outer rails back **`2 mm`** from front edge along `Δy = 160 mm` and `502 mm`, using **`Ø4 × 13–14 mm` screws (MAX 14 mm!)**.
   - **CRITICAL — Stagger holes on `D1` (`16 mm` center divider):** Left face at `z ≈ 37, 165, 293, 421, 549 mm`; Right face at `z ≈ 69, 197, 325, 453, 581 mm` (5 screws/rail).
2. **Assemble all 4 drawer boxes (`DS*`, `DB*`, `DM1`):**
   - Butt-joint `DS*` (`590 mm`) overlapping `DB*` (`418 mm`) ends (`450 × 590 mm` outer) with glue + countersunk `Ø4×35–40 mm` screws (heads `0.5 mm` below outer `DS*` face).
   - Inset **`DM1` (`558 × 418 × 16 mm`)** **flush with bottom edge** *(or **13 mm recessed up** for concealed undermount slides)*, glue and screw horizontally through all 4 walls.
3. **Mount drawer-side rails:** Center vertically on `DS1` (`140 mm` from bottom) and `DS2` (`125 mm` from bottom), flush with box front, fasten with `Ø4×13–14 mm` screws. Click all 4 drawers in and test smooth glide.
4. **Attach drawer fronts (`DF1`, `DF2`) with asymmetric overhang:**
   - Drill 4× `Ø6 mm` adjustment holes per `DB*` front wall; stick `2 mm` silicone bumpers to back corners of `DF*`.
   - Align **`DF1` (`370 mm`)** flush with bottom of `C2` (`y = 100 mm`, `36 mm` below `DS1` box bottom), **`27 mm` outer overhang** (`2 mm` reveal) and **`19 mm` center overhang** (`4 mm` center gap).
   - Place **`3 mm` spacers** on top of `DF1` to position **`DF2` (`330 mm`)** (`20 mm` below `DS2` box bottom, `60 mm` above box rim). Fasten from inside with `4× Ø4×28–30 mm` washer-head screws per front; install the **4 toddler-safe wooden/recessed pulls**.

### Phase 6 — Door Hanging, Mandatory Wall Anchoring & Removable Shelves
1. **Hang `DR1-1` & `DR1-2` (`1191 × 496 mm`):** Mount the `6 × 0 mm` plates (`z = 37 mm`, `y = 907, 1580, 1898`), fit the `6 × 35 mm` soft-close hinges (`Ø3.5×12–13 mm` screws), snap doors on, and adjust cams for crisp **`2 mm` outer/top reveals**, **`4 mm` center gap**, and **`4 mm` gap above `DF2`**. Apply `2 mm` bumpers, install **2 adult wooden pulls high at `y = 1250–1378 mm`**, and optionally add `2×` hidden magnetic child locks.
2. **MANDATORY ANTI-TIP WALL ANCHORING (Before Loading!):** Drive at least **4 primary wall anchors** (**2 through `N1` + 2 through `N2`** + `B1` into studs via `Ø6×80 mm` structural screws, or masonry via `Fischer DuoPower 8×65` + `Ø6×85` + `M6` fender washers, plus solid baseboard spacers if needed), and install the **2 hidden `40×40×3 mm` steel L-brackets** on top of `C2` (`y = 2000 mm`).
3. **Install all 6 removable shelves (`S1 × 6`):** Insert the **`24× Ø5 mm` anti-tip locking shelf pins** at your preferred 32 mm grid heights (e.g., `y = 995, 1219, 1443 mm` for 4 near-equal `~195–208 mm` cubbies per bay — or remove any shelf anytime for tall items!) and snap all six `S1` (`474 × 565 mm`) shelves securely into the locking tabs.
4. **Child-Safe Finish:** Sand to `180–220 grit` and apply 2–3 coats of **EN 71-3 child-safe waterborne matte polyurethane or hardwax oil**.

---

## Part C — Quick-Reference Card: "What to Measure on Your ~60 cm Rails"

> **Workshop Rule:** You can safely cut **all carcass, plinth, shelf, nailer, door, drawer front, and back panels (`C1–C4`, `D1–D2`, `S1`, `P1–P2`, `N1–N2`, `DR1`, `DF1–DF2`, `B1`) right now** — they stay **100% identical** for every standard 600 mm rail! Wait only on cutting **`DB1`, `DB2`, `DM1`, and `DS1–DS2`** until you verify these 5 items on your existing rails:

| # | Check to Make | How to Measure | Locked v2 Default | What Changes If Yours Differ? |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Pair Count** | Total individual rails ÷ 2 | **4 pairs** (8 rails) | Need 4 matching pairs for v2 (if you own 6 pairs, you can also compare the **v1** 6-drawer snapshot in Woodwork Studio!). |
| **2** | **Rail Family** | • Telescopic side track w/ steel balls + black lever = **Side-Mount**<br>• Hidden under-drawer runner + front plastic clips = **Undermount**<br>• Painted steel L-channel w/ wheels = **Euro Roller** | **45 mm Side-Mount Ball-Bearing** | • **Euro Roller (`12.5 mm/side`):** Zero cutlist changes (`418 mm` + 0.5 mm shim, or `419 mm`).<br>• **Undermount (Blum/Hettich):** Verify ply `≤16.0 mm`, widen `DB*`/`DM1` `418 → 434 mm` (**STILL fits on 5× 16 mm sheets in v2!**), recess `DM1` **13 mm up**, notch rear of `DB*`. |
| **3** | **Closed Length (`NL`)** | Fully retracted tip-to-tip (incl. rear damper) | **`600 mm`** *(fits `620 mm` `D_int` w/ `590 mm` box)* | • **`550 mm`:** Shorten `DS*` `590 → 540 mm`, `DM1` `558 → 508 mm` (5 sheets).<br>• **`610 mm` (24" std):** Fits `620 mm` `D_int` as-is (`590 mm` box).<br>• **`620–625 mm` (24" soft-close):** Bump `D_int` `620 → 630 mm` before cutting carcass! |
| **4** | **Side Clearance (`t_rail`)** | Total closed thickness of stacked side-mount rail | **`12.7 mm`/side** (`26 mm` total → `450` box / `418` `DB*`) | Formula: `W_box_outer = 476 − (2 × t_rail rounded up to mm)`; `DB* = W_box_outer − 32 mm`. *(Slim `9.5 mm` rail → `20 mm` total → `DB* = 424 mm`.)* |
| **5** | **Soft-Close Check** | Pull open ~100 mm & push shut — does a piston catch & slow it in the last 30–50 mm? | **Soft-Close** | If **NO**: add **4× universal screw-on drawer dampers** (e.g., Blum `970A`) to prevent pinched toddler fingers! |
