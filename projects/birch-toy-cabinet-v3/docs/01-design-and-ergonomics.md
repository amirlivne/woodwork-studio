# 01 — Cabinet Architecture, Ergonomics & Structural Specification (v3 — 4-Sheet Economy Edition)

**Project:** Family & Toddler Storage Cabinet — **v3** (`1900 × 900 × 609 mm` Carcass / `627 mm` Overall)  
**Configuration:** **4 Split Drawers (2 per side)** + **2 Full-Overlay Doors (`1191 mm`)** + **4 Removable Upper Shelves (`S1`)** + **Fixed Upper-Top Penthouse (`C4`)**  
**Primary Material:** 16 mm Birch Plywood (**actual `2440 × 1220 mm` sheets — 4 sheets**, strict 5 mm kerf, `0 mm` factory-edge trim on `1220 mm` width; `180 ₪` ex-VAT / `212.4 ₪` incl. 18% VAT per sheet)  
**Back Panel Material:** 4 mm Plywood (**`2440 × 1220 mm` sheet — 1 sheet**, surface-mounted; `100 ₪` ex-VAT / `118 ₪` incl. 18% VAT)  
**Total Wood Budget:** **5 sheets total** (`820 ₪` ex-VAT / **`968 ₪`** incl. 18% VAT — saves 1 full 16 mm sheet + cutting ≈ **`~262 ₪`** vs. v1/v2 while keeping your existing ~600 mm rails!)  
**Status:** LOCKED FINAL SPECIFICATION v3 (stored as an independent snapshot in `birch-cabinet-plan-v3/` alongside untouched v1 & v2; synced with `02-hardware-and-mechanisms.md`, `03-cutlist-and-nesting.md`, `04-verification-and-assembly.md`, and `woodwork-studio/projects/birch-toy-cabinet-v3/`)

---

## 1. Executive Summary & Locked Master Dimensions (v3)

Version 3 optimizes the birch storage cabinet specifically for **actual `2440 × 1220 mm` birch plywood sheets** so the **entire body, doors, shelves, plinth, and all-16 mm drawer boxes fit on just 4 sheets of 16 mm plywood + 1 sheet of 4 mm back plywood (5 sheets total)** — while **keeping your existing ~600 mm drawer rails** (`0 ₪` new slides)!

### How v3 Drops from 5 → 4 Sheets of 16 mm Plywood
1. **Two `605 mm` carcass strips fit side-by-side on a `1220 mm` sheet:** `605 + 5 (kerf) + 605 = 1215 mm ≤ 1220 mm`! *(Assumes clean, square factory edges on the `1220 mm` sheet width; if your saw blade has a `3–4 mm` kerf instead of `5 mm`, you gain `2–4 mm` of spare margin — or can push `D_int` up to `607 mm` if your slides need extra rear clearance!)*
2. **Modest 10 cm trim in outer height & width (`2000 × 1000` → `1900 × 900 mm`):** Drops net 16 mm plywood area from `12.755 m²` (v2) down to **`10.562 m²`** (`88.7%` gross across `4 × 2.977 = 11.907 m²`), while keeping full 3-year-old + adult ergonomics and **~22% lighter toddler drawers** (`8.04–8.57 kg` empty vs. `10.09–10.99 kg` in v2)!
3. **1-Strip Matched-Grain Doors Preserved (`1191 × 446 mm`):** Both full-overlay upper doors still cut end-to-end from a single rip strip (`2 × 1191 + 5 = 2387 mm ≤ 2440 mm`), with continuous matched vertical grain and ~`5.95 kg` door mass (3 soft-close cup hinges/door).
4. **4 Removable Upper Shelves + Preserved Full-Width Penthouse (`C4`):** Two removable shelves per upper bay (`4 × S1 = 424 × 550 mm` on `16× Ø5 mm` anti-tip locking pins → 6 generous `268 mm`-tall cubbies) below the fixed `C4` penthouse (`868 × 320 mm`).

| Parameter | Locked Value (mm) | Metric Ref (cm) | Notes |
|---|---:|---:|---|
| **Total Outer Height (`H`)** | **1900 mm** | 190.0 cm | 100 mm separate plinth + 1800 mm main carcass |
| **Total Outer Width (`W`)** | **900 mm** | 90.0 cm | Two equal 426 mm internal bays separated by 16 mm center divider |
| **Carcass Side Depth (`D_int`)** | **605 mm** | 60.5 cm | Unobstructed internal clear depth for 600 mm rails (`15 mm` rear margin behind `590 mm` boxes — *verify rail closed length `≤605 mm` before cutting!*) |
| **Carcass Box Depth (`D_carcass`)** | **609 mm** | 60.9 cm | 605 mm carcass sides + 4 mm surface-mounted plywood back (`B1`) |
| **Overall Depth (`D_total`)** | **627 mm** | 62.7 cm | 609 mm carcass + 16 mm full-overlay doors/drawer fronts + 2 mm silicone bumpers |
| **Plinth Dimensions (`H × W × D`)** | **100 × 900 × 555 mm** | 10 × 90 × 55.5 cm | Separate leveled base; 50 mm front toe-kick recess from carcass (68 mm behind drawer fronts) |
| **Sheet Material (Body & Drawers)** | **16 mm Birch Ply** | 1.6 cm | **4 sheets** of `2440 × 1220 mm` (`10.562 m²`, `88.7%` gross; strict `5 mm` kerf, `0 mm` edge trim on `1220 mm` width) |
| **Sheet Material (Back Panel)** | **4 mm Plywood** | 0.4 cm | **1 sheet** of `2440 × 1220 mm` (`B1 = 1796 × 896 mm`), backed by 16 mm anti-tip wall nailers (`N1`, `N2`) |
| **Total Wooden Parts** | **47 parts** | — | 46 parts in 16 mm birch ply + 1 part (`B1`) in 4 mm ply (20 unique part codes) |

### Why 4 mm Plywood Back + 16 mm Wall Nailers?
- **Benefits of a 4 mm back (`B1`):** Saves an entire 16 mm sheet and cuts cabinet dead weight by ~18 kg. Glued and fastened every 120–150 mm to the carcass perimeter, fixed shelves, and center dividers, 4 mm plywood provides excellent in-plane anti-racking rigidity.
- **Structural trade-off solved:** 4 mm plywood alone **cannot** safely hold anti-tip wall-anchor screws. Three **16 mm birch ply wall-anchoring nailer rails** (`N1` at the top under `C2`, and `2 × N2` just above fixed mid-shelf `C3`) sit inside the upper door zone, carrying all wall-anchor loads without encroaching on the `605 mm` drawer zone below.

---

## 2. Coordinate System & Master Dimensional Math (v3)

All elevations, cutlists, and 3D assemblies use one right-handed coordinate convention:
- **`x` (Width, Left → Right):** `0` (left outer face) to `900 mm` (right outer face).
- **`y` (Height, Floor → Top):** `0` (floor) to `1900 mm` (top surface of carcass).
- **`z` (Depth, Front → Back):** `0` (front edge of carcass sides) to `605 mm` (rear edge of carcass sides) to `609 mm` (outer rear face of 4 mm back `B1`). Full-overlay doors/drawer fronts occupy `z = -18..0 mm` (2 mm bumper gap at `z = -2..0 mm`, 16 mm front at `z = -18..-2 mm`).

### Verified Dimensional Checks (v3)

```text
WIDTH CHECK (x = 0..900 mm):
  Carcass structure:  16 (C1 L) + 426 (Left Bay) + 16 (D1/D2) + 426 (Right Bay) + 16 (C1 R) = 900 mm ✓
  Full-width panels:  900 - 2×16 = 868 mm (C2, C3, C4, N1)                                  = 868 mm ✓
  Front elevation:    2 (L rev) + 446 (L front) + 4 (center gap) + 446 (R front) + 2 (R rev)= 900 mm ✓
  Drawer box width:   426 (bay) - 26 (2×13 mm slide clearance) = 400 mm outer (368 mm inner)         ✓

HEIGHT CHECK — CARCASS STRUCTURE (y = 0..1900 mm):
  Plinth (P1/P2):              y =    0 ..  100  (100 mm)
  Bottom panel (C2):           y =  100 ..  116  ( 16 mm)
  Lower drawer zone (D1):      y =  116 ..  697  (581 mm clear)
  Fixed mid-shelf (C3):        y =  697 ..  713  ( 16 mm)
  Upper split shelving (D2):   y =  713 .. 1548  (835 mm clear, 4 removable S1 shelves)
  Fixed upper-top shelf (C4):  y = 1548 .. 1564  ( 16 mm)
  Top penthouse bay:           y = 1564 .. 1884  (320 mm clear, full 868 mm wide)
  Top panel (C2):              y = 1884 .. 1900  ( 16 mm)
  Sum: 100 + 16 + 581 + 16 + 835 + 16 + 320 + 16 = 1900 mm ✓

HEIGHT CHECK — FRONT ELEVATION (y = 0..1900 mm):
  Recessed plinth toe-kick:    y =    0 ..  100  (100 mm)
  Tier 1 drawer fronts (DF1):  y =  100 ..  410  (310 mm)
  Horizontal reveal:           y =  410 ..  413  (  3 mm)
  Tier 2 drawer fronts (DF2):  y =  413 ..  703  (290 mm; overlays 6 mm onto C3)
  Drawer-to-door reveal:       y =  703 ..  707  (  4 mm)
  Upper doors (DR1):           y =  707 .. 1898  (1191 mm; overlays 6 mm on C3, 14 mm on C2)
  Top reveal:                  y = 1898 .. 1900  (  2 mm)
  Sum: 100 + 310 + 3 + 290 + 4 + 1191 + 2 = 1900 mm ✓

DEPTH CHECK (z = -18..609 mm):
  Overlay fronts + bumpers:    z =  -18 ..    0  ( 18 mm)
  Carcass internal depth:      z =    0 ..  605  (605 mm = D_int)
  4 mm surface-mounted back:   z =  605 ..  609  (  4 mm)
  Total footprint depth:       18 + 605 + 4 = 627 mm ✓
  Drawer box (590 mm outer):   z =    0 ..  590  → 15 mm clear behind box inside 605 mm D_int ✓
  Plinth (555 mm outer):       z =   50 ..  605  → 50 mm toe-kick recess behind carcass front ✓
```

---

## 3. Ergonomics & Storage Zoning (3-Year-Old + Family Storage)

An average 3-year-old is **95–100 cm tall** with comfortable eye level around **85–90 cm**. At `y = 100..703 mm`, v3's 4-drawer lower zone is the **easiest and lightest to pull of all three cabinet versions**:

| Zone | Elevation (`y`) | Configuration | Clear Internal Size (each bay/drawer) | Ergonomic Rationale & Suggested Contents |
|---|---:|---|---|---|
| **Plinth / Toe-Kick** | `0..100 mm` | Recessed 16 mm base (`50 mm` toe recess) | — | Keeps bottom drawers off floor dust/mops, provides toe clearance, allows independent floor leveling before setting the carcass on top. |
| **Kid Zone — Tier 1 (Bottom Drawers, ×2)** | `100..410 mm` (box `136..356`) | 2 split full-extension drawers (`DF1`, `DS1`) | `368 W × 558 L × 204 H mm` (**41.9 L** each; **`8.57 kg`** empty) | **Lowest center of gravity & 22% lighter than v2:** holds heavy Duplo/Lego bins, wooden blocks, Brio train tracks, and vehicles. Standard `270 × 270 mm` games fit **2-deep front-to-back** (`540 ≤ 558 mm`), and large `400 × 300 mm` board games fit **lengthwise** (`400 ≤ 558`, `300 ≤ 368 mm`)! |
| **Kid Zone — Tier 2 (Upper Kid Drawers, ×2)** | `413..703 mm` (box `433..633`) | 2 split full-extension drawers (`DF2`, `DS2`) | `368 W × 558 L × 184 H mm` (**37.8 L** each; **`8.04 kg`** empty) | Top box rim sits at **`63.3 cm`** — toddler waist height! A 3-year-old can see straight to the back of every drawer and pull smoothly with zero racking (`0.68 : 1` W:L ratio). Ideal for stacked board games, Melissa & Doug puzzle trays (`300 × 220 mm`), Magna-Tiles, Play-Doh, and art supplies. |
| **Upper Zone — Split Removable Shelving (×6 cubbies)** | `713..1548 mm` (behind `DR1` doors) | 2 bays (`426 W × 835 H`), **4 removable shelves** (`S1`, 2 per bay) on `16× Ø5 mm` anti-tip locking pins | `426 W × 550 D mm` shelf; default equal spacing at `y = 981, 1265 mm` → **3 tall cubbies/bay (`268 / 268 / 267 mm` clear H)** | **Generous tall cubbies** easily hold upright binders, tall toy/game boxes, storage baskets, and stacked family board games without removing a shelf — and every shelf is tool-free removable/adjustable in 32 mm increments! (Optional hidden magnetic child lock on `DR1` keeps small-part games out of 3yo reach.) |
| **Upper Zone — Top Penthouse Bay (Full Width)** | `1564..1884 mm` (behind `DR1` doors) | 1 full-width bay above fixed shelf `C4` | `868 W × 605 D × 320 H mm` (`589 D` clear of `N1`) | **Unobstructed ~87 cm wide adult-only storage** completely out of toddler reach for wrapping paper rolls, oversized board games, seasonal decor, and wide storage totes. |

### Why 4 Split Drawers in `900 mm` Width Is Ideal for a 3-Year-Old
1. **Lightest Drawers Yet (`8.04–8.57 kg` empty):** Narrowing each box from `450 mm` (v1/v2) to `400 mm` and trimming box heights to `220 / 200 mm` makes every drawer **~2.4 kg lighter** than v2 while staying well below 35–45 kg slide ratings (~14–22 kg loaded).
2. **Zero Racking (`0.68 : 1` Width-to-Depth Ratio):** Even narrower than v2 (`0.76 : 1`), so one-handed off-center toddler pulls glide effortlessly without binding on side-mount rails.
3. **Full Board-Game Compatibility:** Although internal width is `368 mm`, internal length is still **`558 mm`** — so big rectangular games (`400 × 270` or `400 × 300 mm` like Catan, Monopoly, Ticket to Ride) drop straight in **lengthwise**, while square `270 × 270 mm` games fit **2-deep front-to-back**!

---

## 4. Structural Engineering for 16 mm Birch Plywood

### 4.1 Fixed vs. Removable Shelves & Sag Prevention
With Baltic/Finnish birch plywood (`t = 16 mm`, $E \approx 8{,}500\text{ MPa}$, density `700 kg/m³`), v3's narrower **`424 mm` shelf span** is even stiffer than v1/v2 (`474 mm` span):

- **Fixed Structural Shelves (4 panels):**
  1. **`C2` Bottom (`y = 100..116`)** & **`C2` Top (`y = 1884..1900`)** — primary box diaphragms.
  2. **`C3` Fixed Mid-Shelf (`y = 697..713`)** — separates lower drawer zone from upper doors, supported at midpoint (`x = 442..458 mm`) by lower center divider `D1`.
  3. **`C4` Fixed Upper-Top Shelf (`y = 1548..1564`)** — supported at midpoint by upper center divider `D2`, turning the `868 mm` span into two continuous `426 mm` spans (**zero sag**) while creating the full-width `868 × 320 mm` penthouse bay above.
- **4 Removable Upper Shelves (`S1 = 424 × 550 mm`):**
  - Deflection at `15 kg` load: **`0.09 mm`** immediate (`~0.15 mm` creep).
  - Deflection even under a heavy **`30 kg`** single-bay load of hardcover books: **`0.18 mm`** immediate (**`~0.31 mm`** long-term creep — nearly **4× stiffer** than the `L/360 = 1.18 mm` standard!). Zero front cleats required.
  - Supported on **`16× Ø5 mm` anti-tip locking shelf pins** (spring-clip supports for 16 mm ply) so shelves cannot tip out accidentally.
- **Drawer Bottoms (`DM1 = 558 × 368 × 16 mm` inset):** Spanning only `368 mm` and screwed/glued on all four edges, deflection is **`<0.05 mm`** under `25 kg` uniform load and **`<0.12 mm`** under a `20 kg` concentrated point load — zero dadoes or under-bottom battens needed.

### 4.2 DIY-Friendly Joinery Specification (Zero Dadoes / Zero Rabbets Required)
Every structural joint is a **square 90° butt joint** buildable with glue + screws (the user already owns wood glue and screws; edge banding and lacquer are optional/skipped for raw birch look):

| Joint | Connection Method | Fastener & Spacing | Notes |
|---|---|---|---|
| **Outer Carcass (`C1` to `C2`, `C3`, `C4`)** | PVA wood glue (D3) + **Ø4.5×50 mm wood screws** or **Ø5×50 mm Confirmat screws** (pre-drilled & countersunk; *alternative:* pocket screws/dowels for hidden exterior sides) | 4–5 screws per 605 mm joint (~130 mm spacing, ≥50 mm from edges) | Verify carcass diagonals equal within ≤1 mm before driving screws. |
| **Center Dividers (`D1`, `D2`)** | Glue + screws vertically through `C2` (bottom), `C3` (mid-shelf), and `C4` (upper-top shelf) into ends of `D1` (`581 mm`) and `D2` (`835 mm`) | 4 screws per end (~135 mm spacing) | Keep `D1` and `D2` strictly coplanar at `x = 442..458 mm` directly over center plinth stretcher `P2`. |
| **Wall Nailers (`N1`, `N2`)** | Glue + screws through outer sides `C1` (and `D2` for `N2`) into nailer ends, plus through `C2` into `N1` and `C3` into `N2` | 2 screws/end + 3 screws along top/bottom edge | Mount **strictly flush** with the rear face (`z = 589..605 mm`) so `B1` lies flat across them. |
| **4 mm Back Panel (`B1`)** | PVA glue + **Ø3.5×20 mm washer-head/pan-head screws** (or 18-gauge narrow-crown staples + glue) into rear face of `C1`, `C2`, `C3`, `C4`, `D1`, `D2`, `N1`, `N2` | Every 120–150 mm along perimeter and every 150 mm along `C3`, `C4`, `D1`, `D2`, `N1`, `N2` | Cut `1796 × 896 mm` (inset 2 mm from all 4 outer carcass edges). Check diagonals square before fastening `B1`! *(Optional hidden-edge rabbet: cut a `4 × 8 mm` rear rabbet on inside rear edges of `C1`/`C2`, increase **only outer panels `C1` and `C2`** depth from `605` to `609 mm` [note: `2 × 609 + 5 = 1223 > 1220 mm`, so this requires `≤2 mm` kerf OR keeping `C1`/`C2` at `605 mm` and trimming `C3`/`C4`/`D1`/`D2` to `601 mm` — only viable if your slides fit `D_int = 601 mm`! Therefore, **surface-mounted `B1` is strongly recommended for v3**], with `B1 = 1782 × 882 mm`.)* |
| **Plinth Box (`P1`, `P2`)** | Glue + Ø4.5×50 mm screws through `P1` front/back (`900 mm`) into ends of the 3 `P2` stretchers (`523 mm`: L `x=0..16`, R `x=884..900`, Center `x=442..458`) | 2–3 screws per corner/T-joint | Level plinth on floor first, then set carcass on top and screw down through `C2` bottom panel into `P1`/`P2` (6–8 × Ø4.5×35 mm screws, hidden under bottom drawers). |
| **Drawer Boxes (`DS`, `DB`, `DM1`)** | 1. Butt-joint `DS` (`590 mm`) overlapping ends of `DB` (`368 mm`) with glue + Ø4×40 mm countersunk screws.<br>2. Inset `DM1` (`558 × 368 mm`) between all 4 walls, **flush with bottom edge** (default side-mount slides), glue + Ø4×40 mm screws horizontally through all 4 walls (3 per side, 2 per end). | Countersink all screw heads 0.5 mm below outer `DS` face so they never foul drawer slides! | *If using concealed undermount slides:* mount `DM1` **13 mm up** from bottom edge of `DS`/`DB` (see Section 7). |
| **Drawer Fronts (`DF1`, `DF2`) to Boxes** | Attached from inside `DB` sub-front with 4 × Ø4×30 mm washer-head screws through oversized 6 mm adjustment holes (aligned with double-sided tape + 3 mm spacers) | 4 screws per drawer front | Allows ±2 mm fine alignment in all directions before tightening. |

### 4.3 Mandatory Anti-Tip Wall Anchoring & 3-Year-Old Safety
> **CRITICAL SAFETY REQUIREMENT:** A 190 cm tall cabinet with 600 mm full-extension drawers presents a **severe tip-over hazard** around a 3-year-old if left unanchored. **Anchor to the wall BEFORE loading or use.**

1. **Primary Wall Anchors (Through `N1` Top Nailer, `y = 1804..1884 mm`):** Drive at least **2** (ideally 3) heavy-duty anchors through `N1` + `B1` into wall studs (**Ø6×80 mm structural screws** + fender washers) or masonry/concrete (**Fischer DuoPower 8×65 mm** plugs + Ø6×80 mm screws).
2. **Secondary Wall Anchors (Through `N2` Mid Nailers, `y = 713..783 mm`):** Drive **1 anchor per bay** (2 total) through left & right `N2` + `B1` into studs or masonry.
3. **Baseboard / Skirting Board Clearance:** Either notch the rear bottom corners of `P2` **and shift the rear plinth rail `P1` forward by the baseboard thickness** so the carcass sits flush against the wall above the baseboard, **OR** place solid timber spacer blocks of exact baseboard thickness behind `N1` and `N2` before tightening wall anchors.
4. **Child-Safe Detailing:** Sand/chamfer all exposed plywood edges & corners to a **2–3 mm radius** (especially important when leaving raw unfinished birch ply!), use soft-close hinges (`3/door`) + soft-close slides + 4 mm center gap, install rounded toddler-safe pulls on drawers and high adult pulls (`y = 1250–1378 mm`) + optional hidden magnetic locks on upper doors, and use anti-tip locking shelf pins on all 4 `S1` shelves.

---

## 5. Door & Drawer Front Overlay Style, Reveals & Alignment (v3)

Full-overlay fronts conceal carcass tolerances (±1–2 mm) and pair cleanly with straight-arm 35 mm cup hinges:
- **Outer side reveals:** **2 mm** left & right (`x = 0..2`, `x = 898..900`) → **14 mm overlay** onto `16 mm` outer sides (`C1`, exact match for 0 mm crank / 0 mm plate / `TB = 3 mm` cup hinges).
- **Center vertical gap:** **4 mm** (`x = 448..452`) → **6 mm overlay** onto `16 mm` center divider (`D1`/`D2`) on each side.
- **Horizontal reveals:** **3 mm** between `DF1` and `DF2`, **4 mm** between `DF2` and `DR1` (6 mm overlay each onto `C3`), and **2 mm** top reveal below `y = 1900 mm` (14 mm overlay on `C2`).

### Asymmetric Drawer-Front Overhang Reference (Horizontal)
Each `446 mm` drawer front overhangs its `400 mm` drawer box **asymmetrically**:

| Edge | Calculation | Overhang Beyond `400 mm` Drawer Box |
|---|---|---:|
| **Outer Side (towards `C1`)** | `14 mm` (overlay on `C1`) + `13 mm` (slide gap) | **27 mm** |
| **Center Side (towards `D1`)** | `6 mm` (overlay on `D1`) + `13 mm` (slide gap) | **19 mm** |
| **Width Check** | `27 + 400 + 19` | **446 mm ✓** |

### Drawer Vertical Envelope & Front Overhang Reference (`y = 116..697 mm`, `581 mm` clear)

| Tier | Front (`DF`) Span (`y`) | Box (`DS`) Height | Box Mounted Span (`y`) | Slide Centerline (`y` / `Δy` above `C2`) | Clear Inner Height | Empty Weight (Incl. Front) | Bottom / Top Front Overhang | Clear Space Above Box |
|---|---|---:|---|---|---:|---:|---|---|
| **Tier 1 (Bottom, ×2)** | `100..410 mm` (`310 mm`) | `220 mm` | `136..356 mm` | `y = 246 mm` (`Δy = 130 mm`) | `204 mm` (`41.9 L`) | `8.57 kg` | `36 mm` bot / `54 mm` top | `77 mm` below Tier 2 box (`57 mm` below `DF2`) |
| **Tier 2 (Upper Kid, ×2)** | `413..703 mm` (`290 mm`) | `200 mm` | `433..633 mm` | `y = 533 mm` (`Δy = 417 mm`) | `184 mm` (`37.8 L`) | `8.04 kg` | `20 mm` bot / `70 mm` top | **`64 mm`** below fixed mid-shelf `C3` |

### Default Removable Shelf Elevations (`y = 713..1548 mm`, `835 mm` clear, 2 shelves/bay)
- **Shelf 1 (`S1` lower row):** `y = 981..997 mm` (Cubby 1: `713..981` = **`268 mm`** clear; well above mid wall nailer `N2` at `y = 713..783`, and `S1` ends at `z = 570 mm` vs `N2` at `z = 589..605` so it clears `N2` at any pin height).
- **Shelf 2 (`S1` upper row):** `y = 1265..1281 mm` (Cubby 2: `997..1265` = **`268 mm`** clear; Cubby 3: `1281..1548` = **`267 mm`** clear).
- Anti-clash middle door hinge sits at `y = 1480 mm` (`68 mm` below `C4` bottom `1548`, completely clear of both default shelves!).

### Grain Direction Standard
- **Vertical grain (along height):** Outer sides (`C1`), upper doors (`DR1`, cut end-to-end from the same rip strip for continuous matched vertical grain!), center dividers (`D1`, `D2`), back panel (`B1`).
- **Horizontal grain (along width):** Paired drawer fronts (`DF1`, `DF2`) and plinth front/back (`P1`).
- **Span-direction grain (maximum bending stiffness):** `C2`, `C3`, `C4`, `S1`, `N1`, `N2`, and drawer box parts (`DS` along 590 mm, `DB` along 368 mm, `DM1` along 558 mm).

---

## 6. Master Bill of Wooden Parts — v3 (47 Parts Total, 20 Codes)

> **Convention:** `L × W` lists **Length along plywood grain first**, then **Width across grain**, matching `03-cutlist-and-nesting.md` and `optimize_cutlist.py`. *(Edge banding is optional/skipped per user preference; birch multi-ply edges simply get a 2–3 mm sanded chamfer.)*

### A. Main Carcass, Dividers, Removable Shelves & Wall Nailers — 16 mm Birch Plywood (15 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `C1` | Outer Side Panels (L & R) | 2 | 16 | 1800 | 605 | `x = 0..16`, `884..900`; `y = 100..1900`; `z = 0..605` | 1× Long (front) |
| `C2` | Top & Bottom Panels | 2 | 16 | 868 | 605 | `x = 16..884`; `y = 100..116` & `1884..1900`; `z = 0..605` | 1× Long (front) |
| `C3` | Fixed Horizontal Mid-Shelf | 1 | 16 | 868 | 605 | `x = 16..884`; `y = 697..713`; `z = 0..605` | 1× Long (front) |
| `C4` | Fixed Upper-Top Shelf | 1 | 16 | 868 | 605 | `x = 16..884`; `y = 1548..1564`; supported at center by `D2` | 1× Long (front) |
| `D1` | Lower Center Vertical Divider | 1 | 16 | 581 | 605 | `x = 442..458`; `y = 116..697`; splits drawer zone into 2×426 mm bays | 1× Long (front) |
| `D2` | Upper Center Vertical Divider | 1 | 16 | 835 | 605 | `x = 442..458`; `y = 713..1548`; supports `C4` at midpoint | 1× Long (front) |
| `S1` | Removable Upper Shelves | 4 | 16 | 424 | 550 | **2 per upper bay (4 total)** on `16× Ø5 mm` anti-tip locking pins (`z = 20..570`) | 1× Long (front) |
| `N1` | Top Wall-Anchoring Nailer | 1 | 16 | 868 | 80 | `x = 16..884`; `y = 1804..1884`; `z = 589..605` (flush at rear) | None (interior rear) |
| `N2` | Mid Wall-Anchoring Nailers | 2 | 16 | 426 | 70 | Left & right upper bays; `y = 713..783`; `z = 589..605` | None (interior rear) |

### B. Separate Recessed Plinth / Toe-Kick Base — 16 mm Birch Plywood (5 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `P1` | Plinth Front & Back Rails | 2 | 16 | 900 | 100 | `y = 0..100`; front at `z = 50..66`, back at `z = 589..605` | None (front face visible) |
| `P2` | Plinth Side & Center Stretchers | 3 | 16 | 523 | 100 | `y = 0..100`; `z = 66..589`; L (`x=0..16`), R (`x=884..900`), Center (`x=442..458` under `D1`) | None (captured between `P1`) |

### C. Full-Overlay Doors & Drawer Fronts — 16 mm Birch Plywood (6 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `DR1` | Upper Full-Overlay Doors (L & R) | 2 | 16 | 1191 | 446 | `y = 707..1898`; `x = 2..448` & `452..898` (**vertical grain**, 1-strip matched pair; ~`5.95 kg` each) | All 4 edges |
| `DF1` | Tier 1 (Bottom) Drawer Fronts | 2 | 16 | 446 | 310 | `y = 100..410`; **horizontal grain** across pair | All 4 edges |
| `DF2` | Tier 2 (Upper Kid) Drawer Fronts | 2 | 16 | 446 | 290 | `y = 413..703`; **horizontal grain** across pair | All 4 edges |

### D. Drawer Boxes (4 Split Drawers, `400 × 590 mm` Outer) — 16 mm Birch Plywood (20 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `DS1` | Tier 1 (Bottom) Drawer Sides | 4 | 16 | 590 | 220 | 2 drawers × 2 sides; full outer length for slides | 1× Long (top rim) |
| `DB1` | Tier 1 (Bottom) Sub-Fronts & Backs | 4 | 16 | 368 | 220 | Captured between `DS1` (`400 - 32 = 368`) | 1× Long (top rim) |
| `DS2` | Tier 2 (Upper Kid) Drawer Sides | 4 | 16 | 590 | 200 | 2 drawers × 2 sides; full outer length for slides | 1× Long (top rim) |
| `DB2` | Tier 2 (Upper Kid) Sub-Fronts & Backs | 4 | 16 | 368 | 200 | Captured between `DS2` | 1× Long (top rim) |
| `DM1` | Drawer Bottoms (Inset 16 mm) | 4 | 16 | 558 | 368 | 1 per drawer; captured between `DS` & `DB` (`590 - 32 = 558`) | None |

### E. Back Panel — 4 mm Plywood (1 Part)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `B1` | Surface-Mounted Back Panel | 1 | 4 | 1796 | 896 | `x = 2..898`; `y = 102..1898`; `z = 605..609` (inset 2 mm from outer edges) | None |

**Part Count Audit (v3):** `15 (A) + 5 (B) + 6 (C) + 20 (D)` = **46 parts in 16 mm birch ply** (`10.562 m²`) + `1 (E)` = **47 total wooden parts**.

---

## 7. Parametric Adjustment Notes & Critical `605 mm` Rail Check

> **IMPORTANT PRE-CUT CHECK FOR v3 (`D_int = 605 mm`):** Measure the **total closed outer length** of your existing ~60 cm rails (including any rear soft-close actuator/hook) **before cutting plywood**:
> - **If closed length ≤ `603–605 mm`:** Cut v3 exactly as specified (`D_int = 605 mm`, `DS = 590 mm` → `15 mm` rear clearance behind box).
> - **If a rear soft-close damper needs `606–607 mm`:** If the cutting shop's panel saw has a **`3–4 mm` kerf** (most commercial panel saws are `3.2–4.0 mm`!), you can safely bump `D_int` to **`607 mm`** (`607 + 4 + 607 = 1218 ≤ 1220 mm` — still fits 2 strips side-by-side on `4 × 16 mm` sheets!).
> - **If your rails require `>610 mm` internal depth** (e.g., Hettich Quadro `613 mm` or imperial `24"` `615 mm` with rear damper): Switch to **v2** (`D_int = 620 mm`, 5 sheets) — or trim `D_int` only if purchasing shorter `500 mm` slides.

### 7.1 Adjusting for Exact Drawer Rail Family (`W_bay = 426 mm` locked)

| If Your Existing ~60 cm Rails Are... | Side Deduction (`2 × c`) | Drawer Box Outer Width (`W_box`) | Updated `DB1/DB2` Length (`W_box - 32`) | Updated `DM1` Size (`L_inner × W_inner`) | Drawer Box Length (`DS`) & Assembly Change | Carcass / Front Change? |
|---|---:|---:|---:|---|---|---|
| **45 mm Side-Mount Ball-Bearing (600 mm NL) — *Baseline*** | `26 mm` (13/side) | **400 mm** | **368 mm** | **`558 × 368 mm`** | `590 mm` (`15 mm` rear room); `DM1` flush at bottom | **None** *(verify closed rail `≤605 mm`)* |
| **Concealed Undermount (Blum Tandem/Movento 560H/760H, 600 mm NL, `603 mm` min `D_int`)** | `10 mm` *(for 16 mm sides)* | **416 mm** *(verify spec sheet!)* | **384 mm** | **`558 × 384 mm`** | `590 mm` exact factory length (`NL - 10`); mount `DM1` **13 mm recessed up**; notch rear `DB` per rail template | **None** *(re-run `optimize_cutlist.py` to confirm `384 mm` widths fit 4 sheets)* |
| **Euro Bottom-Mount Epoxy Roller Slides (600 mm NL, `605 mm` min `D_int`)** | `25 mm` (12.5/side) | **401 mm** *(or keep 400 mm)* | **369 mm** *(or 368 mm)* | **`558 × 369 mm`** | `590 mm` works cleanly; `64 mm` top clearance easily handles tilt-in! | **None** |

### 7.2 Snapshot Comparison: v3 vs. v2 vs. v1

| Snapshot | Outer `H × W × D_carc` (`D_int`) | Drawers | Removable `S1` | Sheet Stock (`16 mm + 4 mm`) | Wood Cost (incl. 18% VAT) | Best For |
|---|---|---|---|---|---:|---|
| **v3 (Default)** | **`1900 × 900 × 609`** (`605`) | **4 split** (`220/200`) | **4** (`268 mm` cubbies) | **4 + 1 = 5 sheets** (`2440×1220`, `0 mm` width trim) | **`968 ₪`** | **Lowest cost (saves ~`262 ₪` w/ cutting)**, lightest toddler drawers (`8.0–8.6 kg`), keeps existing 60 cm slides! |
| **v2** | `2000 × 1000 × 624` (`620`) | 4 split (`280/250`) | **6** (`197 mm` cubbies) | 5 + 1 = 6 sheets (`2400×1200`, `5 mm` trim) | `1,180 ₪` | Maximum shelving flexibility (6 removable shelves), generous `620 mm` slide margin, full 2×1 m size. |
| **v1** | `2000 × 1000 × 624` (`620`) | **6 split** (`240/220/180`) | 4 (`226 mm` cubbies) | 5 + 1 = 6 sheets (`2400×1200`, `5 mm` trim) | `1,180 ₪` | Maximum drawer organization (6 categorized kid drawers) if user already owns 6 pairs of 60 cm slides. |
