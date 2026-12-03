/**
 * Hardware, Rail Specs, Assembly Steps & Archived Docs Tab Controller
 * Driven 100% by `project.meta`, `project.hardware`, and `project.assembly`.
 */

function escapeHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

export class SpecsUI {
  constructor(callbacks = {}) {
    this.callbacks = callbacks;
    this.els = {
      overview: document.getElementById('specs-overview'),
      docs: document.getElementById('specs-docs'),
      bom: document.getElementById('specs-bom'),
      railChecklist: document.getElementById('specs-rail-checklist'),
      railTable: document.getElementById('specs-rail-table'),
      assembly: document.getElementById('specs-assembly'),
    };
  }

  setProject(project) {
    this._renderOverview(project);
    this._renderDocs(project);
    this._renderBom(project);
    this._renderRailChecklist(project);
    this._renderRailTable(project);
    this._renderAssembly(project);
  }

  _renderOverview(project) {
    if (!this.els.overview) return;
    const meta = project.meta || {};
    const d = meta.dimensions || {};
    const zones = meta.zones || [];

    const dimsSummary = [
      d.width ? `Width: ${d.width} mm` : '',
      d.height ? `Height: ${d.height} mm` : '',
      d.carcassDepth ? `Carcass Depth: ${d.carcassDepth} mm` : '',
      d.overallDepth ? `Overall Depth: ${d.overallDepth} mm` : '',
    ].filter(Boolean).join(' · ');

    this.els.overview.innerHTML = `
      <h2>Project Overview</h2>
      <p style="margin:0 0 8px; color:var(--text-primary); font-weight:550;">${escapeHtml(meta.title || '')}</p>
      <p style="margin:0 0 10px; color:var(--text-secondary);">${escapeHtml(meta.summary || '')}</p>
      <div class="mono" style="font-size:12px; color:var(--accent-bright);">${escapeHtml(dimsSummary)}</div>
      ${zones.length ? `
        <div class="zone-cards">
          ${zones.map((z) => `
            <div class="zone-card" style="border-left-color:${escapeHtml(z.color || '#38bdf8')}">
              <div>
                <strong>${escapeHtml(z.name || z.label)} <span class="mono muted-meta">(${z.yMin}–${z.yMax} mm)</span></strong>
                <p>${escapeHtml(z.description || '')}</p>
              </div>
            </div>
          `).join('')}
        </div>
      ` : ''}
    `;
  }

  _renderDocs(project) {
    if (!this.els.docs) return;
    const docs = project.meta?.docs || [];
    if (!docs.length) {
      this.els.docs.innerHTML = '<h2>Project Documentation</h2><p class="muted-meta">No linked documentation files.</p>';
      return;
    }

    this.els.docs.innerHTML = `
      <h2>Project Plans, Blueprints &amp; Scripts</h2>
      <div class="docs-list">
        ${docs.map((doc, idx) => `
          <a class="doc-link" href="${escapeHtml(doc.path)}" target="_blank" rel="noopener" data-doc-idx="${idx}">
            <span>${escapeHtml(doc.title || doc.label || doc.path)}</span>
            <span class="doc-type">${escapeHtml(doc.type || 'file')}</span>
          </a>
        `).join('')}
      </div>
    `;

    // Let SVG docs preview right inside the clean lightbox modal on normal click
    this.els.docs.querySelectorAll('.doc-link').forEach((link) => {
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

  _renderBom(project) {
    if (!this.els.bom) return;
    const bom = project.hardware?.bom || [];
    if (!bom.length) {
      this.els.bom.classList.add('hidden');
      return;
    }
    this.els.bom.classList.remove('hidden');

    this.els.bom.innerHTML = `
      <h2>Hardware Bill of Materials <span class="muted-meta">${bom.length} items</span></h2>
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
    `;
  }

  _renderRailChecklist(project) {
    if (!this.els.railChecklist) return;
    const list = project.hardware?.railChecklist || [];
    if (!list.length) {
      this.els.railChecklist.classList.add('hidden');
      return;
    }
    this.els.railChecklist.classList.remove('hidden');

    this.els.railChecklist.innerHTML = `
      <h2>Drawer Slide Pre-Cut Verification Checklist</h2>
      <div class="checklist-items">
        ${list.map((c, idx) => `
          <div class="check-card">
            <div class="check-card-head">
              <span>${escapeHtml(c.step ?? idx + 1)}. ${escapeHtml(c.title || c.measure || '')}</span>
              ${c.target || c.assumed ? `<span class="code-pill">${escapeHtml(c.target || c.assumed)}</span>` : ''}
            </div>
            <p>${escapeHtml(c.why || c.description || c.measure || c.notes || '')}</p>
          </div>
        `).join('')}
      </div>
    `;
  }

  _renderRailTable(project) {
    if (!this.els.railTable) return;
    const adj = project.hardware?.railAdjustments || project.hardware?.parametricTable;
    if (!adj) {
      this.els.railTable.classList.add('hidden');
      return;
    }
    this.els.railTable.classList.remove('hidden');

    // Support both { columns, rows } and array-of-objects formats cleanly
    let columns = [];
    let rows = [];
    if (Array.isArray(adj)) {
      if (adj.length) {
        columns = Object.keys(adj[0]);
        rows = adj.map((obj) => columns.map((k) => obj[k]));
      }
    } else if (Array.isArray(adj.columns) && Array.isArray(adj.rows)) {
      columns = adj.columns;
      rows = adj.rows;
    }

    if (!columns.length) {
      this.els.railTable.classList.add('hidden');
      return;
    }

    this.els.railTable.innerHTML = `
      <h2>Parametric Rail Adjustment Table</h2>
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
    `;
  }

  _renderAssembly(project) {
    if (!this.els.assembly) return;
    const asm = project.assembly || {};
    const phases = asm.phases || [];
    const safety = asm.safetyChecklist || [];

    if (!phases.length && !safety.length) {
      this.els.assembly.classList.add('hidden');
      return;
    }
    this.els.assembly.classList.remove('hidden');

    this.els.assembly.innerHTML = `
      <h2>Shop Assembly Sequence</h2>
      <div class="phase-grid">
        ${phases.map((ph, idx) => `
          <div class="phase-card">
            <h3>Phase ${escapeHtml(ph.phase ?? idx + 1)}: ${escapeHtml(ph.title || '')}</h3>
            ${ph.summary ? `<p class="muted-meta" style="margin:0 0 8px;">${escapeHtml(ph.summary)}</p>` : ''}
            <ul>
              ${(ph.steps || []).map((st) => `<li>${escapeHtml(st)}</li>`).join('')}
            </ul>
          </div>
        `).join('')}
      </div>
      ${safety.length ? `
        <div class="safety-banner">
          <h3>Critical Safety &amp; Anti-Tip Checklist</h3>
          <ul>
            ${safety.map((s) => `<li>${escapeHtml(s)}</li>`).join('')}
          </ul>
        </div>
      ` : ''}
    `;
  }
}
