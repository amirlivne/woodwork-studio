# 01 — Cabinet Architecture, Ergonomics & Structural Specification (v2)

**Project:** Family & Toddler Storage Cabinet — **v2** (`2000 × 1000 × 624 mm` Carcass / `642 mm` Overall)  
**Configuration:** **4 Split Drawers (2 per side)** + **2 Full-Overlay Doors (`1191 mm`)** + **6 Removable Upper Shelves (`S1`)** + **Fixed Upper-Top Penthouse (`C4`)**  
**Primary Material:** 16 mm Birch Plywood (`2400 × 1200 mm` sheets — **5 sheets** at strict 5 mm kerf + 5 mm edge trim on all 4 edges)  
**Back Panel Material:** 4 mm Plywood (`2400 × 1200 mm` sheet — **1 sheet**, surface-mounted)  
**Status:** LOCKED FINAL SPECIFICATION v2 (stored alongside v1 in `birch-cabinet-plan-v2/`; synced with `02-hardware-and-mechanisms.md`, `03-cutlist-and-nesting.md`, `04-verification-and-assembly.md`, and `woodwork-studio/projects/birch-toy-cabinet-v2/`)

---

## 1. Executive Summary & Locked Master Dimensions (v2)

Version 2 evolves the `2000 × 1000 × 624 mm` birch cabinet for **simpler hardware & higher interior flexibility** while keeping the exact same **5 × 16 mm + 1 × 4 mm = 6-sheet** material budget and identical `620 mm` primary rip across all 5 birch sheets:

- **What changed from v1 → v2:**
  - **Lower Kid Zone:** Streamlined from 6 drawers (`y = 100..926 mm`) to **4 deeper split drawers (2 per side, `y = 100..803 mm`)** — requires only **4 pairs of ~600 mm rails**, lowers the top drawer rim to a very comfortable **74.3 cm** for a 3-year-old, and increases per-drawer depth (`264 / 234 mm` inner H) for larger toy bins and stacked games.
  - **Upper Doors & Removable Shelves:** Lowering `C3` to `y = 797..813 mm` expands the split shelving bay (`D2 = 835 mm`) to hold **6 fully removable shelves (`S1 = 474 × 565 mm`, 3 per bay → 8 customizable cubbies)** on `Ø5 mm` anti-tip locking pins, while keeping the doors at **`1191 mm` tall** (`2 × 1191 + 5 = 2387 mm ≤ 2390 mm` → **both matched-grain doors still cut end-to-end from a single rip strip!**).
  - **Preserved Full-Width Penthouse (`C4`):** Keeps the fixed upper-top shelf (`C4` at `y = 1648..1664 mm`, supported at center by `D2`) so the cabinet retains its unobstructed `968 × 320 mm` top bay for extra-wide household items.
  - **All-16 mm Drawer Boxes Kept:** Trade-off analysis proved that switching Option A's 4 split drawer boxes to 12 mm ply saves **0 sheets of 16 mm** (the 620 mm carcass strips still require 5 sheets) while adding 1–2 sheets of 12 mm ply; keeping all-16 mm boxes preserves the optimal **5 + 1 = 6-sheet** build, maximum edge-screw strength, and zero bottom sag.

| Parameter | Locked Value (mm) | Metric Ref (cm) | Notes |
|---|---:|---:|---|
| **Total Outer Height (`H`)** | **2000 mm** | 200.0 cm | 100 mm separate plinth + 1900 mm main carcass |
| **Total Outer Width (`W`)** | **1000 mm** | 100.0 cm | Two equal 476 mm internal bays separated by 16 mm center divider |
| **Carcass Side Depth (`D_int`)** | **620 mm** | 62.0 cm | Unobstructed internal clear depth for 600 mm drawer rails (30 mm rear margin behind 590 mm boxes) |
| **Carcass Box Depth (`D_carcass`)** | **624 mm** | 62.4 cm | 620 mm carcass sides + 4 mm surface-mounted plywood back (`B1`) |
| **Overall Depth (`D_total`)** | **642 mm** | 64.2 cm | 624 mm carcass + 16 mm full-overlay doors/drawer fronts + 2 mm silicone bumpers |
| **Plinth Dimensions (`H × W × D`)** | **100 × 1000 × 570 mm** | 10 × 100 × 57 cm | Separate leveled base; 50 mm front toe-kick recess from carcass (68 mm behind drawer fronts) |
| **Sheet Material (Body & Drawers)** | **16 mm Birch Ply** | 1.6 cm | 5 sheets of `2400 × 1200 mm` (`12.755 m²`, `88.6%` gross / `89.7%` usable; all 5 start with identical `620 mm` primary rip) |
| **Sheet Material (Back Panel)** | **4 mm Plywood** | 0.4 cm | 1 sheet of `2400 × 1200 mm` (`B1 = 1896 × 996 mm`), backed by 16 mm anti-tip wall nailers (`N1`, `N2`) |
| **Total Wooden Parts** | **49 parts** | — | 48 parts in 16 mm birch ply + 1 part (`B1`) in 4 mm ply (20 unique part codes) |

### Why 4 mm Plywood Back + 16 mm Wall Nailers?
- **Benefits of a 4 mm back (`B1`):** Saves an entire sheet of 16 mm birch plywood and reduces cabinet dead weight by **~20 kg**. When glued and fastened every 120–150 mm to the carcass perimeter, fixed shelves, and center dividers, 4 mm plywood acts as a rigid shear diaphragm against racking.
- **Structural trade-off solved:** 4 mm plywood alone **cannot** safely carry anti-tip wall-anchor screws. Therefore, this design incorporates **three 16 mm birch ply wall-anchoring nailer rails** (`N1` at the top under the top panel, and `2 × N2` just above the fixed mid-shelf `C3`), positioned inside the upper door zone so they never reduce the 620 mm drawer depth below.

---

## 2. Coordinate System & Master Dimensional Math

All elevations, cutlists, and 3D assemblies use a single right-handed coordinate convention:
- **`x` (Width, Left → Right):** `0` (left outer face) to `1000 mm` (right outer face).
- **`y` (Height, Floor → Top):** `0` (floor) to `2000 mm` (top surface of carcass).
- **`z` (Depth, Front → Back):** `0` (front edge of carcass sides) to `620 mm` (rear edge of carcass sides) to `624 mm` (outer rear face of 4 mm back `B1`). Full-overlay doors/drawer fronts occupy `z = -18..0 mm` (2 mm bumper gap at `z = -2..0 mm`, 16 mm front at `z = -18..-2 mm`).

### Verified Dimensional Checks (v2)

```text
WIDTH CHECK (x = 0..1000 mm):
  Carcass structure:  16 (C1 L) + 476 (Left Bay) + 16 (D1/D2) + 476 (Right Bay) + 16 (C1 R) = 1000 mm ✓
  Full-width panels:  1000 - 2×16 = 968 mm (C2, C3, C4, N1)                                 =  968 mm ✓
  Front elevation:    2 (L rev) + 496 (L front) + 4 (center gap) + 496 (R front) + 2 (R rev)= 1000 mm ✓
  Drawer box width:   476 (bay) - 26 (2×13 mm slide clearance) = 450 mm outer (418 mm inner)         ✓

HEIGHT CHECK — CARCASS STRUCTURE (y = 0..2000 mm):
  Plinth (P1/P2):              y =    0 ..  100  (100 mm)
  Bottom panel (C2):           y =  100 ..  116  ( 16 mm)
  Lower drawer zone (D1):      y =  116 ..  797  (681 mm clear)
  Fixed mid-shelf (C3):        y =  797 ..  813  ( 16 mm)
  Upper split shelving (D2):   y =  813 .. 1648  (835 mm clear, 6 removable S1 shelves)
  Fixed upper-top shelf (C4):  y = 1648 .. 1664  ( 16 mm)
  Top penthouse bay:           y = 1664 .. 1984  (320 mm clear, full 968 mm wide)
  Top panel (C2):              y = 1984 .. 2000  ( 16 mm)
  Sum: 100 + 16 + 681 + 16 + 835 + 16 + 320 + 16 = 2000 mm ✓

HEIGHT CHECK — FRONT ELEVATION (y = 0..2000 mm):
  Recessed plinth toe-kick:    y =    0 ..  100  (100 mm)
  Tier 1 drawer fronts (DF1):  y =  100 ..  470  (370 mm)
  Horizontal reveal:           y =  470 ..  473  (  3 mm)
  Tier 2 drawer fronts (DF2):  y =  473 ..  803  (330 mm; overlays 6 mm onto C3)
  Drawer-to-door reveal:       y =  803 ..  807  (  4 mm)
  Upper doors (DR1):           y =  807 .. 1998  (1191 mm; overlays 6 mm on C3, 14 mm on C2)
  Top reveal:                  y = 1998 .. 2000  (  2 mm)
  Sum: 100 + 370 + 3 + 330 + 4 + 1191 + 2 = 2000 mm ✓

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

An average 3-year-old is **95–100 cm tall** with comfortable eye level around **85–90 cm** and safe chest/waist reach from **10 to ~80–90 cm**. In v2, dropping the 2-tier drawer zone to **`y = 803 mm`** hits the exact sweet spot between **toddler ergonomics** and **1-strip matched-grain door nesting** (`2 × 1191 + 5 = 2387 mm ≤ 2390 mm` usable sheet length):

| Zone | Elevation (`y`) | Configuration | Clear Internal Size (each bay/drawer) | Ergonomic Rationale & Suggested Contents |
|---|---:|---|---|---|
| **Plinth / Toe-Kick** | `0..100 mm` | Recessed 16 mm base (`50 mm` toe recess) | — | Keeps bottom drawers clear of floor dust/mops, provides toe clearance, allows independent floor leveling before placing the carcass on top. |
| **Kid Zone — Tier 1 (Bottom Drawers, ×2)** | `100..470 mm` (box `136..416`) | 2 split full-extension drawers (`DF1`, `DS1`) | `418 W × 558 L × 264 H mm` (**61.6 L** each) | **Lowest center of gravity** for the heaviest, bulkiest toddler toys: Duplo/Lego bins, wooden blocks, Brio train tracks, larger vehicles. Extra 40 mm height vs. v1 easily fits taller toy tubs. |
| **Kid Zone — Tier 2 (Upper Kid Drawers, ×2)** | `473..803 mm` (box `493..743`) | 2 split full-extension drawers (`DF2`, `DS2`) | `418 W × 558 L × 234 H mm` (**54.6 L** each) | Top drawer box rim sits at **74.3 cm** — well below a 3-year-old's eye level so they can effortlessly **see right inside** and pull without straining or climbing! Fits standard `270 × 270 mm` board game boxes **2-deep front-to-back** (18 mm spare) or `400 × 270 mm` boxes flat, plus wooden puzzles, Magna-Tiles, Play-Doh, and art trays. |
| **Upper Zone — Split Removable Shelving (×8 cubbies)** | `813..1648 mm` (behind `DR1` doors) | 2 bays (`476 W × 835 H`), **6 removable shelves** (`S1`, 3 per bay) on `Ø5 mm` anti-tip locking pins | `476 W × 565 D mm` shelf; default equal spacing at `y = 1010, 1223, 1436 mm` → **4 cubbies/bay (~197 mm clear H each)** | **Maximum reconfigurability:** Keep all 6 shelves in for 8 stacked game/book cubbies (~197 mm clear), pull 1 shelf for taller ~268 mm binders/boxes, or pull 2 for ~410 mm tall items! Bottom shelf sits at `81.3 cm` (accessible to older kids, or keep upper doors child-latched with hidden magnetic locks for adult-only items). |
| **Upper Zone — Top Penthouse Bay (Full Width)** | `1664..1984 mm` (behind `DR1` doors) | 1 full-width bay above fixed shelf `C4` | `968 W × 620 D × 320 H mm` (`604 D` clear of top nailer `N1`) | **Unobstructed ~97 cm wide adult-only storage** well out of toddler reach for oversized/wide household items: wrapping paper rolls, extra-wide game boards, seasonal decorations, and large storage totes. |

### Why 4 Split Drawers (Option A) Instead of 2 Full-Width Drawers (Option B)?
1. **Toddler Pull Weight & Zero Racking:** A full-width (`942 × 590 mm`) 280 mm-tall 16 mm birch drawer weighs **~19.2 kg empty** (~35–47 kg loaded, pushing or exceeding standard 35–45 kg slide ratings) and has a `1.60 : 1` width-to-depth ratio that racks/binds when a 3-year-old pulls off-center. Each v2 half-width (`450 × 590 mm`) split drawer (`0.76 : 1` ratio) weighs **`10.09–10.99 kg` empty** (~17–25 kg loaded, 40–60% of 40 kg slide capacity) and glides smoothly even pulled one-handed from a corner.
2. **Continuous Center Support Under `C3`:** Keeping the lower center divider `D1` supports the fixed mid-shelf `C3` at midpoint — preventing the `3.86 mm` immediate (`~6.6 mm` creep) mid-shelf sag that removing `D1` would cause without an apron stiffener cleat.
3. **Natural Categorization:** Four generous `55–62 L` drawers keep toddler categories cleanly separated (e.g., blocks/Duplo, trains/vehicles, board games, puzzles/art) without becoming two giant 120–135 L bottomless toy pits.

---

## 4. Structural Engineering for 16 mm Birch Plywood

### 4.1 Fixed vs. Removable Shelves & Sag Prevention
Multi-ply Baltic/Finnish birch plywood (`t = 16 mm`, 11–13 plies, bending modulus $E \approx 8{,}500\text{ MPa}$ along face grain) has deflection scaling as $\delta \propto L^4$:

- **Which shelves MUST remain fixed (structural stability):**
  1. **`C2` Bottom Panel (`y = 100..116`):** Ties carcass sides to the plinth and resists lower racking.
  2. **`C2` Top Panel (`y = 1984..2000`):** Caps the carcass and anchors the top wall nailer `N1`.
  3. **`C3` Fixed Mid-Shelf (`y = 797..813`):** Encloses the top of the drawer zone, stabilizes the 1900 mm sides mid-height, transfers upper `D2` load into lower `D1`, and provides the horizontal reveal divider between drawers and doors.
  4. **`C4` Fixed Upper-Top Shelf (`y = 1648..1664`, kept by choice for full-width penthouse):** Rests directly on top of `D2` at `x = 492..508 mm`, turning a `968 mm` span into two continuous `476 mm` spans (**zero sag**) while creating an unobstructed `968 × 320 mm` full-width top compartment.
- **All 6 interior upper shelves (`S1`, `474 × 565 mm`) are 100% removable:**
  - Spanning only `474 mm` between `C1` and `D2`, each removable `16 mm` birch shelf deflects only **~0.12 mm** at `15 kg` (and only **~0.25 mm** immediate / **~0.42 mm** long-term creep even under **30 kg** of hardcover books concentrated in a single half-bay — well under the `L/360 = 1.32 mm` standard!). Zero front cleats required.
  - Supported on **`Ø5 mm` anti-tip locking shelf pins** (spring-clip polycarbonate/nylon supports for 16 mm ply) so shelves cannot accidentally tip out when bumped, yet remain tool-free to remove or reposition in 32 mm increments.
- **Drawer bottoms (`DM1`, 16 mm inset, `558 × 418 mm`):** Screwed/glued along all four edges, deflection is **0.07 mm** immediate (`0.13 mm` creep) under 25 kg uniform load and **0.17 mm** (`0.29 mm` creep) under a 20 kg concentrated point load — completely rigid for life with zero dadoes or under-bottom battens.

### 4.2 DIY-Friendly Joinery Specification (Zero Dadoes / Zero Rabbets Required)
Every structural joint is a **square 90° butt joint** buildable with a track saw/table saw, drill/driver, clamps, and a speed square:

| Joint | Connection Method | Fastener & Spacing | Notes |
|---|---|---|---|
| **Outer Carcass (`C1` to `C2`, `C3`, `C4`)** | PVA wood glue (D3) + **Ø5×50 mm Confirmat screws** (or Ø4.5×50 mm structural wood screws, pre-drilled & countersunk; *alternative:* 8 mm dowels + pocket screws from inside for invisible exterior sides) | 4–5 screws per 620 mm joint (~130 mm spacing, ≥50 mm from front/back edges) | Verify carcass diagonals equal within ≤1 mm before driving screws. |
| **Center Dividers (`D1`, `D2`)** | Glue + screws driven vertically through `C2` (bottom), `C3` (mid-shelf), and `C4` (upper-top shelf) into the top/bottom ends of `D1` (`681 mm`) and `D2` (`835 mm`) | 4 screws per end (~140 mm spacing) | Keep `D1` and `D2` strictly coplanar at `x = 492..508 mm` so vertical loads transfer straight down into the center plinth stretcher `P2`. |
| **Wall Nailers (`N1`, `N2`)** | Glue + screws through outer sides `C1` (and `D2` for `N2`) into nailer ends, plus screws down through top panel `C2` into `N1` and up through `C3` into `N2` | 2 screws per end + 3 screws along top/bottom edge | Mount **strictly flush** with the rear face of the carcass (`z = 604..620 mm`) so `B1` lies flat across them. |
| **4 mm Back Panel (`B1`)** | PVA glue + **Ø3.5×20 mm washer-head/pan-head screws** (or 18-gauge narrow-crown staples + glue) into rear face of `C1`, `C2`, `C3`, `C4`, `D1`, `D2`, `N1`, `N2` | Every 120–150 mm along perimeter and every 150 mm along `C3`, `C4`, `D1`, `D2`, `N1`, `N2` | Cut `1896 × 996 mm` (inset 2 mm from all 4 outer carcass edges). Check carcass diagonals square before fastening `B1` — once fastened, the box is locked square! *(Optional: if you own a router/table saw and want the 4 mm edge hidden from the sides, cut a 4 mm deep × 8 mm wide rear rabbet on the rear inside edges of `C1`/`C2`, increase **only outer panels `C1` and `C2`** depth from `620` to `624 mm` while keeping internal panels **`C3`, `C4`, `D1`, `D2` at `620 mm`** [flush with the rabbet shoulder at `z = 620`] and `N1`/`N2` at `z = 604..620`, and cut `B1` to `1882 × 982 mm` [`1884 × 984 mm` nominal pocket minus 2 mm fit clearance].)* |
| **Plinth Box (`P1`, `P2`)** | Glue + Ø4.5×50 mm screws through `P1` front/back into ends of the 3 `P2` stretchers (left `x=0..16`, right `x=984..1000`, center `x=492..508` directly under `D1`) | 2–3 screws per corner/T-joint | Level plinth on floor first, then set carcass on top and screw down through `C2` bottom panel into `P1`/`P2` (6–8 × Ø4.5×35 mm screws) — hidden under the bottom drawers! |
| **Drawer Boxes (`DS`, `DB`, `DM1`)** | 1. Butt-joint `DS` (`590 mm`) overlapping ends of `DB` (`418 mm`) with glue + Ø4×40 mm countersunk screws.<br>2. Inset `DM1` (`558 × 418 mm`) between all 4 walls, **flush with the bottom edge** (default side-mount slides), glue + Ø4×40 mm screws horizontally through all 4 walls into `DM1` edges (3 per side, 2 per end). | Countersink all screw heads 0.5 mm below outer `DS` face so they never foul drawer slides! | *If using concealed undermount slides:* mount `DM1` **13 mm up** from the bottom edge of `DS`/`DB` instead of flush (see Section 7). |
| **Drawer Fronts (`DF1`, `DF2`) to Boxes** | Attached from inside `DB` sub-front using 4 × Ø4×30 mm washer-head screws through oversized 6 mm adjustment holes (after positioning with double-sided tape + 3 mm spacers) | 4 screws per drawer front (2 upper, 2 lower corners) | Allows ±2 mm fine alignment in all directions before tightening. |

### 4.3 Mandatory Anti-Tip Wall Anchoring & 3-Year-Old Safety
> **CRITICAL SAFETY REQUIREMENT:** A 200 cm tall cabinet with 600 mm full-extension drawers presents a **severe tip-over hazard** if left unanchored — especially around a 3-year-old who may open multiple drawers or climb on a lower drawer. **The cabinet MUST be anchored to the wall before loading or use.**

1. **Primary Wall Anchors (Through `N1` Top Nailer, `y = 1904..1984 mm`):** Drive at least **2** (ideally 3) heavy-duty anchors through `N1` + `B1` directly into wall studs (**Ø6×80 mm structural wood/washer-head screws** + large fender washers) or into masonry/concrete (**Fischer DuoPower 8×65 mm** plugs + Ø6×80 mm screws).
2. **Secondary Wall Anchors (Through `N2` Mid Nailers, `y = 813..883 mm`):** Drive **1 anchor per bay** (2 total) through left and right `N2` rails + `B1` into studs or masonry for redundant pull-out resistance right above the drawer zone.
3. **Baseboard / Skirting Board Clearance:** If your wall has a floor baseboard (e.g., 12–18 mm thick × 70–100 mm tall), either:
   - *(Cleanest)* Notch the rear bottom corners of `P2` **and shift the rear plinth rail `P1` forward by the baseboard thickness** so the carcass sits flush against the wall above the baseboard; **OR**
   - Place solid timber spacer blocks of exact baseboard thickness behind `N1` and `N2` before tightening wall anchors so tightening never bows the carcass backward.
4. **Child-Safe Detailing:**
   - **Edge easing:** Sand/chamfer all exposed doors, drawer fronts, carcass front edges, and drawer rims to a **2–3 mm radius**.
   - **Soft-close everywhere:** Soft-close 35 mm cup hinges (`3/door` for `6.62 kg` doors) + soft-close drawer slides + 4 mm center gap prevent slammed toddler fingers.
   - **Toddler-safe pulls & high door handles:** Rounded wooden/recessed pulls on drawers; mount upper door pulls high (`y = 1250–1378 mm`, out of 3-year-old reach) and optionally add hidden magnetic child locks (see `02-hardware-and-mechanisms.md`).
   - **Anti-tip locking shelf pins:** Prevent any of the 6 removable shelves from tipping out if pulled or bumped.
   - **Non-toxic finish:** **EN 71-3 toy-safe** waterborne matte polyurethane or hardwax oil.

---

## 5. Door & Drawer Front Overlay Style, Reveals & Alignment (v2)

This cabinet uses **full-overlay fronts** — forgiving for DIY birch plywood construction, concealing carcass squareness tolerances (±1–2 mm), and pairing directly with straight-arm 35 mm cup hinges.

### Reveal & Overlay Geometry
- **Outer side reveals:** **2 mm** left & right (`x = 0..2`, `x = 998..1000`) → **14 mm overlay** onto the 16 mm outer sides (`C1`), matching 35 mm full-overlay cup hinges (0 mm crank, 0 mm plate, `TB = 3 mm`).
- **Center vertical gap:** **4 mm** (`x = 498..502`) between paired doors (`DR1`) and paired drawer fronts (`DF1`, `DF2`) → **6 mm overlay** onto the 16 mm center divider (`D1`/`D2`) on each side.
- **Horizontal reveals:** **3 mm** between `DF1` and `DF2`, **4 mm** between `DF2` and `DR1` (each overlaying 6 mm onto `C3`), and **2 mm** top reveal below `y = 2000 mm` (14 mm overlay on `C2`).

### Asymmetric Drawer-Front Overhang Reference (Horizontal)
Because each bay is bounded by a `16 mm` outer side (`14 mm` overlay) on one side and a shared `16 mm` center divider (`6 mm` overlay) on the other, each `496 mm` drawer front overhangs its `450 mm` box **asymmetrically**:

| Edge | Calculation | Overhang Beyond `450 mm` Drawer Box |
|---|---|---:|
| **Outer Side (towards `C1`)** | `14 mm` (overlay on `C1`) + `13 mm` (slide gap) | **27 mm** |
| **Center Side (towards `D1`)** | `6 mm` (overlay on `D1`) + `13 mm` (slide gap) | **19 mm** |
| **Width Check** | `27 + 450 + 19` | **496 mm ✓** |

### Drawer Vertical Envelope & Front Overhang Reference (`y = 116..797 mm`, `681 mm` clear)

| Tier | Front (`DF`) Span (`y`) | Box (`DS`) Height | Box Mounted Span (`y`) | Slide Centerline (`y` / `Δy` above `C2`) | Clear Inner Height | Empty Weight (Incl. Front) | Bottom / Top Front Overhang | Clear Space Above Box |
|---|---|---:|---|---|---:|---:|---|---|
| **Tier 1 (Bottom, ×2)** | `100..470 mm` (`370 mm`) | `280 mm` | `136..416 mm` | `y = 276 mm` (`Δy = 160 mm`) | `264 mm` (`61.6 L`) | `10.99 kg` | `36 mm` bot / `54 mm` top | `77 mm` below Tier 2 box (`57 mm` below `DF2`) |
| **Tier 2 (Upper Kid, ×2)** | `473..803 mm` (`330 mm`) | `250 mm` | `493..743 mm` | `y = 618 mm` (`Δy = 502 mm`) | `234 mm` (`54.6 L`) | `10.09 kg` | `20 mm` bot / `60 mm` top | **`54 mm`** below fixed mid-shelf `C3` |

*(Consistent 20 mm bottom clearance and ≥54 mm top clearance cleanly accommodate 45 mm side-mount slides, concealed undermount slides, AND Euro roller tilt-in slides!)*

### Default Removable Shelf Elevations (`y = 813..1648 mm`, `835 mm` clear, 3 shelves/bay)
- **Shelf 1 (`S1` bottom row):** `y = 1010..1026 mm` (Cubby 1: `813..1010` = `197 mm` clear; clears mid wall nailer `N2` at `y = 813..883` even in height, and clears `N2` in depth at any pin height since `S1` ends at `z = 585 mm` vs `N2` at `z = 604..620 mm`).
- **Shelf 2 (`S1` middle row):** `y = 1223..1239 mm` (Cubby 2: `1026..1223` = `197 mm` clear).
- **Shelf 3 (`S1` top row):** `y = 1436..1452 mm` (Cubby 3: `1239..1436` = `197 mm` clear; Cubby 4: `1452..1648` = `196 mm` clear).
- All 6 shelves are fully removable and repositionable along the 32 mm pin grid (skipping ±28 mm around the middle door hinge mounting plate — see `02-hardware-and-mechanisms.md`).

### Grain Direction Standard
- **Vertical grain (along height):** Outer sides (`C1`), upper doors (`DR1`, cut end-to-end from the same rip strip for continuous matched vertical grain!), center dividers (`D1`, `D2`), back panel (`B1`).
- **Horizontal grain (along width):** Paired drawer fronts (`DF1`, `DF2`) so grain flows naturally across the left/right pairs, plus plinth front/back (`P1`).
- **Span-direction grain (maximum bending stiffness):** Top/bottom (`C2`), fixed shelves (`C3`, `C4`), removable shelves (`S1`), wall nailers (`N1`, `N2`), and drawer box parts (`DS` along 590 mm, `DB` along 418 mm, `DM1` along 558 mm).

---

## 6. Master Bill of Wooden Parts — v2 (49 Parts Total, 20 Codes)

> **Convention:** `L × W` lists **Length along plywood grain first**, then **Width across grain**, matching `03-cutlist-and-nesting.md` and `optimize_cutlist.py`.

### A. Main Carcass, Dividers, Removable Shelves & Wall Nailers — 16 mm Birch Plywood (17 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges (Optional Banding) |
|---|---|---:|---:|---:|---:|---|---|
| `C1` | Outer Side Panels (L & R) | 2 | 16 | 1900 | 620 | `x = 0..16`, `984..1000`; `y = 100..2000`; `z = 0..620` | 1× Long (front) |
| `C2` | Top & Bottom Panels | 2 | 16 | 968 | 620 | `x = 16..984`; `y = 100..116` & `1984..2000`; `z = 0..620` | 1× Long (front) |
| `C3` | Fixed Horizontal Mid-Shelf | 1 | 16 | 968 | 620 | `x = 16..984`; `y = 797..813`; `z = 0..620` | 1× Long (front) |
| `C4` | Fixed Upper-Top Shelf | 1 | 16 | 968 | 620 | `x = 16..984`; `y = 1648..1664`; supported at center by `D2` | 1× Long (front) |
| `D1` | Lower Center Vertical Divider | 1 | 16 | 681 | 620 | `x = 492..508`; `y = 116..797`; splits drawer zone into 2×476 mm bays | 1× Long (front) |
| `D2` | Upper Center Vertical Divider | 1 | 16 | 835 | 620 | `x = 492..508`; `y = 813..1648`; supports `C4` at midpoint | 1× Long (front) |
| `S1` | Removable Upper Shelves | 6 | 16 | 474 | 565 | **3 per upper bay (6 total)** on `Ø5 mm` anti-tip locking pins (`z = 20..585`) | 1× Long (front) |
| `N1` | Top Wall-Anchoring Nailer | 1 | 16 | 968 | 80 | `x = 16..984`; `y = 1904..1984`; `z = 604..620` (flush at rear) | None (interior rear) |
| `N2` | Mid Wall-Anchoring Nailers | 2 | 16 | 476 | 70 | Left & right upper bays; `y = 813..883`; `z = 604..620` | None (interior rear) |

### B. Separate Recessed Plinth / Toe-Kick Base — 16 mm Birch Plywood (5 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `P1` | Plinth Front & Back Rails | 2 | 16 | 1000 | 100 | `y = 0..100`; front at `z = 50..66`, back at `z = 604..620` | None (front face visible) |
| `P2` | Plinth Side & Center Stretchers | 3 | 16 | 538 | 100 | `y = 0..100`; `z = 66..604`; L (`x=0..16`), R (`x=984..1000`), Center (`x=492..508` under `D1`) | None (captured between `P1`) |

### C. Full-Overlay Doors & Drawer Fronts — 16 mm Birch Plywood (6 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `DR1` | Upper Full-Overlay Doors (L & R) | 2 | 16 | 1191 | 496 | `y = 807..1998`; `x = 2..498` & `502..998` (**vertical grain**, 1-strip matched pair; ~`6.62 kg` each) | All 4 edges |
| `DF1` | Tier 1 (Bottom) Drawer Fronts | 2 | 16 | 496 | 370 | `y = 100..470`; **horizontal grain** across pair | All 4 edges |
| `DF2` | Tier 2 (Upper Kid) Drawer Fronts | 2 | 16 | 496 | 330 | `y = 473..803`; **horizontal grain** across pair | All 4 edges |

### D. Drawer Boxes (4 Split Drawers, `450 × 590 mm` Outer) — 16 mm Birch Plywood (20 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `DS1` | Tier 1 (Bottom) Drawer Sides | 4 | 16 | 590 | 280 | 2 drawers × 2 sides; full outer length for slides | 1× Long (top rim) |
| `DB1` | Tier 1 (Bottom) Sub-Fronts & Backs | 4 | 16 | 418 | 280 | Captured between `DS1` (`450 - 32 = 418`) | 1× Long (top rim) |
| `DS2` | Tier 2 (Upper Kid) Drawer Sides | 4 | 16 | 590 | 250 | 2 drawers × 2 sides; full outer length for slides | 1× Long (top rim) |
| `DB2` | Tier 2 (Upper Kid) Sub-Fronts & Backs | 4 | 16 | 418 | 250 | Captured between `DS2` | 1× Long (top rim) |
| `DM1` | Drawer Bottoms (Inset 16 mm) | 4 | 16 | 558 | 418 | 1 per drawer; captured between `DS` & `DB` (`590 - 32 = 558`) | None |

### E. Back Panel — 4 mm Plywood (1 Part)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `B1` | Surface-Mounted Back Panel | 1 | 4 | 1896 | 996 | `x = 2..998`; `y = 102..1998`; `z = 620..624` (inset 2 mm from outer edges) | None |

**Part Count Audit (v2):** `17 (A) + 5 (B) + 6 (C) + 20 (D)` = **48 parts in 16 mm birch ply** (`12.755 m²`) + `1 (E)` = **49 total wooden parts**.

---

## 7. Parametric Adjustment Notes (When Exact 60 cm Rail Specs Arrive)

The v2 baseline assumes **4 pairs of standard 600 mm nominal, 45 mm full-extension side-mount ball-bearing soft-close slides** (`12.7 mm` nominal / `13 mm` DIY allowance per side = `26 mm` total deduction, `590 mm` outer drawer box length inside `620 mm` internal depth). Because `D_int = 620 mm`, `DS = 590 mm`, and vertical clearances are generous (`20 mm` bottom, `54–77 mm` top), **most rail variations require ZERO changes to the outer cabinet (`2000 × 1000 × 624 mm`), doors, or drawer fronts!**

### 7.1 Adjusting for Your Exact Drawer Rail Family (`W_bay = 476 mm` locked)

| If Your Existing ~60 cm Rails Are... | Side Deduction (`2 × c`) | Drawer Box Outer Width (`W_box`) | Updated `DB1/DB2` Length (`W_box - 32`) | Updated `DM1` Size (`L_inner × W_inner`) | Drawer Box Length (`DS`) & Assembly Change | Carcass / Front Change? |
|---|---:|---:|---:|---|---|---|
| **45 mm Side-Mount Ball-Bearing (600 mm NL) — *Baseline*** | `26 mm` (13/side) | **450 mm** | **418 mm** | **`558 × 418 mm`** | `590 mm` (30 mm rear room); `DM1` flush at bottom | **None** |
| **Concealed Undermount (Blum Tandem/Movento 560H/760H or Hettich Quadro, 600 mm NL)** | `10 mm` *(for 16 mm sides)* | **466 mm** *(verify slide spec sheet!)* | **434 mm** | **`558 × 434 mm`** | `590 mm` exact factory length (`NL - 10`); mount `DM1` **13 mm recessed up** from bottom edge; notch rear `DB` per rail template | **None** *(re-run `optimize_cutlist.py` to verify 5-sheet nesting for 16 mm wider `DB`/`DM1` — v2 has extra margin vs. v1!)* |
| **Euro Bottom-Mount Epoxy Roller Slides (600 mm NL)** | `25 mm` (12.5/side) | **451 mm** *(or keep 450 mm)* | **419 mm** *(or 418 mm)* | **`558 × 419 mm`** | `590 mm` works cleanly (rear screw sits ~40–50 mm from rail end); `54 mm` top clearance easily handles tilt-in! | **None** |

### 7.2 Adjusting for Exact Rail Length (`NL`)
- **If rails are 550 mm (`NL = 550`):** Keep the cabinet as-is (extra rear margin) OR reduce `D_int` from `620` → `570 mm` (`D_carcass = 574 mm`) and `DS` from `590` → `540 mm` (`DM1` length `508 mm`).
- **If rails are imperial 24" (`610 mm`):** Fits inside `D_int = 620 mm` with `10 mm` rear margin for standard side-mount slides (`615 mm` min); if rear soft-close actuators need `625 mm`, bump `D_int` from `620` → `630 mm` (`C1–C4`, `D1–D2`, `P2` +10 mm) and re-run `optimize_cutlist.py`.
- **If rails are 650 mm:** Increase `D_int` to `670 mm`, adjust `C1–C4`, `D1–D2`, `P2`, and `DS` accordingly, and re-run `optimize_cutlist.py`.

### 7.3 Comparing v2 vs. v1 Snapshot
- **Prefer v2 (`birch-cabinet-plan-v2/`):** 4 deeper split drawers (only 4 pairs of 600 mm rails needed, lower `74.3 cm` rim for a 3-year-old), **6 removable upper shelves** (`S1`, 8 customizable cubbies) + fixed `C4` penthouse, `1191 mm` 1-strip matched-grain doors, 49 wooden parts on **5 × 16 mm + 1 × 4 mm = 6 sheets**.
- **Prefer v1 (`birch-cabinet-plan/`):** 6 categorized split drawers (if you already own 6 pairs of 600 mm rails and want dedicated shallow puzzle/art drawers at `y = 696..926 mm`) + 4 removable upper shelves (`S1`) + fixed `C4` penthouse, `1068 mm` doors, 59 wooden parts on the same **5 × 16 mm + 1 × 4 mm = 6 sheets**.
