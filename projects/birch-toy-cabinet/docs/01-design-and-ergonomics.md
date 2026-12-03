# 01 — Cabinet Architecture, Ergonomics & Structural Specification

**Project:** Family & Toddler Storage Cabinet (`2000 × 1000 × 624 mm` Carcass / `642 mm` Overall)  
**Primary Material:** 16 mm Birch Plywood (`2400 × 1200 mm` sheets — **5 sheets** at strict 5 mm kerf with 10 mm factory-edge trim margin)  
**Back Panel Material:** 4 mm Plywood (`2400 × 1200 mm` sheet — **1 sheet**, surface-mounted)  
**Status:** LOCKED FINAL SPECIFICATION (synced with `02-hardware-and-mechanisms.md`, `03-cutlist-and-nesting.md`, and `04-verification-and-assembly.md`)

---

## 1. Executive Summary & Locked Master Dimensions

This cabinet combines a **3-year-old-accessible lower toy/game drawer zone** with a **high-capacity upper family & adult door zone**, engineered specifically for **16 mm birch plywood** with simple, zero-dado DIY joinery and full compatibility with standard **~600 mm drawer rails**.

| Parameter | Locked Value (mm) | Metric Ref (cm) | Notes |
|---|---:|---:|---|
| **Total Outer Height (`H`)** | **2000 mm** | 200.0 cm | 100 mm separate plinth + 1900 mm main carcass |
| **Total Outer Width (`W`)** | **1000 mm** | 100.0 cm | Two equal 476 mm internal bays separated by 16 mm center divider |
| **Carcass Side Depth (`D_int`)** | **620 mm** | 62.0 cm | Unobstructed internal clear depth for 600 mm drawer rails (30 mm rear margin behind 590 mm boxes) |
| **Carcass Box Depth (`D_carcass`)** | **624 mm** | 62.4 cm | 620 mm carcass sides + 4 mm surface-mounted plywood back (`B1`) |
| **Overall Depth (`D_total`)** | **642 mm** | 64.2 cm | 624 mm carcass + 16 mm full-overlay doors/drawer fronts + 2 mm silicone bumpers |
| **Plinth Dimensions (`H × W × D`)** | **100 × 1000 × 570 mm** | 10 × 100 × 57 cm | Separate leveled base; 50 mm front toe-kick recess from carcass (68 mm behind drawer fronts) |
| **Sheet Material (Body & Drawers)** | **16 mm Birch Ply** | 1.6 cm | 5 sheets of `2400 × 1200 mm` (all 5 start with an identical `620 mm` primary rip) |
| **Sheet Material (Back Panel)** | **4 mm Plywood** | 0.4 cm | 1 sheet of `2400 × 1200 mm` (`B1 = 1896 × 996 mm`), backed by 16 mm anti-tip wall nailers (`N1`, `N2`) |
| **Total Wooden Parts** | **59 parts** | — | 58 parts in 16 mm birch ply + 1 part (`B1`) in 4 mm ply |

### Why 4 mm Plywood Back + 16 mm Wall Nailers?
- **Benefits of a 4 mm back (`B1`):** Saves an entire sheet of 16 mm birch plywood (~$80–140 depending on region) and reduces cabinet dead weight by **~20 kg**, making assembly and positioning far easier for a DIY build. When glued and fastened every 120–150 mm to the carcass perimeter, fixed shelves, and center dividers, 4 mm birch/poplar plywood acts as an exceptionally rigid shear diaphragm against racking.
- **Structural trade-off solved:** 4 mm plywood alone **cannot** safely hold anti-tip wall-anchor screws (screw heads will pull right through if a child climbs on an open drawer). Therefore, this design incorporates **three 16 mm birch ply wall-anchoring nailer rails** (`N1` at the top under the top panel, and `2 × N2` just above the fixed mid-shelf), positioned inside the upper door zone so they never reduce the 620 mm drawer depth below.

---

## 2. Coordinate System & Master Dimensional Math

All elevations and assembly references use a single right-handed coordinate convention:
- **`x` (Width, Left → Right):** `0` (left outer face) to `1000 mm` (right outer face).
- **`y` (Height, Floor → Top):** `0` (floor) to `2000 mm` (top surface of carcass).
- **`z` (Depth, Front → Back):** `0` (front edge of carcass sides) to `620 mm` (rear edge of carcass sides) to `624 mm` (outer rear face of 4 mm back `B1`). Full-overlay doors/drawer fronts occupy `z = -18..0 mm` (2 mm bumper gap at `z = -2..0 mm`, 16 mm door/front at `z = -18..-2 mm`).

### Verified Dimensional Checks

```text
WIDTH CHECK (x = 0..1000 mm):
  Carcass structure:  16 (C1 L) + 476 (Left Bay) + 16 (D1/D2) + 476 (Right Bay) + 16 (C1 R) = 1000 mm ✓
  Full-width panels:  1000 - 2×16 = 968 mm (C2, C3, C4, N1)                                 =  968 mm ✓
  Front elevation:    2 (L rev) + 496 (L front) + 4 (center gap) + 496 (R front) + 2 (R rev)= 1000 mm ✓
  Drawer box width:   476 (bay) - 26 (2×13 mm slide clearance) = 450 mm outer (418 mm inner)         ✓

HEIGHT CHECK — CARCASS STRUCTURE (y = 0..2000 mm):
  Plinth (P1/P2):              y =    0 ..  100  (100 mm)
  Bottom panel (C2):           y =  100 ..  116  ( 16 mm)
  Lower drawer zone (D1):      y =  116 ..  920  (804 mm clear)
  Fixed mid-shelf (C3):        y =  920 ..  936  ( 16 mm)
  Upper split bay (D2):        y =  936 .. 1648  (712 mm clear)
  Fixed upper-top shelf (C4):  y = 1648 .. 1664  ( 16 mm)
  Top penthouse bay:           y = 1664 .. 1984  (320 mm clear, full 968 mm wide)
  Top panel (C2):              y = 1984 .. 2000  ( 16 mm)
  Sum: 100 + 16 + 804 + 16 + 712 + 16 + 320 + 16 = 2000 mm ✓

HEIGHT CHECK — FRONT ELEVATION (y = 0..2000 mm):
  Recessed plinth toe-kick:    y =    0 ..  100  (100 mm)
  Bottom drawer fronts (DF1):  y =  100 ..  420  (320 mm)
  Horizontal reveal:           y =  420 ..  423  (  3 mm)
  Middle drawer fronts (DF2):  y =  423 ..  693  (270 mm)
  Horizontal reveal:           y =  693 ..  696  (  3 mm)
  Top kid drawer fronts (DF3): y =  696 ..  926  (230 mm)
  Drawer-to-door reveal:       y =  926 ..  930  (  4 mm)
  Upper doors (DR1):           y =  930 .. 1998  (1068 mm)
  Top reveal:                  y = 1998 .. 2000  (  2 mm)
  Sum: 100 + 320 + 3 + 270 + 3 + 230 + 4 + 1068 + 2 = 2000 mm ✓

DEPTH CHECK (z = -18..624 mm):
  Overlay fronts + bumpers:    z =  -18 ..    0  ( 18 mm)
  Carcass internal depth:      z =    0 ..  620  (620 mm = D_int)
  4 mm surface-mounted back:   z =  620 ..  624  (  4 mm)
  Total footprint depth:       18 + 620 + 4 = 642 mm ✓
  Drawer box (590 mm outer):   z =    0 ..  590  → 30 mm clear behind box inside 620 mm D_int ✓
  Plinth (570 mm outer):       z =   50 ..  620  → 50 mm toe-kick recess behind carcass front ✓
```

---

## 3. Ergonomics & Storage Zoning (3-Year-Old + Family Storage)

An average 3-year-old is **95–100 cm tall**, with comfortable eye level around **85–90 cm** and safe reach without climbing up to **~92–95 cm**. The cabinet is deliberately zoned along this natural height boundary:

| Zone | Elevation (`y`) | Configuration | Clear Internal Size (each bay/drawer) | Ergonomic Rationale & Suggested Contents |
|---|---:|---|---|---|
| **Plinth / Toe-Kick** | `0..100 mm` | Recessed 16 mm base (`50 mm` toe recess) | — | Keeps bottom drawers off floor dust/mops, provides toe clearance, allows independent floor leveling before setting the carcass on top. |
| **Kid Zone — Tier 1 (Bottom Drawers, ×2)** | `100..420 mm` (box `136..376`) | 2 split full-extension drawers (`DF1`, `DS1`) | `418 W × 558 L × 224 H mm` (52.2 L each) | **Lowest center of gravity** for the heaviest, bulkiest toddler toys: wooden blocks, Duplo/Lego bins, Brio wooden train tracks, toy trucks. Safe to pull at knee/waist height without tipping effort. |
| **Kid Zone — Tier 2 (Middle Drawers, ×2)** | `423..693 mm` (box `443..663`) | 2 split full-extension drawers (`DF2`, `DS2`) | `418 W × 558 L × 204 H mm` (47.6 L each) | **Prime toddler waist/chest zone** for stacked board games (fits standard `270 × 270 mm` boxes **2-deep front-to-back** with 18 mm spare, or wide `400 × 270 mm` boxes flat!), Magna-Tiles, Play-Doh kits, animal figurines. |
| **Kid Zone — Tier 3 (Top Kid Drawers, ×2)** | `696..926 mm` (box `716..896`) | 2 split full-extension drawers (`DF3`, `DS3`) | `418 W × 558 L × 164 H mm` (38.3 L each) | Top drawer box rim sits at **89.6 cm** — a 95–100 cm tall 3-year-old can **see right inside** and reach every item without standing on tiptoes or climbing! Ideal for wooden puzzle trays (`~300 × 220 mm`), memory/card games, coloring books, and crayon caddies. |
| **Upper Zone — Main Split Shelving (×6 cubbies)** | `936..1648 mm` (behind `DR1` doors) | 2 bays (`476 W × 712 H`), 4 adjustable shelves (`S1`, 2 per bay) | `476 W × 565 D mm` shelf; ~`226 mm` avg clear height per cubby (adjustable in 32 mm increments) | **Family & supervised games / household storage** behind soft-close doors (optional hidden magnetic child lock if storing small-part games or craft scissors). Ideal for adult/family board games, taller boxed games, picture/chapter books, binders, and storage baskets. |
| **Upper Zone — Top Penthouse Bay (Full Width)** | `1664..1984 mm` (behind `DR1` doors) | 1 full-width bay above fixed shelf `C4` | `968 W × 620 D × 320 H mm` (`604 D` clear of top nailer `N1`) | **Unobstructed ~97 cm wide adult-only storage** completely out of toddler reach. Accommodates oversized/wide items that won't fit a 476 mm bay: wrapping paper rolls, extra-wide game boards, seasonal decorations, large storage totes, or backup household supplies. |

### Why 6 Split Drawers Instead of 3 Full-Width Drawers?
1. **Toddler Pull Weight & Zero Racking:** A full-width (`942 × 590 mm`) 16 mm birch plywood drawer including front weighs **~14.4–17.3 kg empty** (~25–30 kg loaded with wooden blocks) and racks/binds severely when a 3-year-old pulls from one corner. A half-width (`450 × 590 mm`) split drawer including front (`0.71–0.88 m²` @ `11.2 kg/m²`) weighs **`8.0–9.8 kg` empty** (~13–18 kg loaded), glides smoothly even with one-handed off-center pulls, and stays far below standard 35–45 kg slide ratings.
2. **Natural Toy Organization:** Six categorized drawers prevent the "giant bottomless toy pit" problem and make 3-year-old cleanup routines easy (e.g., sticker/icon labels on each front: blocks, trains, Duplo, puzzles, games, art).
3. **Zero Structural Sag:** Directly enables the continuous center vertical divider (`D1` + `D2`), which solves both drawer-bottom sag and upper shelf sag across the 1000 mm cabinet width in one unified structural move.

---

## 4. Structural Engineering for 16 mm Birch Plywood

### 4.1 Shelf & Drawer-Bottom Sag Prevention
Multi-ply Baltic/Finnish birch plywood (`t = 16 mm`, 11–13 plies, bending modulus $E \approx 8{,}500\text{ MPa}$ along face grain) is far stiffer than particleboard or MDF, but beam deflection scales with span to the fourth power ($\delta \propto L^4$):

- **Problem with an unbraced 968 mm span:** Under a heavy uniform load of 30 kg of books or densely stacked board games (~0.30 N/mm across 968 mm, with $I = b t^3 / 12 = 565 \times 16^3 / 12 = 1.93 \times 10^5\text{ mm}^4$), an unbraced 16 mm shelf deflects $\delta = \frac{5 w L^4}{384 E I} \approx 2.1\text{ mm}$ immediately and **3.5–4.5 mm** long-term under creep — visibly bowed!
- **Our structural solution (`D1` + `D2` center dividers):**
  1. **Adjustable shelves (`S1`, span = 474 mm):** Halving the span reduces deflection at equal load density by $(968/474)^4 \approx \mathbf{17.4\times}$ down to **~0.12 mm** (and only **~0.25 mm** immediate / **~0.45 mm** long-term even if 30 kg of hardcover books is concentrated into a single half-bay!) — completely flat for life, with **no front stiffening cleats** needed.
  2. **Fixed upper-top shelf (`C4`, full width 968 mm):** Rests directly on top of the upper center vertical divider `D2` at `x = 492..508 mm` (glued + screwed). This turns `C4` into a two-span continuous beam of 476 mm per span — **zero sag** while still giving a full 968 mm wide top penthouse compartment above it!
  3. **Fixed mid-shelf (`C3`, full width 968 mm):** Supported at its center directly by `D1` below (and tied continuously along its rear edge to the 4 mm back panel `B1`), giving rock-solid horizontal diaphragm stiffness mid-cabinet.
  4. **Drawer bottoms (`DM1`, 16 mm inset, `558 × 418 mm`):** Spanning only 418 mm and screwed/glued along all four edges, a 16 mm birch ply drawer bottom deflects **<0.1 mm** even under 25 kg of wooden blocks or Duplo — and eliminates the need for router dadoes or under-bottom stiffening battens.

### 4.2 DIY-Friendly Joinery Specification (Zero Dadoes / Zero Rabbets Required)
Every structural joint in this cabinet is a **square, 90° butt joint** achievable with a track saw/table saw, drill/driver, clamps, and a speed square:

| Joint | Connection Method | Fastener & Spacing | Notes |
|---|---|---|---|
| **Outer Carcass (`C1` to `C2`, `C3`, `C4`)** | PVA wood glue (D3) + **Ø5×50 mm Confirmat screws** (or Ø4.5×50 mm structural wood screws, pre-drilled & countersunk; *alternative:* 8 mm dowels + pocket screws from inside if you want invisible exterior sides) | 4–5 screws per 620 mm joint (~130 mm spacing, ≥50 mm from front/back edges) | Use `C3` and `C4` as spacing gauges; verify diagonals equal within ≤1 mm before driving screws. |
| **Center Dividers (`D1`, `D2`)** | Glue + screws driven vertically through `C2` (bottom), `C3` (mid-shelf), and `C4` (upper-top shelf) into the top/bottom ends of `D1` and `D2` | 4 screws per end (~140 mm spacing) | Keep `D1` and `D2` coplanar at `x = 492..508 mm` so vertical loads transfer straight down to the center plinth stretcher `P2`. |
| **Wall Nailers (`N1`, `N2`)** | Glue + screws through outer sides `C1` (and `D2` for `N2`) into nailer ends, plus screws down through top panel `C2` into `N1` and up through `C3` into `N2` | 2 screws per end + 3 screws along top/bottom edge | Mount **strictly flush** with the rear face of the carcass (`z = 604..620 mm`) so `B1` lies flat across them. |
| **4 mm Back Panel (`B1`)** | PVA glue + **Ø3.5×20 mm washer-head/pan-head screws** (or 18-gauge narrow-crown staples + glue) into rear face of `C1`, `C2`, `C3`, `C4`, `D1`, `D2`, `N1`, `N2` | Every 120–150 mm along perimeter and every 150 mm along `C3`, `C4`, `D1`, `D2`, `N1`, `N2` | Cut `1896 × 996 mm` (inset 2 mm from all 4 outer carcass edges so it never overhangs). Check carcass diagonals square before fastening `B1` — once fastened, the box is locked square! *(Optional: if you own a router/table saw and want the 4 mm edge hidden from the sides, cut a 4 mm deep × 8 mm wide rear rabbet on the rear inside edges of `C1`/`C2`, increase **only outer panels `C1` and `C2`** depth from `620` to `624 mm` while keeping internal panels **`C3`, `C4`, `D1`, `D2` at `620 mm`** [flush with the rabbet shoulder at `z = 620`] and `N1`/`N2` at `z = 604..620`, and cut `B1` to `1882 × 982 mm` [`1884 × 984 mm` nominal rabbet pocket minus 2 mm fit clearance].)* |
| **Plinth Box (`P1`, `P2`)** | Glue + Ø4.5×50 mm screws through `P1` front/back into ends of the 3 `P2` stretchers (left, right, center at `x = 492..508 mm`) | 2–3 screws per corner/T-joint | Level plinth on floor (using shims or adjustable leveling feet if floor is uneven), then set carcass on top and screw down through `C2` bottom panel into `P1`/`P2` (6–8 × Ø4.5×35 mm screws) — hidden under the bottom drawers! |
| **Drawer Boxes (`DS`, `DB`, `DM1`)** | 1. Butt-joint `DS` (590 mm) overlapping the ends of `DB` (418 mm) with glue + Ø4×40 mm countersunk screws (keeps outer side faces smooth for slides).<br>2. Inset `DM1` (`558 × 418 mm`) between all 4 walls, **flush with the bottom edge** (default side-mount slides), glue + Ø4×40 mm screws horizontally through all 4 walls into the edges of `DM1` (3 per side, 2 per end). | Countersink all screw heads 0.5 mm below outer `DS` face so they never foul drawer slides! | *If using concealed undermount slides:* mount `DM1` **13 mm up** from the bottom edge of `DS`/`DB` instead of flush (see Section 7). |
| **Drawer Fronts (`DF1–DF3`) to Boxes** | Attached from inside `DB` sub-front using 4 × Ø4×30 mm washer-head screws through oversized 6 mm adjustment holes (after positioning with double-sided tape + 3 mm spacers) | 4 screws per drawer front (2 upper corners, 2 lower corners) | Allows ±2 mm fine alignment in all directions before tightening. |

### 4.3 Mandatory Anti-Tip Wall Anchoring & 3-Year-Old Safety
> **CRITICAL SAFETY REQUIREMENT:** A 200 cm tall cabinet with 600 mm full-extension drawers presents a **severe tip-over hazard** if left unanchored — especially around a 3-year-old who may open multiple drawers or climb on a lower drawer. **The cabinet MUST be anchored to the wall before loading or use.**

1. **Primary Wall Anchors (Through `N1` Top Nailer, `y = 1904..1984 mm`):** Drive at least **2** (ideally 3) heavy-duty anchors through `N1` + `B1` directly into wall studs (**Ø6×80 mm structural wood/washer-head screws** + large fender washers) or into masonry/concrete (**Fischer DuoPower 8×65 mm** plugs + Ø6×80 mm screws).
2. **Secondary Wall Anchors (Through `N2` Mid Nailers, `y = 936..1006 mm`):** Drive **1 anchor per bay** (2 total) through left and right `N2` rails + `B1` into studs or masonry for redundant pull-out resistance right above the drawer zone.
3. **Baseboard / Skirting Board Clearance:** If your wall has a floor baseboard (e.g., 12–18 mm thick × 70–100 mm tall), either:
   - *(Cleanest)* Notch the rear bottom corners of the plinth (`P2`) and move the rear plinth rail `P1` forward by the baseboard thickness so the carcass sits flush against the wall above the baseboard; **OR**
   - Place solid timber spacer blocks of exact baseboard thickness behind `N1` and `N2` before tightening the wall anchors so tightening never bows the carcass backward.
4. **Child-Safe Detailing:**
   - **Edge easing:** Sand/chamfer all exposed doors, drawer fronts, carcass front edges, and drawer rims to a **2–3 mm radius** (no sharp plywood splinters or corners at toddler face height).
   - **Soft-close everywhere:** Soft-close 35 mm cup hinges on doors + soft-close drawer slides (or add-on dampers) + 4 mm center gap prevent slammed toddler fingers.
   - **Toddler-safe pulls:** Use rounded wooden knobs/bar pulls or recessed finger pulls (no sharp square metal corners protruding at child eye level); see `02-hardware-and-mechanisms.md`.
   - **Non-toxic finish:** Finish with a **child-safe, EN 71-3 certified** waterborne matte polyurethane (e.g., Bona / General Finishes / Osmo Polyx-Oil) so birch ply resists crayon, Play-Doh, and juice spills while staying zero-VOC once cured.

---

## 5. Door & Drawer Front Overlay Style, Reveals & Alignment

This cabinet uses **full-overlay fronts** — strongly preferred over inset fronts for DIY birch plywood construction because full overlay conceals carcass squareness tolerances (±1–2 mm), allows generous screw-slot alignment, and pairs directly with standard straight-arm 35 mm cup hinges.

### Reveal & Overlay Geometry
- **Outer side reveals:** **2 mm** left and right (`x = 0..2` and `x = 998..1000`) → gives **14 mm overlay** onto the 16 mm outer side panels (`C1`), hitting the exact nominal sweet spot for straight-arm (0 mm crank) 35 mm cup hinges with 0 mm mounting plates and 3 mm tab (`TB = 3 mm`).
- **Center vertical gap:** **4 mm** (`x = 498..502`) between paired doors (`DR1`) and paired drawer fronts (`DF1–DF3`) → each front overlaps **6 mm** onto the 16 mm center divider (`D1`/`D2`) and gives a crisp, forgiving DIY reveal with comfortable toddler finger margin.
- **Horizontal reveals:** **3 mm** between drawer rows (`DF1`/`DF2` and `DF2`/`DF3`), **4 mm** between top drawer front (`DF3`) and upper doors (`DR1`, each overlaying 6 mm onto the 16 mm fixed mid-shelf `C3`), and **2 mm** top reveal below `y = 2000 mm` (14 mm overlay on top panel `C2`).

### Asymmetric Drawer-Front Overhang Reference (Critical for Assembly!)
Because each drawer bay is bounded by a **16 mm outer carcass side** on one side (`14 mm` overlay) and a **shared 16 mm center divider** on the other (`6 mm` overlay), each `496 mm` wide drawer front overhangs its `450 mm` wide drawer box **asymmetrically**:

| Edge | Calculation | Overhang Beyond `450 mm` Drawer Box |
|---|---|---:|
| **Outer Side (towards `C1`)** | `14 mm` (overlay on `C1`) + `13 mm` (slide gap) | **27 mm** |
| **Center Side (towards `D1`)** | `6 mm` (overlay on `D1`) + `13 mm` (slide gap) | **19 mm** |
| **Width Check** | `27 + 450 + 19` | **496 mm ✓** |

### Drawer Vertical Envelope & Front Overhang Reference (`y = 116..920 mm` clear)

| Tier | Front (`DF`) Span (`y`) | Box (`DS`) Height | Box Mounted Span (`y`) | Clear Inner Height | Bottom Overhang (Front below Box) | Top Overhang (Front above Box) | Clear Space Above Box |
|---|---|---:|---|---:|---:|---:|---:|
| **Tier 1 (Bottom)** | `100..420 mm` (`320 mm`) | `240 mm` | `136..376 mm` | `224 mm` | `36 mm` (clears `16 mm` bottom + `20 mm` gap) | `44 mm` | `67 mm` below Tier 2 box |
| **Tier 2 (Middle)** | `423..693 mm` (`270 mm`) | `220 mm` | `443..663 mm` | `204 mm` | `20 mm` | `30 mm` | `53 mm` below Tier 3 box |
| **Tier 3 (Top Kid)** | `696..926 mm` (`230 mm`) | `180 mm` | `716..896 mm` | `164 mm` | `20 mm` | `30 mm` | **`24 mm`** below fixed mid-shelf `C3` |

*(20 mm bottom clearance and ≥24 mm top clearance on all tiers cleanly accommodate 45 mm side-mount slides, concealed undermount slides, AND Euro roller tilt-in slides!)*

### Grain Direction Standard
- **Vertical grain (along height):** Outer sides (`C1`), upper doors (`DR1`, cut end-to-end from the same rip strip for continuous matched vertical grain!), center dividers (`D1`, `D2`), back panel (`B1`).
- **Horizontal grain (along width):** Paired drawer fronts (`DF1`, `DF2`, `DF3`) so grain flows naturally across the left/right drawer pairs, plus plinth front/back (`P1`).
- **Span-direction grain (for maximum bending stiffness):** Top/bottom (`C2`), fixed shelves (`C3`, `C4`), adjustable shelves (`S1`), wall nailers (`N1`, `N2`), and drawer box parts (`DS` along 590 mm length, `DB` along 418 mm width, `DM1` along 558 mm length).

---

## 6. Master Bill of Wooden Parts (59 Parts Total)

> **Convention:** `L × W` lists **Length along plywood grain first**, then **Width across grain**, matching `03-cutlist-and-nesting.md` and `optimize_cutlist.py`. Edge-banding is optional on birch plywood (many builders leave multi-ply birch edges exposed and clear-coated — shown below for front-visible edges if iron-on birch veneer banding is desired).

### A. Main Carcass, Dividers, Shelves & Wall Nailers — 16 mm Birch Plywood (15 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges (Optional Banding) |
|---|---|---:|---:|---:|---:|---|---|
| `C1` | Outer Side Panels (L & R) | 2 | 16 | 1900 | 620 | `x = 0..16`, `984..1000`; `y = 100..2000`; `z = 0..620` | 1× Long (front) |
| `C2` | Top & Bottom Panels | 2 | 16 | 968 | 620 | `x = 16..984`; `y = 100..116` & `1984..2000`; `z = 0..620` | 1× Long (front) |
| `C3` | Fixed Horizontal Mid-Shelf | 1 | 16 | 968 | 620 | `x = 16..984`; `y = 920..936`; `z = 0..620` | 1× Long (front) |
| `C4` | Fixed Upper-Top Shelf | 1 | 16 | 968 | 620 | `x = 16..984`; `y = 1648..1664`; supported at center by `D2` | 1× Long (front) |
| `D1` | Lower Center Vertical Divider | 1 | 16 | 804 | 620 | `x = 492..508`; `y = 116..920`; splits drawer zone into 2×476 mm bays | 1× Long (front) |
| `D2` | Upper Center Vertical Divider | 1 | 16 | 712 | 620 | `x = 492..508`; `y = 936..1648`; supports `C4` at midpoint | 1× Long (front) |
| `S1` | Upper Adjustable Shelves | 4 | 16 | 474 | 565 | 2 per upper bay on 5 mm pins (`z = 20..585`, clears hinges & `N2`) | 1× Long (front) |
| `N1` | Top Wall-Anchoring Nailer | 1 | 16 | 968 | 80 | `x = 16..984`; `y = 1904..1984`; `z = 604..620` (flush at rear) | None (interior rear) |
| `N2` | Mid Wall-Anchoring Nailers | 2 | 16 | 476 | 70 | Left & right upper bays; `y = 936..1006`; `z = 604..620` | None (interior rear) |

### B. Separate Recessed Plinth / Toe-Kick Base — 16 mm Birch Plywood (5 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `P1` | Plinth Front & Back Rails | 2 | 16 | 1000 | 100 | `y = 0..100`; front at `z = 50..66`, back at `z = 604..620` | None (front face visible) |
| `P2` | Plinth Side & Center Stretchers | 3 | 16 | 538 | 100 | `y = 0..100`; `z = 66..604`; L (`x=0..16`), R (`x=984..1000`), Center (`x=492..508` under `D1`) | None (captured between `P1`) |

### C. Full-Overlay Doors & Drawer Fronts — 16 mm Birch Plywood (8 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `DR1` | Upper Full-Overlay Doors (L & R) | 2 | 16 | 1068 | 496 | `y = 930..1998`; `x = 2..498` & `502..998` (**vertical grain**, matched pair) | All 4 edges |
| `DF1` | Bottom-Row Drawer Fronts (L & R) | 2 | 16 | 496 | 320 | `y = 100..420`; **horizontal grain** across pair | All 4 edges |
| `DF2` | Middle-Row Drawer Fronts (L & R) | 2 | 16 | 496 | 270 | `y = 423..693`; **horizontal grain** across pair | All 4 edges |
| `DF3` | Top-Row Drawer Fronts (L & R) | 2 | 16 | 496 | 230 | `y = 696..926`; **horizontal grain** across pair | All 4 edges |

### D. Drawer Boxes (6 Split Drawers, `450 × 590 mm` Outer) — 16 mm Birch Plywood (30 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `DS1` | Tier 1 (Bottom) Drawer Sides | 4 | 16 | 590 | 240 | 2 drawers × 2 sides; full outer length for slides | 1× Long (top rim) |
| `DB1` | Tier 1 (Bottom) Sub-Fronts & Backs | 4 | 16 | 418 | 240 | Captured between `DS1` (`450 - 32 = 418`) | 1× Long (top rim) |
| `DS2` | Tier 2 (Middle) Drawer Sides | 4 | 16 | 590 | 220 | 2 drawers × 2 sides; full outer length for slides | 1× Long (top rim) |
| `DB2` | Tier 2 (Middle) Sub-Fronts & Backs | 4 | 16 | 418 | 220 | Captured between `DS2` | 1× Long (top rim) |
| `DS3` | Tier 3 (Top Kid) Drawer Sides | 4 | 16 | 590 | 180 | 2 drawers × 2 sides; full outer length for slides | 1× Long (top rim) |
| `DB3` | Tier 3 (Top Kid) Sub-Fronts & Backs | 4 | 16 | 418 | 180 | Captured between `DS3` | 1× Long (top rim) |
| `DM1` | Drawer Bottoms (Inset 16 mm) | 6 | 16 | 558 | 418 | 1 per drawer; captured between `DS` & `DB` (`590 - 32 = 558`) | None |

### E. Back Panel — 4 mm Plywood (1 Part)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `B1` | Surface-Mounted Back Panel | 1 | 4 | 1896 | 996 | `x = 2..998`; `y = 102..1998`; `z = 620..624` (inset 2 mm from outer edges) | None |

**Part Count Audit:** `15 (A) + 5 (B) + 8 (C) + 30 (D)` = **58 parts in 16 mm birch ply** + `1 (E)` = **59 total wooden parts**.

---

## 7. Parametric Adjustment Notes (When Exact 60 cm Rail Specs Arrive)

The baseline design assumes **standard 600 mm nominal, 45 mm full-extension side-mount ball-bearing soft-close slides** (`12.7 mm` nominal / `13 mm` DIY allowance per side = `26 mm` total side deduction, `590 mm` outer drawer box length inside `620 mm` internal depth). Because we engineered `D_int = 620 mm`, `590 mm` drawer boxes, and generous vertical clearances (`20 mm` bottom, `24–67 mm` top), **most rail variations require ZERO changes to the outer cabinet (`2000 × 1000 × 624 mm`), doors, or drawer fronts!**

### 7.1 Adjusting for Your Exact Drawer Rail Family (`W_bay = 476 mm` locked)

| If Your Existing ~60 cm Rails Are... | Side Deduction (`2 × c`) | Drawer Box Outer Width (`W_box`) | Updated `DB1/DB2/DB3` Length (`W_box - 32`) | Updated `DM1` Size (`L_inner × W_inner`) | Drawer Box Length (`DS`) & Assembly Change | Carcass / Front Change? |
|---|---:|---:|---:|---|---|---|
| **45 mm Side-Mount Ball-Bearing (600 mm NL) — *Baseline*** | `26 mm` (13/side) | **450 mm** | **418 mm** | **`558 × 418 mm`** | `590 mm` (30 mm rear room); `DM1` flush at bottom | **None** |
| **Concealed Undermount (Blum Tandem/Movento 560H/760H or Hettich Quadro, 600 mm NL)** | `10 mm` *(for 16 mm sides)* | **466 mm** *(verify exact slide spec sheet!)* | **434 mm** | **`558 × 434 mm`** | `590 mm` exact factory length (`NL - 10`); mount `DM1` **13 mm recessed up** from bottom edge; notch rear `DB` per rail template | **None** *(note: re-check sheet nesting for 16 mm wider `DB`/`DM1` in `optimize_cutlist.py`)* |
| **Euro Bottom-Mount Epoxy Roller Slides (600 mm NL)** | `25 mm` (12.5/side) | **451 mm** *(or keep 450 mm)* | **419 mm** *(or 418 mm)* | **`558 × 419 mm`** | `590 mm` works cleanly (rear mounting holes sit ~40–50 mm from rail rear); keep ≥24 mm top tilt-in clearance (already built in!) | **None** |

### 7.2 Adjusting for Exact Rail Length (`NL`)
- **If rails are 550 mm (`NL = 550`):** You can keep the cabinet as-is (leaving extra rear space) OR reduce `D_int` from `620` → `570 mm` (`D_carcass = 574 mm`) and `DS` from `590` → `540 mm` (`DM1` length `508 mm`).
- **If rails are imperial 24" (`610 mm`):** Still fits inside `D_int = 620 mm` with `10 mm` rear clearance (standard non-soft-close 24" side-mount needs 615 mm min); if they have bulky rear soft-close actuators needing `625 mm`, bump `D_int` from `620` → `630 mm` (`C1–C4`, `D1–D2`, `P2` +10 mm) and re-run `optimize_cutlist.py`.
- **If rails are longer than 615 mm (e.g., 650 mm):** Increase `D_int` to `NL + 20 mm`, adjust `C1–C4`, `D1–D2`, `P2`, and `DS` accordingly, and re-run `optimize_cutlist.py` (expect sheet width trade-off since `1200 - 670 - 5 = 525 mm` still fits `496 mm` doors!).

### 7.3 Adjusting for Number of Rail Pairs Owned
- **6 pairs of rails (Baseline):** Build all 6 split drawers exactly as specified.
- **4 pairs of rails:** Keep Tiers 1 & 2 as 4 deep toy/game drawers (`y = 100..693 mm`), and turn Tier 3 (`y = 696..920 mm`) into **two open toddler-height cubbies** (`476 W × 224 H × 620 D mm`) by omitting `DF3`, `DS3`, `DB3`, and 2× `DM1` (add a fixed `476 × 620 mm` divider shelf per bay at `y = 693..709 mm` between Tier 2 and the open cubbies!). Open cubbies at 70–92 cm height are great for quick-grab toy baskets and board books.
- **3 pairs of rails (Full-Width Alternative):** Omit `D1` (lower center divider), build 3 full-width drawers (`W_box = 942 mm`, fronts `996 mm`), and **add 2× `16 × 60 × 910 mm` under-bottom stiffening ribs** glued/screwed vertically beneath each `DM1` bottom to prevent sag (note: significantly heavier pull weight for a 3-year-old, and `C3` mid-shelf then spans 968 mm and should be reinforced with a `16 × 50 × 968 mm` front/rear apron cleat).
