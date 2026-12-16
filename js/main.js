/**
 * Woodwork Studio — Application Entry & State Controller
 * Loads `projects/index.json` and the active `project.json` dynamically with
 * strict separation between the visualization engine and woodworking project data.
 */

import { WoodworkScene } from './scene.js';
import { CutlistUI } from './cutlist-ui.js';
import { SheetsUI, summarizeSheets } from './sheets-ui.js';
import { SpecsUI } from './specs-ui.js';

function escapeHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

class WoodworkStudioApp {
  constructor() {
    this.indexData = null;
    this.project = null;
    this.inspectedPart = null;
    this._lastInspectKey = '';
    this.autoFadedFronts = false;

    this._cacheDom();
    this._initModules();
    this._bindEvents();
    this.boot();
  }

  _cacheDom() {
    this.dom = {
      projectSelect: document.getElementById('project-select'),
      projectSubtitle: document.getElementById('project-subtitle'),
      headerDims: document.getElementById('header-dims'),
      statusOverlay: document.getElementById('status-overlay'),
      statusSpinner: document.getElementById('status-spinner'),
      statusMessage: document.getElementById('status-message'),

      tabBtns: document.querySelectorAll('.tab-btn'),
      tabPanels: document.querySelectorAll('.tab-panel'),

      canvasMount: document.getElementById('canvas-mount'),
      overlayLabels: document.getElementById('overlay-labels'),
      controlPanel: document.getElementById('control-panel'),
      btnToggleDrawer: document.getElementById('btn-toggle-drawer'),

      camBtns: document.querySelectorAll('.cam-btn'),
      btnProjection: document.getElementById('btn-projection'),
      btnResetCam: document.getElementById('btn-reset-cam'),
      btnShowAllHidden: document.getElementById('btn-show-all-hidden'),
      btnToggleZones: document.getElementById('btn-toggle-zones'),
      btnToggleDims: document.getElementById('btn-toggle-dims'),
      btnToggleEdges: document.getElementById('btn-toggle-edges'),
      btnToggleGrid: document.getElementById('btn-toggle-grid'),

      btnOpenAll: document.getElementById('btn-open-all'),
      btnCloseAll: document.getElementById('btn-close-all'),
      sliderDoors: document.getElementById('slider-doors'),
      valDoors: document.getElementById('val-doors'),
      sliderDrawers: document.getElementById('slider-drawers'),
      valDrawers: document.getElementById('val-drawers'),
      sliderExplode: document.getElementById('slider-explode'),
      valExplode: document.getElementById('val-explode'),
      mechChipsWrap: document.getElementById('mechanism-chips'),

      sliderOpBody: document.getElementById('slider-opacity-body'),
      valOpBody: document.getElementById('val-opacity-body'),
      sliderOpFront: document.getElementById('slider-opacity-front'),
      valOpFront: document.getElementById('val-opacity-front'),
      sliderOpSchem: document.getElementById('slider-opacity-schematics'),
      valOpSchem: document.getElementById('val-opacity-schematics'),
      btnResetOpacity: document.getElementById('btn-reset-opacity'),
      chkHardware: document.getElementById('chk-hardware'),
      btnHideBack: document.getElementById('btn-hide-back'),
      btnShowAllSidebar: document.getElementById('btn-show-all-sidebar'),

      btnOverlayPieces: document.getElementById('btn-overlay-pieces'),
      btnOverlayLevels: document.getElementById('btn-overlay-levels'),
      btnOverlayRulers: document.getElementById('btn-overlay-rulers'),
      btnOverlayToddler: document.getElementById('btn-overlay-toddler'),
      chkZones: document.getElementById('chk-zones'),
      zoneLegend: document.getElementById('zone-legend'),
      btnOpenSvgModal: document.getElementById('btn-open-svg-modal'),

      // Inspector (docked in sidebar)
      inspector: document.getElementById('part-inspector'),
      inspStatePill: document.getElementById('insp-state-pill'),
      inspIdle: document.getElementById('insp-idle'),
      inspActive: document.getElementById('insp-active'),
      inspCode: document.getElementById('insp-code'),
      inspCat: document.getElementById('insp-category'),
      inspSheetPill: document.getElementById('insp-sheet-pill'),
      inspClose: document.getElementById('insp-close'),
      inspName: document.getElementById('insp-name'),
      inspDimsLabel: document.getElementById('insp-dims-label'),
      inspDimsValue: document.getElementById('insp-dims-value'),
      inspGrid: document.getElementById('insp-grid'),
      inspNotes: document.getElementById('insp-notes'),
      inspToggleMech: document.getElementById('insp-toggle-mech'),
      inspHidePart: document.getElementById('insp-hide-part'),
      inspGotoCutlist: document.getElementById('insp-goto-cutlist'),

      // SVG Lightbox Modal
      svgModal: document.getElementById('svg-modal'),
      svgModalTitle: document.getElementById('svg-modal-title'),
      svgModalNewTab: document.getElementById('svg-modal-newtab'),
      svgModalClose: document.getElementById('svg-modal-close'),
      svgModalObject: document.getElementById('svg-modal-object'),
    };
  }

  _initModules() {
    this.scene = new WoodworkScene(this.dom.canvasMount, {
      overlayEl: this.dom.overlayLabels,
      onInspect: (part, mode) => this._renderInspector(part, mode),
      onHiddenChange: (summary) => this._syncHiddenControls(summary),
    });

    this.scene.mechanisms.onChange(() => this._syncMechanismControls());

    this.cutlistUI = new CutlistUI({
      onFocusPart3D: (partId) => this.focusPartIn3D(partId),
    });

    this.sheetsUI = new SheetsUI({
      onFocusPart3D: (partId) => this.focusPartIn3D(partId),
      onOpenSvg: (path, title) => this.openSvgModal(path, title),
    });

    this.specsUI = new SpecsUI({
      onOpenSvg: (path, title) => this.openSvgModal(path, title),
    });
  }

  _bindEvents() {
    // Workspace Tabs
    this.dom.tabBtns.forEach((btn) => {
      btn.addEventListener('click', () => this.switchTab(btn.dataset.tab));
    });

    // Project switcher
    this.dom.projectSelect.addEventListener('change', () => {
      const slug = this.dom.projectSelect.value;
      const entry = (this.indexData?.projects || []).find((p) => p.slug === slug);
      if (entry) {
        const url = new URL(window.location.href);
        url.searchParams.set('project', entry.slug);
        window.history.replaceState({}, '', url);
        this.loadProject(entry.path);
      }
    });

    // Sidebar collapse
    this.dom.btnToggleDrawer.addEventListener('click', () => {
      this.dom.controlPanel.classList.toggle('collapsed');
      setTimeout(() => this.scene.resize(), 220);
    });

    // Camera presets
    this.dom.camBtns.forEach((btn) => {
      btn.addEventListener('click', () => {
        const preset = btn.dataset.cam;
        this.dom.camBtns.forEach((b) => b.classList.toggle('active', b === btn));
        this.scene.setCameraPreset(preset, true);

        // Helpful CAD convenience: Internal view automatically peeks through fronts
        if (preset === 'internal') {
          if (Number(this.dom.sliderOpFront.value) > 35) {
            this.autoFadedFronts = true;
            this._setFrontOpacityPct(14);
          }
        } else if (this.autoFadedFronts) {
          this.autoFadedFronts = false;
          this._setFrontOpacityPct(100);
        }
      });
    });

    this.dom.btnProjection.addEventListener('click', () => {
      const isOrtho = this.scene.toggleProjection();
      this.dom.btnProjection.textContent = isOrtho ? 'Ortho' : 'Persp';
      this.dom.btnProjection.classList.toggle('active', isOrtho);
    });

    this.dom.btnResetCam.addEventListener('click', () => {
      this.dom.camBtns.forEach((b) => b.classList.toggle('active', b.dataset.cam === 'iso'));
      this.scene.setCameraPreset('iso', true);
    });

    // Quick viewport toggles
    const setZones = (visible) => {
      this.scene.setZonesVisible(visible);
      this.dom.btnToggleZones.classList.toggle('active', visible);
      this.dom.chkZones.checked = visible;
      this.dom.zoneLegend.classList.toggle('hidden', !visible);
    };

    this.dom.btnToggleZones.addEventListener('click', () => setZones(!this.dom.chkZones.checked));
    this.dom.chkZones.addEventListener('change', () => setZones(this.dom.chkZones.checked));

    const setRulers = (visible) => {
      this.dom.btnToggleDims.classList.toggle('active', visible);
      this.dom.btnOverlayRulers.classList.toggle('active', visible);
      this.scene.setDimsVisible(visible);
    };

    this.dom.btnToggleDims.addEventListener('click', () => {
      setRulers(!this.dom.btnToggleDims.classList.contains('active'));
    });

    this.dom.btnOverlayRulers.addEventListener('click', () => {
      setRulers(!this.dom.btnOverlayRulers.classList.contains('active'));
    });

    this.dom.btnOverlayPieces.addEventListener('click', () => {
      const next = !this.dom.btnOverlayPieces.classList.contains('active');
      this.dom.btnOverlayPieces.classList.toggle('active', next);
      this.scene.setPieceDimsVisible(next);
    });

    this.dom.btnOverlayLevels.addEventListener('click', () => {
      const next = !this.dom.btnOverlayLevels.classList.contains('active');
      this.dom.btnOverlayLevels.classList.toggle('active', next);
      this.scene.setShelfLevelsVisible(next);
    });

    this.dom.btnOverlayToddler?.addEventListener('click', () => {
      const next = !this.dom.btnOverlayToddler.classList.contains('active');
      this.dom.btnOverlayToddler.classList.toggle('active', next);
      this.scene.setScaleFigureVisible(next);
    });

    this.dom.btnToggleEdges.addEventListener('click', () => {
      const next = !this.dom.btnToggleEdges.classList.contains('active');
      this.dom.btnToggleEdges.classList.toggle('active', next);
      this.scene.setEdgesVisible(next);
    });

    this.dom.btnToggleGrid.addEventListener('click', () => {
      const next = !this.dom.btnToggleGrid.classList.contains('active');
      this.dom.btnToggleGrid.classList.toggle('active', next);
      this.scene.setGridVisible(next);
    });

    // Kinematics controls
    this.dom.btnOpenAll.addEventListener('click', () => this.scene.mechanisms.openAll());
    this.dom.btnCloseAll.addEventListener('click', () => this.scene.mechanisms.closeAll());

    this.dom.sliderDoors.addEventListener('input', () => {
      const pct = Number(this.dom.sliderDoors.value);
      this.dom.valDoors.textContent = `${pct}%`;
      this.scene.mechanisms.setKindTarget('door', pct / 100);
    });

    this.dom.sliderDrawers.addEventListener('input', () => {
      const pct = Number(this.dom.sliderDrawers.value);
      this.dom.valDrawers.textContent = `${pct}%`;
      this.scene.mechanisms.setKindTarget('drawer', pct / 100);
    });

    this.dom.sliderExplode.addEventListener('input', () => {
      const pct = Number(this.dom.sliderExplode.value);
      this.dom.valExplode.textContent = `${pct}%`;
      this.scene.mechanisms.setExplode(pct / 100);
    });

    // Opacity sliders
    this.dom.sliderOpBody.addEventListener('input', () => {
      const pct = Number(this.dom.sliderOpBody.value);
      this.dom.valOpBody.textContent = `${pct}%`;
      this.scene.setBodyOpacity(pct / 100);
    });

    this.dom.sliderOpFront.addEventListener('input', () => {
      this.autoFadedFronts = false;
      this._setFrontOpacityPct(Number(this.dom.sliderOpFront.value));
    });

    this.dom.sliderOpSchem.addEventListener('input', () => {
      const pct = Number(this.dom.sliderOpSchem.value);
      this.dom.valOpSchem.textContent = `${pct}%`;
      this.scene.setSchematicsOpacity(pct / 100);
    });

    this.dom.btnResetOpacity.addEventListener('click', () => {
      this.autoFadedFronts = false;
      this.dom.sliderOpBody.value = '100';
      this.dom.valOpBody.textContent = '100%';
      this.scene.setBodyOpacity(1);

      this._setFrontOpacityPct(100);

      this.dom.sliderOpSchem.value = '95';
      this.dom.valOpSchem.textContent = '95%';
      this.scene.setSchematicsOpacity(0.95);
    });

    this.dom.chkHardware.addEventListener('change', () => {
      this.scene.setHardwareVisible(this.dom.chkHardware.checked);
    });

    this.dom.btnHideBack?.addEventListener('click', () => {
      this.scene.toggleHideBack();
    });

    const restoreAll = () => this.scene.showAllParts();
    this.dom.btnShowAllHidden?.addEventListener('click', restoreAll);
    this.dom.btnShowAllSidebar?.addEventListener('click', restoreAll);

    this.dom.btnOpenSvgModal.addEventListener('click', () => {
      const svgPath = this.project?.schematics?.svgFiles?.elevation;
      if (svgPath) this.openSvgModal(svgPath, 'Technical Elevation & Section Blueprint');
    });

    // Part inspector buttons
    this.dom.inspClose.addEventListener('click', () => this.scene.clearSelection());
    this.dom.inspToggleMech.addEventListener('click', () => {
      if (this.inspectedPart?.mechanismId) {
        this.scene.mechanisms.toggle(this.inspectedPart.mechanismId);
      }
    });
    this.dom.inspHidePart?.addEventListener('click', () => {
      if (this.inspectedPart?.id) {
        this.scene.hidePart(this.inspectedPart.id);
      }
    });
    this.dom.inspGotoCutlist.addEventListener('click', () => {
      if (!this.inspectedPart) return;
      this.switchTab('cutlist');
      this.cutlistUI.highlightPart(this.inspectedPart.id);
    });

    // SVG Modal close
    this.dom.svgModalClose.addEventListener('click', () => this.closeSvgModal());
    this.dom.svgModal.addEventListener('click', (e) => {
      if (e.target === this.dom.svgModal) this.closeSvgModal();
    });
    window.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') this.closeSvgModal();
    });
  }

  _setFrontOpacityPct(pct) {
    this.dom.sliderOpFront.value = String(pct);
    this.dom.valOpFront.textContent = `${pct}%`;
    this.scene.setFrontOpacity(pct / 100);
  }

  async boot() {
    try {
      this._setLoading(true, 'Loading project catalog...');
      const res = await fetch('./projects/index.json');
      if (!res.ok) throw new Error(`Unable to load projects/index.json (HTTP ${res.status})`);
      this.indexData = await res.json();

      const projects = this.indexData.projects || [];
      if (!projects.length) throw new Error('No projects defined in projects/index.json');

      this.dom.projectSelect.innerHTML = projects.map((p) => (
        `<option value="${escapeHtml(p.slug)}">${escapeHtml(p.title)}</option>`
      )).join('');

      const params = new URLSearchParams(window.location.search);
      const requestedSlug = params.get('project') || this.indexData.defaultProject || this.indexData.default || projects[0].slug;
      const chosen = projects.find((p) => p.slug === requestedSlug) || projects[0];
      this.dom.projectSelect.value = chosen.slug;

      await this.loadProject(chosen.path);
    } catch (err) {
      this._showError(err.message || String(err));
    }
  }

  async loadProject(projectJsonPath) {
    try {
      this._setLoading(true, 'Building 3D model, schematics & cutlist...');
      const res = await fetch(projectJsonPath);
      if (!res.ok) throw new Error(`Failed to fetch ${projectJsonPath} (HTTP ${res.status})`);
      const project = await res.json();
      this.project = project;

      // Update header metadata dynamically
      const meta = project.meta || {};
      const dims = meta.dimensions || {};
      const sheetSummary = summarizeSheets(project);
      document.title = `${meta.title || 'Project'} — Woodwork Studio`;
      const subtitleText = sheetSummary.total > 0
        ? `${sheetSummary.compact} (${sheetSummary.total} sheets)`
        : (meta.title || meta.slug || '');
      this.dom.projectSubtitle.textContent = subtitleText;
      this.dom.projectSubtitle.title = `${meta.title || ''} — ${sheetSummary.spaced} (${sheetSummary.total} sheets total)`;
      this.dom.headerDims.textContent = `${dims.width ?? '—'} × ${dims.height ?? '—'} × ${dims.overallDepth ?? dims.carcassDepth ?? '—'} mm`;

      // Reset sliders, scene state & UI toggles for clean project switching
      this.autoFadedFronts = false;
      this.dom.sliderDoors.value = '0';
      this.dom.valDoors.textContent = '0%';
      this.dom.sliderDrawers.value = '0';
      this.dom.valDrawers.textContent = '0%';
      this.dom.sliderExplode.value = '0';
      this.dom.valExplode.textContent = '0%';
      this.dom.sliderOpBody.value = '100';
      this.dom.valOpBody.textContent = '100%';
      this.dom.sliderOpFront.value = '100';
      this.dom.valOpFront.textContent = '100%';
      this.dom.sliderOpSchem.value = '95';
      this.dom.valOpSchem.textContent = '95%';
      this.dom.chkHardware.checked = true;
      this.dom.chkZones.checked = false;
      this.dom.btnToggleZones.classList.remove('active');
      this.dom.zoneLegend.classList.add('hidden');
      this.dom.camBtns.forEach((b) => b.classList.toggle('active', b.dataset.cam === 'iso'));

      this.scene.setBodyOpacity(1);
      this.scene.setFrontOpacity(1);
      this.scene.setSchematicsOpacity(0.95);
      this.scene.setHardwareVisible(true);

      // Load into 3D Scene & all UI tabs
      this.scene.loadProject(project);
      this.scene.setDimsVisible(this.dom.btnToggleDims.classList.contains('active'));
      this.scene.setPieceDimsVisible(this.dom.btnOverlayPieces.classList.contains('active'));
      this.scene.setShelfLevelsVisible(this.dom.btnOverlayLevels.classList.contains('active'));
      if (this.dom.btnOverlayToddler) {
        this.scene.setScaleFigureVisible(this.dom.btnOverlayToddler.classList.contains('active'));
      }
      this.scene.setGridVisible(this.dom.btnToggleGrid.classList.contains('active'));
      this.scene.setEdgesVisible(this.dom.btnToggleEdges.classList.contains('active'));
      this.cutlistUI.setProject(project);
      this.sheetsUI.setProject(project);
      this.specsUI.setProject(project);

      this._buildMechanismChips();
      this._buildZoneLegend();
      this._updateAvailableSchematics();
      this._lastInspectKey = '';
      this._renderInspector(null, 'idle');

      this._setLoading(false);
    } catch (err) {
      this._showError(err.message || String(err));
    }
  }

  _buildMechanismChips() {
    const list = this.scene.mechanisms.getList();
    const doors = list.filter((m) => m.kind === 'door');
    const drawers = list.filter((m) => m.kind === 'drawer');

    const renderGroup = (title, items) => {
      if (!items.length) return '';
      return `
        <div>
          <div class="mech-group-title">${escapeHtml(title)}</div>
          <div class="mech-chip-grid">
            ${items.map((m) => `
              <button class="mech-chip" data-mech-id="${escapeHtml(m.id)}" title="${escapeHtml(m.label)}">
                <span style="overflow:hidden;text-overflow:ellipsis;white-space:nowrap;">${escapeHtml(m.label)}</span>
                <span class="mech-chip-state">0%</span>
              </button>
            `).join('')}
          </div>
        </div>
      `;
    };

    this.dom.mechChipsWrap.innerHTML = renderGroup('Doors', doors) + renderGroup('Drawers', drawers);

    this.dom.mechChipsWrap.querySelectorAll('.mech-chip').forEach((chip) => {
      chip.addEventListener('click', () => {
        this.scene.mechanisms.toggle(chip.dataset.mechId);
      });
    });
  }

  _syncMechanismControls() {
    const doorPct = Math.round(this.scene.mechanisms.getAverageTarget('door') * 100);
    const drawerPct = Math.round(this.scene.mechanisms.getAverageTarget('drawer') * 100);
    this.dom.sliderDoors.value = String(doorPct);
    this.dom.valDoors.textContent = `${doorPct}%`;
    this.dom.sliderDrawers.value = String(drawerPct);
    this.dom.valDrawers.textContent = `${drawerPct}%`;

    this.dom.mechChipsWrap.querySelectorAll('.mech-chip').forEach((chip) => {
      const m = this.scene.mechanisms.getById(chip.dataset.mechId);
      if (!m) return;
      const pct = Math.round(m.target * 100);
      chip.classList.toggle('open', m.target > 0.05);
      const stateEl = chip.querySelector('.mech-chip-state');
      if (stateEl) stateEl.textContent = `${pct}%`;
    });
  }

  _buildZoneLegend() {
    const zones = this.project?.meta?.zones || [];
    this.dom.zoneLegend.innerHTML = zones.map((z) => `
      <div class="zone-legend-item">
        <span class="zone-swatch" style="background:${escapeHtml(z.color || '#38bdf8')}"></span>
        <span>${escapeHtml(z.name || z.label)} <span class="mono">(${z.yMin}–${z.yMax})</span></span>
      </div>
    `).join('');
  }

  _updateAvailableSchematics() {
    const hasSvg = !!this.project?.schematics?.svgFiles?.elevation;
    this.dom.btnOpenSvgModal.classList.toggle('hidden', !hasSvg);
  }

  _syncHiddenControls(summary) {
    const { count = 0, hasBackParts = false, allBackHidden = false } = summary || {};

    if (this.dom.btnHideBack) {
      this.dom.btnHideBack.classList.toggle('hidden', !hasBackParts);
      this.dom.btnHideBack.classList.toggle('active', allBackHidden);
      this.dom.btnHideBack.textContent = allBackHidden ? 'Show Back' : 'Hide Back';
    }

    const label = `Show All (${count})`;
    if (this.dom.btnShowAllHidden) {
      this.dom.btnShowAllHidden.classList.toggle('hidden', count === 0);
      this.dom.btnShowAllHidden.textContent = label;
    }
    if (this.dom.btnShowAllSidebar) {
      this.dom.btnShowAllSidebar.classList.toggle('hidden', count === 0);
      this.dom.btnShowAllSidebar.textContent = label;
    }
  }

  _renderInspector(part, mode = 'idle') {
    const resolvedMode = !part ? 'idle' : (mode === 'selected' ? 'selected' : 'hover');
    const key = `${resolvedMode}:${part?.id || ''}`;
    if (key === this._lastInspectKey) return;
    this._lastInspectKey = key;
    this.inspectedPart = part;

    // Update card border state & pill
    this.dom.inspector.classList.toggle('is-hovering', resolvedMode === 'hover');
    this.dom.inspector.classList.toggle('is-selected', resolvedMode === 'selected');

    const pill = this.dom.inspStatePill;
    pill.classList.remove('idle', 'hover', 'selected');
    pill.classList.add(resolvedMode);
    pill.textContent = resolvedMode === 'hover' ? 'Hovering' : resolvedMode === 'selected' ? 'Selected' : 'Idle';

    this.dom.inspClose.classList.toggle('hidden', resolvedMode !== 'selected');

    if (!part) {
      this.dom.inspIdle.classList.remove('hidden');
      this.dom.inspActive.classList.add('hidden');
      return;
    }

    this.dom.inspIdle.classList.add('hidden');
    this.dom.inspActive.classList.remove('hidden');

    this.dom.inspCode.textContent = part.code || part.id;
    this.dom.inspCat.textContent = (part.category || (part.isHardware ? 'hardware' : 'part')).replace(/_/g, ' ');
    this.dom.inspSheetPill.textContent = part.sheet ? `Sheet ${part.sheet}` : (part.isHardware ? 'Hardware' : 'Custom');
    this.dom.inspName.textContent = part.name || part.id;

    const [, , , dx, dy, dz] = part.box;
    const matName = this.project?.materials?.[part.material]?.name || part.material || '—';
    const hasCutDims = typeof part.cutL === 'number' && typeof part.cutW === 'number';
    const thick = part.thickness ?? Math.round(Math.min(dx, dy, dz));
    const dimsHeroStr = hasCutDims
      ? `${part.cutL} × ${part.cutW} × ${thick} mm`
      : `${Math.round(dx)} × ${Math.round(dy)} × ${Math.round(dz)} mm`;
    const boxExtentsStr = `${Math.round(dx)} × ${Math.round(dy)} × ${Math.round(dz)} mm`;

    this.dom.inspDimsLabel.textContent = hasCutDims ? 'Cut Dimensions (L × W × T)' : '3D Extents (W × H × D)';
    this.dom.inspDimsValue.textContent = dimsHeroStr;

    const ebStr = part.edgeBanding?.edges
      ? `${part.edgeBanding.edges} (${part.edgeBanding.lengthMm ?? 0} mm)`
      : 'None';
    const grainStr = part.grainAxis ? `${String(part.grainAxis).toUpperCase()}-axis` : '—';

    const kvs = [
      ['Material', matName],
      ['Edge Banding', ebStr],
      ['Grain', grainStr],
      ['3D Box (X×Y×Z)', boxExtentsStr],
    ];
    this.dom.inspGrid.innerHTML = kvs.map(([k, v]) => `
      <div class="insp-kv" title="${escapeHtml(v)}">
        <span class="insp-k">${escapeHtml(k)}</span>
        <span class="insp-v">${escapeHtml(v)}</span>
      </div>
    `).join('');

    if (part.notes) {
      this.dom.inspNotes.textContent = part.notes;
      this.dom.inspNotes.classList.remove('hidden');
    } else {
      this.dom.inspNotes.classList.add('hidden');
    }

    this.dom.inspToggleMech.classList.toggle('hidden', !part.mechanismId);
    this.dom.inspGotoCutlist.classList.toggle('hidden', !!part.isHardware);
  }

  switchTab(tabName) {
    this.dom.tabBtns.forEach((btn) => {
      const active = btn.dataset.tab === tabName;
      btn.classList.toggle('active', active);
      btn.setAttribute('aria-selected', String(active));
    });
    this.dom.tabPanels.forEach((panel) => {
      panel.classList.toggle('active', panel.id === `view-${tabName}`);
    });
    if (tabName === 'viewport') {
      requestAnimationFrame(() => this.scene.resize());
    }
  }

  focusPartIn3D(partId) {
    this.switchTab('viewport');
    requestAnimationFrame(() => {
      this.scene.resize();
      const part = this.scene.selectPartById(partId, true);
      // If inspecting an internal carcass/drawer part while fronts are solid, gently reveal it
      if (part && part.opacityGroup !== 'front' && Number(this.dom.sliderOpFront.value) > 70) {
        const cat = (part.category || '').toLowerCase();
        if (cat.includes('drawer_box') || cat === 'shelf' || cat === 'divider' || cat === 'nailer') {
          this.autoFadedFronts = true;
          this._setFrontOpacityPct(18);
        }
      }
    });
  }

  openSvgModal(path, title) {
    this.dom.svgModalTitle.textContent = title || 'Blueprint SVG';
    this.dom.svgModalNewTab.href = path;
    this.dom.svgModalObject.data = path;
    this.dom.svgModal.classList.remove('hidden');
  }

  closeSvgModal() {
    this.dom.svgModal.classList.add('hidden');
    this.dom.svgModalObject.removeAttribute('data');
  }

  _setLoading(show, msg = '') {
    this.dom.statusOverlay.classList.toggle('hidden', !show);
    this.dom.statusSpinner.classList.remove('hidden');
    if (msg) this.dom.statusMessage.textContent = msg;
  }

  _showError(msg) {
    this.dom.statusOverlay.classList.remove('hidden');
    this.dom.statusSpinner.classList.add('hidden');
    this.dom.statusMessage.innerHTML = `<strong>Unable to load project</strong><br/><span class="muted-meta">${escapeHtml(msg)}</span><br/><br/><span class="muted-meta">Serve this folder over HTTP (e.g. <code>python3 -m http.server</code>) so browser ES modules and JSON files can load.</span>`;
  }
}

new WoodworkStudioApp();
