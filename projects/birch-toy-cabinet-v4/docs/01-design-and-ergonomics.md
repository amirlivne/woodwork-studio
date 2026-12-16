# 01 — Cabinet Architecture, Ergonomics & Structural Specification (v4 — 500 mm Rails / Full 200 × 100 cm on 4 Sheets)

**Project:** Family & Toddler Storage Cabinet — **v4** (`2000 × 1000 × 524 mm` Carcass / `542 mm` Overall)  
**Configuration:** **4 Split Drawers (2 per side, for existing 500 mm rails)** + **2 Full-Overlay Doors (`1191 mm`)** + **4 Removable Upper Shelves (`S1`)** + **Fixed Upper-Top Penthouse (`C4`)**  
**Primary Material:** 16 mm Birch Plywood (**actual `2440 × 1220 mm` sheets — 4 sheets**, strict `5 mm` kerf + `5 mm` factory-edge trim on ALL 4 edges → `2430 × 1210 mm` usable; `180 ₪` ex-VAT / `212.4 ₪` incl. 18% VAT per sheet)  
**Back Panel Material:** 4 mm Plywood (**`2440 × 1220 mm` sheet — 1 sheet**, 2-piece horizontal split `B1a`/`B1b` surface-mounted for flat car transport; `100 ₪` ex-VAT / `118 ₪` incl. 18% VAT)  
**Total Wood Budget:** **5 sheets total** (`820 ₪` ex-VAT / **`968 ₪`** incl. 18% VAT — full `200 × 100 cm` footprint on just 4 sheets of 16 mm ply, **`0 ₪`** for new slides!)  
**Status:** LOCKED FINAL SPECIFICATION v4 (stored as an independent snapshot in `birch-cabinet-plan-v4/` alongside untouched v1, v2 & v3; synced with `02-hardware-and-mechanisms.md`, `03-cutlist-and-nesting.md`, `04-verification-and-assembly.md`, and `woodwork-studio/projects/birch-toy-cabinet-v4/`)

---

## 1. Executive Summary & Locked Master Dimensions (v4)

Once the user confirmed their existing drawer rails are **`50 cm` (`500 mm`)**, version 4 unlocks the **best of every world** with zero trade-offs:

1. **Full `2000 × 1000 mm` Cabinet Size on Just 4 Sheets of `16 mm` Ply:** At `D_int = 520 mm`, **two `520 mm` carcass strips fit comfortably side-by-side** on `2440 × 1220 mm` sheets **even WITH `5 mm` factory-edge trim on all 4 edges** (`520 + 5 + 520 = 1045 mm ≤ 1210 mm` usable, leaving a `160 mm` companion strip!). Total 16 mm area is **`10.701 m²`** (`89.9%` gross / `91.0%` usable on 4 sheets — all 4 sheets start with an identical `520 mm` primary rip!).
2. **Classic Kids'-Room / Living-Room Depth (`54.2 cm` overall):** Projects **10 cm less** into the room than the 60 cm-rail versions (`64.2 cm`), keeps upper shelves bright and easy to reach (`465 mm` deep), and drops drawer empty weight by **`~1.1 kg`** per drawer vs. v2 (`9.06–9.89 kg` empty).
3. **Zero-Compromise 500 mm Rail Fit (`30 mm` Rear Margin):** `D_int = 520 mm` with `490 mm` outer drawer boxes fits **every** standard `500 mm` rail family natively — 45 mm side-mount (`505–515 mm`), concealed undermount (`Blum Tandem/Movento 500 mm = 503–513 mm`, exact factory box length `NL − 10 = 490 mm`!), and Euro roller (`505 mm`).
4. **Matched 1-Strip Doors (`1191 × 496 mm`) + 4 Removable Shelves + Full-Width Penthouse (`C4`):** Keeps the exact v2 ergonomic vertical elevation (`y = 100..803 mm` toddler drawer zone, `1191 mm` matched-grain doors, `968 × 320 mm` top penthouse), with **4 removable upper shelves (`S1 = 474 × 465 mm`, 2 per bay → 6 tall `268 mm` cubbies)** on `16× Ø5 mm` anti-tip locking pins.

| Parameter | Locked Value (mm) | Metric Ref (cm) | Notes |
|---|---:|---:|---|
| **Total Outer Height (`H`)** | **2000 mm** | 200.0 cm | 100 mm separate plinth + 1900 mm main carcass |
| **Total Outer Width (`W`)** | **1000 mm** | 100.0 cm | Two equal 476 mm internal bays separated by 16 mm center divider |
| **Carcass Side Depth (`D_int`)** | **520 mm** | 52.0 cm | Unobstructed internal clear depth for 500 mm rails (`30 mm` rear margin behind `490 mm` boxes!) |
| **Carcass Box Depth (`D_carcass`)** | **524 mm** | 52.4 cm | 520 mm carcass sides + 4 mm surface-mounted 2-piece plywood back (`B1a` + `B1b`) |
| **Overall Depth (`D_total`)** | **542 mm** | 54.2 cm | 524 mm carcass + 16 mm full-overlay doors/drawer fronts + 2 mm silicone bumpers |
| **Plinth Dimensions (`H × W × D`)** | **100 × 1000 × 470 mm** | 10 × 100 × 47.0 cm | Separate leveled base; 50 mm front toe-kick recess from carcass (68 mm behind drawer fronts) |
| **Sheet Material (Body & Drawers)** | **16 mm Birch Ply** | 1.6 cm | **4 sheets** of `2440 × 1220 mm` (`10.701 m²`, `89.9%` gross / `91.0%` usable; strict `5 mm` kerf + `5 mm` edge trim all 4 sides; identical `520 mm` primary rip on all 4 sheets; **12 lumberyard rough cuts** for Kia Sportage 2021 transport) |
| **Sheet Material (Back Panel)** | **4 mm Plywood** | 0.4 cm | **1 sheet** of `2440 × 1220 mm`, split horizontally on `C3` centerline (`y = 805 mm`) into `B1a = 703 × 996 mm` + `B1b = 1193 × 996 mm` (**2 rough cuts**, both halves lie flat in trunk), backed by 16 mm anti-tip wall nailers (`N1`, `N2`) |
| **Total Wooden Parts** | **48 parts** | — | 46 parts in 16 mm birch ply + 2 parts (`B1a`, `B1b`) in 4 mm ply (21 unique part codes) |

### Why 2-Piece 4 mm Plywood Back (`B1a` + `B1b`) + 16 mm Wall Nailers?
- **Benefits of a 4 mm back (`B1a` + `B1b`):** Saves an entire 16 mm sheet and reduces dead weight by ~20 kg. Splitting the back horizontally at the **exact centerline of fixed mid-shelf `C3` (`y = 805 mm`)** into `B1a` (`703 × 996 mm`, `y = 102..805`) and `B1b` (`1193 × 996 mm`, `y = 805..1998`) lets both halves lie **100% flat** in a 2021 Kia Sportage trunk (`≤ 122.5 × 100.5 cm`) with **zero loss of structural racking rigidity** — both halves receive `8 mm` of continuous glue + screw/staple bearing onto the `16 mm` rear edge of `C3`, and the seam is completely invisible behind `C3`!
- **Structural trade-off solved:** 4 mm plywood alone cannot safely carry anti-tip wall-anchor screws. Three **16 mm birch ply wall-anchoring nailer rails** (`N1` under top `C2`, `2 × N2` just above fixed mid-shelf `C3`) sit inside the upper door zone (`z = 504..520 mm`), carrying all wall-anchor loads with zero impact on the `520 mm` drawer zone below.

---

## 2. Coordinate System & Master Dimensional Math (v4)

All elevations, cutlists, and 3D assemblies use a single right-handed coordinate convention:
- **`x` (Width, Left → Right):** `0` (left outer face) to `1000 mm` (right outer face).
- **`y` (Height, Floor → Top):** `0` (floor) to `2000 mm` (top surface of carcass).
- **`z` (Depth, Front → Back):** `0` (front edge of carcass sides) to `520 mm` (rear edge of carcass sides) to `524 mm` (outer rear face of 4 mm split back `B1a`/`B1b`). Full-overlay doors/drawer fronts occupy `z = -18..0 mm` (2 mm bumper gap at `z = -2..0 mm`, 16 mm front at `z = -18..-2 mm`).

### Verified Dimensional Checks (v4)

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
  Upper split shelving (D2):   y =  813 .. 1648  (835 mm clear, 4 removable S1 shelves)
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

DEPTH CHECK (z = -18..524 mm):
  Overlay fronts + bumpers:    z =  -18 ..    0  ( 18 mm)
  Carcass internal depth:      z =    0 ..  520  (520 mm = D_int)
  4 mm surface-mounted back:   z =  520 ..  524  (  4 mm)
  Total footprint depth:       18 + 520 + 4 = 542 mm ✓
  Drawer box (490 mm outer):   z =    0 ..  490  → 30 mm clear behind box inside 520 mm D_int ✓
  Plinth (470 mm outer):       z =   50 ..  520  → 50 mm toe-kick recess behind carcass front ✓
```

---

## 3. Ergonomics & Storage Zoning (3-Year-Old + Family Storage)

An average 3-year-old is **95–100 cm tall** with comfortable eye level around **85–90 cm**. Combining full **`200 × 100 cm`** height/width with a sleek **`54.2 cm`** overall depth makes v4 the ideal living-room or kids'-room proportion:

| Zone | Elevation (`y`) | Configuration | Clear Internal Size (each bay/drawer) | Ergonomic Rationale & Suggested Contents |
|---|---:|---|---|---|
| **Plinth / Toe-Kick** | `0..100 mm` | Recessed 16 mm base (`50 mm` toe recess) | — | Clears floor dust/mops, provides toe clearance, allows independent floor leveling before setting the carcass on top. |
| **Kid Zone — Tier 1 (Bottom Drawers, ×2)** | `100..470 mm` (box `136..416`) | 2 split full-extension drawers (`DF1`, `DS1`) | `418 W × 458 L × 264 H mm` (**50.5 L** each; **`9.89 kg`** empty) | **Lowest center of gravity & 1.1 kg lighter than v2:** holds heavy Duplo/Lego bins, wooden blocks, Brio train tracks, and vehicles. Fits IKEA Trofast (`420 × 300 mm` rotated `300 × 420`) and tall toy tubs easily! |
| **Kid Zone — Tier 2 (Upper Kid Drawers, ×2)** | `473..803 mm` (box `493..743`) | 2 split full-extension drawers (`DF2`, `DS2`) | `418 W × 458 L × 234 H mm` (**44.8 L** each; **`9.06 kg`** empty) | Top drawer box rim sits at **`74.3 cm`** — well below a 3-year-old's eye level so they can see straight inside without climbing! Fits **every standard board game (`270×270`, `300×300`, `400×270`, `400×300 mm`) flat** with generous finger clearance (stack 4–5 games vertically!), plus wooden puzzles, Magna-Tiles, Play-Doh, and art trays. |
| **Upper Zone — Split Removable Shelving (×6 cubbies)** | `813..1648 mm` (behind `DR1` doors) | 2 bays (`476 W × 835 H`), **4 removable shelves** (`S1`, 2 per bay) on `16× Ø5 mm` anti-tip locking pins | `476 W × 465 D mm` shelf; default equal spacing at `y = 1081, 1365 mm` → **3 tall cubbies/bay (`268 / 268 / 267 mm` clear H)** | **Bright, accessible `46.5 cm` depth** (small items don't vanish into the back!) with generous `268 mm` tall cubbies for upright binders, tall game boxes, books, and baskets — every shelf is tool-free removable/adjustable in 32 mm increments! (Optional hidden magnetic child lock on `DR1`.) |
| **Upper Zone — Top Penthouse Bay (Full Width)** | `1664..1984 mm` (behind `DR1` doors) | 1 full-width bay above fixed shelf `C4` | `968 W × 520 D × 320 H mm` (`504 D` clear of `N1`) | **Unobstructed ~97 cm wide adult-only storage** completely out of toddler reach for wrapping paper rolls, oversized game boards, seasonal decor, and wide storage totes. |

### Why `450 × 490 mm` Split Drawers Are Ideal for a 3-Year-Old
1. **Compact Anti-Rack Proportions (`0.92 : 1` Width-to-Depth Ratio):** Narrower than deep (`<1 : 1`), so one-handed off-center toddler pulls glide smoothly without binding on 500 mm slides.
2. **Lighter Pull Mass (`9.06–9.89 kg` Empty):** Over `1 kg` lighter than v2's 600 mm drawers (`10.09–10.99 kg`), keeping loaded weight (`~16–23 kg`) at just `40–55%` of standard `35–45 kg` 500 mm slide ratings.
3. **Continuous Mid-Shelf Support:** Keeping lower center divider `D1` supports fixed mid-shelf `C3` at midpoint (`x = 492..508 mm`) — zero sag under the upper bays.

---

## 4. Structural Engineering for 16 mm Birch Plywood

### 4.1 Fixed vs. Removable Shelves & Sag Prevention
With multi-ply Baltic/Finnish birch plywood (`t = 16 mm`, $E \approx 8{,}500\text{ MPa}$, density `700 kg/m³`):

- **Fixed Structural Shelves (4 panels):**
  1. **`C2` Bottom (`y = 100..116`)** & **`C2` Top (`y = 1984..2000`)** — primary box diaphragms.
  2. **`C3` Fixed Mid-Shelf (`y = 797..813`)** — separates lower drawer zone from upper doors, supported at midpoint (`x = 492..508 mm`) by lower center divider `D1`.
  3. **`C4` Fixed Upper-Top Shelf (`y = 1648..1664`)** — rests continuously on upper center divider `D2`, turning the `968 mm` span into two continuous `476 mm` spans (**zero sag**) while creating the full-width `968 × 320 mm` penthouse bay above.
- **4 Removable Upper Shelves (`S1 = 474 × 465 mm`):**
  - Deflection at `15 kg` load: **`0.15 mm`** immediate (`~0.25 mm` creep).
  - Deflection even under a heavy **`30 kg`** single-bay load of hardcover books: **`0.30 mm`** immediate (**`~0.51 mm`** long-term creep — well below the `L/360 = 1.32 mm` limit!). Zero front cleats required.
  - Supported on **`16× Ø5 mm` anti-tip locking shelf pins** (spring-clip supports for 16 mm ply) so shelves cannot tip out accidentally.
- **Drawer Bottoms (`DM1 = 458 × 418 × 16 mm` inset):** Nearly square (`1.10 : 1` aspect ratio) and glued/screwed on all four edges → deflection is **`0.07 mm`** (`0.11 mm` creep) under `25 kg` uniform load and **`0.15 mm`** (`0.26 mm` creep) under a `20 kg` concentrated point load — zero dadoes or under-bottom battens required.

### 4.2 DIY-Friendly Joinery Specification (Zero Dadoes / Zero Rabbets Required)
Every structural joint is a **square 90° butt joint** buildable with wood glue + screws (user already owns wood glue and screws; lacquer & edge banding are skipped for a clean raw-birch finish):

| Joint | Connection Method | Fastener & Spacing | Notes |
|---|---|---|---|
| **Outer Carcass (`C1` to `C2`, `C3`, `C4`)** | PVA wood glue (D3) + **Ø4.5×50 mm wood screws** or **Ø5×50 mm Confirmat screws** (pre-drilled & countersunk; *alternative:* pocket screws/dowels for hidden exterior sides) | 4–5 screws per 520 mm joint (~115 mm spacing, ≥50 mm from edges) | Verify carcass diagonals equal within ≤1 mm before driving screws. |
| **Center Dividers (`D1`, `D2`)** | Glue + screws vertically through `C2` (bottom), `C3` (mid-shelf), and `C4` (upper-top shelf) into ends of `D1` (`681 mm`) and `D2` (`835 mm`) | 4 screws per end (~120 mm spacing) | Keep `D1` and `D2` strictly coplanar at `x = 492..508 mm` directly over center plinth stretcher `P2`. |
| **Wall Nailers (`N1`, `N2`)** | Glue + screws through outer sides `C1` (and `D2` for `N2`) into nailer ends, plus through `C2` into `N1` and `C3` into `N2` | 2 screws/end + 3 screws along top/bottom edge | Mount **strictly flush** with rear face (`z = 504..520 mm`) so `B1b` lies flat across them. |
| **4 mm Split Back Panel (`B1a`, `B1b`)** | PVA glue + **Ø3.5×20 mm washer-head/pan-head screws** (or 18-gauge narrow-crown staples + glue) into rear face of `C1`, `C2`, `C3`, `C4`, `D1`, `D2`, `N1`, `N2` | Every 120–150 mm along perimeter and every 150 mm along `C3` (both halves!), `C4`, `D1`, `D2`, `N1`, `N2` | Cut two halves: **`B1a = 703 × 996 mm`** (`y = 102..805`) and **`B1b = 1193 × 996 mm`** (`y = 805..1998`; `703 + 1193 = 1896 mm`, inset 2 mm from all 4 outer carcass edges). The horizontal butt seam lands squarely on the **`C3` centerline (`y = 805 mm`)**, giving `8 mm` of solid glue + fastener bearing per half on the `16 mm` rear edge of `C3` (stagger fasteners slightly along `y = 801` for `B1a` and `y = 809` for `B1b`). Check diagonals square before fastening `B1a`/`B1b`! *(Optional hidden-edge rabbet: cut a `4 × 8 mm` rear rabbet on inside rear edges of `C1`/`C2`, increase **only outer panels `C1` and `C2`** depth from `520` to `524 mm` while keeping internal panels **`C3`, `C4`, `D1`, `D2` at `520 mm`** [flush with rabbet shoulder at `z = 520`] and `N1`/`N2` at `z = 504..520`, and cut `B1a = 697 × 982 mm` + `B1b = 1185 × 982 mm` [`697 + 1185 = 1882 mm` meeting at `y = 805 mm`] — `524 + 5 + 524 = 1053 ≤ 1210 mm` easily stays on 4 sheets!)* |
| **Plinth Box (`P1`, `P2`)** | Glue + Ø4.5×50 mm screws through `P1` front/back (`1000 mm`) into ends of the 3 `P2` stretchers (`438 mm`: L `x=0..16`, R `x=984..1000`, Center `x=492..508`) | 2–3 screws per corner/T-joint | Level plinth on floor first, then set carcass on top and screw down through `C2` bottom panel into `P1`/`P2` (6–8 × Ø4.5×35 mm screws, hidden under bottom drawers). |
| **Drawer Boxes (`DS`, `DB`, `DM1`)** | 1. Butt-joint `DS` (`490 mm`) overlapping ends of `DB` (`418 mm`) with glue + Ø4×40 mm countersunk screws.<br>2. Inset `DM1` (`458 × 418 mm`) between all 4 walls, **flush with bottom edge** (default side-mount slides), glue + Ø4×40 mm screws horizontally through all 4 walls (3 per side, 2 per end). | Countersink all screw heads 0.5 mm below outer `DS` face so they never foul drawer slides! | *If using concealed undermount slides:* mount `DM1` **13 mm up** from bottom edge of `DS`/`DB` (see Section 7). |
| **Drawer Fronts (`DF1`, `DF2`) to Boxes** | Attached from inside `DB` sub-front with 4 × Ø4×30 mm washer-head screws through oversized 6 mm adjustment holes (aligned with double-sided tape + 3 mm spacers) | 4 screws per drawer front | Allows ±2 mm fine alignment in all directions before tightening. |

### 4.3 Mandatory Anti-Tip Wall Anchoring & 3-Year-Old Safety
> **CRITICAL SAFETY REQUIREMENT:** A 200 cm tall cabinet with 500 mm full-extension drawers presents a **severe tip-over hazard** around a 3-year-old if left unanchored (especially at `52.4 cm` carcass depth, which has a slightly shorter tipping lever arm than `62.4 cm`!). **Anchor to the wall BEFORE loading or use.**

1. **Primary Wall Anchors (Through `N1` Top Nailer, `y = 1904..1984 mm`):** Drive at least **2** (ideally 3) heavy-duty anchors through `N1` + `B1b` into wall studs (**Ø6×80 mm structural screws** + fender washers) or masonry/concrete (**Fischer DuoPower 8×65 mm** plugs + Ø6×80 mm screws).
2. **Secondary Wall Anchors (Through `N2` Mid Nailers, `y = 813..883 mm`):** Drive **1 anchor per bay** (2 total) through left & right `N2` + `B1b` into studs or masonry.
3. **Baseboard / Skirting Board Clearance:** Either notch the rear bottom corners of `P2` **and shift the rear plinth rail `P1` forward by the baseboard thickness** so the carcass sits flush against the wall above the baseboard, **OR** place solid timber spacer blocks of exact baseboard thickness behind `N1` and `N2` before tightening wall anchors.
4. **Child-Safe Detailing:** Sand/chamfer all exposed raw birch plywood edges & corners to a **2–3 mm radius**, use soft-close hinges (`3/door` for `6.62 kg` doors) + soft-close slides + 4 mm center gap, install rounded toddler-safe pulls on drawers and high adult pulls (`y = 1250–1378 mm`) + optional hidden magnetic locks on upper doors, and use `16× Ø5 mm` anti-tip locking pins on all 4 `S1` shelves.

---

## 5. Door & Drawer Front Overlay Style, Reveals & Alignment (v4)

Full-overlay fronts conceal carcass tolerances (±1–2 mm) and pair directly with straight-arm 35 mm cup hinges:
- **Outer side reveals:** **2 mm** left & right (`x = 0..2`, `x = 998..1000`) → **14 mm overlay** onto `16 mm` outer sides (`C1`, exact match for 0 mm crank / 0 mm plate / `TB = 3 mm` cup hinges).
- **Center vertical gap:** **4 mm** (`x = 498..502`) → **6 mm overlay** onto `16 mm` center divider (`D1`/`D2`) on each side.
- **Horizontal reveals:** **3 mm** between `DF1` and `DF2`, **4 mm** between `DF2` and `DR1` (6 mm overlay each onto `C3`), and **2 mm** top reveal below `y = 2000 mm` (14 mm overlay on `C2`).

### Asymmetric Drawer-Front Overhang Reference (Horizontal)
Each `496 mm` drawer front overhangs its `450 mm` drawer box **asymmetrically**:

| Edge | Calculation | Overhang Beyond `450 mm` Drawer Box |
|---|---|---:|
| **Outer Side (towards `C1`)** | `14 mm` (overlay on `C1`) + `13 mm` (slide gap) | **27 mm** |
| **Center Side (towards `D1`)** | `6 mm` (overlay on `D1`) + `13 mm` (slide gap) | **19 mm** |
| **Width Check** | `27 + 450 + 19` | **496 mm ✓** |

### Drawer Vertical Envelope & Front Overhang Reference (`y = 116..797 mm`, `681 mm` clear)

| Tier | Front (`DF`) Span (`y`) | Box (`DS`) Height | Box Mounted Span (`y`) | Slide Centerline (`y` / `Δy` above `C2`) | Clear Inner Height | Empty Weight (Incl. Front) | Bottom / Top Front Overhang | Clear Space Above Box |
|---|---|---:|---|---|---:|---:|---|---|
| **Tier 1 (Bottom, ×2)** | `100..470 mm` (`370 mm`) | `280 mm` | `136..416 mm` | `y = 276 mm` (`Δy = 160 mm`) | `264 mm` (`50.5 L`) | `9.89 kg` | `36 mm` bot / `54 mm` top | `77 mm` below Tier 2 box (`57 mm` below `DF2`) |
| **Tier 2 (Upper Kid, ×2)** | `473..803 mm` (`330 mm`) | `250 mm` | `493..743 mm` | `y = 618 mm` (`Δy = 502 mm`) | `234 mm` (`44.8 L`) | `9.06 kg` | `20 mm` bot / `60 mm` top | **`54 mm`** below fixed mid-shelf `C3` |

### Default Removable Shelf Elevations (`y = 813..1648 mm`, `835 mm` clear, 2 shelves/bay)
- **Shelf 1 (`S1` lower row):** `y = 1081..1097 mm` (Cubby 1: `813..1081` = **`268 mm`** clear; well above mid wall nailer `N2` at `y = 813..883`, and `S1` ends at `z = 485 mm` vs `N2` at `z = 504..520` so it clears `N2` by `19 mm` at any pin height).
- **Shelf 2 (`S1` upper row):** `y = 1365..1381 mm` (Cubby 2: `1097..1365` = **`268 mm`** clear; Cubby 3: `1381..1648` = **`267 mm`** clear).
- Anti-clash middle door hinge sits at `y = 1580 mm` (`68 mm` center-to-bottom / `42 mm` plate-edge clearance below `C4` bottom `1648`, and `199 mm` above Shelf 2 top `1381`, completely clear of both default shelves!).

### Grain Direction Standard
- **Vertical grain (along height):** Outer sides (`C1`), upper doors (`DR1`, cut end-to-end from the same rip strip `2 × 1191 + 5 = 2387 ≤ 2430 mm` for continuous matched vertical grain!), center dividers (`D1`, `D2`), split back panels (`B1a`, `B1b`).
- **Horizontal grain (along width):** Paired drawer fronts (`DF1`, `DF2`) and plinth front/back (`P1`).
- **Span-direction grain (maximum bending stiffness):** `C2`, `C3`, `C4`, `S1`, `N1`, `N2`, and drawer box parts (`DS` along 490 mm, `DB` along 418 mm, `DM1` along 458 mm).

---

## 6. Master Bill of Wooden Parts — v4 (48 Parts Total, 21 Codes)

> **Convention:** `L × W` lists **Length along plywood grain first**, then **Width across grain**, matching `03-cutlist-and-nesting.md` and `optimize_cutlist.py`. *(Edge banding & lacquer are skipped per user preference; birch multi-ply edges simply get a 2–3 mm sanded chamfer.)*

### A. Main Carcass, Dividers, Removable Shelves & Wall Nailers — 16 mm Birch Plywood (15 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `C1` | Outer Side Panels (L & R) | 2 | 16 | 1900 | 520 | `x = 0..16`, `984..1000`; `y = 100..2000`; `z = 0..520` | 1× Long (front) |
| `C2` | Top & Bottom Panels | 2 | 16 | 968 | 520 | `x = 16..984`; `y = 100..116` & `1984..2000`; `z = 0..520` | 1× Long (front) |
| `C3` | Fixed Horizontal Mid-Shelf | 1 | 16 | 968 | 520 | `x = 16..984`; `y = 797..813`; `z = 0..520` | 1× Long (front) |
| `C4` | Fixed Upper-Top Shelf | 1 | 16 | 968 | 520 | `x = 16..984`; `y = 1648..1664`; supported at center by `D2` | 1× Long (front) |
| `D1` | Lower Center Vertical Divider | 1 | 16 | 681 | 520 | `x = 492..508`; `y = 116..797`; splits drawer zone into 2×476 mm bays | 1× Long (front) |
| `D2` | Upper Center Vertical Divider | 1 | 16 | 835 | 520 | `x = 492..508`; `y = 813..1648`; supports `C4` at midpoint | 1× Long (front) |
| `S1` | Removable Upper Shelves | 4 | 16 | 474 | 465 | **2 per upper bay (4 total)** on `16× Ø5 mm` anti-tip locking pins (`z = 20..485`) | 1× Long (front) |
| `N1` | Top Wall-Anchoring Nailer | 1 | 16 | 968 | 80 | `x = 16..984`; `y = 1904..1984`; `z = 504..520` (flush at rear) | None (interior rear) |
| `N2` | Mid Wall-Anchoring Nailers | 2 | 16 | 476 | 70 | Left & right upper bays; `y = 813..883`; `z = 504..520` | None (interior rear) |

### B. Separate Recessed Plinth / Toe-Kick Base — 16 mm Birch Plywood (5 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `P1` | Plinth Front & Back Rails | 2 | 16 | 1000 | 100 | `y = 0..100`; front at `z = 50..66`, back at `z = 504..520` | None (front face visible) |
| `P2` | Plinth Side & Center Stretchers | 3 | 16 | 438 | 100 | `y = 0..100`; `z = 66..504`; L (`x=0..16`), R (`x=984..1000`), Center (`x=492..508` under `D1`) | None (captured between `P1`) |

### C. Full-Overlay Doors & Drawer Fronts — 16 mm Birch Plywood (6 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `DR1` | Upper Full-Overlay Doors (L & R) | 2 | 16 | 1191 | 496 | `y = 807..1998`; `x = 2..498` & `502..998` (**vertical grain**, 1-strip matched pair; ~`6.62 kg` each) | All 4 edges |
| `DF1` | Tier 1 (Bottom) Drawer Fronts | 2 | 16 | 496 | 370 | `y = 100..470`; **horizontal grain** across pair | All 4 edges |
| `DF2` | Tier 2 (Upper Kid) Drawer Fronts | 2 | 16 | 496 | 330 | `y = 473..803`; **horizontal grain** across pair | All 4 edges |

### D. Drawer Boxes (4 Split Drawers, `450 × 490 mm` Outer) — 16 mm Birch Plywood (20 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `DS1` | Tier 1 (Bottom) Drawer Sides | 4 | 16 | 490 | 280 | 2 drawers × 2 sides; full outer length for 500 mm slides | 1× Long (top rim) |
| `DB1` | Tier 1 (Bottom) Sub-Fronts & Backs | 4 | 16 | 418 | 280 | Captured between `DS1` (`450 - 32 = 418`) | 1× Long (top rim) |
| `DS2` | Tier 2 (Upper Kid) Drawer Sides | 4 | 16 | 490 | 250 | 2 drawers × 2 sides; full outer length for 500 mm slides | 1× Long (top rim) |
| `DB2` | Tier 2 (Upper Kid) Sub-Fronts & Backs | 4 | 16 | 418 | 250 | Captured between `DS2` | 1× Long (top rim) |
| `DM1` | Drawer Bottoms (Inset 16 mm) | 4 | 16 | 458 | 418 | 1 per drawer; captured between `DS` & `DB` (`490 - 32 = 458`) | None |

### E. 2-Piece Split Back Panel — 4 mm Plywood (2 Parts)

| Code | Part Name | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `B1a` | Lower Back Panel (4 mm Split) | 1 | 4 | 703 | 996 | `x = 2..998`; `y = 102..805`; `z = 520..524` (top seam lands on `C3` centerline `y = 805 mm`, `8 mm` bearing) | None |
| `B1b` | Upper Back Panel (4 mm Split) | 1 | 4 | 1193 | 996 | `x = 2..998`; `y = 805..1998`; `z = 520..524` (`703 + 1193 = 1896 mm`; bottom seam lands on `C3` centerline `y = 805 mm`, `8 mm` bearing) | None |

**Part Count Audit (v4):** `15 (A) + 5 (B) + 6 (C) + 20 (D)` = **46 parts in 16 mm birch ply** (`10.701 m²`) + `2 (E)` = **48 total wooden parts** (`21` unique part codes).

### 6.1 Transport & Lumberyard 14-Cut Rough-Breakdown Summary (2021 Kia Sportage)
To avoid hauling full `244 × 122 cm` sheets (and to pay for only **2–3 straight rough cuts per sheet** at the lumberyard before doing precision finish cuts at home), the v4 sheet nesting and `B1a`/`B1b` split back are specifically engineered for a **2021 Kia Sportage (rear seats folded)**:
- **14 straight rough cuts total** (`3` cuts each on `16 mm` Sheets 1–4 + `2` cuts on `4 mm` Sheet 5; exact coordinates in `03-cutlist-and-nesting.md` and `sheet-layouts.svg`).
- **100% flat behind front seats:** `13 × 16 mm` chunks + `2 × 4 mm` back halves (`B1a`/`B1b`) are all strictly **`≤ 154.5 × 100.5 cm`** (max single-stack height **`21.6 cm`** vs. `73 cm` tailgate clearance).
- **Passenger side only (`4.8 cm` thick stack):** Just **3 narrow strips** from Sheet 1 (`2 × 193 × 53 cm` for `C1` outer sides + `1 × 193 × 15 cm` for `N1/N2/P2`) slide cleanly forward on the front passenger side with zero driver interference.

---

## 7. Parametric Adjustment Notes (Final 4 Quick Checks on Your 500 mm Rails)

Because v4 uses `D_int = 520 mm`, `DS = 490 mm` (`30 mm` rear margin), and `20 mm` bottom / `54–77 mm` top clearance, **ALL three standard 500 mm rail families fit without touching the outer cabinet (`2000 × 1000 × 524 mm`), doors, or drawer fronts!** Only verify the remaining 4 quick items on your 50 cm rails (pair count = 4 pairs, rail type, side thickness, soft-close — see `02-hardware-and-mechanisms.md`):

### 7.1 Adjusting for Exact 500 mm Drawer Rail Family (`W_bay = 476 mm` locked)

| If Your Existing 500 mm Rails Are... | Side Deduction (`2 × c`) | Drawer Box Outer Width (`W_box`) | Updated `DB1/DB2` Length (`W_box - 32`) | Updated `DM1` Size (`L_inner × W_inner`) | Drawer Box Length (`DS`) & Assembly Change | Carcass / Front Change? |
|---|---:|---:|---:|---|---|---|
| **45 mm Side-Mount Ball-Bearing (500 mm NL) — *Baseline*** | `26 mm` (13/side) | **450 mm** | **418 mm** | **`458 × 418 mm`** | `490 mm` (`30 mm` rear room); `DM1` flush at bottom | **None** |
| **Concealed Undermount (Blum Tandem/Movento 560H/760H or Hettich Quadro, 500 mm NL)** | `10 mm` *(for 16 mm sides)* | **466 mm** *(verify spec sheet!)* | **434 mm** | **`458 × 434 mm`** | **`490 mm` exact factory length (`NL − 10`)!** Mount `DM1` **13 mm recessed up**; notch rear `DB` per rail template | **None** *(re-run `optimize_cutlist.py` to confirm `434 mm` widths fit 4 sheets)* |
| **Euro Bottom-Mount Epoxy Roller Slides (500 mm NL)** | `25 mm` (12.5/side) | **451 mm** *(or keep 450 mm)* | **419 mm** *(or 418 mm)* | **`458 × 419 mm`** | `490 mm` works cleanly; `54 mm` top clearance easily handles tilt-in! | **None** |

### 7.2 Snapshot Comparison: v4 vs. v3 vs. v2 vs. v1

| Snapshot | Outer `H × W × D_carc` (`D_int`) | Rails | Drawers | Remov. `S1` | Sheet Stock (`16 mm + 4 mm`) | Wood Cost (incl. 18% VAT) | Best For |
|---|---|---|---|---|---|---:|---|
| **v4 (Default)** | **`2000 × 1000 × 524`** (`520`) | **500 mm** *(owned)* | **4 split** (`280/250`) | **4** (`268 mm` cubbies) | **4 + 1 = 5 sheets** (`2440×1220`, **`5 mm` trim all 4 sides!**) | **`968 ₪`** | **Best overall match:** full `200 × 100 cm` size, lowest wood cost (`4+1` sheets), `5 mm` trim margin, `30 mm` rear rail room, sleek `54.2 cm` depth! |
| **v3** | `1900 × 900 × 609` (`605`) | 600 mm | 4 split (`220/200`) | 4 (`268 mm` cubbies) | 4 + 1 = 5 sheets (`2440×1220`, `0 mm` width trim) | `968 ₪` | Compact 4-sheet build if rails were 600 mm. |
| **v2** | `2000 × 1000 × 624` (`620`) | 600 mm | 4 split (`280/250`) | **6** (`197 mm` cubbies) | 5 + 1 = 6 sheets (`2400×1200`, `5 mm` trim) | `1,180 ₪` | Full 2×1 m + extra 10 cm depth & 6 shelves if rails were 600 mm. |
| **v1** | `2000 × 1000 × 624` (`620`) | 600 mm | **6 split** (`240/220/180`) | 4 (`226 mm` cubbies) | 5 + 1 = 6 sheets (`2400×1200`, `5 mm` trim) | `1,180 ₪` | 6 categorized toddler drawers if 6 pairs of 600 mm rails were owned. |
