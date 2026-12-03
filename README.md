# Woodwork Studio — Interactive 3D CAD, Schematics & Cutlist Visualizer

A **100% static, offline-capable, zero-build-step** Three.js woodworking studio that separates the visualization engine cleanly from woodworking project data. Drop any new cabinet, bookcase, desk, or furniture plan into `projects/<slug>/project.json`, register it in `projects/index.json`, and immediately inspect it in 3D with animated doors/drawers, registered schematics, searchable cutlists, and interactive 2D sheet nesting diagrams.

## Features

- **Geometrically Accurate 3D Viewport (`1 unit = 1 mm`, right-handed Y-up):**
  - Procedural birch plywood face grain aligned to each panel's grain axis, multi-ply laminated edge textures, brushed steel slides, turned hardwood pulls, and crisp panel seam outlines.
  - Smooth OrbitControls, Perspective / Orthographic toggle, and instant camera presets (`Iso`, `Front`, `Internal`, `Side`, `Top`).
  - Interactive **Part Inspector** (hover/click any part to view exact mm dimensions, material, sheet #, edge banding, and jump directly to the Cutlist).
- **Interactive Doors, Drawers & Exploded View:**
  - Click directly on any door or drawer in 3D to open/close it with smooth eased kinematics.
  - Accurate hinge pivots (`0–maxAngleDeg`), full-extension drawer translation with optional half-travel telescoping middle rails, group sliders (`Doors Open %`, `Drawers Open %`), `Open All / Close All`, individual toggle chips, and an **Exploded View** slider.
- **Registered 3D Schematics & Layer Opacity:**
  - Toggle **Front Elevation**, **Internal Layout**, and **Side Section** blueprint planes rendered directly from `project.json` and registered 1:1 onto the 3D geometry, plus **Ergonomic Zone** bands, **3D Dimension Callouts**, and an in-app 2D vector SVG lightbox.
  - Independent opacity sliders for **Cabinet Body**, **Doors & Fronts** (peek straight through fronts into internal dividers & drawer rails), and **Schematics Overlay**.
- **Multi-Tab Workshop Workspace:**
  - **Cutlist:** Search, filter by category/sheet/material, sort, export CSV, and click `3D View` on any row to highlight and focus that panel in 3D.
  - **Sheet Nesting:** Interactive vector SVG nesting layouts with exact part placements, kerf/trim visualization, primary rip guide, offcuts, hover readout, and ordered rip-then-crosscut shop sequence.
  - **Hardware & Docs:** Full hardware BOM, pre-cut rail measurement checklist, parametric rail adjustment table, shop assembly phases, safety checklist, and links to archived plans/SVGs/scripts.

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
│   ├── schematics.js           # Geometrically registered 3D schematic planes & zones
│   ├── cutlist-ui.js           # Filterable/sortable cutlist + CSV export
│   ├── sheets-ui.js            # Interactive 2D SVG sheet nesting viewer
│   └── specs-ui.js             # Hardware BOM, rail specs, assembly & doc links
├── vendor/                     # Vendored Three.js r170 + OrbitControls (offline-ready)
├── SCHEMA.md                   # Complete project.json v1.0 & index.json specification
└── projects/
    ├── index.json              # Catalog of woodworking projects for the header switcher
    └── birch-toy-cabinet/      # Default included project
        ├── project.json        # Complete 125-part 3D/cutlist/sheet/hardware data
        ├── export_project_json.py
        └── docs/               # Full design plans, SVGs, and cutlist optimizer
```

No cabinet dimensions, part codes, or sheet layouts are hardcoded in `index.html` or `js/*.js`. See [SCHEMA.md](./SCHEMA.md) to add your own woodworking project.

## Included Project: Birch Toy & Household Storage Cabinet

Full design documentation, vector blueprints, and Python cutlist optimizer are archived in [`projects/birch-toy-cabinet/docs/`](./projects/birch-toy-cabinet/docs/):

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
