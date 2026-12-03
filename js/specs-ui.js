/**
 * Schematics & Working Stages Plan Tab Controller
 * 100% project-agnostic:
 *   1. Hero inline SVG schematic viewer (auto-discovered from `meta.docs` & `schematics.svgFiles`)
 *   2. Compact Working Stages workshop checklist (`assembly.phases`, persisted per project in localStorage)
 *   3. Collapsed `<details>` drawer for Hardware Shopping List, Rail Reference & Archived Docs
 */

function escapeHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function formatInlineMarkdown(str) {
  return escapeHtml(str)
    .replace(/\*\*(.+?)\*\*/g, '<strong>$1</strong>')
    .replace(/`([^`]+)`/g, '<code class="mono" style="background:rgba(255,255,255,0.08);padding:1px 4px;border-radius:3px;font-size:11px;">$1</code>');
}

export class SpecsUI {
  constructor(callbacks = {}) {
    this.callbacks = callbacks;
    this.project = null;
    this.svgDocs = [];
    this.activeSvgIdx = 0;

    this.els = {
      svgHero: document.getElementById('specs-svg-hero'),
      stages: document.getElementById('specs-stages'),
      extras: document.getElementById('specs-extras'),
    };
  }

  setProject(project) {
    this.project = project;
    this.svgDocs = this._collectSvgDocs(project);
    this.activeSvgIdx = 0;

    this._renderSvgHero();
    this._renderWorkingStages();
    this._renderCollapsedExtras();
  }

  _collectSvgDocs(project) {
    const found = [];
    const seen = new Set();
    const pushDoc = (path, title) => {
      if (!path || seen.has(path)) return;
      seen.add(path);
      found.push({ path, title: title || path.split('/').pop() });
    };

    // Prioritize primary elevation schematic first if present
    const svgFiles = project.schematics?.svgFiles || {};
    if (svgFiles.elevation) {
      const match = (project.meta?.docs || []).find((d) => d.path === svgFiles.elevation);
      pushDoc(svgFiles.elevation, match?.title || 'Elevation & Section Blueprint');
    }

    // Add any SVG entries from `meta.docs`
    for (const doc of project.meta?.docs || []) {
      if (doc.type === 'svg' || String(doc.path || '').toLowerCase().endsWith('.svg')) {
        pushDoc(doc.path, doc.title || doc.label);
      }
    }

    // Add any remaining SVG paths from `schematics.svgFiles` or `schematics.views.*.svgPath`
    for (const [k, p] of Object.entries(svgFiles)) {
      if (typeof p === 'string') pushDoc(p, k.replace(/_/g, ' '));
    }
    const views = project.schematics?.views || {};
    for (const [k, v] of Object.entries(views)) {
      if (v && typeof v.svgPath === 'string') pushDoc(v.svgPath, v.title || k.replace(/_/g, ' '));
    }

    return found;
  }

  _renderSvgHero() {
    if (!this.els.svgHero) return;
    if (!this.svgDocs.length) {
      this.els.svgHero.classList.add('hidden');
      return;
    }
    this.els.svgHero.classList.remove('hidden');

    const active = this.svgDocs[this.activeSvgIdx] || this.svgDocs[0];
    const pillsHtml = this.svgDocs.length > 1
      ? `<div class="svg-pill-group">
          ${this.svgDocs.map((doc, idx) => `
            <button class="svg-pill ${idx === this.activeSvgIdx ? 'active' : ''}" data-svg-idx="${idx}">
              ${escapeHtml(doc.title)}
            </button>
          `).join('')}
        </div>`
      : '';

    this.els.svgHero.innerHTML = `
      <div class="plan-card-head">
        <h2>
          <span>Technical Schematics</span>
          <span class="muted-meta" style="font-weight:400; font-size:12px;">${escapeHtml(active.title)}</span>
        </h2>
        <div class="plan-head-actions">
          ${pillsHtml}
          <button id="btn-hero-svg-modal" class="btn-xs btn-cyan">Open Full Size</button>
          <a class="btn-xs" href="${escapeHtml(active.path)}" target="_blank" rel="noopener">New Tab</a>
        </div>
      </div>
      <div class="svg-hero-stage">
        <img class="svg-hero-img" src="${escapeHtml(active.path)}" alt="${escapeHtml(active.title)}" />
      </div>
    `;

    this.els.svgHero.querySelectorAll('.svg-pill').forEach((btn) => {
      btn.addEventListener('click', () => {
        this.activeSvgIdx = Number(btn.dataset.svgIdx);
        this._renderSvgHero();
      });
    });

    const modalBtn = this.els.svgHero.querySelector('#btn-hero-svg-modal');
    if (modalBtn) {
      modalBtn.addEventListener('click', () => {
        if (this.callbacks.onOpenSvg) {
          this.callbacks.onOpenSvg(active.path, active.title);
        }
      });
    }
  }

  _getStorageKey() {
    const slug = this.project?.meta?.slug || 'default';
    return `woodwork_studio_steps_v1_${slug}`;
  }

  _loadCheckedSteps() {
    try {
      const raw = window.localStorage.getItem(this._getStorageKey());
      return new Set(raw ? JSON.parse(raw) : []);
    } catch {
      return new Set();
    }
  }

  _saveCheckedSteps(set) {
    try {
      window.localStorage.setItem(this._getStorageKey(), JSON.stringify([...set]));
    } catch {
      // Ignore storage quota / private mode failures
    }
  }

  _renderWorkingStages() {
    if (!this.els.stages) return;
    const asm = this.project?.assembly || {};
    const phases = asm.phases || [];
    const safety = asm.safetyChecklist || [];

    if (!phases.length && !safety.length) {
      this.els.stages.classList.add('hidden');
      return;
    }
    this.els.stages.classList.remove('hidden');

    const checked = this._loadCheckedSteps();
    let totalSteps = 0;
    for (const ph of phases) totalSteps += (ph.steps || []).length;
    const checkedCount = [...checked].filter((id) => {
      const [pi, si] = id.split('-').map(Number);
      return phases[pi]?.steps?.[si] !== undefined;
    }).length;

    this.els.stages.innerHTML = `
      <div class="plan-card-head">
        <h2>
          <span>Working Stages</span>
          <span id="stages-progress-pill" class="stages-progress-pill">${checkedCount} / ${totalSteps} done</span>
        </h2>
        <div class="plan-head-actions">
          <button id="btn-reset-stages" class="btn-xs ${checkedCount === 0 ? 'hidden' : ''}">Reset Checks</button>
        </div>
      </div>

      <div class="stages-grid">
        ${phases.map((ph, pIdx) => `
          <div class="stage-card">
            <div class="stage-card-head">
              <span class="stage-num">Stage ${escapeHtml(ph.phase ?? pIdx + 1)}</span>
              <h3>${escapeHtml(ph.title || '')}</h3>
            </div>
            <div class="stage-steps">
              ${(ph.steps || []).map((step, sIdx) => {
                const sid = `${pIdx}-${sIdx}`;
                const isDone = checked.has(sid);
                return `
                  <label class="stage-step-row ${isDone ? 'done' : ''}">
                    <input type="checkbox" data-step-id="${sid}" ${isDone ? 'checked' : ''} />
                    <span>${formatInlineMarkdown(step)}</span>
                  </label>
                `;
              }).join('')}
            </div>
          </div>
        `).join('')}
      </div>

      ${safety.length ? `
        <div class="safety-strip">
          <div class="safety-strip-title">Safety &amp; Anti-Tip Must-Dos</div>
          <ul>
            ${safety.map((s) => `<li>${formatInlineMarkdown(s)}</li>`).join('')}
          </ul>
        </div>
      ` : ''}
    `;

    const updateProgressUI = () => {
      const curChecked = this._loadCheckedSteps();
      const count = [...curChecked].filter((id) => {
        const [pi, si] = id.split('-').map(Number);
        return phases[pi]?.steps?.[si] !== undefined;
      }).length;
      const pill = this.els.stages.querySelector('#stages-progress-pill');
      const resetBtn = this.els.stages.querySelector('#btn-reset-stages');
      if (pill) pill.textContent = `${count} / ${totalSteps} done`;
      if (resetBtn) resetBtn.classList.toggle('hidden', count === 0);
    };

    this.els.stages.querySelectorAll('input[data-step-id]').forEach((cb) => {
      cb.addEventListener('change', () => {
        const set = this._loadCheckedSteps();
        const sid = cb.dataset.stepId;
        if (cb.checked) set.add(sid);
        else set.delete(sid);
        this._saveCheckedSteps(set);
        cb.closest('.stage-step-row')?.classList.toggle('done', cb.checked);
        updateProgressUI();
      });
    });

    const resetBtn = this.els.stages.querySelector('#btn-reset-stages');
    if (resetBtn) {
      resetBtn.addEventListener('click', () => {
        this._saveCheckedSteps(new Set());
        this._renderWorkingStages();
      });
    }
  }

  _renderCollapsedExtras() {
    if (!this.els.extras) return;
    const bom = this.project?.hardware?.bom || [];
    const railChecklist = this.project?.hardware?.railChecklist || [];
    const railAdj = this.project?.hardware?.railAdjustments || this.project?.hardware?.parametricTable;
    const docs = this.project?.meta?.docs || [];

    // Build parametric table HTML if available
    let railTableHtml = '';
    if (railAdj) {
      let columns = [];
      let rows = [];
      if (Array.isArray(railAdj) && railAdj.length) {
        columns = Object.keys(railAdj[0]);
        rows = railAdj.map((obj) => columns.map((k) => obj[k]));
      } else if (Array.isArray(railAdj.columns) && Array.isArray(railAdj.rows)) {
        columns = railAdj.columns;
        rows = railAdj.rows;
      }
      if (columns.length) {
        railTableHtml = `
          <div>
            <div class="drawer-subhead">Parametric Slide Adjustment Lookup</div>
            <div class="table-card">
              <table class="data-table">
                <thead>
                  <tr>${columns.map((c) => `<th>${escapeHtml(c.replace(/([A-Z])/g, ' $1').replace(/_/g, ' ').trim())}</th>`).join('')}</tr>
                </thead>
                <tbody>
                  ${rows.map((r) => `
                    <tr>${r.map((cell, ci) => `<td class="${ci === 0 ? 'mono' : ''}">${escapeHtml(cell)}</td>`).join('')}</tr>
                  `).join('')}
                </tbody>
              </table>
            </div>
          </div>
        `;
      }
    }

    this.els.extras.innerHTML = `
      <details class="plan-drawer">
        <summary>
          <span class="drawer-summary-left">
            <span class="drawer-chevron">&#9656;</span>
            <span>Hardware Shopping List &amp; Full Docs</span>
          </span>
          <span class="drawer-badges">
            ${bom.length ? `<span class="tab-badge">${bom.length} hardware</span>` : ''}
            ${docs.length ? `<span class="tab-badge">${docs.length} docs</span>` : ''}
          </span>
        </summary>

        <div class="drawer-body">
          ${docs.length ? `
            <div>
              <div class="drawer-subhead">Archived Plans, Blueprints &amp; Scripts</div>
              <div class="docs-strip">
                ${docs.map((doc, idx) => `
                  <a class="doc-pill-link" href="${escapeHtml(doc.path)}" target="_blank" rel="noopener" data-doc-idx="${idx}">
                    <span>${escapeHtml(doc.title || doc.label || doc.path)}</span>
                    <span class="doc-type">${escapeHtml(doc.type || 'file')}</span>
                  </a>
                `).join('')}
              </div>
            </div>
          ` : ''}

          ${bom.length ? `
            <div>
              <div class="drawer-subhead">Hardware Bill of Materials</div>
              <div class="table-card">
                <table class="data-table">
                  <thead>
                    <tr>
                      <th>Item</th>
                      <th>Specification</th>
                      <th>Qty</th>
                      <th>Purpose / Notes</th>
                    </tr>
                  </thead>
                  <tbody>
                    ${bom.map((row) => `
                      <tr>
                        <td><strong>${escapeHtml(row.item || row.name)}</strong></td>
                        <td class="mono">${escapeHtml(row.spec || row.specification || '—')}</td>
                        <td class="mono">${escapeHtml(row.qty ?? row.quantity ?? '—')}${row.unit ? ` ${escapeHtml(row.unit)}` : ''}</td>
                        <td class="muted-meta">${escapeHtml(row.purpose || row.notes || '—')}</td>
                      </tr>
                    `).join('')}
                  </tbody>
                </table>
              </div>
            </div>
          ` : ''}

          ${railChecklist.length ? `
            <div>
              <div class="drawer-subhead">Drawer Slide Pre-Cut Verification Checklist</div>
              <div class="rail-subgrid">
                ${railChecklist.map((c, idx) => `
                  <div class="check-card">
                    <div class="check-card-head">
                      <span>${escapeHtml(c.step ?? idx + 1)}. ${escapeHtml(c.title || c.measure || '')}</span>
                      ${c.target || c.assumed ? `<span class="code-pill">${escapeHtml(c.target || c.assumed)}</span>` : ''}
                    </div>
                    <p>${escapeHtml(c.why || c.description || c.measure || c.notes || '')}</p>
                  </div>
                `).join('')}
              </div>
            </div>
          ` : ''}

          ${railTableHtml}
        </div>
      </details>
    `;

    // Let SVG links open in lightbox on normal click
    this.els.extras.querySelectorAll('.doc-pill-link').forEach((link) => {
      const doc = docs[Number(link.dataset.docIdx)];
      if (doc && (doc.type === 'svg' || String(doc.path).endsWith('.svg'))) {
        link.addEventListener('click', (e) => {
          if (e.metaKey || e.ctrlKey) return;
          e.preventDefault();
          if (this.callbacks.onOpenSvg) {
            this.callbacks.onOpenSvg(doc.path, doc.title || doc.label || 'Blueprint SVG');
          }
        });
      }
    });
  }
}
