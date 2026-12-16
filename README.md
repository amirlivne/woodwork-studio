# Woodwork Studio — Interactive 3D CAD, Schematics & Cutlist Visualizer

A **100% static, offline-capable, zero-build-step** Three.js woodworking studio that separates the visualization engine cleanly from woodworking project data. Drop any new cabinet, bookcase, desk, or furniture plan into `projects/<slug>/project.json`, register it in `projects/index.json`, and immediately inspect it in 3D with animated doors/drawers, registered schematics, searchable cutlists, and interactive 2D sheet nesting diagrams.

## Features

- **Geometrically Accurate 3D Viewport (`1 unit = 1 mm`, right-handed Y-up):**
  - Procedural birch plywood face grain aligned to each panel's grain axis, multi-ply laminated edge textures, brushed steel slides, turned hardwood pulls, and crisp panel seam outlines.
  - Smooth OrbitControls, Perspective / Orthographic toggle, and instant camera presets (`Iso`, `Front`, `Internal`, `Side`, `Top`).
  - Live-hover floating **Part Inspector** HUD pinned cleanly inside the 3D viewport (hover any door, drawer, shelf, or carcass panel for instant `L × W × T mm` cut dimensions, material, sheet #, edge banding, and one-click jump to the Cutlist — always visible regardless of sidebar scroll).
- **Interactive Doors, Drawers & Exploded View:**
  - Click directly on any door or drawer in 3D to open/close it with smooth eased kinematics.
  - Accurate hinge pivots (`0–maxAngleDeg`), full-extension drawer translation with optional half-travel telescoping middle rails, group sliders (`Doors Open %`, `Drawers Open %`), `Open All / Close All`, individual toggle chips, and an **Exploded View** slider.
- **3D Piece Dimensions, Shelf Elevation Callouts, Scale Figure & Layer Opacity:**
  - Directly projected, collision-avoiding **Piece Dimensions** (`CODE · L×W`, tracking swinging doors, sliding drawers & exploded view), data-driven **Shelf & Level Heights** (`y = <mm>` + clear gap heights derived automatically from `project.json`), toggleable **96 cm 3YO Toddler** real-world scale figure (`js/scale-figure.js`), **Overall Rulers**, **Ergonomic Zone** bands, and an in-app 2D vector SVG lightbox.
  - Independent opacity sliders for **Cabinet Body**, **Doors & Fronts** (peek straight through fronts into internal shelves, dividers & drawer rails), and **Labels & Guides**, plus per-piece hiding via **`Shift+Click` / `Alt+Click`** (or the Part Inspector `Hide` button), 1-click **`Hide Back`**, and **`Show All (N)`** restore.
- **Multi-Tab Workshop Workspace:**
  - **Cutlist:** Search, filter by category/sheet/material, sort, export CSV, and click `3D View` on any row to highlight and focus that panel in 3D.
  - **Sheet Nesting:** Interactive vector SVG nesting layouts with explicit human-readable piece names, kerf/trim visualization, primary rip guide, optional **Lumberyard Panel-Saw / Rough Cuts** overlays (`sheet.lumberyardTitle`, `sheet.roughCuts` & `sheet.transportChunks` with `Finished` / `Home Cuts` / `Flat` / `Passenger Side` badges), offcuts, Parts-on-Sheet legend table, hover readout, and ordered rip-then-crosscut shop sequence.
  - **Schematics & Plan:** Inline full-width SVG elevation & section blueprint viewer (with pill switcher + full-size lightbox), interactive Working Stages workshop checklist (persisted per project in `localStorage`), and a collapsed drawer for the Hardware Shopping List (BOM), rail reference tables, and archived design docs/scripts.

## Architecture (Engine vs. Project Data)

```text
woodwork-studio/
├── index.html                  # Zero-build app shell + ES import map
├── css/styles.css              # Modern workshop-CAD theme (100% offline fonts)
├── js/
│   ├── main.js                 # Project loader, tabs, inspector & UI bindings
│   ├── scene.js                # Three.js renderer, cameras, raycasting & opacity
│   ├── textures.js             # Procedural plywood face/edge & brushed metal textures
│   ├── mechanisms.js           # Eased door hinges, telescoping drawer slides & explode
│   ├── schematics.js           # Projected 3D piece dims, shelf level guides & rulers
│   ├── scale-figure.js         # Toggleable 96 cm 3YO toddler scale figure
│   ├── part-labels.js          # Project-agnostic human-readable part name formatter
│   ├── cutlist-ui.js           # Filterable/sortable cutlist + CSV export
│   ├── sheets-ui.js            # Interactive 2D SVG sheet nesting viewer
│   └── specs-ui.js             # Hardware BOM, rail specs, assembly & doc links
├── vendor/                     # Vendored Three.js r170 + OrbitControls (offline-ready)
├── SCHEMA.md                   # Complete project.json v1.0 & index.json specification
└── projects/
    ├── index.json                  # Catalog of woodworking projects for the header switcher
    ├── birch-toy-cabinet-v4/       # Default project (v4: full-size 200×100×52 cm, 500 mm rails, 4-sheet 2440×1220)
    │   ├── project.json            # Complete 3D/cutlist/sheet/hardware data
    │   ├── export_project_json.py
    │   └── docs/                   # Full v4 design plans, SVGs, and cutlist optimizer
    ├── birch-toy-cabinet-v3/       # v3 snapshot (4-sheet 2440×1220 economy build, 190×90×61 cm, 600 mm rails)
    │   ├── project.json
    │   ├── export_project_json.py
    │   └── docs/                   # Full v3 design plans, SVGs, and cutlist optimizer
    ├── birch-toy-cabinet-v2/       # v2 snapshot (5-sheet 200×100×62 cm, 4 split drawers + 6 removable shelves)
    │   ├── project.json
    │   ├── export_project_json.py
    │   └── docs/                   # Full v2 design plans, SVGs, and cutlist optimizer
    └── birch-toy-cabinet/          # Original v1 snapshot (6 split drawers + 4 removable shelves)
        ├── project.json
        ├── export_project_json.py
        └── docs/                   # Full v1 design plans, SVGs, and cutlist optimizer
```

No cabinet dimensions, part codes, or sheet layouts are hardcoded in `index.html` or `js/*.js`. See [SCHEMA.md](./SCHEMA.md) to add your own woodworking project.

## Included Projects (Switchable in the Header Dropdown)

Switch between snapshots anytime using the **Project Switcher** dropdown in the top-right header (or link directly via `?project=<slug>`):

### Birch Toy Cabinet v4 — Default (Full-Size 200 × 100 × 52 cm, 500 mm Rails, 4-Sheet Build, 4 Drawers, 4 Removable Shelves)

Archived in [`projects/birch-toy-cabinet-v4/docs/`](./projects/birch-toy-cabinet-v4/docs/):

- [01 — Design & Ergonomics](./projects/birch-toy-cabinet-v4/docs/01-design-and-ergonomics.md)
- [02 — Hardware & Mechanisms](./projects/birch-toy-cabinet-v4/docs/02-hardware-and-mechanisms.md)
- [03 — Cutlist & Nesting Guide](./projects/birch-toy-cabinet-v4/docs/03-cutlist-and-nesting.md)
- [04 — Verification & Build Guide](./projects/birch-toy-cabinet-v4/docs/04-verification-and-assembly.md)
- [Technical Elevation SVG](./projects/birch-toy-cabinet-v4/docs/cabinet-elevation.svg) · [Sheet Layouts SVG](./projects/birch-toy-cabinet-v4/docs/sheet-layouts.svg) · [Cutlist Optimizer (`optimize_cutlist.py`)](./projects/birch-toy-cabinet-v4/docs/optimize_cutlist.py)

### Birch Toy Cabinet v3 — Snapshot (4-Sheet Economy, 190 × 90 × 61 cm, 600 mm Rails, 4 Drawers, 4 Removable Shelves)

Archived in [`projects/birch-toy-cabinet-v3/docs/`](./projects/birch-toy-cabinet-v3/docs/):

- [01 — Design & Ergonomics](./projects/birch-toy-cabinet-v3/docs/01-design-and-ergonomics.md)
- [02 — Hardware & Mechanisms](./projects/birch-toy-cabinet-v3/docs/02-hardware-and-mechanisms.md)
- [03 — Cutlist & Nesting Guide](./projects/birch-toy-cabinet-v3/docs/03-cutlist-and-nesting.md)
- [04 — Verification & Build Guide](./projects/birch-toy-cabinet-v3/docs/04-verification-and-assembly.md)
- [Technical Elevation SVG](./projects/birch-toy-cabinet-v3/docs/cabinet-elevation.svg) · [Sheet Layouts SVG](./projects/birch-toy-cabinet-v3/docs/sheet-layouts.svg) · [Cutlist Optimizer (`optimize_cutlist.py`)](./projects/birch-toy-cabinet-v3/docs/optimize_cutlist.py)

### Birch Toy Cabinet v2 — Snapshot (5-Sheet Full Size, 200 × 100 × 62 cm, 4 Split Drawers, 6 Removable Shelves)

Archived in [`projects/birch-toy-cabinet-v2/docs/`](./projects/birch-toy-cabinet-v2/docs/):

- [01 — Design & Ergonomics](./projects/birch-toy-cabinet-v2/docs/01-design-and-ergonomics.md)
- [02 — Hardware & Mechanisms](./projects/birch-toy-cabinet-v2/docs/02-hardware-and-mechanisms.md)
- [03 — Cutlist & Nesting Guide](./projects/birch-toy-cabinet-v2/docs/03-cutlist-and-nesting.md)
- [04 — Verification & Build Guide](./projects/birch-toy-cabinet-v2/docs/04-verification-and-assembly.md)
- [Technical Elevation SVG](./projects/birch-toy-cabinet-v2/docs/cabinet-elevation.svg) · [Sheet Layouts SVG](./projects/birch-toy-cabinet-v2/docs/sheet-layouts.svg) · [Cutlist Optimizer (`optimize_cutlist.py`)](./projects/birch-toy-cabinet-v2/docs/optimize_cutlist.py)

### Birch Toy Cabinet v1 — Original Snapshot (6 Split Drawers, 4 Removable Shelves)

Archived in [`projects/birch-toy-cabinet/docs/`](./projects/birch-toy-cabinet/docs/):

- [01 — Design & Ergonomics](./projects/birch-toy-cabinet/docs/01-design-and-ergonomics.md)
- [02 — Hardware & Mechanisms](./projects/birch-toy-cabinet/docs/02-hardware-and-mechanisms.md)
- [03 — Cutlist & Nesting Guide](./projects/birch-toy-cabinet/docs/03-cutlist-and-nesting.md)
- [04 — Verification & Build Guide](./projects/birch-toy-cabinet/docs/04-verification-and-assembly.md)
- [Technical Elevation SVG](./projects/birch-toy-cabinet/docs/cabinet-elevation.svg) · [Sheet Layouts SVG](./projects/birch-toy-cabinet/docs/sheet-layouts.svg) · [Cutlist Optimizer (`optimize_cutlist.py`)](./projects/birch-toy-cabinet/docs/optimize_cutlist.py)

## Running Locally

Because browsers restrict `fetch()` and ES modules over `file://`, serve the directory with any static HTTP server (zero dependencies required):

```bash
cd woodwork-studio
python3 -m http.server 8000
```

Then open [http://localhost:8000](http://localhost:8000) in your browser. Everything — including Three.js and OrbitControls — is vendored locally and works completely offline.

## Deploying to GitHub Pages

1. Push this repository to GitHub.
2. Open **Settings → Pages → Build and deployment**.
3. Select **Deploy from a branch**, pick `main` and `/ (root)`, and click **Save**.
4. Your interactive 3D woodworking visualizer will be live at `https://<username>.github.io/<repo>/` with zero build pipeline needed.
