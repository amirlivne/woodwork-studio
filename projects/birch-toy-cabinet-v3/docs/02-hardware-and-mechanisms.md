# 02 — Cabinet Hardware, Drawer Slides & Door Mechanisms (v3 — 4-Sheet Compact Edition)

> **Synced to Locked v3 Specification (`birch-cabinet-plan-v3/` — v1 & v2 preserved untouched):**
> - **Sheet Stock:** Actual **`2440 × 1220 mm`** birch plywood (**4 × `16 mm`** sheets + **1 × `4 mm`** back sheet = **5 sheets total**, `47 wooden parts`, strict `5 mm` kerf, `0 mm` width trim on `1220 mm` so two `605 mm` carcass strips fit side-by-side: `605 + 5 + 605 = 1215 ≤ 1220 mm`).
> - **Carcass:** **`1900 mm H × 900 mm W × 609 mm D`** (`605 mm` clear internal depth `D_int` + `4 mm` surface-mounted plywood back `B1 = 1796 × 896 mm`; `627 mm` overall footprint including `16 mm` full-overlay fronts + `2 mm` bumpers).
> - **Layout (v3):** Lower toddler zone (`y = 100..703 mm`) = **4 split drawers** (2 columns × 2 tiers inside two `426 mm` bays, `220 / 200 mm` boxes); Upper household zone (`y = 707..1898 mm`) = **2 full-overlay matched-grain doors** (`DR1`, `1191 × 446 mm`) over **4 removable shelves** (`S1`, `424 × 550 mm`, 2 per bay on `Ø5 mm` anti-tip locking pins) + **1 fixed upper-top shelf** (`C4`, preserving the `868 × 320 mm` full-width penthouse bay above).

---

## 1. Drawer Rail Engineering (~600 mm Existing Rails in `605 mm` `D_int`)

> **CRITICAL v3 PRE-CUT CHECK (`D_int = 605 mm`):**
> To drop `16 mm` birch plywood from 5 sheets (v2) to **4 sheets** (v3) on actual `2440 × 1220 mm` panels, carcass side depth is tightened from `620 mm` → **`605 mm`** (`605 + 5 mm kerf + 605 = 1215 ≤ 1220 mm`), leaving **`15 mm` rear clearance** behind the `590 mm` drawer boxes.
> **Measure your existing ~600 mm rails tip-to-tip completely closed BEFORE ripping the carcass panels:**
> - **If `L_closed ≤ 605 mm`** (standard 600 mm side-mount, frameless Blum Tandem `560H` / Movento `760H` at `603 mm`, or 600 mm Euro roller at `603–605 mm`): **Fits `D_int = 605 mm` directly!**
> - **If `L_closed = 606–607 mm`** (some 600 mm soft-close side-mount rails with rear damper piston) **AND your saw blade kerf is `3–4 mm`:** Rip carcass panels at **`607 mm`** (`607 + 4 + 607 = 1218 ≤ 1220 mm`, or up to `608 mm` with a `3.2 mm` blade) on the **EXACT SAME 4 SHEETS** (just add `+2 mm` to plinth stretchers `P2`: `523 → 525 mm`, `D_carcass = 611 mm`)!
> - **If `L_closed = 608–620 mm`** (e.g., Hettich Quadro V6 `613 mm`, imperial 24" = `610 mm` needing `615–620 mm`, or bulky rear dampers): Do **NOT** force into `605 mm` — either build the **v2 (`620 mm` `D_int`, 5 sheets)** plan, OR add a `16 mm` plywood perimeter spacer frame (from offcuts) between the rear of the carcass and `B1` (expands `D_int` from `605 → 621 mm`, `D_carcass = 625 mm`, preserving 4 sheets!).

### 1.1 Comparison of the Three ~600 mm Rail Families in v3 (`W_bay = 426 mm`, `D_int = 605 mm`)

| Parameter | (a) 45 mm Full-Extension Side-Mount Ball-Bearing *(Default Design)* | (b) Concealed Undermount Soft-Close *(e.g., Blum Tandem/Movento, Hettich Quadro)* | (c) Bottom-Mount Epoxy Roller ("Euro" Slides) |
| :--- | :--- | :--- | :--- |
| **Typical Examples** | Accuride 3832, Hettich KA 4532, King Slide, standard 45 mm soft-close | Blum Tandem `560H`/`563H`, Blum Movento `760H`, Hettich Quadro V6, Grass Dynapro | Blum Standard `230M`, Hettich `FR 302`, white/cream steel roller slides |
| **Nominal Closed Length (`NL`)** | `600 mm` *(imperial 24" = `610 mm`)* | `600 mm` *(imperial 24" = `610 mm`)* | `600 mm` |
| **Extension Travel** | 100% full extension (~600 mm) | 100% full extension (~590–600 mm) | ~75–80% partial extension (~450–480 mm) |
| **Side Clearance per Side** | `12.7 mm` (½") nominal → **`13.0 mm` DIY metric** | **`5.0 mm`** outer gap per side *(with 16 mm sides; inner width = `W_bay − 42 mm`)* | **`12.5 mm`** per side |
| **Total Width Deduction (`W_bay − W_box_outer`)** | **`26 mm`** *(exact `25.4 mm`; `26 mm` avoids binding)* | **`10 mm`** *(Blum `42 − 2×16`; Hettich Quadro `41 − 2×16 = 9 mm`)* | **`25 mm`** *(our `26 mm` default works with a 0.5 mm shim/side)* |
| **Drawer Box Outer Width (`W_bay = 426 mm`)** | **`400 mm`** *(inner `368 mm`)* | **`416 mm`** *(inner `384 mm`; Hettich `417 mm`)* | **`401 mm`** *(inner `369 mm`; or `400 mm` + 0.5 mm shim)* |
| **Drawer Box Outer Length (`L_box`)** | **`590 mm`** *(leaves `15 mm` rear clearance in `605 mm` `D_int`)* | **`590 mm`** *(exact factory spec `NL − 10 mm`)* | **`590 mm`** *(rear screw sits ~45 mm from tail, safely on box)* |
| **Min Internal Carcass Depth (`D_int_min`)** | Standard: **`603–605 mm`** ✓<br>Soft-close damper: **`606–612 mm`** *(check!)* | Blum `560H`/`760H` frameless: **`603 mm`** ✓<br>Hettich Quadro V6: **`613 mm`** *(needs spacer or v2)* | **`603–605 mm`** ✓ |
| **Fit in Locked `D_int = 605 mm`?** | **YES** for `L_closed ≤ 605 mm` *(up to `607 mm` w/ `3–4 mm` kerf; check rear damper!)* | **YES** for Blum frameless `560H`/`760H` (`603 mm`); **NO** for `613 mm` rear-socket models without rear spacer | **YES** (`0–2 mm` behind rail, `15 mm` behind box) |
| **16 mm Birch Ply Compatibility** | Native — any side thickness works | **CRITICAL LIMIT:** `16.0 mm` is the exact **maximum** side thickness for Blum `560H`/`563H`/`760H` & Hettich Quadro! Measure ply with caliper; if `16.2–16.5 mm`, sand/rabbet lower 15 mm of inner side face to `≤16.0 mm`. | Native — any side thickness works |
| **Bottom Recess & Rear Notching** | None required (flush `16 mm` inset bottom `DM1`) | **Required:** Recess `DM1` upward by **`13 mm`** (`12–15 mm` clearance under bottom) + rear notch (~`33–35 mm W × 15 mm H`) + `Ø6 × 10 mm` rear hook hole in `DB*` | None required (L-flange wraps under drawer bottom edge) |
| **Vertical Clearance Needed** | `≥12 mm` below box, `≥15 mm` above box | `≥7 mm` below side edge + `13 mm` recess (`≥20 mm` below bottom), `≥15 mm` above box | `≥3 mm` below bottom, **`≥22–25 mm` above box** (v3 provides `64–77 mm`!) |
| **Load Rating (per pair)** | `35–45 kg` (standard 45 mm) | `30–40 kg` (heavy-duty up to 60–70 kg) | `20–25 kg` |
| **3-Year-Old Safety Rating** | **High** *(if soft-close; add external damper if standard)* | **Highest** *(hidden steel mechanism, smooth soft-close, anti-pinch)* | **Low–Moderate** *(no soft-close, easier to pull past stop; add universal soft-close damper)* |

### 1.2 Locked Default Design Formulas (v3)

Our locked v3 cutlist assumes **4 pairs of 600 mm × 45 mm Full-Extension Side-Mount Ball-Bearing Slides** (`L_closed ≤ 605 mm`) inside **`D_int = 605 mm`**:

- **Carcass Depth Formula (4 mm surface-mounted back `B1` — REQUIRED for `D_int = 605 mm`):**
  - `D_side = D_int = 605 mm` (`C1`, `C2`, `C3`, `C4`, `D1`, `D2`)
  - `D_carcass = D_side + t_back = 605 + 4 = 609 mm`
  - `D_overall = D_carcass + t_front + t_bumper = 609 + 16 + 2 = 627 mm`
  - *(Do **NOT** cut a `4 mm` rear rabbet into `605 mm` sides — that would shrink `D_int` to `601 mm`, too tight for 600 mm slides! Keep `B1` surface-mounted to the rear face of the carcass as designed.)*
- **Internal Bay Width (`W_bay`):**
  - `W_bay = (W_outer − 3 × t_ply) / 2 = (900 − 48) / 2 = 426 mm`
- **Drawer Box Aspect Ratio (`W : L`) & Racking Resistance:**
  - `W_box_outer = W_bay − 2 × c_slide = 426 − 26 = 400 mm` (`W_box_inner = 368 mm`)
  - `L_box_outer = 590 mm` (`L_box_inner = 558 mm`, `15 mm` rear clearance inside `605 mm` `D_int`)
  - **`W : L = 400 : 590 = 0.68 : 1`** → ultra-smooth, **zero-racking glide** even when a 3-year-old pulls one-handed from the very corner of the drawer front!
- **v3 Drawer Weight & Payload Check (16 mm birch ply @ `700 kg/m³` = `11.2 kg/m²`):**

| Tier | Box Outer (`W × L × H`) | Inner Clear (`W × L × H`) | Inner Volume | Empty Weight (Box + `16 mm` Bottom + Front) | Remaining Payload on 40 kg Slides |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Tier 1 — Bottom (`DF1`/`DS1`)** ×2 | `400 × 590 × 220 mm` | `368 × 558 × 204 mm` | `41.9 L` | **`8.57 kg`** (`0.765 m²`) | ~31 kg *(Duplo, wooden trains, bulky blocks)* |
| **Tier 2 — Upper Kid (`DF2`/`DS2`)** ×2 | `400 × 590 × 200 mm` | `368 × 558 × 184 mm` | `37.8 L` | **`8.04 kg`** (`0.718 m²`) | ~32 kg *(board games up to 360 mm, puzzles, art)* |

*(Bonus ergonomic win in v3: empty drawer weight drops **~2.2 kg per drawer** compared to v2 — super easy for a 3-year-old to pull!)*

### 1.3 Rail Measurement Checklist (5 Quick Measurements to Take BEFORE Cutting)

Grab one of your existing rails and a tape measure/caliper and verify these **5 items** before making any cuts:

1. **Quantity Check:** Confirm you have at least **4 pairs (8 individual rails)** for v3's 4 split drawers.
2. **Rail Type (Visual ID):**
   - *Flat telescopic steel track with visible ball bearings & black release lever?* → **Side-Mount Ball-Bearing**.
   - *Concealed steel runner that sits underneath the drawer + plastic front locking clips + rear hooks?* → **Concealed Undermount**.
   - *White/cream painted steel L-channel with plastic wheels at the ends?* → **Bottom-Mount Epoxy Roller (Euro)**.
3. **CRITICAL — Exact Closed Length (`L_closed`):** Measure tip-to-tip with the rail completely retracted (**including** any protruding rear soft-close damper or mounting bracket!):
   - `≤605 mm` → cut v3 carcass at **`605 mm`** as specified.
   - `606–607 mm` → if your saw kerf is `3–4 mm`, bump carcass depth to **`607 mm`** (still fits the same 4 sheets!).
   - `≥608 mm` (e.g., `610 mm` 24" or `613 mm` Hettich Quadro) → either add a `16 mm` offcut rear spacer frame behind the carcass (gives `D_int = 621 mm`), or switch to **v2** (`620 mm` `D_int`).
4. **Rail Thickness / Side Clearance (`t_rail`):**
   - *Side-mount / Euro roller:* Measure closed thickness across the stacked slide profile (`12.5–12.7 mm` standard; some slim slides are `9.5 mm`, heavy-duty `19 mm`).
   - *Undermount:* Read the stamped model code (e.g., `560H6000`, `760H6000`, `Quadro V6`) to verify `≤16 mm` max side thickness and `SKW` deduction (`LW − 42` vs `LW − 41 mm`).
5. **Soft-Close Test:** Pull open ~100 mm and push shut — does a damper pull it closed silently in the final `30–50 mm`? *(If NO, see Section 4.2 for 4× add-on toddler finger-safety dampers.)*

### 1.4 Parametric Adjustment Lookup Table (What Changes in the v3 Cutlist?)

If your measured rails differ from the locked default (`600 mm` side-mount `12.7 mm/side`, `L_closed ≤ 605 mm`):

| Measured Rail Family & Length | Carcass Depth (`C1`–`C4`, `D1`–`D2`) | `DS1`–`DS2` Length | `DB1`–`DB2` Width | `DM1` Bottom (`L × W`) | Assembly / Hardware Delta |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **600 mm Side-Mount `12.7 mm/side`, `L_closed ≤ 605` *(LOCKED DEFAULT)*** | **`605 mm`** (`D_int = 605`) | **`590 mm`** | **`368 mm`** | **`558 × 368 mm`** | Flush inset `DM1`; `27 / 19 mm` front overhang |
| **600 mm Soft-Close Side-Mount (`L_closed = 606–607 mm`)** | **`607 mm`** *(w/ `3–4 mm` kerf; `P2 = 525`)* | **`590 mm`** | **`368 mm`** | **`558 × 368 mm`** | Still fits on **same 4 sheets** (`607 + 4 + 607 = 1218 ≤ 1220`)! |
| **600 mm Side-Mount `9.5 mm/side`** *(slim 35 mm rail)* | `605 mm` *(no change)* | `590 mm` | **`374 mm`** (`+6`) | **`558 × 374 mm`** | `W_box_outer = 406 mm` (`426 − 20 mm`); `24 / 16 mm` front overhang |
| **600 mm Undermount (Blum `560H`/`760H`, ≤16 mm side, `603 mm` min)** | `605 mm` *(fits `603 mm` min!)* | **`590 mm`** *(exact `NL − 10`)* | **`384 mm`** (`+16`) | **`558 × 384 mm`** | Mount `DM1` **13 mm up** from lower edge; notch rear of `DB*` (`33×15 mm`) + `Ø6×10 mm` hook hole; `19 / 11 mm` front overhang; verify ply `≤16.0 mm` |
| **600 mm Undermount (Hettich Quadro V6, `613 mm` min)** | `605 mm` + **`16 mm` rear spacer frame** *(or use v2 `620 mm`)* | **`590 mm`** | **`385 mm`** (`+17`) | **`558 × 385 mm`** | 13 mm bottom recess + rear catch hole; `18.5 / 10.5 mm` front overhang |
| **600 mm Euro Epoxy Roller (`12.5 mm/side`, `605 mm` min)** | `605 mm` *(no change)* | `590 mm` | **`369 mm`** *(or keep `368 mm` + 0.5 mm shim)* | **`558 × 369 mm`** *(or keep `368`)* | Verified `64 mm` clearance above `DS2` easily allows tilt-in; add 4× universal soft-close dampers |
| **550 mm Side-Mount (`12.7 mm/side`)** | `605 mm` *(keep, or trim to `570 mm`)* | **`540 mm`** (`−50`) | `368 mm` *(no change)* | **`508 × 368 mm`** | Fits `605 mm` carcass as-is (`65 mm` rear spare), or shrink depth to `570 mm` |
| **610 mm (24") Side-Mount (`615–620 mm` min)** | `605 mm` + **`16 mm` rear spacer frame** *(or use v2 `620 mm`)* | **`590–600 mm`** | `368 mm` | **`558–568 × 368 mm`** | Rear spacer frame expands `D_int` to `621 mm` while preserving 4 sheets |

---

## 2. Drawer Slide Mounting & Front Alignment Spec (v3 — 2 Tiers)

### 2.1 Vertical Mounting Coordinates (`y` from floor / `Δy` from `C2` inner floor)

All 45 mm side-mount slides mount **vertically centered on each drawer box side** (far clear of the `0..16 mm` bottom-panel screws) inside the `581 mm` clear lower zone (`y = 116..697 mm`):

| Drawer Tier | Front `y` Span (`H`) | Box `y` Span (`H`) | Box Gap Above Floor / Lower Box | **Slide Centerline `y` (from floor)** | **Slide Centerline `Δy` (above `C2` at `y = 116`)** | Front Vertical Overhang (Bottom / Top) | Clearance Below `C3` / Next Front |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 1 — Bottom (`DF1`/`DS1`)** ×2 | `100..410 mm` (`310`) | `136..356 mm` (`220`) | `20 mm` above `C2` | **`246 mm`** | **`130 mm`** | `36 mm` bot / `54 mm` top | `57 mm` below `DF2` (`77 mm` below `DS2`) |
| **Tier 2 — Upper Kid (`DF2`/`DS2`)** ×2 | `413..703 mm` (`290`) | `433..633 mm` (`200`) | `77 mm` above `DS1` | **`533 mm`** | **`417 mm`** | `20 mm` bot / `70 mm` top | **`64 mm`** below `C3` (`697`) |

*(Both `20 mm` bottom clearance and `64–77 mm` top clearance comfortably exceed requirements for side-mount, concealed undermount, AND Euro roller tilt-in slides!)*

### 2.2 Critical 16 mm Plywood Mounting Rules for Slides & Fronts

1. **Front Setback (`z`):** Mount outer cabinet slide members **`1–2 mm` back from the front edge of `C1`/`D1`** (if your rails measure exactly `604–605 mm` closed, set front flush at **`z = 0–1 mm`** so the rear end clears `B1` at `z = 605 mm` without touching!).
2. **CRITICAL — Center Divider (`D1`) Screw-Collision Prevention:** Both left and right drawer columns mount onto opposite faces of the same **`16 mm` thick `D1` divider** (`581 × 605 mm`) at identical heights (`Δy = 130 / 417 mm`).
   - **Max screw length:** **`Ø4 × 13–14 mm`** pan-head wood screws (or `Ø6.3 × 13 mm` Euro system screws in `Ø5 × 13 mm` holes) — never use `16 mm` screws or tips will breach `C1` outer faces or collide inside `D1`!
   - **Mandatory hole stagger on `D1`:** Use **alternating 32 mm slots** on opposite faces of `D1`:
     - *Left-bay slide (left face of `D1`):* fasten at `z ≈ 37, 165, 293, 421, 549 mm` (5 screws/rail).
     - *Right-bay slide (right face of `D1`):* fasten at `z ≈ 69, 197, 325, 453, 581 mm` (5 screws/rail).
3. **Asymmetric Horizontal Overhang of Drawer Fronts (`DF1`, `DF2`):**
   - Each `446 mm` wide drawer front overlays the `16 mm` outer side `C1` by **`14 mm`** (`2 mm` reveal) and the `16 mm` center divider `D1` by **`6 mm`** (`4 mm` center gap).
   - Because the `400 mm` box is centered in the `426 mm` bay (`13 mm` slide gap each side), **DO NOT center `DF*` on the drawer box!**
   - Exact horizontal overhang of `DF*` past the `400 mm` drawer box sides:
     - **Outer edge (toward `C1`):** `13 + 14 =` **`27 mm`**
     - **Inner edge (toward `D1`):** `13 + 6 =` **`19 mm`**
     - *Check:* `27 + 400 + 19 = 446 mm` ✓ *(For undermount `416 mm` boxes: `19 mm` outer / `11 mm` inner = `446 mm`.)*
   - Drill **4× `Ø6 mm` oversized holes** in each drawer box front (`DB1`/`DB2`) and attach `DF1`/`DF2` from inside using **4× `Ø4 × 28–30 mm` washer-head screws** (`16 mm` `DB*` + `12–14 mm` bite into `16 mm` `DF*`; safe `2–4 mm` margin from show face, ±1–2 mm fine reveal adjustment before final tightening).

---

## 3. Door Hinge & Mechanism Engineering (v3 — `1191 × 446 mm` Doors in 16 mm Birch Ply)

### 3.1 Door Weight & Hinge Count Verification

- **Doors (`DR1` × 2):** `1191 mm H × 446 mm W × 16 mm T`, vertical matched grain (both doors cut end-to-end from ONE rip strip: `2 × 1191 + 5 = 2387 ≤ 2440 mm`), full overlay (`y = 707..1898 mm`).
- **Area per door:** `1.191 × 0.446 = 0.5312 m²`.
- **16 mm Birch Plywood Weight (`680–700 kg/m³` → `10.88–11.20 kg/m²`):**
  - Bare wood door = **`5.78–5.95 kg`** (~**`5.95 kg`**).
  - With wooden handle + 3 hinge cups (~`0.25 kg`) ≈ **`6.2 kg`** per door.
- **Required Hinge Count:** **`3 hinges per door` (6 total)**.
  - Per Blum/Hettich hinge-count charts, `3` hinges cover doors up to `1500 mm` tall and `12 kg` — essential on `1191 mm` tall `16 mm` birch doors for long-term warp resistance and toddler hanging/pulling safety.

### 3.2 Hinge Arm Style, Overlay, Plate & Opening Angle

| Specification | Locked Choice | Engineering Justification |
| :--- | :--- | :--- |
| **Overlay Style** | **Full Overlay (Straight Arm, `0 mm` crank)** | Both doors mount to the outer `16 mm` sides `C1`. Straight-arm hinges with `0 mm` plates and `TB = 3 mm` give **`14.0 mm` nominal overlay** (±2 mm cam adjustment) → exact **`2 mm` outer reveal** and **`4 mm` center gap** (`2 + 446 + 4 + 446 + 2 = 900 mm`). |
| **Mounting Plate** | **`0 mm` height cruciform / inline plate** | Standard Euro `37 mm` front setback, `32 mm` vertical hole spacing. Use `Ø3.5 × 13–14 mm` wood screws or `Ø6.3 × 13 mm` Euro screws (never `>14 mm` into `16 mm` `C1`). |
| **Opening Angle** | **`110°` standard soft-close** | Opens cleanly past 90° for unobstructed shelf access; `155°` zero-protrusion hinges are not needed (no pull-out drawers behind `DR1`). |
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
> - **Required tooling:** Dedicated **Ø35 mm carbide hinge-boring bit with a short/low-profile center spur (`≤0.8 mm`)** mounted in a **drill press**, **plunge router**, or **Kreg Concealed Hinge Jig** with a locked depth stop.
> - **Test first:** Always bore one test cup in a `16 mm` birch offcut and inspect the show face under raking light before drilling `DR1`.
> - **Cup screws:** Use **`Ø3.5 × 12–13 mm`** screws (max `14 mm`) for the cup flange — never `16 mm` screws.

### 3.4 Exact v3 Hinge Drilling Layout (Zero Clash with 4 Removable Shelves `S1` or Nailers)

- **Horizontal cup center (from outer vertical edge of `DR1`):** `TB = 3.0 mm` → **`20.5 mm`** to center of Ø35 mm hole (`3.0 + 17.5 mm`).
- **Vertical hinge centers on `DR1` (`1191 mm` tall, spanning `y = 707..1898 mm`):**

| Hinge Position | Distance from `DR1` Bottom Edge | Absolute Height `y` (from floor) | Distance from `C3` Top (`y = 713`) | Clearance Check |
| :--- | :--- | :--- | :--- | :--- |
| **Bottom Hinge** | `100 mm` | **`807 mm`** | `94 mm` above `C3` | Clears `C3` (`713`), below first shelf pin (`863`), `z = 37 mm` far clear of rear `N2` (`y = 713..783`, `z = 589..605`) |
| **Middle Hinge** *(anti-clash below `C4`)* | `773 mm` | **`1480 mm`** | `767 mm` above `C3` | Plate spans `y = 1454..1506 mm` → **`42 mm` below fixed shelf `C4` (`1548`)**; leaves the entire `863..1407 mm` removable shelf-pin zone 100% free of hinge plates! *(Spans: `673 mm` / `318 mm`, well inside Blum/Hettich limits.)* |
| **Top Hinge** | `1091 mm` (`100 mm` from top) | **`1798 mm`** | `1085 mm` above `C3` | `86 mm` below `C2` top (`1884`), sits in penthouse bay (`1564..1884`); `z = 37 mm` far clear of rear `N1` (`z = 589..605`) |

```text
DR1 Outer Edge (x = 2 mm / 898 mm)           Carcass Side C1 (Inner Face)
  |<-- 3 mm (TB) --><--- Ø35 mm Cup --->       Front Edge (z = 0)
  |                 |        +         |       |<--- 37 mm --->|
  |<----- 20.5 mm (cup center) ------->|       |               O  (top screw, y + 16)
                                               |              [Plate: 0 mm]
                                               |               O  (bot screw, y - 16)
  Bore depth: 11.5–12.0 mm (preferred)         z = 37 mm (32 mm vertical pitch)
              or max 13.0 mm (low-spur bit)    Hinge arm protrudes ~12 mm inward to z ≈ 69 mm
```

---

## 4. Removable Shelf Pins, Child Safety & Anti-Tip Wall Anchoring (v3)

### 4.1 4 Removable Upper Shelves (`S1`) & Anti-Tip Locking Pins (`D2 = 835 mm` Clear)

- **Shelves (`S1` × 4 — 2 per bay = 6 customizable cubbies):** `424 × 550 mm` (`1 mm` clearance/side inside `426 mm` bays; `z = 20..570 mm` → `20 mm` front door setback and `19 mm` clearance in front of `N2` nailers at `z = 589..605 mm`).
- **Upgraded Hardware (Toddler-Safe Removable Shelves):** **`16× Ø5 mm` anti-tip locking shelf pins** (spring-clip clear polycarbonate/nylon locking shelf supports sized for **`16 mm` thick shelves**, or `Ø5 mm` steel spoon pins with integral retaining lip — buy a **20-pack**).
  - *Why locking pins?* Snaps over the `16 mm` shelf edge so a 3-year-old pulling a heavy board game can never tip a removable shelf loose, while adults can remove/reposition any shelf tool-free in seconds.
- **CRITICAL — `16 mm` Upper Center Divider (`D2`) Blow-Through Prevention:**
  - Drilling standard `10 mm` deep `Ø5 mm` holes at matching `(y, z)` coordinates from both faces of `16 mm` `D2` punches right through (`10 + 10 = 20 > 16 mm`)!
  - **Recommended solution — Staggered `z` Columns on Left vs. Right Bay (`Ø5 × 8–9 mm` pins in `10 mm` blind holes):**
    - **Left Bay (`C1` left + `D2` left face):** drill vertical columns at **`z = 60 mm`** and **`z = 515 mm`** (`455 mm` support span under `550 mm` `S1`).
    - **Right Bay (`D2` right face + `C1` right):** drill vertical columns at **`z = 92 mm`** and **`z = 535 mm`** (`443 mm` support span under `550 mm` `S1`, staggered `32 mm` / `20 mm` from Left Bay → zero hole overlap inside `D2`!).
  - *(Alternative: drill `Ø5 mm × 7.5 mm` shallow blind holes at matching `z = 60 / 515 mm` using short-shank `Ø5 × 7 mm` locking pins.)*
- **Vertical Shelf-Pin Grid inside `y = 713..1548 mm` (`835 mm` clear):**
  - **Default equal-cubby shelf bottoms** (shown in elevation & 3D): **`y = 981, 1265 mm`** (3 equal cubbies of **`268 / 268 / 267 mm`** clear height!).
  - **Standard 32 mm adjustable grid:** Drill **18 holes per column** starting at **`y = 863 mm`** (`150 mm` above `C3` top, `80 mm` clear above `N2` at `783`, `56 mm` above bottom hinge center `807`) up to **`y = 1407 mm`** (`863 + 17 × 32 = 1407 mm`, stopping **`47 mm` clear below** the middle hinge plate at `1454..1506 mm`). Closest evenly spaced 32 mm pin positions for 2 shelves: **`y = 991, 1279 mm`** (`278 / 272 / 253 mm` cubbies — 100% hinge-clash-free!).

### 4.2 3-Year-Old Safety Hardware (Pinch, Impact, Access & Raw-Edge Prep)

1. **Finger-Pinch & Impact Mitigation:**
   - **Soft-close dampers everywhere:** If your existing ~600 mm drawer rails are **non-soft-close**, install **4× universal add-on drawer soft-close damper kits** (e.g., Blum `970A` / generic screw-on piston dampers) to prevent slammed toddler fingers.
   - **Silicone Bumpers:** **12× clear `2 mm × Ø8–10 mm` self-adhesive silicone bumpers** (`2/door = 4` + `2/drawer = 8`; buy a **24-pack**). Sets the exact `2 mm` bumper gap in the `627 mm` overall depth.
   - **Raw Birch Edge Easing (User Skipping Edge Banding & Lacquer):** Since you are skipping iron-on edge banding and lacquer, **sand every exposed door, drawer-front, drawer-rim, and front carcass edge/corner to a smooth `2–3 mm` radius** (`120 → 180 → 220` grit) so multi-ply birch edges are completely splinter-free and gentle around toddler hands and heads.
2. **Toddler-Safe Pulls & Handles:**
   - **Lower 4 Kid Drawers (`DF1`, `DF2`, `y = 100..703 mm`):** Avoid sharp metal T-bars! Use **4× rounded solid birch/beech wood knobs (`Ø35–40 mm`)**, **rounded wooden arch pulls**, **flush recessed finger-pull cups (`120 × 40 mm`)**, or a zero-hardware jigsaw-cut top finger scoop (`110 × 24 mm`, fits cleanly inside the `54–70 mm` top overhang above the boxes!).
   - **Upper 2 Adult Doors (`DR1`, `y = 707..1898 mm`):** **2× matching rounded solid wood D-pulls (`128 mm` C-to-C) or knobs**, mounted **high at `y = 1200–1328 mm`** (bottom of handle `120 cm` off floor — naturally above a 3-year-old's standing reach of ~110–115 cm!).
3. **Optional Child Safety Locks (Upper Adult Section `DR1`):**
   - **2× Hidden Magnetic Cabinet Safety Locks** (e.g., Dreambaby / Safety 1st / Munchkin) mounted inside the lower-inner corner of each `DR1` catching behind `C3` or `D2`. Completely invisible from outside; store magnetic key on top of the `1900 mm` cabinet.

### 4.3 Mandatory Anti-Tip Wall Anchoring (Engineered for a 4 mm Back Panel)

> **SAFETY CRITICAL:** A `1900 mm` tall cabinet with 4 full-extension `600 mm` drawers is a severe tip-over hazard if a 3-year-old opens lower drawers and climbs them. **A `4 mm` plywood back panel (`B1`) CANNOT carry anti-tip wall screws alone** — screws will pull straight through `4 mm` ply under climbing loads.

All structural wall loads transfer through the **three `16 mm` birch plywood wall-anchoring nailers** glued and screwed into the carcass sides and fixed shelves inside the upper door zone (zero conflict with the `605 mm` drawer zone below):
- **Top Nailer (`N1`):** `868 × 80 × 16 mm` at `y = 1804..1884 mm`, `z = 589..605 mm` (flush tight under top panel `C2` and tight against `B1`).
- **Mid Nailers (`N2` × 2):** `426 × 70 × 16 mm` at `y = 713..783 mm`, `z = 589..605 mm` (flush tight on top of fixed mid-shelf `C3`, one per upper bay).
- Every screw sits centered vertically (`35–40 mm` edge margin in birch ply = `>5×` screw diameter, zero split risk).

**Fastener Specification by Wall Construction (Minimum 4 Primary Anchors: 2 through `N1` + 2 through `N2`):**

| Wall Type | Primary Anchors (through `16 mm` `N1`/`N2` + `4 mm` `B1`) | Minimum Embedment / Rating | Secondary Top Backup |
| :--- | :--- | :--- | :--- |
| **Concrete / Brick / Block Wall** *(standard in Israel)* | **4× Fischer DuoPower `8 × 65 mm`** (or `SX 8×65`) nylon plugs + **4× `Ø6 × 85–90 mm`** pan/hex screws + `M6 × 25 mm` fender washers | `≥55 mm` anchor embedment in masonry (~100+ kg pullout each) | 2× `40 × 40 × 3 mm` steel L-brackets on top of `C2` (`y = 1900`, hidden from view) w/ `8 × 50 mm` plugs |
| **Timber Stud Framing** | **4× `Ø6 × 80 mm` structural washer-head wood screws** (e.g., Spax / GRK Cabinet Screws) into studs | `16` nailer + `4` back + `12.5` drywall = `32.5 mm` → **`47.5 mm` into solid stud** | Same 2× top steel L-brackets into studs |
| **Hollow Drywall / Metal Stud** *(if no studs align)* | **4× `1/4"-20` Snaptoggle (Toggler) heavy-duty hollow-wall anchors** + `65 mm` (`2.5"`) machine bolts + `M6 × 25 mm` fender washers | Rated `>100 kg` shear each in `12.5 mm` gypsum board | Locate at least 1 stud above `C2` for steel anti-tip strap/bracket |

- **Baseboard / Skirting Board Note:** If the room has a rear baseboard (`12–18 mm` thick × `70–100 mm` tall), either **notch the rear bottom corners of plinth stretchers `P2` AND shift the rear plinth rail `P1` (`z = 589..605 mm`) forward by the baseboard thickness** so the carcass sits flush against the wall above the baseboard (matching `01-design-and-ergonomics.md`), **OR** place solid plywood spacer strips of exact baseboard thickness behind `N1`/`N2` between `B1` and the wall before tightening anchors so tightening screws never bows `B1` or tilts the cabinet backward.

---

## 5. Complete Hardware & Fastener Bill of Materials (BOM — v3)

Aligned 100% to the locked v3 **4-drawer, 2-door (`1191 × 446 mm`), 4-removable-shelf, fixed-`C4`-penthouse, 4 mm-back** design (`#81`/`#83`) and separated cleanly into **To Buy** vs. **Already Owned / Skipped**:

### 5.1 Required Hardware — To Buy

| Item | Specification | Qty Needed | Buy Pack | Notes |
| :--- | :--- | :---: | :---: | :--- |
| **Door Cup Hinges (35 mm)** | Full-overlay (`0 mm` crank), `110°` soft-close, `Ø35 mm` cup (`11.5–12.0 mm` depth preferred: Blum `71T3550` + `973A` OR Salice Silentia 200; alt. Blum `71B3550` / Hettich Sensys w/ low-spur bit) | **6** *(3/door)* | **6** | `TB = 3 mm` (`20.5 mm` center) → `14 mm` overlay (`2 mm` reveal); `y = 807 / 1480 / 1798 mm` |
| **Hinge Mounting Plates** | `0 mm` height cruciform/inline plate matching hinge brand (`37 mm` setback, `32 mm` pitch) | **6** | **6** | Usually bundled with hinges; verify `0 mm` plate height |
| **Anti-Tip Locking Shelf Pins** | `Ø5 mm` spring-clip anti-tip locking shelf supports for **`16 mm` ply** *(or locking-tooth steel spoon pins, `8–9 mm` shank)* | **16** *(4/shelf × 4)* | **20-pack** | Prevents accidental shelf tip-out; stagger `z` columns on `D2` (`60/515` vs `92/535 mm`) |
| **Kid-Drawer Pulls (`DF1`–`DF2`)** | Rounded solid birch/beech wood knobs (`Ø35–40 mm`) or recessed flush wooden/silicone cups (`120 × 40 mm`) | **4** | **4** *(or `0` w/ cutout scoop)* | Rounded, zero sharp metal edges at toddler waist/chest height |
| **Upper-Door Pulls (`DR1`)** | Matching rounded solid wood D-pulls (`128 mm` C-to-C) or knobs | **2** | **2** | Mount high (`y = 1200–1328 mm`) out of 3yo reach |
| **Silicone Door/Drawer Bumpers** | Clear `2 mm` thick × `Ø8–10 mm` self-adhesive silicone pads | **12** | **24-pack** | `2/door` (`4`) + `2/drawer` (`8`); sets exact `2 mm` front gap |
| **Primary Wall Anchors** | Masonry: Fischer DuoPower `8 × 65` + `Ø6 × 85–90` screws + `M6` fender washers **OR** Studs: `Ø6 × 80` structural screws | **4** *(2 in `N1`, 2 in `N2`)* | **6–8** | Anchors through `16 mm` `N1`/`N2` + `4 mm` `B1` |
| **Backup Top Anti-Tip Brackets** | Heavy-duty galvanized steel L-brackets (`40 × 40 × 3 mm`) + wall plugs/screws | **2** | **2** | Mounted on top face of `C2` (`y = 1900`, hidden from view) |
| **Child Safety Locks** *(optional)* | Hidden magnetic cabinet locks + 1–2 magnetic keys | **2** *(1/door)* | **1 kit (2–4 locks)** | Secures upper adult section `DR1` without external hardware |
| **Add-On Drawer Dampers** *(conditional)* | Universal clip/screw-on soft-close drawer dampers (e.g., Blum `970A` / generic piston) | `0` *(or `4`)* | **Only if existing rails lack soft-close** | Crucial for 3yo finger safety if existing rails are non-soft-close |

### 5.2 Already Owned / Shop Stock & Skipped Items *(Size & Safety Reference)*

Per user confirmation, you **already own drawer rails, screws, and wood glue**, and are **skipping lacquer/varnish and iron-on edge banding**. Use the table below to pull the right fastener lengths from your workshop bins without poking through `16 mm` plywood:

| Item | Status | Exact Size & Safety Limit | Est. Qty | Where Used |
| :--- | :---: | :--- | :---: | :--- |
| **Drawer Slides (~600 mm)** | **Already Owned** | 45 mm full-extension side-mount (`12.7 mm/side`, **`L_closed ≤ 605 mm`**, or `≤607 mm` w/ `3–4 mm` kerf) | **4 pairs** *(8 rails)* | Verify via Section 1.3 checklist BEFORE cutting! |
| **Carcass & Plinth Screws** | **Already Owned** | `Ø4.5 × 45–50 mm` wood screws *(plus `Ø4.5 × 35 mm` for `C2`-to-plinth)* | ~75–80 | `C1`, `C2`, `C3`, `C4`, `D1`, `D2`, `N1`, `N2`, `P1`, `P2` |
| **Drawer Box Screws** | **Already Owned** | `Ø4 × 35–40 mm` wood screws *(countersunk 0.5 mm below outer `DS*` face)* | ~80 *(~20/box × 4)* | Joining `DS*`, `DB*`, and inset `16 mm` `DM1` |
| **Drawer Front Screws** | **Already Owned** | **`Ø4 × 28–30 mm`** washer-head screws *(12–14 mm bite into `16 mm` `DF*`)* | **16** *(4/drawer × 4)* | Through `Ø6 mm` adjustment holes in `DB*` into `DF*` |
| **Slide Mounting Screws** | **Verify in Stock** | **`Ø4 × 13–14 mm` pan-head** *(or `Ø6.3 × 13 mm` Euro)* — **STRICT MAX `14 mm`!** | **72–80** *(18–20/pair × 4)* | Never `>14 mm` in `16 mm` ply; stagger `5/rail` on `D1` |
| **Hinge Screws** | **Usually w/ Hinges** | **`Ø3.5 × 12–13 mm`** — **STRICT MAX `14 mm`!** | **30–36** | `16 mm` `DR1` cups & `C1` mounting plates |
| **4 mm Back Fasteners (`B1`)** | **Already Owned** | `Ø3–3.5 × 20 mm` pan/washer-head screws *(or `18 ga × 20 mm` staples)* | ~75–80 | Every `120–150 mm` along perimeter + `C3`, `C4`, `D1`, `D2`, `N1`, `N2` |
| **PVA Wood Glue** | **Already Owned** | D2/D3 PVA wood glue | ~300 ml | All carcass, plinth, drawer box, nailer, and `B1` perimeter joints |
| **Lacquer & Edge Banding** | **Skipped** | Raw sanded birch ply — sand all exposed edges/corners to `2–3 mm` radius (`120→220` grit) | — | Splinter-free toddler safety without coatings or banding |
| **Specialty Drill Bits** | **Verify in Shop** | **`Ø35 mm` low-spur hinge-boring bit (`≤0.8 mm` spur)** + `Ø5 mm` brad-point bit w/ depth collar | 1 each | Essential for safe `11.5–13 mm` cup bores & `10 mm` shelf-pin holes in `16 mm` ply |
