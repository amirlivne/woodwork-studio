# 01 — Cabinet Architecture, Ergonomics & Structural Specification (v4 — 500 mm Rails / Full 200 × 100 cm on 4 Sheets)

**Project:** Family & Toddler Storage Cabinet — **v4** (`2000 × 1000 × 524 mm` Carcass / `542 mm` Overall excl. pulls)  
**Configuration:** **4 Split Drawers (2 per side, for existing 500 × 13 mm side-mount rails)** + **2 Full-Overlay Doors (`1191 mm`)** + **4 Removable Upper Shelves (`S1`)** + **Fixed Upper-Top Penthouse (`C4`)**  
**Primary Material:** 16 mm Birch Plywood (real thickness typically `15.5–15.8 mm`; **actual `2440 × 1220 mm` sheets — 4 sheets**, budgeted for **`6.0 mm` per cut on ALL cuts** [`3 mm` blade + `3 mm` safety] + `5 mm` factory-edge trim → `2430 × 1210 mm` usable; `180 ₪` ex-VAT / `212.4 ₪` incl. 18% VAT per sheet)  
**Back Panel Material:** 4 mm Birch Plywood (**`2440 × 1220 mm` sheet — 1 sheet**, 2-piece horizontal split `B1a`/`B1b` meeting at `C3` top face `y = 813 mm` for effortless handling & assembly — or optional 1-piece `1896 × 996 mm` with delivery; `100 ₪` ex-VAT / `118 ₪` incl. 18% VAT)  
**Total Wood Budget:** **5 sheets total** (`820 ₪` ex-VAT / **`968 ₪`** incl. 18% VAT — full `200 × 100 cm` footprint on 4 sheets of 16 mm ply + 1 sheet of 4 mm back, **`0 ₪`** for new slides!)  
**Status:** LOCKED FINAL SPECIFICATION v4 (Pre-Build Audit Revision; stored independently in `birch-cabinet-plan-v4/` alongside untouched v1, v2 & v3; synced with `02-hardware-and-mechanisms.md`, `03-cutlist-and-nesting.md`, `04-verification-and-assembly.md`, and `woodwork-studio/projects/birch-toy-cabinet-v4/`)

---

## 1. Executive Summary & Locked Master Dimensions (v4)

Built around the user's **existing `500 mm` × `13 mm/side` side-mount drawer rails** (4 pairs), version 4 delivers the **full `200 × 100 cm` cabinet footprint** on **4 sheets of `16 mm` birch plywood + 1 sheet of `4 mm` back plywood (5 sheets total)** with generous `6.0 mm` kerf+safety cut allowance and a **Unified Carcass-First, Zero-`244 cm` Sequential 8-Cut Layout** (`8 cuts/sheet` × 4 @ Egoz Wood + `100 ₪` delivery) that delivers **15 critical panels 100% finished** and leaves **zero `244 cm` strips** (`max non-C1 strip ≤ 150.6 cm`):

1. **Full `2000 × 1000 mm` Size on 4 Sheets of `16 mm` Ply:** At `D_int = 520 mm`, **two `520 mm` carcass strips fit side-by-side** on `2440 × 1220 mm` sheets with `5 mm` factory-edge trim on all 4 edges (`520 + 6 + 520 = 1046 mm ≤ 1210 mm` usable, leaving a companion strip for wall nailers and plinth rails/braces). Net 16 mm wood area is **`10.696 m²`** (`89.8%` gross / `90.9%` usable across 4 sheets).
2. **Classic Kids'-Room / Living-Room Depth (`54.2 cm` excl. pulls):** Projects **10 cm less** into the room than 60 cm-rail versions, keeps upper shelves bright and accessible (`465 mm` deep), and trims drawer empty weight to **`9.05–9.88 kg`**.
3. **Generous 500 mm Rail Margin (`30–32 mm` behind `490 mm` box):** `D_int = 520 mm` fits standard `500 mm` side-mount rails (`505–515 mm`), concealed undermount (`Blum Tandem/Movento 500 mm = 503–513 mm`, `NL − 10 = 490 mm`), and Euro roller (`505 mm`). *(Because `490 mm` boxes are `10 mm` shorter than `500 mm` side-mount rails, verify the rail's hole pattern before cutting `DS` so rear screws sit `≥15 mm` from the rear box edge.)*
4. **Matched 1-Strip Doors (`1191 × 496 mm`) + 4 Removable Shelves + Full-Width Penthouse (`C4`):** Keeps the ergonomic toddler drawer zone (`y = 100..803 mm`), `1191 mm` matched-grain doors (`2 × 1191 + 6 = 2388 mm ≤ 2430 mm`), **4 removable upper shelves (`S1 = 473 × 465 mm` nominal, cut last to measured bay)** on the 32 mm pin grid (`y = 1091, 1379 mm`), and the full-width `968 × 320 mm` top penthouse.

| Parameter | Locked Value (mm) | Metric Ref (cm) | Notes |
|---|---:|---:|---|
| **Total Outer Height (`H`)** | **2000 mm** | 200.0 cm | 100 mm separate plinth + 1900 mm main carcass |
| **Total Outer Width (`W`)** | **1000 mm** | 100.0 cm | Nominal at `16.0 mm` ply (`~999.2 mm` at `15.6 mm` real ply); two equal `476 mm` nominal bays |
| **Carcass Side Depth (`D_int`)** | **520 mm** | 52.0 cm | Unobstructed internal clear depth for `500 mm` rails (`30–32 mm` rear margin behind `490 mm` box / `~20 mm` behind `500 mm` rail) |
| **Carcass Box Depth (`D_carcass`)** | **524 mm** | 52.4 cm | 520 mm carcass sides + 4 mm surface-mounted 2-piece plywood back (`B1a` + `B1b`) |
| **Overall Depth (`D_total`)** | **542 mm** *(excl. pulls)* | 54.2 cm | 524 mm carcass + 16 mm overlay fronts + 2 mm front setback/bumper clearance (pulls add `~22–26 mm` projection) |
| **Plinth Dimensions (`H × W × D`)** | **100 × 1000 × 470 mm** | 10 × 100 × 47.0 cm | Separate leveled base; 50 mm front toe-kick recess from carcass (68 mm behind fronts) |
| **Sheet Material (Body & Drawers)** | **16 mm Birch Ply** | 1.6 cm | **4 sheets** of `2440 × 1220 mm` (`10.696 m²`, `89.8%` gross / `90.9%` usable; **`6.0 mm` allowance on ALL cuts**, `≥+12 mm` X / `≥+21 mm` Y spare on all 4 sheets; **Unified Carcass-First 32-cut plan**: `8` sequential cuts/sheet @ `80 ₪/sheet` + `100 ₪` delivery → **15 parts finished**, **0 `244 cm` strips**, `max non-C1 = 150.6 cm`!) |
| **Sheet Material (Back Panel)** | **4 mm Birch Ply** | 0.4 cm | **1 sheet** of `2440 × 1220 mm`, split horizontally at `C3` top face (`y = 813 mm`) into **`B1a = 711 × 996 mm`** + **`B1b = 1185 × 996 mm`** (**2 cuts**; with delivery, 1-piece `1896 × 996 mm` also works), backed by 16 mm anti-tip wall nailers (`N1`, `N2`) |
| **Total Wooden Parts** | **48 parts** | — | 46 parts in 16 mm birch ply + 2 parts (`B1a`, `B1b`) in 4 mm ply (21 unique part codes) |

### Why 2-Piece 4 mm Plywood Back (`B1a` + `B1b` Seam at `y = 813 mm`) + 16 mm Wall Nailers?
- **Strong bearing with zero edge-splitting:** Placing the horizontal back seam squarely on the **top face of fixed mid-shelf `C3` (`y = 813 mm`)** gives `B1a` (`711 × 996 mm`, `y = 102..813`) the **full `16 mm` rear edge of `C3`** to screw into cleanly along `C3`'s centerline (`y ≈ 805 mm`), while `B1b` (`1185 × 996 mm`, `y = 813..1998`) fastens directly into the **`70 mm` tall `N2` mid wall nailers (`y ≈ 845 mm`)** and `D2` right above `C3`! Neither panel ever risks splitting a 4 mm edge or `C3`'s laminate. *(Cut `B1a` to the measured height `C3_top − 102` on the assembled carcass to account for real `15.5–15.8 mm` plywood.)*
- **Easy solo handling & weight savings:** Saves a full 16 mm sheet and ~20 kg dead weight; the two smaller halves (`B1a` + `B1b`) are much easier for one person to square and fasten than a floppy 1.9 m sheet *(and with Egoz Wood delivery, keeping a single `1896 × 996 mm` back panel is also an option if preferred)*.
- **Anti-tip wall anchoring:** Because 4 mm ply alone cannot carry wall-anchor tension, three **16 mm birch ply wall-anchoring nailer rails** (`N1` under top `C2`, `2 × N2` above `C3`) sit inside the upper door zone (`z = 504..520 mm`), leaving the lower `520 mm` drawer depth 100% unobstructed.

---

## 2. Coordinate System & Master Dimensional Math (v4)

All elevations, cutlists, and 3D assemblies use a single right-handed coordinate convention (nominal `t = 16.0 mm`; see real-thickness `15.5–15.8 mm` build notes in Sections 4.2 & 6):
- **`x` (Width, Left → Right):** `0` (left outer face) to `1000 mm` (right outer face).
- **`y` (Height, Floor → Top):** `0` (floor) to `2000 mm` (top surface of carcass).
- **`z` (Depth, Front → Back):** `0` (front edge of carcass sides) to `520 mm` (rear edge of carcass sides) to `524 mm` (outer rear face of 4 mm split back `B1a`/`B1b`). Full-overlay doors/drawer fronts occupy `z = -18..0 mm` (2 mm setback/bumper clearance at `z = -2..0 mm`, 16 mm front at `z = -18..-2 mm`; pulls project forward to `~z = -40..-44 mm`).

### Verified Nominal Dimensional Checks (v4, at `t = 16.0 mm`)

```text
WIDTH CHECK (x = 0..1000 mm):
  Carcass structure:  16 (C1 L) + 476 (Left Bay) + 16 (D1/D2) + 476 (Right Bay) + 16 (C1 R) = 1000 mm ✓
  Full-width panels:  1000 - 2×16 = 968 mm (C2, C3, C4, N1)                                 =  968 mm ✓
  Front elevation:    2 (L rev) + 496 (L front) + 4 (center gap) + 496 (R front) + 2 (R rev)= 1000 mm ✓
  Drawer box width:   476 (bay) - 27 (2×13.0 mm rails + 1.0 mm running clearance)
                      = 449 mm nominal outer (DB = DM1 width = 417 mm — CUT LAST to measured bay!)    ✓

HEIGHT CHECK — CARCASS STRUCTURE (y = 0..2000 mm):
  Plinth (P1/P2):              y =    0 ..  100  (100 mm)
  Bottom panel (C2):           y =  100 ..  116  ( 16 mm)
  Lower drawer zone (D1):      y =  116 ..  797  (681 mm clear)
  Fixed Mid Shelf (C3):        y =  797 ..  813  ( 16 mm)  ← B1a/B1b back seam at top face y = 813!
  Upper split shelving (D2):   y =  813 .. 1648  (835 mm clear, 4 removable S1 shelves)
  Fixed Top Shelf (C4):        y = 1648 .. 1664  ( 16 mm)
  Top penthouse bay:           y = 1664 .. 1984  (320 mm clear, full 968 mm wide)
  Top/Bot Panel — Top (C2):    y = 1984 .. 2000  ( 16 mm)
  Sum: 100 + 16 + 681 + 16 + 835 + 16 + 320 + 16 = 2000 mm ✓

HEIGHT CHECK — FRONT ELEVATION (y = 0..2000 mm):
  Recessed plinth toe-kick:    y =    0 ..  100  (100 mm)
  Bot Drawer Front (DF1):      y =  100 ..  470  (370 mm)
  Horizontal reveal:           y =  470 ..  473  (  3 mm)
  Top Drawer Front (DF2):      y =  473 ..  803  (330 mm; overlays 6 mm onto C3)
  Drawer-to-door reveal:       y =  803 ..  807  (  4 mm)
  Upper Door (DR1):            y =  807 .. 1998  (1191 mm; overlays 6 mm on C3, 14 mm on C2)
  Top reveal:                  y = 1998 .. 2000  (  2 mm)
  Sum: 100 + 370 + 3 + 330 + 4 + 1191 + 2 = 2000 mm ✓

DEPTH CHECK (z = -18..524 mm, excl. pulls):
  Overlay fronts + clearance:  z =  -18 ..    0  ( 18 mm; drawer fronts screw directly to DB sub-front)
  Carcass internal depth:      z =    0 ..  520  (520 mm = D_int)
  4 mm split back (B1a/B1b):   z =  520 ..  524  (  4 mm)
  Total footprint depth:       18 + 520 + 4 = 542 mm excl. pulls ✓
  Drawer box (490 mm outer):   z = 0..490 (or -2..488 flush behind DF w/ cabinet rail at z = 0–1 mm)
                               → 30–32 mm behind box / ~20 mm clear behind 500 mm rails inside 520 mm D_int ✓
  Plinth (470 mm outer):       z =   50 ..  520  → 50 mm toe-kick recess behind carcass front ✓
```

---

## 3. Ergonomics & Storage Zoning (3-Year-Old + Family Storage)

An average 3-year-old is **95–100 cm tall** with comfortable eye level around **85–90 cm**. Combining full **`200 × 100 cm`** height/width with a sleek **`54.2 cm`** overall depth (excl. pulls) fits living rooms and kids' rooms cleanly:

| Zone | Elevation (`y`) | Configuration | Clear Internal Size (each bay/drawer) | Ergonomic Rationale & Suggested Contents |
|---|---:|---|---|---|
| **Plinth / Toe-Kick** | `0..100 mm` | Recessed 16 mm base (`50 mm` toe recess) | — | Clears floor dust/mops, provides toe clearance, allows independent floor leveling before setting the carcass on top. |
| **Kid Zone — Tier 1 (Bottom Drawers, ×2)** | `100..470 mm` (box `136..416`) | 2 split full-extension drawers (`DF1`, `DS1`) | `417 W × 458 L × 264 H mm` (**50.4 L** each; **`9.88 kg`** empty) | **Lowest center of gravity & ~1.1 kg lighter than 60 cm drawers:** holds heavy Duplo/Lego bins, wooden blocks, Brio train tracks, and vehicles. Fits IKEA Trofast (`420 × 300 mm` rotated `300 × 420`) and tall toy tubs easily! |
| **Kid Zone — Tier 2 (Upper Kid Drawers, ×2)** | `473..803 mm` (box `493..743`) | 2 split full-extension drawers (`DF2`, `DS2`) | `417 W × 458 L × 234 H mm` (**44.7 L** each; **`9.05 kg`** empty) | Top drawer box rim sits at **`74.3 cm`** — well below a 3-year-old's eye level so they can see straight inside without climbing! Fits **every standard board game (`270×270`, `300×300`, `400×270`, `400×300 mm`) flat** with generous clearance (stack 4–5 games vertically), plus wooden puzzles, Magna-Tiles, Play-Doh, and art trays. |
| **Upper Zone — Split Removable Shelving (×6 cubbies)** | `813..1648 mm` (behind `DR1` doors) | 2 bays (`476 W × 835 H`), **4 removable shelves** (`S1`, 2 per bay) on `16× Ø5 mm` anti-tip locking pins | `473 W × 465 D mm` shelf; default 32 mm-grid positions `y = 1091, 1379 mm` → **3 tall cubbies/bay (`278 / 272 / 253 mm` clear H)** | **Bright, accessible `46.5 cm` depth** with tall cubbies for upright binders, tall game boxes, books, and baskets — every shelf is tool-free removable/adjustable in 32 mm increments! **Required hidden magnetic child locks on both `DR1` doors** keep small-part games and spare pins safely out of toddler reach. |
| **Upper Zone — Top Penthouse Bay (Full Width)** | `1664..1984 mm` (behind `DR1` doors) | 1 full-width bay above fixed shelf `C4` | `968 W × 520 D × 320 H mm` (`504 D` clear of `N1`) | **Unobstructed ~97 cm wide adult-only storage** completely out of toddler reach for wrapping paper rolls, oversized game boards, seasonal decor, and wide storage totes. |

### Why `449 × 490 mm` Split Drawers Are Ideal for a 3-Year-Old
1. **Compact Anti-Rack Proportions (`0.92 : 1` Width-to-Depth Ratio):** Narrower than deep (`<1 : 1`), so one-handed off-center toddler pulls glide smoothly without binding on 500 mm side-mount slides.
2. **Lighter Pull Mass (`9.05–9.88 kg` Empty):** Keeps loaded weight (`~16–23 kg`) at just `40–55%` of standard `35–45 kg` 500 mm slide ratings.
3. **Continuous Mid-Shelf Support:** Keeping lower center divider `D1` supports fixed mid-shelf `C3` at midpoint (`x = 492..508 mm`) — zero sag under the upper bays.

---

## 4. Structural Engineering for 16 mm Birch Plywood

### 4.1 Fixed vs. Removable Shelves & Sag Prevention
With multi-ply Baltic/Finnish birch plywood (`t = 16 mm`, $E \approx 8{,}500\text{ MPa}$, density `700 kg/m³`):

- **Fixed Structural Shelves (4 panels):**
  1. **`C2` Top/Bot Panel (`y = 100..116` & `y = 1984..2000`)** — primary box diaphragms.
  2. **`C3` Fixed Mid Shelf (`y = 797..813`)** — separates lower drawer zone from upper doors, supported at midpoint (`x = 492..508 mm`) by Lower Divider `D1`.
  3. **`C4` Fixed Top Shelf (`y = 1648..1664`)** — rests continuously on Upper Divider `D2`, turning the `968 mm` span into two continuous `476 mm` spans (**zero sag**) while creating the full-width `968 × 320 mm` penthouse bay above.
- **4 Removable Shelves (`S1 = 473 × 465 mm` nominal):**
  - Deflection at `15 kg` load: **`0.15 mm`** immediate (`~0.26 mm` creep).
  - Deflection even under a heavy **`30 kg`** single-bay load of hardcover books: **`0.30 mm`** immediate (**`~0.51 mm`** long-term creep — well below `L/360 = 1.31 mm`!). Zero front cleats required.
  - Supported on **`16× Ø5 mm` anti-tip locking shelf pins** (spoon/underside-peg locking pins preferred, or wrap-around spring-clip supports — buy pins FIRST before cutting `S1`!).
- **Drawer Bottoms (`DM1 = 458 × 417 × 16 mm` nominal inset):** Nearly square (`1.10 : 1`) and glued/screwed on all four edges → deflection is **`0.07 mm`** (`0.11 mm` creep) under `25 kg` uniform load and **`0.15 mm`** (`0.26 mm` creep) under a `20 kg` concentrated point load — zero dadoes or under-bottom battens required.

### 4.2 DIY-Friendly Joinery Specification (Zero Dadoes / Zero Rabbets Required)
Every structural joint is a **square 90° butt joint** buildable with wood glue + screws (user already owns wood glue and screws; lacquer & edge banding are skipped for a clean raw-birch finish):

| Joint | Connection Method | Fastener, Pilot & Spacing | Notes |
|---|---|---|---|
| **Outer Carcass (`C1` to `C2`, `C3`, `C4`)** | PVA wood glue (D3) + **`7 × 50 mm` Confirmat screws** (with stepped Confirmat bit) OR **`Ø4.5 × 50 mm` wood screws** (`5 mm` clearance hole in `C1` + centered `3 mm × 45 mm` pilot into ply edge, clamped) | 4–5 screws per 520 mm joint (~115 mm spacing, ≥50 mm from edges) | Verify carcass diagonals equal within ≤1 mm (`2147.1 mm` nominal) before driving screws. |
| **Center Dividers (`D1`, `D2`)** | **Two-step sequence (avoids blocked screw path at `C3`!):**<br>1. Screw `D1` bottom up through `C2` and **`D1` top DOWN through `C3` FIRST** (4 screws per end, before `D2` is placed).<br>2. Attach **`D2` bottom to `C3` using 3–4 pocket screws into `D2`'s side faces near the rear (below `y = 963` pin holes), Ø8 mm dowels, or 2 small steel angle brackets at the rear** (plus `N2` locks it at the back).<br>3. Screw `D2` top down through `C4` (4 screws). | 4 screws per screw-through end (~120 mm spacing); `3 mm` centered edge pilot | Keep `D1` and `D2` strictly coplanar at `x = 492..508 mm` directly over center Plinth Brace `P2`. |
| **Wall Nailers (`N1`, `N2`)** | - `N1`: glue + screws through `C1` (2/end) and down through `C2` (3 along top).<br>- `N2` (×2): fasten **both `N2`s up through `C3` (3 screws each, from the open back before `B1a`/`B1b`) + through outer `C1` (2 screws each) + glue** (do NOT drive screws through `D2`!). | `3 mm` centered edge pilot | Mount **strictly flush** with rear face (`z = 504..520 mm`) so `B1b` lies flat across them. |
| **4 mm Split Back (`B1a`, `B1b`)** | PVA glue + **Ø3.5×20 mm washer-head/pan-head screws** (or 18-gauge narrow-crown staples + glue) into rear face of `C1`, `C2`, `C3`, `C4`, `D1`, `D2`, `N1`, `N2` | Every 120–150 mm along perimeter and every 150 mm along `C3`, `C4`, `D1`, `D2`, `N1`, `N2` | Horizontal seam sits at **`C3` top face (`y = 813 mm`)**: **`B1a = 711 × 996 mm`** (`y = 102..813`, cut to measured `C3_top − 102`) screws cleanly along `C3`'s center (`y ≈ 805 mm`, full 16 mm bearing!); **`B1b = 1185 × 996 mm`** (`y = 813..1998`) screws directly into **`N2` (`y ≈ 845 mm`, 70 mm bearing!)** and `D2`. Check diagonals square before fastening! *(Optional hidden-edge rabbet: cut a `4 × 8 mm` rear rabbet on inside rear edges of `C1`/`C2`, grow **only outer panels `C1`/`C2`** to `524 mm` while keeping internal `C3`/`C4`/`D1`/`D2` at `520 mm` and `N1`/`N2` at `z = 504..520`, and cut `B1a = 704 × 982 mm` [`y = 109..813`] + `B1b = 1178 × 982 mm` [`y = 813..1991`], sum `1882 mm`.)* |
| **Plinth Box (`P1`, `P2`)** | Glue + Ø4.5×50 mm screws through `P1` front/back (`1000 mm`) into ends of the 3 `P2` Plinth Braces (`438 mm`: L `x=0..16`, R `x=984..1000`, Center `x=492..508`) | 2–3 screws per corner/T-joint | Level plinth on floor first, then set carcass on top and screw down through `C2` (`x = 16..984`) into **front `P1` (`z = 58 mm`) and rear `P1` (`z = 512 mm`) ONLY** (`3–4× Ø4.5×35 mm` per rail, avoiding `x = 492..508` under `D1`; left/right `P2` sit under `C1` and center `P2` sits under `D1` — add optional internal brackets/pocket screws from inside the plinth into `C1` if desired). |
| **Drawer Boxes (`DS`, `DB`, `DM1`)** | 1. **Cut `DB` and `DM1` LAST** after carcass is assembled, squared & anchored (see Section 6 formula).<br>2. Butt-joint `DS` (`490 mm`) overlapping ends of `DB` (`417 mm` nominal) with glue + Ø4×40 mm countersunk screws (`2.5–2.8 mm` pilot; **keep corner screws OUTSIDE the slide band `centerline ±25 mm`**!).<br>3. Inset `DM1` (`458 × 417 mm` nominal) between all 4 walls, **flush with bottom edge**, glue + Ø4×40 mm screws horizontally through all 4 walls (`2.5–2.8 mm` pilot, 3/side, 2/end). | Countersink all screw heads 0.5 mm below outer `DS` face so they never foul slides! | *If real ply `t = 15.6 mm`:* `DM1` length = `DS − 2t` (`~458.8 mm`, or `458 mm` with `0.8 mm` harmless clearance). *If concealed undermount:* recess `DM1` **13 mm up** (Section 7). |
| **Drawer Fronts (`DF1`, `DF2`) to Boxes** | Attached from inside `DB` sub-front with **4 × `Ø4 × 25 mm` washer-head screws** through oversized 6 mm adjustment holes (aligned with double-sided tape + 3 mm spacers) | **`Ø4 × 25 mm` ONLY** (`9 mm` bite into `15.5–16 mm` `DF`, `≥6 mm` safe cover; `2.5 mm` pilot + depth stop — **never 28–30 mm!**) | Allows ±2 mm fine alignment in all directions before tightening. |

### 4.3 Mandatory Anti-Tip Wall Anchoring & 3-Year-Old Safety
> **CRITICAL SAFETY REQUIREMENT:** A 200 cm tall cabinet (`~60 kg` carcass with `50 mm` recessed toe-kick) with `500 mm` full-extension drawers is a **severe tip-over hazard** around a 3-year-old. **Anchor the carcass to the wall in Phase 4 — IMMEDIATELY after setting it onto the leveled plinth and BEFORE installing any slides, drawers, or doors!**

1. **Primary Wall Anchors (Through `N1` Top Nailer, `y = 1904..1984 mm`):** Drive at least **2** (ideally 3) heavy-duty anchors **within `~100 mm` of each outer side** (push-through install: drill `Ø8 mm` straight through `N1` + `B1b` + wall) using **Fischer DuoPower `8 × 65 mm` plugs + `Ø6 × 100 mm` minimum screws** (**`Ø6 × 110–120 mm`** if there is `10–15 mm` wall plaster or a baseboard spacer!) + fender washers (or `Ø6 × 100 mm` structural wood screws into wall studs).
2. **Secondary Wall Anchors (Through `N2` Mid Nailers, `y = 813..883 mm`):** Drive **1 anchor per bay** (2 total) push-through via left & right `N2` + `B1b` into masonry (`8 × 65` + `Ø6 × 100–120 mm`) or studs.
3. **Baseboard / Skirting Board Clearance:** Either notch the rear bottom corners of `P2`, **shorten `P2` by the baseboard thickness, shift rear plinth rail `P1` forward by that same thickness, and shift the rear `C2`→`P1` screws forward to match** so the carcass sits flush against the wall above the baseboard, **OR** leave the plinth standard and place solid timber spacer blocks of exact baseboard thickness behind `N1` and `N2` (increasing anchor screw length to `110–120 mm`) before tightening.
4. **Child-Safe Detailing (All Required):**
   - **Magnetic door locks REQUIRED (1 per door):** Because the door bottom sits at `807 mm` (3-year-old chest height), a toddler can pull the door open by its lower edge even with high adult pulls (`y = 1250–1378 mm`). Install **1 hidden magnetic child lock per door** with the catch mounted high (`y ≈ 1600 mm` or on `C4` underside), and keep small-part games and spare shelf pins behind locked doors.
   - **Latch-edge press-in door bumpers only (NO stick-on toddler drawer bumpers):** Self-adhesive `Ø8–10 mm` dots are a choking hazard if picked off by a 3-year-old — omit bumpers on soft-close drawers. On upper doors, place **2× `Ø6–8 × 2 mm` press-in bumpers at top-latch corners on `C2` (`x = 480 / 520, y = 1988`)** + **2× `Ø5 × 2 mm` press-in bumpers at bottom-latch corners on `C3` (`x = 480 / 520, y = 809`)** (or omit the bottom pair since soft-close cushions it) — **never place bumpers on the hinge stile `C1`!**
   - **Drawer pull mount height & bolts:** Mount toddler-safe rounded drawer pulls cleanly in the **upper `DF` overhang above `DB`** — **`DF1` center `y = 440 mm`** (`24 mm` above `DB1` top `416`, `30 mm` below `DF1` top `470`) and **`DF2` center `y = 773 mm`** (`30 mm` above `DB2` top `743`, `30 mm` below `DF2` top `803`) — using standard **`M4 × 22–25 mm` bolts** through `16 mm` `DF` alone *(alternative if through-bolting `DF + DB`: mount at `y ≤ 390 mm` on `DF1` / `y ≤ 715 mm` on `DF2` with `M4 × 40–45 mm` bolts)*.
   - **Edge easing, wall clearance & hinge plates:** Sand/chamfer all exposed raw birch plywood edges & corners to a **2–3 mm radius**. Leave **`≥30 mm` side clearance** to any adjacent wall so full-overlay `110°` doors open without binding. For hinge mounting plates, use **`Ø6.3 × 13 mm` Euro screws** (requires **Euro-screw mounting plates**, `Ø5 mm` pilot capped at **`≤11 mm` total depth including tip/spur**) OR **`Ø4 × 13 mm` wood screws** (`Ø2.5 mm` pilot, `≤11 mm` total) in standard retail slotted plates, and use **`16× Ø5 mm` anti-tip locking pins** on all 4 `S1` shelves.

---

## 5. Door & Drawer Front Overlay Style, Reveals & Alignment (v4)

Full-overlay fronts conceal carcass tolerances (±1–2 mm) and pair cleanly with straight-arm 35 mm cup hinges (`0 mm` crank, `0 mm` plate, `TB = 3 mm`, cup depth per actual bought hinge datasheet — keeping `≥3 mm` ply remaining in measured `15.5–15.8 mm` birch; test-bore scrap!):
- **Outer side reveals:** **2 mm** nominal left & right (`x = 0..2`, `x = 998..1000`; `~1.6 mm` at `t = 15.6 mm` ply unless `DR1`/`DF` are trimmed to measured carcass width) → **14 mm overlay** onto `C1`.
- **Center vertical gap:** **4 mm** (`x = 498..502`) → **6 mm overlay** onto `D1`/`D2` on each side.
- **Horizontal reveals:** **3 mm** between `DF1` and `DF2`, **4 mm** between `DF2` and `DR1` (6 mm overlay each onto `C3`), and **2 mm** top reveal below `y = 2000 mm` (14 mm overlay on `C2`).

### Asymmetric Drawer-Front Overhang Reference (Horizontal)
Each `496 mm` drawer front overhangs its `449 mm` nominal drawer box (`417 + 32`) **asymmetrically** (or `27 / 19 mm` if measured bay yields a `450 mm` box):

| Edge | Calculation (Nominal `449 mm` Box / `13.5 mm` Side Space) | Overhang Beyond Drawer Box |
|---|---|---:|
| **Outer Side (towards `C1`)** | `14 mm` (overlay on `C1`) + `13.5 mm` (rail + 0.5 mm clearance) | **27.5 mm** *(27 mm on 450 box)* |
| **Center Side (towards `D1`)** | `6 mm` (overlay on `D1`) + `13.5 mm` (rail + 0.5 mm clearance) | **19.5 mm** *(19 mm on 450 box)* |
| **Width Check** | `27.5 + 449 + 19.5` | **496 mm ✓** |

### Drawer Vertical Envelope, Part-Relative Slide Marks & Overhangs (`y = 116..797 mm`, `681 mm` clear)

| Tier | Front (`DF`) Span (`y`) | Box (`DS`) Height | Box Span (`y`) | Slide Centerline: Floor `y` / **From `C1` Bottom** / **From `D1` Bottom** | Clear Inner H & Vol | Empty Weight (Incl. Front) | Front Overhang (Bot / Top) | Clearance Above Box |
|---|---|---:|---|---|---:|---:|---|---|
| **Tier 1 (Bottom, ×2)** | `100..470` (`370`) | `280 mm` | `136..416` | `y = 276` / **`176 mm` (`C1`)** / **`160 mm` (`D1`)** | `264 mm` (`50.4 L`) | `9.88 kg` | `36` bot / `54` top | `77 mm` below Tier 2 box |
| **Tier 2 (Upper Kid, ×2)** | `473..803` (`330`) | `250 mm` | `493..743` | `y = 618` / **`518 mm` (`C1`)** / **`502 mm` (`D1`)** | `234 mm` (`44.7 L`) | `9.05 kg` | `20` bot / `60` top | **`54 mm`** below `C3` |

*(Part-relative note: `C1` starts at `y = 100 mm` below `C2` (`16 mm`), so `C1` slide marks are `+16 mm` higher than `D1` marks: **`176 / 518 mm` from `C1` bottom edge** [`175.6 / 517.6` at `t = 15.6 mm`] vs. **`160 / 502 mm` from `D1` bottom edge** — or cut spacer boards resting on `C2` to height **`160 − (slide_height / 2)`** and **`502 − (slide_height / 2)`** [`137.5 / 479.5 mm` for a `45 mm` rail]! Set cabinet rail member at `z = 0–1 mm`, drawer member flush with box front, rear screw `≤475 mm` from front, and check real rail hole patterns on `D1` so opposing left/right screws are `≥10 mm` apart!)*

### Default Removable Shelf Elevations (On 32 mm Pin Grid `y = 963 + 32n`, inside `y = 813..1648`)
- **Pre-assembly pin-hole jig (part-relative, total blind depth `≤10 mm` incl. brad spur!):**
  - On `C1` outer sides: **`863..1407 mm` from `C1` bottom edge** (`18` holes @ `32 mm` pitch).
  - On `D2` center divider: **`150..694 mm` from `D2` bottom edge** (reference one jig to `C3` top face; stagger left/right `z` columns on `D2`).
- **Shelf 1 (`S1` lower row, `n = 4`):** `y = 1091..1107 mm` (Cubby 1: `813..1091` = **`278 mm`** clear; clears `N2` at `813..883` in height and by `19 mm` in depth at any pin slot since `S1` ends at `z = 485 mm`).
- **Shelf 2 (`S1` upper row, `n = 13`):** `y = 1379..1395 mm` (Cubby 2: `1107..1379` = **`272 mm`** clear; Cubby 3: `1395..1648` = **`253 mm`** clear; sum `278 + 16 + 272 + 16 + 253 = 835 mm` ✓).
- Anti-clash middle door hinge sits at `y = 1580 mm` (`68 mm` center-to-bottom / `42 mm` plate-edge clearance below `C4` bottom `1648`, and `159 mm` above Shelf 2 top `1395`!).

### Grain Direction Standard
- **Vertical grain (along height):** Outer sides (`C1`), upper doors (`DR1`, cut end-to-end from the same rip strip `2 × 1191 + 6 = 2388 ≤ 2430 mm` for continuous matched vertical grain!), center dividers (`D1`, `D2`), split back panels (`B1a`, `B1b`).
- **Horizontal grain (along width):** Paired drawer fronts (`DF1`, `DF2`) and plinth front/back (`P1`).
- **Span-direction grain (maximum bending stiffness):** `C2`, `C3`, `C4`, `S1`, `N1`, `N2`, and drawer box parts (`DS` along 490 mm, `DB` along 417 mm, `DM1` along 458 mm).

---

## 6. Master Bill of Wooden Parts — v4 (48 Parts Total, 21 Codes)

> **Convention:** `L × W` lists **Length along plywood grain first**, then **Width across grain**, matching `03-cutlist-and-nesting.md` and `optimize_cutlist.py`. *(Edge banding & lacquer are skipped per user preference; birch multi-ply edges simply get a 2–3 mm sanded chamfer.)*  
> **CRITICAL "CUT LAST" RULE (Real Ply `15.5–15.8 mm` Tolerance):** Assemble, square, and wall-anchor the carcass FIRST, then measure actual bay widths (`W_bay(min)` at both slide heights, front & back) and actual ply thickness `t_measured` before cutting **`DB1`, `DB2`, `DM1`**, **`S1`**, and **`B1a`**:
> - **`DB1` = `DB2` = `DM1` width = `W_bay(min) − 26.5 − 2 × t_measured`** *(nominal `417 mm` at `t = 16.0 mm`; `~418.5 mm` at `t = 15.6 mm` — gives `0.5–1.0 mm` bind-free clearance with `13.0 mm` rails!)*
> - **`S1` length = `W_bay(measured) − 3 mm`** *(nominal `473 mm` for spoon/underside-peg locking pins; or `−4 to −6 mm` per datasheet for wrap-around clips — buy pins first!)*
> - **`B1a` height = measured `C3_top − 102`** *(nominal `711 mm`)*.

### A. Main Carcass, Dividers, Removable Shelves & Wall Nailers — 16 mm Birch Plywood (15 Parts)

| Code | Part Name *(Canonical Print PDF Name)* | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `C1` | Outer Side | 2 | 16 | 1900 | 520 | `x = 0..16`, `984..1000`; `y = 100..2000`; `z = 0..520` (Sh 1: `C1-1/2`) | 1× Long (front) |
| `C2` | Top/Bot Panel | 2 | 16 | 968 | 520 | `x = 16..984`; `y = 100..116` & `1984..2000`; `z = 0..520` (Sh 2: `C2-1/2`) | 1× Long (front) |
| `C3` | Fixed Mid Shelf | 1 | 16 | 968 | 520 | `x = 16..984`; `y = 797..813`; `z = 0..520` (Sh 2: `C3`) | 1× Long (front) |
| `C4` | Fixed Top Shelf | 1 | 16 | 968 | 520 | `x = 16..984`; `y = 1648..1664`; supported at center by `D2` (Sh 2: `C4`) | 1× Long (front) |
| `D1` | Lower Divider | 1 | 16 | 681 | 520 | `x = 492..508`; `y = 116..797`; splits drawer zone into 2×476 mm bays (Sh 3: `D1`) | 1× Long (front) |
| `D2` | Upper Divider | 1 | 16 | 835 | 520 | `x = 492..508`; `y = 813..1648`; supports `C4` at midpoint (Sh 3: `D2`) | 1× Long (front) |
| `S1` | Removable Shelf *(CUT LAST)* | 4 | 16 | 473 | 465 | **2/bay (4 total)** on `16× Ø5 mm` locking pins (`z = 20..485`, default `y = 1091, 1379`); cut to `W_bay − 3` or clip spec (Sh 1: `S1-1/2`, Sh 2: `S1-3/4`) | 1× Long (front) |
| `N1` | Top Wall Nailer | 1 | 16 | 968 | 80 | `x = 16..984`; `y = 1904..1984`; `z = 504..520` (flush at rear; Sh 2: `N1`) | None (interior rear) |
| `N2` | Wall Nailer | 2 | 16 | 476 | 70 | Left & right upper bays; `y = 813..883`; `z = 504..520` (Sh 2: `N2-1/2`) | None (interior rear) |

### B. Separate Recessed Plinth / Toe-Kick Base — 16 mm Birch Plywood (5 Parts)

| Code | Part Name *(Canonical Print PDF Name)* | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `P1` | Plinth Rail | 2 | 16 | 1000 | 100 | `y = 0..100`; front at `z = 50..66`, back at `z = 504..520` (Sh 1: `P1-1/2`) | None (front face visible) |
| `P2` | Plinth Brace | 3 | 16 | 438 | 100 | `y = 0..100`; `z = 66..504`; L (`x=0..16`), R (`x=984..1000`), Center (`x=492..508` under `D1`; Sh 2: `P2-1`, Sh 3: `P2-2/3`) | None (captured between `P1`) |

### C. Full-Overlay Doors & Drawer Fronts — 16 mm Birch Plywood (6 Parts)

| Code | Part Name *(Canonical Print PDF Name)* | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `DR1` | Upper Door | 2 | 16 | 1191 | 496 | `y = 807..1998`; `x = 2..498` & `502..998` (**vertical grain**, 1-strip matched pair; ~`6.62 kg` each; Sh 4: `DR1-1/2`) | All 4 edges |
| `DF1` | Bot Drawer Front | 2 | 16 | 496 | 370 | `y = 100..470`; **horizontal grain** across pair (Sh 4: `DF1-1/2`) | All 4 edges |
| `DF2` | Top Drawer Front | 2 | 16 | 496 | 330 | `y = 473..803`; **horizontal grain** across pair (Sh 4: `DF2-1/2`) | All 4 edges |

### D. Drawer Boxes (4 Split Drawers, `449 × 490 mm` Nominal Outer) — 16 mm Birch Plywood (20 Parts)

| Code | Part Name *(Canonical Print PDF Name)* | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `DS1` | Bot Drawer Side | 4 | 16 | 490 | 280 | 2 bottom drawers × 2 sides; verify 500 mm rail hole pattern (`≤475 mm` rear hole; Sh 4: `DS1-1..4`) | 1× Long (top rim) |
| `DB1` | Bot Drawer End *(Sub-Front / Back — CUT LAST)* | 4 | 16 | 417 | 280 | Nominal (`W_bay(min) − 26.5 − 2t`); captured between `DS1` (**Sh 3: `DB1-1/2` rot**, **Sh 4: `DB1-3/4`**) | 1× Long (top rim) |
| `DS2` | Top Drawer Side | 4 | 16 | 490 | 250 | 2 upper kid drawers × 2 sides; verify 500 mm rail hole pattern (`≤475 mm` rear hole; Sh 3: `DS2-1..4`) | 1× Long (top rim) |
| `DB2` | Top Drawer End *(Sub-Front / Back — CUT LAST)* | 4 | 16 | 417 | 250 | Nominal (`W_bay(min) − 26.5 − 2t`); captured between `DS2` (Sh 3: `DB2-1..4`) | 1× Long (top rim) |
| `DM1` | Drawer Bottom *(CUT LAST)* | 4 | 16 | 458 | 417 | 1/drawer; inset flush between `DS` & `DB` (`L = DS − 2t`, `W = DB`; Sh 3: `DM1-1..4`) | None |

### E. 2-Piece Split Back Panel — 4 mm Birch Plywood (2 Parts)

| Code | Part Name *(Canonical Print PDF Name)* | Qty | Thick (mm) | Length `L` (mm, grain) | Width `W` (mm) | Location / Functional Notes | Visible Edges |
|---|---|---:|---:|---:|---:|---|---|
| `B1a` | Lower Back (4 mm) *(CUT LAST)* | 1 | 4 | 711 | 996 | `x = 2..998`; `y = 102..813`; `z = 520..524` (top edge flush with `C3` top `y = 813`, screws into `C3` center `y ≈ 805`; cut to measured `C3_top − 102`; Sh 5) | None |
| `B1b` | Upper Back (4 mm) | 1 | 4 | 1185 | 996 | `x = 2..998`; `y = 813..1998`; `z = 520..524` (`711 + 1185 = 1896 mm`; bottom screws into `N2` at `y ≈ 845 mm` + `D2`; Sh 5) | None |

**Part Count Audit (v4):** `15 (A) + 5 (B) + 6 (C) + 20 (D)` = **46 parts in 16 mm birch ply** (`10.696 m²`) + `2 (E)` = **48 total wooden parts** (`21` unique part codes).

### 6.1 Unified Carcass-First Zero-`244 cm` Sequential 8-Cut Summary (`8 Cuts/Sheet` × 4 + `100 ₪` Delivery)
With Egoz Wood's **`80 ₪ / sheet` cutting service (up to 8 sequential straight panel-saw cuts `1..8` per sheet)** and **`100 ₪` flat delivery**, the v4 nesting cleanly separates carcass/plinth/nailers/shelves (Sheets 1–2) from dividers/upper drawers (Sheet 3) and doors/fronts/bottom drawers (Sheet 4) at strict **`6.0 mm` kerf** (`Y spare ≥ +21 mm` on every sheet; kerf-independent `52.0 cm` direct rips on Sheets 1 & 2):
- **15 / 46 `16 mm` parts arrive 100% FINISHED off the truck:** **ALL 8 structural carcass panels** (`C1-1/2`, `C2-1/2`, `C3`, `C4`, `D1`, `D2`, dead-on `520 mm` depth), **BOTH matched-grain Upper Doors** (`DR1-1/2`), **BOTH Bot Drawer Fronts** (`DF1-1/2`), Plinth Rails (`P1-1/2`), and Top Wall Nailer (`N1`).
- **ZERO `244 cm` strips left over (`max non-C1 strip ≤ 150.6 cm`):** Every remaining blank is broken down to manageable length (`100.0 cm` Sh 1, `146.6 cm` Sh 2, `150.6 cm` Sh 3, `143.6 cm` Sh 4) for short home finish cuts and Cut-Last parts (`DB1/2`, `DM1`, `S1`) — exact numbered `1..8` cut sequences and cost tables in `03-cutlist-and-nesting.md` and `sheet-layouts.svg`.
- **Optional DIY-from-0 Sheet 3 Workflow (Saves `80 ₪`):** Every piece on Sheet 3 (`D1`, `D2`, `P2-2/3`, `DS2×4`, `DB2×4`, `DM1×4`, `DB1-1/2` rot) is **`≤ 83.5 cm` long** — a single `122 cm` home crosscut at `152.0 cm` splits Sheet 3 cleanly with **zero `244 cm` rips at home**, letting you cut `D1`, `D2`, `P2-2/3`, and `DS2×4` right away while dropping yard cutting+wood+delivery from `1,140 ₪` → **`1,060 ₪` ex-VAT**!
- **`4 mm` Back Sheet (Sheet 5):** Keeps our verified 2-piece `B1a (711 × 996)` + `B1b (1185 × 996)` (2 sequential cuts — or optionally kept as a single `1896 × 996 mm` piece since delivery eliminates trunk limits).

---

## 7. Parametric Adjustment Notes (Existing 500 × 13 mm Rails & Rail Families)

Because v4 uses `D_int = 520 mm`, `DS = 490 mm`, and `20 mm` bottom / `54–77 mm` top clearance, **ALL three standard 500 mm rail families fit without touching the outer cabinet (`2000 × 1000 × 524 mm`), doors, or drawer fronts!**

### 7.1 Adjusting for Exact 500 mm Drawer Rail Family (`W_bay = 476 mm` nominal)

| If Your Existing 500 mm Rails Are... | Total Deduction (incl. running clearance) | Nominal Box Outer (`W_box`) | Nominal `DB1/DB2` & `DM1` Width *(CUT LAST!)* | Drawer Box Length (`DS`) & Assembly Change | Carcass / Front Change? |
|---|---:|---:|---:|---|---|
| **45 mm Side-Mount Ball-Bearing (`500 mm` NL, `13.0 mm`/side) — *Baseline*** | `26.5–27.0 mm` (`2×13 + 0.5..1.0`) | **449 mm** | **`417 mm`** (`W_bay(min) − 26.5 − 2t`) | `490 mm` (`~20 mm` rear margin behind 500 mm rail; rear screw `≤475 mm` from front); `DM1` flush at bottom | **None** |
| **Concealed Undermount (Blum Tandem/Movento 560H/760H or Hettich Quadro, 500 mm NL)** | `10 mm` *(for 16 mm sides)* | **466 mm** *(verify datasheet!)* | **434 mm** | **`490 mm` exact factory length (`NL − 10`)!** Mount `DM1` **13 mm recessed up**; notch rear `DB` per rail template | **None** *(re-run `optimize_cutlist.py` to check `434 mm` nesting @ 6 mm kerf)* |
| **Euro Bottom-Mount Epoxy Roller Slides (500 mm NL)** | `25.5–26.0 mm` (`2×12.5 + 0.5..1.0`) | **450 mm** | **418 mm** | `490 mm` works cleanly; `54 mm` top clearance easily handles tilt-in! | **None** |

### 7.2 Snapshot Comparison: v4 vs. v3 vs. v2 vs. v1

| Snapshot | Outer `H × W × D_carc` (`D_int`) | Rails | Drawers | Remov. `S1` | Sheet Stock (`16 mm + 4 mm`) | Wood Cost (incl. 18% VAT) | Best For |
|---|---|---|---|---|---|---:|---|
| **v4 (Default)** | **`2000 × 1000 × 524`** (`520`) | **500 × 13 mm** *(owned)* | **4 split** (`280/250`) | **4** (`278/272/253 mm` cubbies) | **4 + 1 = 5 sheets** (`2440×1220`, `6 mm` cut allowance, sequential 8-cut zero-`244 cm` plan + delivery) | **`968 ₪`** | **Best overall match:** full `200 × 100 cm` size, lowest wood cost (`4+1` sheets), 15 parts finished off truck, `0` `244 cm` strips (`≤150.6 cm`), `500 mm` rails! |
| **v3** | `1900 × 900 × 609` (`605`) | 600 mm | 4 split (`220/200`) | 4 (`268 mm` cubbies) | 4 + 1 = 5 sheets (`2440×1220`, `0 mm` width trim) | `968 ₪` | Compact 4-sheet build if rails were 600 mm. |
| **v2** | `2000 × 1000 × 624` (`620`) | 600 mm | 4 split (`280/250`) | **6** (`197 mm` cubbies) | 5 + 1 = 6 sheets (`2400×1200`, `5 mm` trim) | `1,180 ₪` | Full 2×1 m + extra 10 cm depth & 6 shelves if rails were 600 mm. |
| **v1** | `2000 × 1000 × 624` (`620`) | 600 mm | **6 split** (`240/220/180`) | 4 (`226 mm` cubbies) | 5 + 1 = 6 sheets (`2400×1200`, `5 mm` trim) | `1,180 ₪` | 6 categorized toddler drawers if 6 pairs of 600 mm rails were owned. |
