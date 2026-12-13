/**
 * Cutlist Tab Controller
 * Renders wooden parts from `project.parts`, material & edge-banding totals,
 * search/category/sheet/material filtering, sorting, CSV export, and "Inspect in 3D" links.
 */

import { summarizeSheets, formatSheetThicknessTag } from './sheets-ui.js';

function escapeHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

function formatEdgeBanding(eb) {
  if (!eb) return '—';
  if (typeof eb === 'string') return eb;
  const parts = [];
  if (eb.edges) parts.push(eb.edges);
  if (typeof eb.lengthMm === 'number' && eb.lengthMm > 0) {
    parts.push(`${eb.lengthMm} mm`);
  }
  if (eb.optional) parts.push('(opt)');
  return parts.length ? parts.join(' · ') : '—';
}

export class CutlistUI {
  constructor(callbacks = {}) {
    this.callbacks = callbacks;
    this.project = null;
    this.woodParts = [];
    this.sortKey = 'code';
    this.sortAsc = true;
    this.highlightedPartId = null;

    this.els = {
      kpis: document.getElementById('cutlist-kpis'),
      search: document.getElementById('cutlist-search'),
      cat: document.getElementById('cutlist-cat'),
      sheet: document.getElementById('cutlist-sheet'),
      mat: document.getElementById('cutlist-mat'),
      count: document.getElementById('cutlist-result-count'),
      tbody: document.getElementById('cutlist-tbody'),
      exportBtn: document.getElementById('btn-export-csv'),
      tabBadge: document.getElementById('tab-cutlist-count'),
    };

    this._bindEvents();
  }

  _bindEvents() {
    const rerender = () => this.renderTable();
    this.els.search?.addEventListener('input', rerender);
    this.els.cat?.addEventListener('change', rerender);
    this.els.sheet?.addEventListener('change', rerender);
    this.els.mat?.addEventListener('change', rerender);

    document.querySelectorAll('#cutlist-table th[data-sort]').forEach((th) => {
      th.addEventListener('click', () => {
        const key = th.dataset.sort;
        if (this.sortKey === key) this.sortAsc = !this.sortAsc;
        else {
          this.sortKey = key;
          this.sortAsc = true;
        }
        this.renderTable();
      });
    });

    this.els.exportBtn?.addEventListener('click', () => this.exportCsv());
  }

  setProject(project) {
    this.project = project;
    this.woodParts = (project.parts || []).filter((p) => !p.isHardware);
    this.highlightedPartId = null;

    if (this.els.tabBadge) {
      this.els.tabBadge.textContent = String(this.woodParts.length);
    }

    this._populateFilters();
    this._renderKpis();
    this.renderTable();
  }

  highlightPart(partId) {
    this.highlightedPartId = partId;
    if (this.els.search) this.els.search.value = '';
    if (this.els.cat) this.els.cat.value = '';
    if (this.els.sheet) this.els.sheet.value = '';
    if (this.els.mat) this.els.mat.value = '';
    this.renderTable();

    const row = this.els.tbody?.querySelector(`tr[data-part-id="${CSS.escape(partId)}"]`);
    if (row) row.scrollIntoView({ behavior: 'smooth', block: 'center' });
  }

  _populateFilters() {
    const fillSelect = (el, values, placeholder, labelFn = (v) => v) => {
      if (!el) return;
      el.innerHTML = `<option value="">${escapeHtml(placeholder)}</option>`;
      for (const v of values) {
        const opt = document.createElement('option');
        opt.value = String(v);
        opt.textContent = labelFn(v);
        el.appendChild(opt);
      }
    };

    const cats = [...new Set(this.woodParts.map((p) => p.category).filter(Boolean))].sort();
    const sheets = [...new Set(this.woodParts.map((p) => p.sheet).filter((s) => s !== null && s !== undefined))]
      .sort((a, b) => Number(a) - Number(b));
    const mats = [...new Set(this.woodParts.map((p) => p.material).filter(Boolean))].sort();
    const matDefs = this.project.materials || {};
    const summary = summarizeSheets(this.project);
    const sheetByNum = new Map((this.project.sheets || []).map((s, idx) => [String(s.sheetNumber ?? idx + 1), s]));

    fillSelect(this.els.cat, cats, 'All categories', (c) => c.replace(/_/g, ' '));
    fillSelect(this.els.sheet, sheets, 'All sheets', (s) => {
      const sh = sheetByNum.get(String(s));
      const tag = sh ? formatSheetThicknessTag(sh, this.project, summary).text : '';
      return tag ? `Sheet ${s} (${tag})` : `Sheet ${s}`;
    });
    fillSelect(this.els.mat, mats, 'All materials', (m) => matDefs[m]?.name || m);
  }

  _renderKpis() {
    if (!this.els.kpis) return;
    const stock = this.project.meta?.stock || {};
    const summary = summarizeSheets(this.project);
    const eb = this.project.edgeBandingSummary || {};

    // Compute total wood area in m²
    let totalAreaM2 = 0;
    let totalEdgeMm = 0;
    for (const p of this.woodParts) {
      const l = p.cutL || 0;
      const w = p.cutW || 0;
      totalAreaM2 += (l * w) / 1_000_000;
      if (p.edgeBanding && typeof p.edgeBanding.lengthMm === 'number') {
        totalEdgeMm += p.edgeBanding.lengthMm;
      }
    }

    const edgeDisplay = typeof eb.totalM === 'number'
      ? `${eb.totalM.toFixed(1)} m`
      : typeof eb.totalLinearMeters === 'number'
        ? `${eb.totalLinearMeters.toFixed(1)} m`
        : `${(totalEdgeMm / 1000).toFixed(1)} m`;

    const orderM = typeof eb.recommendedOrderM === 'number' && eb.recommendedOrderM > 0
      ? eb.recommendedOrderM
      : (typeof eb.totalM === 'number' && eb.totalM > 0 ? Math.ceil(eb.totalM * 1.15) : 0);
    const edgeSub = orderM > 0
      ? `Exposed ${eb.exposedM?.toFixed(1) ?? '—'} m · Order ~${orderM} m roll`
      : eb.recommendedPurchase || eb.notes || `Measured ${(totalEdgeMm / 1000).toFixed(2)} m`;
    const stockDims = stock.sheetLength && stock.sheetWidth
      ? `${stock.sheetLength} × ${stock.sheetWidth} mm`
      : 'Custom stock';
    const kerfSub = stock.kerf ? `${stock.kerf} mm kerf · ${stock.edgeTrim ?? 0} mm trim` : '';

    const kpis = [
      {
        label: 'Wooden Parts',
        value: String(this.woodParts.length),
        sub: `${totalAreaM2.toFixed(2)} m² net panel area`,
      },
      {
        label: 'Plywood Sheets',
        value: summary.spaced,
        sub: `${summary.total} sheets total · ${stockDims}`,
        compact: summary.groups.length > 1,
      },
      {
        label: 'Edge Banding',
        value: edgeDisplay,
        sub: edgeSub,
      },
      {
        label: 'Primary Thickness',
        value: stock.thickness ? `${stock.thickness} mm` : '—',
        sub: kerfSub || (stock.backThickness ? `Back: ${stock.backThickness} mm` : ''),
      },
    ];

    this.els.kpis.innerHTML = kpis.map((k) => `
      <div class="kpi-card">
        <div class="kpi-label">${escapeHtml(k.label)}</div>
        <div class="kpi-value ${k.compact ? 'kpi-value-compact' : ''}">${escapeHtml(k.value)}</div>
        <div class="kpi-sub">${escapeHtml(k.sub)}</div>
      </div>
    `).join('');
  }

  _getFilteredParts() {
    const q = (this.els.search?.value || '').trim().toLowerCase();
    const cat = this.els.cat?.value || '';
    const sheet = this.els.sheet?.value || '';
    const mat = this.els.mat?.value || '';

    const list = this.woodParts.filter((p) => {
      if (cat && p.category !== cat) return false;
      if (sheet && String(p.sheet) !== sheet) return false;
      if (mat && p.material !== mat) return false;
      if (q) {
        const hay = `${p.code} ${p.id} ${p.name} ${p.category} ${p.notes || ''}`.toLowerCase();
        if (!hay.includes(q)) return false;
      }
      return true;
    });

    const dir = this.sortAsc ? 1 : -1;
    list.sort((a, b) => {
      let va = a[this.sortKey];
      let vb = b[this.sortKey];
      if (this.sortKey === 'edgeBanding') {
        va = a.edgeBanding?.lengthMm || 0;
        vb = b.edgeBanding?.lengthMm || 0;
      }
      if (typeof va === 'number' && typeof vb === 'number') return (va - vb) * dir;
      return String(va ?? '').localeCompare(String(vb ?? ''), undefined, { numeric: true }) * dir;
    });

    return list;
  }

  renderTable() {
    if (!this.els.tbody || !this.project) return;
    const rows = this._getFilteredParts();
    const mats = this.project.materials || {};

    if (this.els.count) {
      this.els.count.textContent = `Showing ${rows.length} of ${this.woodParts.length} wooden parts`;
    }

    this.els.tbody.innerHTML = rows.map((p) => {
      const matName = mats[p.material]?.name || p.material || '—';
      const sizeStr = `${p.cutL ?? Math.round(p.box[3])} × ${p.cutW ?? Math.round(p.box[4])} × ${p.thickness ?? Math.round(Math.min(p.box[3], p.box[4], p.box[5]))}`;
      const sheetStr = p.sheet ? `S${p.sheet}` : '—';
      const ebStr = formatEdgeBanding(p.edgeBanding);
      const isHl = p.id === this.highlightedPartId;

      return `
        <tr data-part-id="${escapeHtml(p.id)}" class="${isHl ? 'row-highlighted' : ''}">
          <td>
            <strong>${escapeHtml(p.name)}</strong>
            ${p.notes ? `<div class="muted-meta">${escapeHtml(p.notes)}</div>` : ''}
          </td>
          <td><span class="code-pill">${escapeHtml(p.code)}</span></td>
          <td><span class="cat-badge">${escapeHtml((p.category || '').replace(/_/g, ' '))}</span></td>
          <td class="mono">${escapeHtml(sizeStr)}</td>
          <td>${escapeHtml(matName)}</td>
          <td class="mono">${escapeHtml((p.grainAxis || '—').toUpperCase())}</td>
          <td class="mono">${escapeHtml(sheetStr)}</td>
          <td>${escapeHtml(ebStr)}</td>
          <td class="col-action">
            <button class="btn-xs btn-accent" data-inspect-id="${escapeHtml(p.id)}">3D View</button>
          </td>
        </tr>
      `;
    }).join('');

    this.els.tbody.querySelectorAll('button[data-inspect-id]').forEach((btn) => {
      btn.addEventListener('click', () => {
        if (this.callbacks.onFocusPart3D) {
          this.callbacks.onFocusPart3D(btn.dataset.inspectId);
        }
      });
    });
  }

  exportCsv() {
    const rows = this._getFilteredParts();
    const header = ['Code', 'ID', 'Name', 'Category', 'CutL_mm', 'CutW_mm', 'Thickness_mm', 'Material', 'Grain', 'Sheet', 'EdgeBanding', 'Notes'];
    const escapeCsv = (v) => `"${String(v ?? '').replace(/"/g, '""')}"`;

    const lines = [header.join(',')];
    for (const p of rows) {
      lines.push([
        p.code,
        p.id,
        p.name,
        p.category,
        p.cutL ?? '',
        p.cutW ?? '',
        p.thickness ?? '',
        p.material ?? '',
        p.grainAxis ?? '',
        p.sheet ?? '',
        formatEdgeBanding(p.edgeBanding),
        p.notes ?? '',
      ].map(escapeCsv).join(','));
    }

    const blob = new Blob([lines.join('\n')], { type: 'text/csv;charset=utf-8;' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${this.project?.meta?.slug || 'woodwork'}-cutlist.csv`;
    a.click();
    URL.revokeObjectURL(url);
  }
}
