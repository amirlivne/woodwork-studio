# 02 — Cabinet Hardware, Drawer Slides & Door Mechanisms (v2)

> **Synced to Locked v2 Specification (`birch-cabinet-plan-v2/` — v1 preserved separately):**
> - **Carcass:** `2000 mm H × 1000 mm W × 624 mm D` (`620 mm` clear internal depth `D_int` + `4 mm` surface-mounted plywood back `B1`; `642 mm` overall footprint including `16 mm` full-overlay fronts + `2 mm` bumpers).
> - **Material:** `16 mm` birch plywood body/drawers/doors (`5 sheets`, `48 pcs`) + `4 mm` plywood back (`1 sheet`, `B1 = 1896 × 996 mm`) + `16 mm` rear wall-anchoring nailers (`N1`, `N2`) = **49 wooden parts across 6 sheets**.
> - **Layout (v2):** Lower toddler zone (`y = 100..803 mm`) = **4 split drawers** (2 columns × 2 deep tiers inside two `476 mm` bays, `280 / 250 mm` boxes); Upper household zone (`y = 807..1998 mm`) = **2 full-overlay matched-grain doors** (`DR1`, `1191 × 496 mm`) over **6 removable shelves** (`S1`, `474 × 565 mm`, 3 per bay on `Ø5 mm` anti-tip locking pins) + **1 fixed upper-top shelf** (`C4`, preserving the `968 × 320 mm` full-width penthouse bay above).

---

## 1. Drawer Rail Engineering (~600 mm Existing Rails)

Because you already own ~60 cm (~600 mm) drawer rails whose exact profile and brand have not yet been measured, the v2 carcass retains **`D_int = 620 mm` unobstructed clear internal depth** and **`590 mm` outer drawer box length**. This single geometry accepts **all three standard 600 mm rail families** (and even imperial 24" / 610 mm side-mount slides) with zero changes to the main carcass panels (`C1`, `C2`, `C3`, `C4`, `D1`, `D2`), while reducing your rail requirement from 6 pairs (v1) to **4 pairs (8 rails)**.

### 1.1 Comparison of the Three ~600 mm Rail Families

| Parameter | (a) 45 mm Full-Extension Side-Mount Ball-Bearing *(Default Design)* | (b) Concealed Undermount Soft-Close *(e.g., Blum Tandem/Movento, Hettich Quadro)* | (c) Bottom-Mount Epoxy Roller ("Euro" Slides) |
| :--- | :--- | :--- | :--- |
| **Typical Examples** | Accuride 3832, Hettich KA 4532, King Slide, standard 45 mm soft-close | Blum Tandem `560H`/`563H`, Blum Movento `760H`, Hettich Quadro V6, Grass Dynapro | Blum Standard `230M`, Hettich `FR 302`, white/cream steel roller slides |
| **Nominal Closed Length (`NL`)** | `600 mm` *(imperial 24" = `610 mm`)* | `600 mm` *(imperial 24" = `610 mm`)* | `600 mm` |
| **Extension Travel** | 100% full extension (~600 mm) | 100% full extension (~590–600 mm) | ~75–80% partial extension (~450–480 mm) |
| **Side Clearance per Side** | `12.7 mm` (½") nominal → **`13.0 mm` DIY metric** | **`5.0 mm`** outer gap per side *(with 16 mm sides; inner width = `W_bay − 42 mm`)* | **`12.5 mm`** per side |
| **Total Width Deduction (`W_bay − W_box_outer`)** | **`26 mm`** *(exact `25.4 mm`; `26 mm` avoids binding)* | **`10 mm`** *(Blum `42 − 2×16`; Hettich Quadro `41 − 2×16 = 9 mm`)* | **`25 mm`** *(our `26 mm` default works with a 0.5 mm shim/side)* |
| **Drawer Box Outer Width (`W_bay = 476 mm`)** | **`450 mm`** *(inner `418 mm`)* | **`466 mm`** *(inner `434 mm`; Hettich `467 mm`)* | **`451 mm`** *(inner `419 mm`; or `450 mm` + 0.5 mm shim)* |
| **Drawer Box Outer Length (`L_box`)** | **`590 mm`** *(max `600 mm`; `590 mm` saves 1 full ply sheet & clears dampers)* | **`590 mm`** *(exact factory spec `NL − 10 mm`)* | **`590 mm`** *(rear screw sits ~45 mm from tail, safely on box)* |
| **Min Internal Carcass Depth (`D_int_min`)** | `605–615 mm` *(standard `605`, soft-close `607–615`; 24" = `615–620`)* | `603–620 mm` *(Blum frameless `603`, Hettich Quadro `613`, rear-socket `613–620`)* | `603–605 mm` |
| **Fit in Locked `D_int = 620 mm`?** | **YES** (`5–15 mm` spare behind rail, `30 mm` behind `590 mm` box) | **YES** (`7–17 mm` spare behind rail; verify rear bracket if US face-frame model) | **YES** (`15–17 mm` spare behind rail) |
| **16 mm Birch Ply Compatibility** | Native — any side thickness works | **CRITICAL LIMIT:** `16.0 mm` is the exact **maximum** side thickness for Blum `560H`/`563H`/`760H` & Hettich Quadro! Measure ply with caliper; if `16.2–16.5 mm`, sand/rabbet lower 15 mm of inner side face to `≤16.0 mm`. | Native — any side thickness works |
| **Bottom Recess & Rear Notching** | None required (flush `16 mm` inset bottom `DM1`) | **Required:** Recess `DM1` upward by **`13 mm`** (`12–15 mm` clearance under bottom) + rear notch (~`33–35 mm W × 15 mm H`) + `Ø6 × 10 mm` rear hook hole in `DB*` | None required (L-flange wraps under drawer bottom edge) |
| **Vertical Clearance Needed** | `≥12 mm` below box, `≥15 mm` above box | `≥7 mm` below side edge + `13 mm` recess (`≥20 mm` below bottom), `≥15 mm` above box | `≥3 mm` below bottom, **`≥22–25 mm` above box** (required to tilt drawer over rollers) |
| **Load Rating (per pair)** | `35–45 kg` (standard 45 mm) | `30–40 kg` (heavy-duty up to 60–70 kg) | `20–25 kg` |
| **3-Year-Old Safety Rating** | **High** *(if soft-close; add external damper if standard)* | **Highest** *(hidden steel mechanism, smooth soft-close, anti-pinch)* | **Low–Moderate** *(no soft-close, easier to pull past stop; add universal soft-close damper)* |

### 1.2 Locked Default Design Formulas (v2)

Our locked v2 cutlist assumes **4 pairs of 600 mm × 45 mm Full-Extension Side-Mount Soft-Close Ball-Bearing Slides** inside **`D_int = 620 mm`**:

- **Carcass Depth Formula (4 mm surface-mounted back `B1`):**
  - `D_side = D_int = 620 mm` (`C1`, `C2`, `C3`, `C4`, `D1`, `D2`)
  - `D_carcass = D_side + t_back = 620 + 4 = 624 mm`
  - `D_overall = D_carcass + t_front + t_bumper = 624 + 16 + 2 = 642 mm`
  - *(Optional hidden-edge rabbet variant — synced with `01-design-and-ergonomics.md`: cut a `4 mm` deep × `8 mm` wide rabbet on the rear inside edges of `C1`/`C2` so `B1` sits flush. Either **grow `C1`/`C2` to `624 mm`** while keeping internal panels `C3`/`C4`/`D1`/`D2` at **`620 mm`** to preserve `D_int = 620 mm`, **OR** keep `C1`/`C2` at `620 mm` and **trim internal panels `C3`/`C4`/`D1`/`D2` to `616 mm`** (`D_int = 616 mm`, still clears all 600 mm side-mount, Hettich Quadro, and Euro roller slides). In both rabbet variants, size `B1` to `1882 × 982 mm` [nominal `1884 × 984 mm` minus `1 mm` fit clearance per edge].)*
- **Internal Bay Width (`W_bay`):**
  - `W_bay = (W_outer − 3 × t_ply) / 2 = (1000 − 48) / 2 = 476 mm`
- **Drawer Box Aspect Ratio (`W : L`) & Racking Resistance:**
  - `W_box_outer = W_bay − 2 × c_slide = 476 − 26 = 450 mm` (`W_box_inner = 418 mm`)
  - `L_box_outer = 590 mm` (`L_box_inner = 558 mm`, `30 mm` rear clearance inside `620 mm` `D_int`)
  - **`W : L = 450 : 590 = 0.76 : 1`** (narrower than deep) → **zero racking or binding** even when a 3-year-old pulls one-handed from an outer corner!
- **v2 Drawer Weight & Payload Check (16 mm birch ply @ `700 kg/m³` = `11.2 kg/m²`):**

| Tier | Box Outer (`W × L × H`) | Inner Clear (`W × L × H`) | Inner Volume | Empty Weight (Box + `16 mm` Bottom + Front) | Remaining Payload on 40 kg Slides |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Tier 1 — Bottom (`DF1`/`DS1`)** ×2 | `450 × 590 × 280 mm` | `418 × 558 × 264 mm` | `61.6 L` | **`10.99 kg`** (`0.981 m²`) | ~29 kg *(Duplo, wooden trains, bulky blocks)* |
| **Tier 2 — Upper Kid (`DF2`/`DS2`)** ×2 | `450 × 590 × 250 mm` | `418 × 558 × 234 mm` | `54.6 L` | **`10.09 kg`** (`0.901 m²`) | ~30 kg *(board games up to 400 mm, puzzles, art)* |

> **Why keep `16 mm` inset drawer bottoms (`DM1`) in v2?** Because the 4 split boxes already nest inside the exact `5 × 16 mm` sheet budget required by the seven `620 mm`-deep carcass panels (`88.6%` gross / `89.7%` usable), keeping all boxes in `16 mm` birch ply avoids buying extra `12 mm` sheets, eliminates edge-splitting risk on thin ply, keeps bottom deflection `<0.15 mm` under heavy wooden blocks, and needs zero dado grooves.

### 1.3 Rail Measurement Checklist (5 Quick Measurements to Take)

Before making your final drawer-box width cuts (`DB1`–`DB2`, `DM1`), grab one of your existing rails and a tape measure/caliper and check these **5 items**:

1. **Quantity Check:** Count how many **pairs** you have. v2 uses **4 drawers = 4 pairs (8 individual rails)** *(2 fewer pairs than v1)*.
2. **Rail Type (Visual ID):**
   - *Flat telescopic steel track with visible ball bearings & black release lever?* → **Side-Mount Ball-Bearing**.
   - *Concealed steel runner that sits underneath the drawer + plastic front locking clips + rear hooks?* → **Concealed Undermount**.
   - *White/cream painted steel L-channel with plastic wheels at the ends?* → **Bottom-Mount Epoxy Roller (Euro)**.
3. **Exact Closed Length (`L_closed`):** Measure tip-to-tip with the rail completely retracted (including any protruding rear soft-close damper or mounting bracket). Note whether it is **`550 mm`**, **`600 mm`**, or **`610 mm` (24")**.
4. **Rail Thickness / Side Clearance (`t_rail`):**
   - *Side-mount / Euro roller:* Measure the total closed thickness across the stacked slide profile (typically `12.5 mm` or `12.7 mm`; some slim slides are `9.5 mm`, heavy-duty `19 mm`).
   - *Undermount:* Read the stamped model code (e.g., `560H6000`, `760H6000`, `Quadro V6`) to confirm max side thickness (`≤16 mm` vs `19 mm`) and exact `SKW` deduction (`LW − 42` vs `LW − 41 mm`).
5. **Soft-Close Test:** Pull the slide open ~100 mm and push it shut — does a spring/hydraulic piston grab it in the final `30–50 mm` and pull it closed silently? *(If NO, see Section 4.2 for add-on toddler finger-safety dampers.)*

### 1.4 Parametric Adjustment Lookup Table (What Changes in the v2 Cutlist?)

If your measured rails differ from the locked default (`600 mm` side-mount `12.7 mm/side`), **the outer carcass (`2000 × 1000 × 624 mm`), doors (`1191 × 496 mm`), 6 removable shelves, and drawer fronts DO NOT CHANGE** (except for `610 mm` soft-close/rear-bracket rails). Only the highlighted drawer parts adjust:

| Measured Rail Family & Length | Carcass Depth (`C1`–`C4`, `D1`–`D2`) | `DS1`–`DS2` Length | `DB1`–`DB2` Width | `DM1` Bottom (`L × W`) | Assembly / Hardware Delta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **600 mm Side-Mount `12.7 mm/side` *(LOCKED DEFAULT)*** | **`620 mm`** (`D_int = 620`) | **`590 mm`** | **`418 mm`** | **`558 × 418 mm`** | Flush inset `DM1`; `27 / 19 mm` front overhang |
| **600 mm Side-Mount `9.5 mm/side`** *(slim 35 mm rail)* | `620 mm` *(no change)* | `590 mm` | **`424 mm`** (`+6`) | **`558 × 424 mm`** | `W_box_outer = 456 mm` (`476 − 20 mm`); `24 / 16 mm` front overhang |
| **600 mm Undermount (Blum `560H`/`760H`, ≤16 mm side)** | `620 mm` *(no change)* | **`590 mm`** *(no change!)* | **`434 mm`** (`+16`) | **`558 × 434 mm`** | Mount `DM1` **13 mm up** from lower edge; notch rear of `DB*` (`33×15 mm`) + `Ø6×10 mm` hook hole; `19 / 11 mm` front overhang; verify ply `≤16.0 mm` |
| **600 mm Undermount (Hettich Quadro V6, EB20)** | `620 mm` *(no change)* | **`590 mm`** *(no change!)* | **`435 mm`** (`+17`) | **`558 × 435 mm`** | Same 13 mm bottom recess + rear catch pin hole; `18.5 / 10.5 mm` front overhang |
| **600 mm Euro Epoxy Roller (`12.5 mm/side`)** | `620 mm` *(no change)* | `590 mm` | **`419 mm`** *(or keep `418 mm` + 0.5 mm shim)* | **`558 × 419 mm`** *(or keep `418`)* | Verified `54 mm` clearance above `DS2` easily allows tilt-in; add 4× universal soft-close dampers |
| **550 mm Side-Mount (`12.7 mm/side`)** | `620 mm` *(keep, or trim to `570 mm`)* | **`540 mm`** (`−50`) | `418 mm` *(no change)* | **`508 × 418 mm`** | Fits `620 mm` carcass as-is (`80 mm` dead space at rear), or shrink carcass depth to `570 mm` (`D_carcass = 574 mm`) |
| **550 mm Undermount (Blum/Hettich)** | `620 mm` *(or trim to `570 mm`)* | **`540 mm`** (`−50`) | **`434 mm`** (`+16`) | **`508 × 434 mm`** | 13 mm bottom recess + rear notch |
| **610 mm (24") Side-Mount Standard (`12.7 mm/side`)** | `620 mm` *(fits `615 mm` min!)* | **`600 mm`** *(or keep `590 mm`)* | `418 mm` | **`568 × 418 mm`** *(or `558 × 418`)* | Verify closed length `≤618 mm`; if **24" soft-close (`620–625 mm` closed)**, increase carcass side depth `620 → 630 mm` (`D_carcass = 634 mm`) |

---

## 2. Drawer Slide Mounting & Front Alignment Spec (v2 — 2 Tiers)

### 2.1 Vertical Mounting Coordinates (`y` from floor / `Δy` from `C2` inner floor)

All 45 mm side-mount slides mount **vertically centered on each drawer box side** (far clear of the `0..16 mm` bottom-panel screws) inside the `681 mm` clear lower zone (`y = 116..797 mm`):

| Drawer Tier | Front `y` Span (`H`) | Box `y` Span (`H`) | Box Gap Above Floor / Lower Box | **Slide Centerline `y` (from floor)** | **Slide Centerline `Δy` (above `C2` at `y = 116`)** | Front Vertical Overhang (Bottom / Top) | Clearance Below `C3` / Next Front |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 1 — Bottom (`DF1`/`DS1`)** ×2 | `100..470 mm` (`370`) | `136..416 mm` (`280`) | `20 mm` above `C2` | **`276 mm`** | **`160 mm`** | `36 mm` bot / `54 mm` top | `57 mm` below `DF2` (`77 mm` below `DS2`) |
| **Tier 2 — Upper Kid (`DF2`/`DS2`)** ×2 | `473..803 mm` (`330`) | `493..743 mm` (`250`) | `77 mm` above `DS1` | **`618 mm`** | **`502 mm`** | `20 mm` bot / `60 mm` top | **`54 mm`** below `C3` (`797`) |

*(Both `20 mm` bottom clearance and `54–77 mm` top clearance comfortably exceed requirements for side-mount, concealed undermount, AND Euro roller tilt-in slides!)*

### 2.2 Critical 16 mm Plywood Mounting Rules for Slides & Fronts

1. **Front Setback (`z`):** Mount outer cabinet slide members **`2 mm` back from the front edge of `C1`/`D1`** (`z = 2 mm`), or per your rail's instruction sheet (typically `1–2 mm` setback so the drawer front compresses the `2 mm` bumpers lightly when soft-close pulls shut).
2. **CRITICAL — Center Divider (`D1`) Screw-Collision Prevention:** Both left and right drawer columns mount onto opposite faces of the same **`16 mm` thick `D1` divider** (`681 × 620 mm`) at identical heights (`Δy = 160 / 502 mm`).
   - **Max screw length:** **`Ø4 × 13–14 mm`** pan-head wood screws (or `Ø6.3 × 13 mm` Euro system screws in `Ø5 × 13 mm` holes) — never use `16 mm` screws or tips will breach `C1` outer faces or collide inside `D1`!
   - **Mandatory hole stagger on `D1`:** Use **alternating 32 mm slots** on opposite faces of `D1`:
     - *Left-bay slide (left face of `D1`):* fasten at `z ≈ 37, 165, 293, 421, 549 mm` (5 screws/rail).
     - *Right-bay slide (right face of `D1`):* fasten at `z ≈ 69, 197, 325, 453, 581 mm` (5 screws/rail).
3. **Asymmetric Horizontal Overhang of Drawer Fronts (`DF1`, `DF2`):**
   - Each `496 mm` wide drawer front overlays the `16 mm` outer side `C1` by **`14 mm`** (`2 mm` reveal) and the `16 mm` center divider `D1` by **`6 mm`** (`4 mm` center gap).
   - Because the `450 mm` box is centered in the `476 mm` bay (`13 mm` slide gap each side), **DO NOT center `DF*` on the drawer box!**
   - Exact horizontal overhang of `DF*` past the `450 mm` drawer box sides:
     - **Outer edge (toward `C1`):** `13 + 14 =` **`27 mm`**
     - **Inner edge (toward `D1`):** `13 + 6 =` **`19 mm`**
     - *Check:* `27 + 450 + 19 = 496 mm` ✓ *(For undermount `466 mm` boxes: `19 mm` outer / `11 mm` inner = `496 mm`.)*
   - Drill **4× `Ø6 mm` oversized holes** in each drawer box front (`DB1`/`DB2`) and attach `DF1`/`DF2` from inside using **4× `Ø4 × 28–30 mm` washer-head screws** (`16 mm` `DB*` + `12–14 mm` bite into `16 mm` `DF*`; safe `2–4 mm` margin from show face, ±1–2 mm fine reveal adjustment before final tightening).

---

## 3. Door Hinge & Mechanism Engineering (v2 — `1191 mm` Doors in 16 mm Birch Ply)

### 3.1 Door Weight & Hinge Count Verification

- **Doors (`DR1` × 2):** `1191 mm H × 496 mm W × 16 mm T`, vertical matched grain (both doors cut end-to-end from ONE rip strip: `2 × 1191 + 5 = 2387 ≤ 2390 mm`), full overlay (`y = 807..1998 mm`).
- **Area per door:** `1.191 × 0.496 = 0.5907 m²`.
- **16 mm Birch Plywood Weight (`680–700 kg/m³` → `10.88–11.20 kg/m²`):**
  - Bare wood door = **`6.43–6.62 kg`** (~**`6.6 kg`**).
  - With wooden handle + 3 hinge cups (~`0.28 kg`) ≈ **`6.9 kg`** per door.
- **Required Hinge Count:** **`3 hinges per door` (6 total)** — unchanged from v1!
  - Per Blum/Hettich hinge-count charts, `3` hinges cover doors up to **`1500 mm` tall** and **`12 kg`** (`DR1` is `1191 mm` and `6.9 kg` — right in the sweet spot with generous safety margin against 16 mm ply warp and toddler pulling/hanging!).

### 3.2 Hinge Arm Style, Overlay, Plate & Opening Angle

| Specification | Locked Choice | Engineering Justification |
| :--- | :--- | :--- |
| **Overlay Style** | **Full Overlay (Straight Arm, `0 mm` crank)** | Both doors mount to the outer `16 mm` sides `C1` (not center divider `D2`). Straight-arm hinges with `0 mm` plates and `TB = 3 mm` give **`14.0 mm` nominal overlay** (±2 mm cam adjustment) → exact **`2 mm` outer reveal** and **`4 mm` center gap** (`2 + 496 + 4 + 496 + 2 = 1000 mm`). |
| **Mounting Plate** | **`0 mm` height cruciform / inline plate** | Standard Euro `37 mm` front setback, `32 mm` vertical hole spacing. Use `Ø3.5 × 13–14 mm` wood screws or `Ø6.3 × 13 mm` Euro screws (never `>14 mm` into `16 mm` `C1`). |
| **Opening Angle** | **`110°` standard soft-close** | Opens cleanly past 90° for unobstructed shelf access; **`155°` zero-protrusion hinges are NOT needed** (no internal pull-out drawers behind `DR1`). |
| **Soft-Close** | **Mandatory integrated or clip-on soft-close** | Prevents slammed doors and protects a 3-year-old's fingers. |

### 3.3 CRITICAL: Ø35 mm Cup Boring Depth in 16 mm Birch Plywood

`16 mm` birch plywood sits right near the minimum door thickness for integrated soft-close cup hinges. Compare exact cup depths before buying:

| Hinge Model | Cup Ø | Cup Depth | Remaining Face Material in `16 mm` Ply | DIY Drilling Risk & Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Blum Clip Top `71T3550` + Clip-On Blumotion `973A0500`** | `35 mm` | **`11.5 mm`** | **`4.5 mm`** | **SAFEST DIY CHOICE** — generous 4.5 mm back wall; zero risk of dimpling show face (1–2 clip-on dampers per door). |
| **Salice Silentia Series 200 (110°)** | `35 mm` | **`12.0 mm`** | **`4.0 mm`** | **EXCELLENT** — integrated soft-close with safe 4.0 mm remaining ply. |
| **Grass Tiomos 110° (Impresso/Screw-on)** | `35 mm` | **`12.6 mm`** | **`3.4 mm`** | **GOOD** — requires accurate depth stop + low-spur bit. |
| **Hettich Sensys `8645i` (110°)** | `35 mm` | **`12.8 mm`** | **`3.2 mm`** | **GOOD** — requires accurate depth stop + low-spur bit. |
| **Blum Clip Top Blumotion `71B3550` (110°)** | `35 mm` | **`13.0 mm`** | **`3.0 mm`** | **VALID (at Blum's 16 mm min)** — **strict depth stop + low-spur bit mandatory!** |

> **Forstner Bit Spur Warning (DO NOT SKIP):**
> Standard woodworker Forstner bits often have a **`1.5–2.5 mm`** protruding center brad point. Drilling a `13.0 mm` cup with a `2.0 mm` spur drives the tip **`15.0 mm`** deep — leaving only **`1.0 mm`** of birch veneer, which will bruise, dimple, or pierce the show face of `DR1`!
> - **Required tooling:** Dedicated **Ø35 mm carbide hinge-boring bit with a short/low-profile center spur (`≤0.8 mm`)** (e.g., Fisch / CMT / Freud hinge bit) mounted in a **drill press**, **plunge router**, or **Kreg Concealed Hinge Jig** with a locked depth stop.
> - **Test first:** Always bore one test cup in a `16 mm` birch scrap offcut and inspect the show face under raking light before drilling `DR1`.
> - **Cup screws:** Use **`Ø3.5 × 12–13 mm`** screws (max `14 mm`) for the cup flange — never `16 mm` screws.

### 3.4 Exact v2 Hinge Drilling Layout (Zero Clash with 6 Removable Shelves `S1` or Nailers)

- **Horizontal cup center (from outer vertical edge of `DR1`):** `TB = 3.0 mm` → **`20.5 mm`** to center of Ø35 mm hole (`3.0 + 17.5 mm`).
- **Vertical hinge centers on `DR1` (`1191 mm` tall, spanning `y = 807..1998 mm`):**

| Hinge Position | Distance from `DR1` Bottom Edge | Absolute Height `y` (from floor) | Distance from `C3` Top (`y = 813`) | Clearance Check |
| :--- | :--- | :--- | :--- | :--- |
| **Bottom Hinge** | `100 mm` | **`907 mm`** | `94 mm` above `C3` | Clears `C3` (`813`), below first shelf pin (`963`), `z = 37 mm` far clear of rear `N2` (`y = 813..883`, `z = 604..620`) |
| **Middle Hinge** *(anti-clash below `C4`)* | `773 mm` | **`1580 mm`** | `767 mm` above `C3` | Plate spans `y = 1554..1606 mm` → **`42 mm` below fixed shelf `C4` (`1648`)**; leaves the entire `963..1507 mm` removable shelf-pin zone 100% free of hinge plates! *(Spans: `673 mm` / `318 mm`, well inside Blum/Hettich limits.)* |
| **Top Hinge** | `1091 mm` (`100 mm` from top) | **`1898 mm`** | `1085 mm` above `C3` | `86 mm` below `C2` top (`1984`), sits in penthouse bay (`1664..1984`); `z = 37 mm` far clear of rear `N1` (`z = 604..620`) |

```text
DR1 Outer Edge (x = 2 mm / 998 mm)           Carcass Side C1 (Inner Face)
  |<-- 3 mm (TB) --><--- Ø35 mm Cup --->       Front Edge (z = 0)
  |                 |        +         |       |<--- 37 mm --->|
  |<----- 20.5 mm (cup center) ------->|       |               O  (top screw, y + 16)
                                               |              [Plate: 0 mm]
                                               |               O  (bot screw, y - 16)
  Bore depth: 11.5–12.0 mm (preferred)         z = 37 mm (32 mm vertical pitch)
              or max 13.0 mm (low-spur bit)    Hinge arm protrudes ~12 mm inward to z ≈ 69 mm
```

---

## 4. Removable Shelf Pins, Child Safety & Anti-Tip Wall Anchoring (v2)

### 4.1 6 Removable Upper Shelves (`S1`) & Anti-Tip Locking Pins (`D2 = 835 mm` Clear)

- **Shelves (`S1` × 6 — 3 per bay = 8 customizable cubbies):** `474 × 565 mm` (`1 mm` clearance/side inside `476 mm` bays; `z = 20..585 mm` → `20 mm` front door setback and `19 mm` clearance in front of `N2` nailers).
- **Upgraded Hardware (Toddler-Safe Removable Shelves):** **`24× Ø5 mm` anti-tip locking shelf pins** (spring-clip clear polycarbonate/nylon locking shelf supports sized for **`16 mm` thick shelves**, or `Ø5 mm` steel spoon pins with integral retaining lip — buy a **30-pack**).
  - *Why locking pins instead of plain spoon pins?* Because ALL 6 shelves below `C4` are removable (including the lowest cubby right at `y ≈ 101 cm`, near toddler reach when doors open), spring-clip locking pins snap over the `16 mm` shelf edge so a pulled board game can never tip a shelf loose, while adults can flex the tab and reposition or remove any shelf tool-free in seconds!
- **CRITICAL — `16 mm` Upper Center Divider (`D2`) Blow-Through Prevention:**
  - Drilling standard `10 mm` deep `Ø5 mm` holes at matching `(y, z)` coordinates from both faces of `16 mm` `D2` punches right through (`10 + 10 = 20 > 16 mm`)!
  - **Recommended solution — Staggered `z` Columns on Left vs. Right Bay (`Ø5 × 8–9 mm` pins in `10 mm` blind holes):**
    - **Left Bay (`C1` left + `D2` left face):** drill vertical columns at **`z = 60 mm`** and **`z = 530 mm`** (`470 mm` support span under `S1`).
    - **Right Bay (`D2` right face + `C1` right):** drill vertical columns at **`z = 92 mm`** and **`z = 550 mm`** (`458 mm` support span under `S1`, staggered `32 mm` / `20 mm` from Left Bay → zero hole overlap inside `D2`!).
  - *(Alternative: drill `Ø5 mm × 7.5 mm` shallow blind holes at matching `z = 60 / 530 mm` using short-shank `Ø5 × 7 mm` locking pins.)*
- **Vertical Shelf-Pin Grid inside `y = 813..1648 mm` (`835 mm` clear):**
  - **Default equal-cubby shelf bottoms** (shown in elevation & 3D): **`y = 1010, 1223, 1436 mm`** (4 equal cubbies of `197 / 197 / 197 / 196 mm` clear height).
  - **Standard 32 mm adjustable grid:** Drill **18 holes per column** starting at **`y = 963 mm`** (`150 mm` above `C3` top, `80 mm` clear above `N2` at `883`, `56 mm` above bottom hinge center `907`) up to **`y = 1507 mm`** (`963 + 17 × 32 mm`, stopping **`47 mm` clear below** the middle hinge plate at `1554..1606 mm`). Closest evenly spaced 32 mm pin positions for 3 shelves: **`y = 995, 1219, 1443 mm`** (`182 / 208 / 208 / 189 mm` cubbies — 100% hinge-clash-free!).

### 4.2 3-Year-Old Safety Hardware (Pinch, Impact, Access & Non-Soft-Close Mitigation)

1. **Finger-Pinch & Impact Mitigation:**
   - **Soft-close dampers everywhere:** If your existing ~600 mm drawer rails are **non-soft-close** (standard ball-bearing or Euro roller), install **4× universal add-on drawer soft-close damper kits** (e.g., Blum `970A` / generic screw-on piston dampers mounted to the inner carcass side wall at the rear of each drawer) — prevents slammed fingers!
   - **Silicone Bumpers:** **12× clear `2 mm × Ø8–10 mm` self-adhesive silicone bumpers** (2 per door on meeting corners = `4` + 2 per drawer front = `8`; buy a 24-pack). Sets the exact `2 mm` bumper gap in the `642 mm` overall depth.
   - **4 mm Center Gap:** Leaves forgiving tolerance against wood movement while minimizing narrow scissor-pinch edges.
2. **Toddler-Safe Pulls & Handles:**
   - **Lower 4 Kid Drawers (`DF1`, `DF2`, `y = 100..803 mm` — right at 3-year-old waist/chest height!):**
     - **AVOID** sharp-cornered metal T-bar pulls or thin edge-tab pulls.
     - **Option 1 (Safest — Zero Protrusion):** **4× Flush Recessed Wooden or Silicone Finger-Pull Cups** (`120 × 40 mm` oval or `Ø50 mm` round, `11–12 mm` mortise depth in `16 mm` ply).
     - **Option 2 (Easiest DIY & Toddler Grip):** **4× Rounded Solid Beech/Birch Wooden Knobs (`Ø35–40 mm` mushroom)** or **Rounded Wooden Arch/D-Pulls (`96 mm` or `128 mm` center-to-center)** centered horizontally on each `DF*`, mounted near the upper third (`70 mm` down from top edge of `DF*`).
     - **Option 3 (Zero-Hardware Alternative):** Jigsaw-cut a smooth `110 × 24 mm` radiused finger scoop at the top center of `DF1`/`DF2` (stays cleanly inside the `54–60 mm` top overhang above the drawer boxes!).
   - **Upper 2 Adult Doors (`DR1`, `y = 807..1998 mm`):**
     - **2× Matching Rounded Wooden D-Pulls (`128 mm` C-to-C) or Knobs**, mounted **high at `y = 1250–1378 mm`** (bottom of handle `125 cm` off floor — naturally above a 3-year-old's standing reach of ~110–115 cm!).
3. **Optional Child Safety Locks (Upper Adult Section `DR1`):**
   - **2× Hidden Magnetic Cabinet Safety Locks** (e.g., Dreambaby / Safety 1st / Munchkin adhesive or `12 mm` screw-on tot-locks) mounted inside the lower-inner corner of each `DR1` catching behind `C3` or `D2`. Completely invisible from outside, unlocked with a magnetic key stored on top of the `2000 mm` cabinet.

### 4.3 Mandatory Anti-Tip Wall Anchoring (Engineered for a 4 mm Back Panel)

> **SAFETY CRITICAL:** A `2000 mm` tall cabinet with 4 deep full-extension `600 mm` drawers is a severe tip-over hazard if a 3-year-old opens lower drawers and climbs them. **A `4 mm` plywood back panel (`B1`) CANNOT carry anti-tip wall screws alone** — screws will tear straight through `4 mm` ply under climbing loads.

All structural wall loads transfer through the **three `16 mm` birch plywood wall-anchoring nailers** glued and screwed into the carcass sides and fixed shelves inside the upper door zone (zero conflict with the 600 mm drawers below):
- **Top Nailer (`N1`):** `968 × 80 × 16 mm` at `y = 1904..1984 mm`, `z = 604..620 mm` (flush tight under top panel `C2` and tight against `B1`).
- **Mid Nailers (`N2` × 2):** `476 × 70 × 16 mm` at `y = 813..883 mm`, `z = 604..620 mm` (flush tight on top of fixed mid-shelf `C3`, one per upper bay).
- Every screw sits centered vertically (`35–40 mm` edge margin in birch ply = `>5×` screw diameter, zero split risk).

**Fastener Specification by Wall Construction (Minimum 4 Primary Anchors: 2 through `N1` + 2 through `N2`):**

| Wall Type | Primary Anchors (through `16 mm` `N1`/`N2` + `4 mm` `B1`) | Minimum Embedment / Rating | Secondary Top Backup |
| :--- | :--- | :--- | :--- |
| **Timber Stud Framing** | **4× `Ø6 × 80 mm` structural washer-head wood screws** (e.g., Spax / GRK Cabinet Screws) into studs | `16` nailer + `4` back + `12.5` drywall = `32.5 mm` → **`47.5 mm` into solid stud** | 2× `40 × 40 × 3 mm` steel L-brackets on top of `C2` (`y = 2000`, hidden from view) |
| **Concrete / Brick / Masonry** | **4× Fischer DuoPower `8 × 65 mm`** (or `SX 8×65`) nylon plugs + **4× `Ø6 × 85–90 mm`** pan/hex screws + `M6 × 25 mm` fender washers | `≥55 mm` anchor embedment in masonry (~100+ kg pullout each) | Same 2× top steel L-brackets with `8 × 50 mm` plugs |
| **Hollow Drywall / Metal Stud** *(if no timber studs align)* | **4× `1/4"-20` Snaptoggle (Toggler) heavy-duty hollow-wall anchors** + `65 mm` (`2.5"`) machine bolts + `M6 × 25 mm` fender washers | Rated `>100 kg` shear each in `12.5 mm` gypsum board | Locate at least 1 stud above `C2` for steel anti-tip strap/bracket |

- **Baseboard / Skirting Board Note:** If the room has a rear baseboard (`12–18 mm` thick × `70–100 mm` tall), either **notch the rear bottom corners of plinth stretchers `P2` AND shift the rear plinth rail `P1` (`z = 604..620 mm`) forward by the baseboard thickness** so the carcass sits flush against the wall above the baseboard (matching `01-design-and-ergonomics.md`), **OR** place solid plywood spacer strips of exact baseboard thickness behind `N1`/`N2` between `B1` and the wall before tightening anchors so tightening screws never bows `B1` or tilts the cabinet backward.

---

## 5. Complete Hardware & Fastener Bill of Materials (BOM — v2)

Quantities below are aligned 100% to the locked v2 **4-drawer, 2-door (`1191 mm`), 6-removable-shelf, fixed-`C4`-penthouse, 4 mm-back** design (`#54`/`#55`):

### 5.1 Mechanisms & Functional Hardware

| Item | Specification | Qty Needed | Order Qty | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Drawer Slides (~600 mm)** | 45 mm full-extension soft-close side-mount ball-bearing, `600 mm` NL (`12.7 mm/side`, `≥35–45 kg/pair`) | **4 pairs** *(8 rails)* | **Existing** *(top up if `<4` pairs)* | Verify via Section 1.3 checklist before cutting `DB*` / `DM1` |
| **Add-On Drawer Dampers** *(conditional)* | Universal clip/screw-on soft-close drawer dampers (e.g., Blum `970A` / generic piston) | `0` *(or `4`)* | **Only if existing rails lack soft-close** | Essential for 3-year-old finger safety if using standard or Euro roller rails |
| **Door Cup Hinges (35 mm)** | Full-overlay (`0 mm` crank), `110°` soft-close, `Ø35 mm` cup (`11.5–12.0 mm` depth preferred: Blum `71T3550` + `973A` OR Salice Silentia 200; alt. Blum `71B3550` / Hettich Sensys w/ low-spur bit) | **6** *(3/door)* | **6** | `TB = 3 mm` (`20.5 mm` center) → `14 mm` overlay (`2 mm` reveal); `y = 907 / 1580 / 1898 mm` |
| **Hinge Mounting Plates** | `0 mm` height cruciform/inline plate matching hinge brand (`37 mm` setback, `32 mm` pitch) | **6** | **6** | Usually sold with hinges; verify `0 mm` plate height |
| **Anti-Tip Locking Shelf Pins** | `Ø5 mm` spring-clip anti-tip locking shelf supports for **`16 mm` ply** *(or locking-tooth steel spoon pins, `8–9 mm` shank)* | **24** *(4/shelf × 6)* | **30-pack** | Prevents accidental shelf tip-out; stagger `z` columns on `D2` (`60/530` vs `92/550 mm`) |
| **Kid-Drawer Pulls (`DF1`–`DF2`)** | Rounded solid birch/beech wood knobs (`Ø35–40 mm`) or recessed flush wooden/silicone cups (`120 × 40 mm`) | **4** | **4** | Rounded, zero sharp metal edges at toddler chest/waist height |
| **Upper-Door Pulls (`DR1`)** | Matching rounded solid wood D-pulls (`128 mm` C-to-C) or knobs | **2** | **2** | Mount high (`y = 1250–1378 mm`) out of 3yo reach |
| **Silicone Door/Drawer Bumpers** | Clear `2 mm` thick × `Ø8–10 mm` self-adhesive silicone pads | **12** | **24-pack** | 2/door (`4`) + 2/drawer (`8`); sets exact `2 mm` front gap |
| **Child Safety Locks** *(optional)* | Hidden magnetic cabinet locks + 1–2 magnetic keys | **2** *(1/door)* | **1 kit (2–4 locks)** | Secures upper adult section `DR1` without external hardware |
| **Primary Wall Anchors** | Studs: `Ø6 × 80 mm` washer-head structural screws **OR** Masonry: Fischer DuoPower `8 × 65` + `Ø6 × 85` screws + `M6` fender washers | **4** *(2 in `N1`, 2 in `N2`)* | **6–8** | Anchors through `16 mm` `N1`/`N2` + `4 mm` `B1` |
| **Backup Top Anti-Tip Brackets** | Heavy-duty galvanized steel L-brackets (`40 × 40 × 3 mm`) + wall/wood screws | **2** | **2** | Mounted on top face of `C2` (`y = 2000`, hidden from view) |

### 5.2 Structural Fasteners, Adhesives & Shop Tooling

| Item | Specification | Est. Qty | Buy Pack | Where Used & Safety Limit |
| :--- | :--- | :---: | :---: | :--- |
| **Carcass & Plinth Screws** | `Ø4.5 × 45–50 mm` partial-thread wood screws *(or `Ø5 × 50 mm` Confirmat / `32 mm` pocket screws)* | ~80 | **100-pack** | `C1`, `C2`, `C3`, `C4`, `D1`, `D2`, `N1`, `N2`, `P1`, `P2` + carcass-to-plinth (`Ø4.5 × 35 mm` for `C2`-to-plinth) |
| **Drawer Box Screws** | `Ø4 × 35–40 mm` wood screws *(or `32 mm` pocket screws)* | ~80 *(~20/box × 4)* | **100-pack** | Joining `DS*`, `DB*`, and inset `16 mm` `DM1` (glue + screw, countersunk 0.5 mm below `DS*` face) |
| **Drawer Front Screws** | `Ø4 × 28–30 mm` washer-head cabinet screws | **16** *(4/drawer × 4)* | **25–50 pack** | Through `Ø6 mm` adjustment holes in `DB*` into `DF*` (`12–14 mm` bite, safe `2–4 mm` margin) |
| **Slide Mounting Screws** | `Ø4 × 13–14 mm` pan-head wood screws *(or `Ø6.3 × 13 mm` Euro screws)* | **72–80** *(18–20/pair × 4: 10 carcass + 8–10 drawer)* | **100-pack** | **MAX 14 mm** so tips never breach `16 mm` `C1`/`DS*`; stagger 5 screws/rail on `D1` |
| **Hinge Screws** | `Ø3.5 × 13 mm` flat/pan screws *(verify if included with hinges)* | **30–36** | **50-pack** | **MAX 14 mm** for `16 mm` `DR1` & `C1` |
| **4 mm Back Fasteners (`B1`)** | `Ø3–3.5 × 20 mm` pan/washer-head screws *(or `18 ga × 20 mm` narrow-crown staples)* | ~80 | **100-pack** | Every `120–150 mm` along perimeter + `C3`, `C4`, `D1`, `D2`, `N1`, `N2` |
| **Wood Glue** | PVA D2/D3 wood glue (e.g., Titebond II / Soudal Pro 30D) | ~300 ml | **500 ml** | All carcass, plinth, drawer box, nailer, and `B1` perimeter joints |
| **Specialty Drill Bits** | `Ø35 mm` low-spur carbide hinge-boring bit (`≤0.8 mm` spur) + `Ø5 mm` brad-point bit w/ depth collar | 1 each | **Shop tools** | Essential for safe `11.5–13 mm` cup bores & `10 mm` shelf-pin holes in `16 mm` ply |
