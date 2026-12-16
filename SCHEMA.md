# Woodwork Studio — Project Data Schema (`project.json` v1.0)

Woodwork Studio strictly separates its reusable Three.js visualizer & cutlist engine (`index.html`, `css/`, `js/`) from woodworking project data (`projects/<slug>/`). To add a brand-new woodworking build (bookcase, desk, vanity, workbench, etc.) with zero changes to the app code:

1. Create a new folder `projects/<your-slug>/`.
2. Add a `projects/<your-slug>/project.json` following this schema (optionally generated from a parametric Python script like `projects/birch-toy-cabinet/export_project_json.py`).
3. Register the project in `projects/index.json`.

---

## 1. Registry File (`projects/index.json`)

Loaded on startup to populate the header project switcher:

```json
{
  "defaultProject": "birch-toy-cabinet",
  "projects": [
    {
      "slug": "birch-toy-cabinet",
      "title": "Birch Toy & Household Storage Cabinet",
      "subtitle": "2000 × 1000 × 624 mm Carcass · 16 mm Birch Ply · 6 Split Drawers + 2 Overlay Doors",
      "path": "projects/birch-toy-cabinet/project.json"
    }
  ]
}
```

---

## 2. 3D Coordinate Convention (`1 unit = 1 mm`)

All coordinates in `project.json` use a **right-handed Y-up millimeter coordinate system** with the origin `(0, 0, 0)` at the **rear-bottom-left corner** of the furniture piece:

| Axis | Meaning | Direction | Example (`birch-toy-cabinet`) |
| :---: | :--- | :--- | :--- |
| **`X`** | Width | Left (`0`) → Right (`+X`) | `0 .. 1000 mm` |
| **`Y`** | Height | Floor (`0`) → Top (`+Y`) | `0 .. 2000 mm` |
| **`Z`** | Depth | Rear wall (`0`) → Front face (`+Z`, facing camera) | `0 .. 642 mm` (`0..4` back, `4..624` carcass, `626..642` overlay fronts) |

- Every part bounding box is stored as `[x, y, z, dx, dy, dz]`, where `(x, y, z)` is the minimum corner and `(dx, dy, dz)` are strictly positive extents in millimeters.
- The viewer automatically centers the root model horizontally by `(-meta.dimensions.width / 2, 0, -meta.dimensions.overallDepth / 2)` so OrbitControls pivots cleanly around the piece on the floor plane `y = 0`.

---

## 3. Top-Level `project.json` Structure

```json
{
  "schemaVersion": "1.0",
  "meta": { ... },
  "materials": { ... },
  "parts": [ ... ],
  "mechanisms": [ ... ],
  "schematics": { ... },
  "sheets": [ ... ],
  "edgeBandingSummary": { ... },
  "hardware": { ... },
  "assembly": { ... }
}
```

### 3.1 `meta`

Project metadata, overall dimensions, sheet stock summary, ergonomic zones, and linked docs (all `path` values are relative to the repository root):

```json
"meta": {
  "slug": "my-cabinet",
  "title": "Project Title",
  "subtitle": "Short dimension & material summary",
  "summary": "Paragraph describing purpose, structure, and sheet optimization.",
  "units": "mm",
  "dimensions": {
    "width": 1000,
    "height": 2000,
    "carcassDepth": 624,
    "overallDepth": 642,
    "sideDepth": 620,
    "backThickness": 4,
    "plinthHeight": 100,
    "plinthRecess": 50
  },
  "stock": {
    "sheetLength": 2400,
    "sheetWidth": 1200,
    "kerf": 5,
    "edgeTrim": 5,
    "thickness": 16,
    "backThickness": 4,
    "sheets16mm": 5,
    "sheets4mm": 1,
    "utilization16mmGrossPct": 91.2,
    "utilization16mmUsablePct": 92.3
  },
  "zones": [
    { "id": "kid_zone", "name": "3yo Toddler Toy Zone", "yMin": 100, "yMax": 926, "color": "#D97706", "description": "..." }
  ],
  "docs": [
    { "id": "design", "title": "01 — Design & Ergonomics", "path": "projects/my-cabinet/docs/01-design.md", "type": "markdown" }
  ]
}
```

### 3.2 `materials`

Dictionary keyed by material ID (referenced by `parts[].material` and `sheets[].material`). The procedural texture engine generates aligned wood grain + laminated plywood edges when `type === "plywood"`:

```json
"birch_16mm": {
  "name": "16 mm Birch Plywood",
  "type": "plywood",       // "plywood" | "wood" | "metal" | "rubber" | "solid"
  "color": "#E6CFA8",
  "edgeColor": "#C49A6C",
  "roughness": 0.68,
  "metalness": 0.02,
  "thickness": 16
}
```

### 3.3 `parts`

Array of every individual wooden panel (`isHardware: false`) plus optional visual hardware components (`isHardware: true`, e.g., telescoping drawer rails, pulls, hinges, bumpers) so hardware renders in 3D without polluting the wooden cutlist:

```json
{
  "id": "C1-1",
  "code": "C1",
  "name": "Outer Side Panel (Left)",
  "category": "carcass",        // carcass | plinth | divider | shelf | nailer | back | door | drawer_front | drawer_box | hardware_*
  "material": "birch_16mm",
  "isHardware": false,
  "opacityGroup": "body",       // "body" (carcass/interior) | "front" (overlay doors, drawer fronts, pulls)
  "box": [0, 100, 4, 16, 1900, 620],
  "cutL": 1900,
  "cutW": 620,
  "thickness": 16,
  "grainAxis": "y",             // "x" | "y" | "z" | null
  "sheet": 1,                   // 1-indexed sheetNumber (null for hardware)
  "edgeBanding": {
    "edges": "Front (1 × 1900 mm)",
    "lengthMm": 1900,
    "optional": false
  },
  "mechanismId": null,          // ID from mechanisms[] if this part moves
  "explodeDir": [-1.3, 0, 0],   // Normalized/weighted direction vector for Exploded View slider
  "notes": "Vertical grain; full carcass depth (620 mm)"
}
```

### 3.4 `mechanisms`

Defines interactive doors (`type: "hinge"`) and drawers (`type: "slide"`):

- **Hinged Door (`type: "hinge"`):**
  ```json
  {
    "id": "door_L",
    "label": "Left Upper Door",
    "type": "hinge",
    "pivot": [2, 1464, 626],
    "axis": [0, 1, 0],
    "direction": -1,            // -1 opens left-hinged door toward +Z; +1 opens right-hinged door toward +Z
    "maxAngleDeg": 110,
    "partIds": ["DR1-1", "HW-PULL-DL", "HW-BMP-DL1", "HW-BMP-DL2"]
  }
  ```
- **Sliding Drawer (`type: "slide"`):**
  ```json
  {
    "id": "drawer_L1",
    "label": "Left Bottom (Blocks)",
    "type": "slide",
    "axis": [0, 0, 1],
    "maxTravel": 590,
    "tier": "bottom",
    "bay": "left",
    "partIds": ["DF1-1", "DS1-1", "DS1-2", "DB1-1", "DB1-2", "DM1-1", "HW-PULL-L1", "..."],
    "halfTravelPartIds": ["HW-SLIDE-L1-L-MID", "HW-SLIDE-L1-R-MID"]
  }
  ```
  - `halfTravelPartIds` (optional) move at `0.5 × travel` for realistic 3-member telescoping ball-bearing drawer slides.

### 3.5 `schematics`

Structured, geometrically aligned overlay definitions rendered onto 3D planes (and optionally opened as linked vector SVGs):

- `svgFiles`: `{ elevation, sheets }` (repo-root-relative paths to vector SVGs).
- `views`: keyed by `front_elevation`, `internal_layout`, and `side_section`. Each view specifies:
  - `title`: display label
  - `plane`: `{ axis: "z"|"x", offsetMm, widthMm, heightMm }` (`front`/`internal` map 2D `(x, y)` to 3D `(X, Y)`; `side` maps 2D `(x, y)` to 3D `(Z, Y)`)
  - `zones`: `[{ label, x, y, w, h, color }]`
  - `referenceLines`: `[{ y, label, color, dashed }]`
  - `dimensions`: `[{ x1, y1, x2, y2, label, offset }]`
  - `callouts`: `[{ x, y, text, color }]`

### 3.6 `sheets`

Verified 2D guillotine sheet layouts powering the interactive Sheet Nesting tab:

```json
{
  "sheetNumber": 1,
  "title": "Sheet 1 (16 mm) — Side C1-1, Upper Doors DR1, Shelf S1-1",
  "material": "birch_16mm",
  "thickness": 16,
  "length": 2400,
  "width": 1200,
  "kerf": 5,
  "edgeTrim": 5,
  "primaryRip": 620,
  "utilizationGrossPct": 90.2,
  "utilizationUsablePct": 91.3,
  "partCount": 5,
  "placements": [
    { "id": "C1-1", "code": "C1", "label": "C1-1", "name": "Outer Side Panels (L/R)", "category": "carcass", "x": 5, "y": 5, "w": 1900, "h": 620, "rotated": false, "grainLocked": true }
  ],
  "cuts": [
    { "orientation": "H", "pos": 625, "spanStart": 5, "spanEnd": 2395, "stage": 1, "label": "Primary Rip @ 620 mm" }
  ],
  "offcuts": [{ "x": 1910, "y": 575, "w": 474, "h": 50 }],
  "shopSteps": ["..."],
  "lumberyardTitle": "Egoz Wood Panel-Saw Cuts (8 Cuts)",
  "roughCuts": [
    { "step": 1, "axis": "y", "posMm": 520, "fromMm": 0, "toMm": 2440, "label": "Cut 1 · 52.0 cm" }
  ],
  "transportSummary": "Optional 1-line finished-parts or vehicle-fit summary for this sheet.",
  "transportChunks": [
    { "id": "1A", "sizeCm": "190.0 × 52.0 cm", "fit": "finished", "contents": "Outer Side Left (C1-1) — ready for assembly" }
  ]
}
```

- `lumberyardTitle`, `roughCuts`, `transportSummary`, and `transportChunks` are **optional** per-sheet fields for projects that include a lumberyard panel-saw cutting plan or rough-breakdown / vehicle-transport plan:
  - `lumberyardTitle`: Optional custom card header rendered in the Sheet Nesting sidebar (falls back to `"Lumberyard Cuts & Breakdown"` when omitted).
  - `roughCuts[].axis`: `"x"` draws a vertical crosscut segment at `x = posMm` from `y = fromMm` to `toMm`; `"y"` draws a horizontal rip segment at `y = posMm` from `x = fromMm` to `toMm`.
  - `transportChunks[].fit`: `"finished"` (arrives 100% finished off the lumberyard saw — emerald `Finished` badge), `"strip"` (pre-ripped strip/blank needing short home cuts — amber `Home Cuts` badge), `"flat"` (lies flat in trunk — emerald `Flat` badge), or `"passenger"` (narrow long strip riding along the passenger side — amber `Passenger Side` badge).
  - When omitted (e.g. v1, v2, v3, or projects without lumberyard cut breakdowns), the UI cleanly hides the Lumberyard Cuts toggle and sidebar card.

### 3.7 `edgeBandingSummary`, `hardware`, and `assembly`

- `edgeBandingSummary`: `{ exposedM, optionalDrawerTopsM, totalM, recommendedOrderM }`.
- `hardware`: `{ bom: [{ category, item, spec, qty, unit, notes }], railChecklist: [{ step, title, target, why }], railAdjustments: [{ railType, sideDeductionMm, boxOuterW, boxInnerW, boxLength, bottomRecess, sheetImpact }] }`.
- `assembly`: `{ phases: [{ phase, title, summary, steps: [string] }], safetyChecklist: [string] }`.

---

## 4. Regenerating After Dimension or Rail Changes

For `birch-toy-cabinet`, adjust parameters in `projects/birch-toy-cabinet/docs/optimize_cutlist.py` (`CabinetParams`) and run:

```bash
python3 projects/birch-toy-cabinet/export_project_json.py
```

The script automatically re-verifies all 59 wooden parts, zero 3D collisions, door/drawer kinematics, and strict 5 mm kerf sheet nesting before overwriting `project.json`.
