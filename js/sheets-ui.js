/**
 * Interactive 2D Sheet Nesting & Shop Cut Sequence Viewer
 * Renders exact millimeter SVG sheet layouts from `project.sheets` with trim borders,
 * kerf spacing, primary rip lines, grain arrows, offcuts, hover info, and click-to-3D.
 */

import { buildPartLabelMap, resolvePartShortName, annotateStepWithPartNames } from './part-labels.js';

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
    .replace(/`([^`]+)`/g, '<code class="mono" style="background:rgba(255,255,255,0.08);padding:1px 5px;border-radius:3px;font-size:11.5px;">$1</code>');
}

const CATEGORY_COLORS = [
  '#d8b686',
  '#c9a270',
  '#e0c49a',
  '#c29c6d',
  '#d3ae7f',
  '#b99262',
];

function colorForCode(code) {
  let h = 0;
  const s = String(code || '');
  for (let i = 0; i < s.length; i++) h = ((h << 5) - h + s.charCodeAt(i)) | 0;
  return CATEGORY_COLORS[Math.abs(h) % CATEGORY_COLORS.length];
}

/**
 * Summarizes `project.sheets` grouped by thickness (thickest -> thinnest).
 * 100% project-agnostic: works for single- or multi-thickness woodworking projects.
 */
export function summarizeSheets(project) {
  const sheets = project?.sheets || [];
  const mats = project?.materials || {};
  const byThick = new Map();

  for (const s of sheets) {
    const rawThick = s.thickness ?? mats[s.material]?.thickness ?? 0;
    const thick = Number(rawThick) || 0;
    if (!byThick.has(thick)) {
      byThick.set(thick, { thickness: thick, count: 0, sheets: [], grossSum: 0, isBack: true });
    }
    const g = byThick.get(thick);
    g.count += 1;
    g.sheets.push(s);
    g.grossSum += Number(s.utilizationGrossPct ?? s.utilizationPct ?? 0);

    const placements = s.placements || [];
    const titleLower = String(s.title || '').toLowerCase();
    const matLower = String(s.material || '').toLowerCase();
    const sheetIsBack =
      (placements.length > 0 && placements.every((pl) => String(pl.category || '').toLowerCase() === 'back')) ||
      titleLower.includes('back') ||
      matLower.includes('back');
    if (!sheetIsBack) g.isBack = false;
  }

  const groups = Array.from(byThick.values())
    .sort((a, b) => b.thickness - a.thickness)
    .map((g) => ({
      ...g,
      avgGrossPct: g.count ? g.grossSum / g.count : 0,
    }));

  // Only tag a group as "Back" if there are multiple thicknesses and it's thinner than primary
  const maxThick = groups[0]?.thickness || 0;
  for (const g of groups) {
    if (g.thickness === maxThick) g.isBack = false;
  }

  const spaced = groups.length
    ? groups.map((g) => (g.thickness ? `${g.count} × ${g.thickness}mm` : `${g.count}`)).join(' + ')
    : '—';
  const compact = groups.length
    ? groups.map((g) => (g.thickness ? `${g.count}×${g.thickness}mm` : `${g.count}`)).join(' + ')
    : '—';
  const badge = groups.length > 1
    ? groups.map((g) => (g.thickness ? `${g.count}×${g.thickness}` : `${g.count}`)).join('+')
    : String(sheets.length || '—');

  return {
    total: sheets.length,
    groups,
    primary: groups[0] || null,
    secondary: groups.slice(1),
    spaced,
    compact,
    badge,
  };
}

export function formatSheetThicknessTag(sheet, project, summary) {
  const mats = project?.materials || {};
  const thick = Number(sheet.thickness ?? mats[sheet.material]?.thickness ?? 0);
  if (!thick) return { text: '', isThin: false };
  const primaryThick = summary?.primary?.thickness || thick;
  const isThin = summary && summary.groups.length > 1 && thick < primaryThick;
  const placements = sheet.placements || [];
  const isBack = isThin && (
    (placements.length > 0 && placements.every((pl) => String(pl.category || '').toLowerCase() === 'back')) ||
    String(sheet.title || '').toLowerCase().includes('back')
  );
  return {
    text: isBack ? `${thick}mm Back` : `${thick}mm`,
    isThin,
  };
}

export class SheetsUI {
  constructor(callbacks = {}) {
    this.callbacks = callbacks;
    this.project = null;
    this.activeIdx = 0;
    this.showRoughCuts = true;

    this.els = {
      pills: document.getElementById('sheet-pills'),
      kpis: document.getElementById('sheets-summary-kpis'),
      title: document.getElementById('sheet-active-title'),
      meta: document.getElementById('sheet-active-meta'),
      stage: document.getElementById('sheet-svg-stage'),
      hoverBar: document.getElementById('sheet-hover-bar'),
      steps: document.getElementById('sheet-cut-steps'),
      partsList: document.getElementById('sheet-parts-list'),
      svgBtn: document.getElementById('btn-view-sheets-svg'),
      tabBadge: document.getElementById('tab-sheets-count'),
      headerActions: document.querySelector('.sheets-header-actions'),
      legend: document.querySelector('.sheet-legend'),
      sidebar: document.querySelector('.sheet-sidebar-card'),
    };

    // Dynamically create project-agnostic Lumberyard Rough Cuts toggle pill & sidebar card
    this._initRoughCutControls();

    this.els.svgBtn?.addEventListener('click', () => {
      const svgPath = this.project?.schematics?.svgFiles?.sheets;
      if (svgPath && this.callbacks.onOpenSvg) {
        this.callbacks.onOpenSvg(svgPath, 'Sheet Nesting Vector Blueprint');
      }
    });
  }

  _initRoughCutControls() {
    if (this.els.headerActions) {
      const btn = document.createElement('button');
      btn.id = 'btn-toggle-rough-cuts';
      btn.className = 'rough-toggle-pill active hidden';
      btn.type = 'button';
      btn.innerHTML = '<i class="leg-swatch swatch-rough"></i><span>Lumberyard Cuts</span><span class="rough-toggle-state">ON</span>';
      btn.addEventListener('click', () => {
        this.showRoughCuts = !this.showRoughCuts;
        this._syncRoughToggleBtn();
        this.renderSheet(this.activeIdx);
      });
      this.els.headerActions.prepend(btn);
      this.els.roughToggleBtn = btn;
    }

    if (this.els.legend) {
      const item = document.createElement('span');
      item.id = 'leg-rough-cut';
      item.className = 'leg-item hidden';
      item.innerHTML = '<i class="leg-swatch swatch-rough"></i>Yard Cut';
      this.els.legend.prepend(item);
      this.els.roughLegendItem = item;
    }

    if (this.els.sidebar) {
      const card = document.createElement('div');
      card.id = 'sheet-rough-card';
      card.className = 'rough-cuts-card hidden';
      this.els.sidebar.prepend(card);
      this.els.roughCard = card;
    }
  }

  _syncRoughToggleBtn() {
    const btn = this.els.roughToggleBtn;
    if (!btn) return;
    btn.classList.toggle('active', this.showRoughCuts);
    const st = btn.querySelector('.rough-toggle-state');
    if (st) st.textContent = this.showRoughCuts ? 'ON' : 'OFF';
  }

  setProject(project) {
    this.project = project;
    this.activeIdx = 0;
    this.sheetSummary = summarizeSheets(project);
    this.labelMap = buildPartLabelMap(project);

    if (this.els.tabBadge) {
      this.els.tabBadge.textContent = this.sheetSummary.badge;
      this.els.tabBadge.title = `${this.sheetSummary.spaced} (${this.sheetSummary.total} sheets total)`;
    }
    if (this.els.svgBtn) {
      this.els.svgBtn.classList.toggle('hidden', !project.schematics?.svgFiles?.sheets);
    }

    this._renderPills();
    this._renderKpis();
    this.renderSheet(0);
  }

  _renderPills() {
    if (!this.els.pills) return;
    const sheets = this.project?.sheets || [];
    const summary = this.sheetSummary || summarizeSheets(this.project);

    this.els.pills.innerHTML = sheets.map((s, idx) => {
      const num = s.sheetNumber ?? idx + 1;
      const pct = s.utilizationGrossPct ?? s.utilizationPct ?? 0;
      const tag = formatSheetThicknessTag(s, this.project, summary);
      return `
        <button class="sheet-pill ${idx === this.activeIdx ? 'active' : ''}" data-sheet-idx="${idx}">
          <span>Sheet ${escapeHtml(num)}</span>
          ${tag.text ? `<span class="sheet-pill-thick ${tag.isThin ? 'is-thin' : ''}">${escapeHtml(tag.text)}</span>` : ''}
          <span class="sheet-pill-pct">${Number(pct).toFixed(1)}%</span>
        </button>
      `;
    }).join('');

    this.els.pills.querySelectorAll('.sheet-pill').forEach((btn) => {
      btn.addEventListener('click', () => {
        this.renderSheet(Number(btn.dataset.sheetIdx));
      });
    });
  }

  _renderKpis() {
    if (!this.els.kpis) return;
    const sheets = this.project?.sheets || [];
    if (!sheets.length) {
      this.els.kpis.innerHTML = '';
      return;
    }

    const summary = this.sheetSummary || summarizeSheets(this.project);
    const totalParts = sheets.reduce((a, s) => a + (s.partCount ?? s.placements?.length ?? 0), 0);
    const first = sheets[0];
    const sheetL = first.length ?? first.width ?? 2400;
    const sheetW = first.length ? first.width : first.height ?? 1200;

    // Show primary thickness structural yield clearly, with secondary (e.g. thin back) noted in sublabel
    const primary = summary.primary;
    const yieldValue = primary ? `${primary.avgGrossPct.toFixed(1)}%` : '—';
    let yieldSub = 'Gross sheet area yield';
    if (summary.groups.length > 1 && primary) {
      const secText = summary.secondary
        .map((g) => `${g.thickness}mm${g.isBack ? ' back' : ''}: ${g.avgGrossPct.toFixed(1)}%`)
        .join(' · ');
      yieldSub = `${primary.thickness}mm sheets (${primary.count}) · ${secText}`;
    }

    const kpis = [
      {
        label: 'Plywood Sheets',
        value: summary.spaced,
        sub: `${summary.total} sheets total · ${sheetL} × ${sheetW} mm`,
        compact: summary.groups.length > 1,
      },
      {
        label: primary && summary.groups.length > 1 ? `${primary.thickness}mm Avg Yield` : 'Avg Utilization',
        value: yieldValue,
        sub: yieldSub,
      },
      {
        label: 'Nested Parts',
        value: String(totalParts),
        sub: `Kerf ${first.kerf ?? 5} mm · Trim ${first.edgeTrim ?? first.trim ?? 5} mm`,
      },
      {
        label: 'Cut Strategy',
        value: 'Rip → Crosscut',
        sub: 'Guillotine panel-saw safe',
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

  renderSheet(idx) {
    const sheets = this.project?.sheets || [];
    const sheet = sheets[idx];
    if (!sheet) return;
    this.activeIdx = idx;

    this.els.pills?.querySelectorAll('.sheet-pill').forEach((btn) => {
      btn.classList.toggle('active', Number(btn.dataset.sheetIdx) === idx);
    });

    const sheetL = sheet.length ?? sheet.width ?? 2400;
    const sheetW = sheet.length ? sheet.width : (sheet.height ?? 1200);
    const trim = sheet.edgeTrim ?? sheet.trim ?? 5;
    const kerf = sheet.kerf ?? 5;
    const grossPct = sheet.utilizationGrossPct ?? sheet.utilizationPct ?? 0;
    const usablePct = sheet.utilizationUsablePct;

    if (this.els.title) {
      this.els.title.textContent = sheet.title || `Sheet ${sheet.sheetNumber ?? idx + 1}`;
    }
    if (this.els.meta) {
      const matName = this.project.materials?.[sheet.material]?.name || sheet.material || '';
      const usableStr = typeof usablePct === 'number' ? ` · ${usablePct.toFixed(1)}% usable` : '';
      this.els.meta.textContent = `${matName} (${sheet.thickness ?? ''} mm) · ${sheetL} × ${sheetW} mm · ${grossPct.toFixed(1)}% gross${usableStr} · ${sheet.placements?.length || 0} parts`;
    }

    // Build crisp SVG with margin for ruler ticks
    const margin = 70;
    const vbW = sheetL + margin * 2;
    const vbH = sheetW + margin * 2;
    const placements = sheet.placements || [];
    const offcuts = sheet.offcuts || [];

    const partRectsSvg = placements.map((pl, i) => {
      const fill = colorForCode(pl.code);
      const pw = pl.w;
      const ph = pl.h;
      const cx = pl.x + pw / 2;
      const cy = pl.y + ph / 2;
      const shortName = resolvePartShortName(pl, this.labelMap);
      const dimsText = `${Math.round(pw)}×${Math.round(ph)}`;
      const codeTag = pl.label || pl.code || '';

      // Narrow horizontal strip (e.g. nailers, plinth rails/stretchers): crisp single line guaranteed inside rect
      if (ph < 135) {
        const fullSingle = `${shortName} · ${dimsText} (${codeTag})`;
        const midSingle = `${shortName} · ${dimsText}`;
        const fitWidth = pw * 0.90;
        const maxFontH = ph * 0.44;
        const textToUse = (fitWidth / (fullSingle.length * 0.58)) >= 17 ? fullSingle : midSingle;
        const fontSize = Math.max(13, Math.min(28, maxFontH, fitWidth / Math.max(textToUse.length * 0.58, 1)));
        return `
          <g class="sheet-part-rect" data-pl-idx="${i}">
            <rect x="${pl.x}" y="${pl.y}" width="${pw}" height="${ph}" rx="3"
                  fill="${fill}" stroke="#5b3f1e" stroke-width="3" />
            <text x="${cx}" y="${cy + fontSize * 0.34}"
                  text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-weight="700"
                  font-size="${fontSize.toFixed(1)}" fill="#1b140b">${escapeHtml(textToUse)}</text>
          </g>
        `;
      }

      // Standard / large panel: bold explicit human-readable name + dimensions & compact code below
      const fitWidth = pw * 0.88;
      const nameFont = Math.max(17, Math.min(38, ph * 0.17, fitWidth / Math.max(shortName.length * 0.58, 1)));
      const subText = codeTag ? `${dimsText} · ${codeTag}` : dimsText;
      const subFont = Math.max(14, Math.min(nameFont * 0.72, fitWidth / Math.max(subText.length * 0.62, 1)));
      const showSub = ph >= 140 && pw >= 170;
      const showGrain = pw >= 180 && ph >= 220;

      // Grain arrow along sheet X (length) unless vertical
      const grainVert = pl.grainDir === 'y';
      const arrowLen = Math.min(pw * 0.22, ph * 0.18, 95);
      const grainY = cy + subFont * 1.45;
      const grainSvg = showGrain
        ? (grainVert
          ? `<line x1="${cx}" y1="${grainY}" x2="${cx}" y2="${grainY + arrowLen * 0.55}" stroke="#4a3319" stroke-width="2.5" opacity="0.5" />`
          : `<line x1="${cx - arrowLen}" y1="${grainY}" x2="${cx + arrowLen}" y2="${grainY}" stroke="#4a3319" stroke-width="2.5" opacity="0.5" />`)
        : '';

      return `
        <g class="sheet-part-rect" data-pl-idx="${i}">
          <rect x="${pl.x}" y="${pl.y}" width="${pw}" height="${ph}" rx="3"
                fill="${fill}" stroke="#5b3f1e" stroke-width="3" />
          <text x="${cx}" y="${showSub ? cy - subFont * 0.28 : cy + nameFont * 0.34}"
                text-anchor="middle" font-family="-apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" font-weight="700"
                font-size="${nameFont.toFixed(1)}" fill="#1b140b">${escapeHtml(shortName)}</text>
          ${showSub ? `<text x="${cx}" y="${cy + subFont * 0.96}" text-anchor="middle"
                font-family="ui-monospace, monospace" font-weight="600" font-size="${subFont.toFixed(1)}" fill="#3a2914">${escapeHtml(subText)}</text>` : ''}
          ${grainSvg}
        </g>
      `;
    }).join('');

    // Offcut zones
    const offcutsSvg = offcuts.map((oc) => {
      const showLabel = oc.w >= 140 && oc.h >= 70;
      const dimsText = `${Math.round(oc.w)}×${Math.round(oc.h)}`;
      const fullText = oc.w >= 340 ? `${oc.label || 'Offcut'} (${dimsText})` : dimsText;
      const ocFont = Math.max(16, Math.min(24, (oc.w * 0.82) / Math.max(fullText.length * 0.62, 1), oc.h * 0.36));
      return `
      <g>
        <rect x="${oc.x}" y="${oc.y}" width="${oc.w}" height="${oc.h}"
              fill="rgba(52, 211, 153, 0.1)" stroke="#34d399" stroke-width="2.5" stroke-dasharray="14 10" />
        ${showLabel ? `<text x="${oc.x + oc.w / 2}" y="${oc.y + oc.h / 2 + ocFont * 0.32}" text-anchor="middle"
              font-family="ui-monospace, monospace" font-size="${ocFont.toFixed(1)}" fill="#6ee7b7" opacity="0.85">${escapeHtml(fullText)}</text>` : ''}
      </g>
    `;
    }).join('');

    // Primary rip line (if present; subtly softened if an active lumberyard rough cut overlaps it)
    const roughCuts = Array.isArray(sheet.roughCuts) ? sheet.roughCuts : [];
    const hasRoughCuts = roughCuts.length > 0;
    const hasTransport = Array.isArray(sheet.transportChunks) && sheet.transportChunks.length > 0;
    const projectHasRoughCuts = (this.project?.sheets || []).some((s) => Array.isArray(s.roughCuts) && s.roughCuts.length > 0);

    if (this.els.roughToggleBtn) {
      this.els.roughToggleBtn.classList.toggle('hidden', !projectHasRoughCuts);
      this._syncRoughToggleBtn();
    }
    if (this.els.roughLegendItem) {
      this.els.roughLegendItem.classList.toggle('hidden', !hasRoughCuts);
    }

    let ripSvg = '';
    const rip = sheet.primaryRip;
    if (rip) {
      const ripOp = hasRoughCuts && this.showRoughCuts ? '0.42' : '1';
      if (typeof rip === 'number') {
        const ripY = trim + rip + kerf / 2;
        ripSvg = `
          <g opacity="${ripOp}">
            <line x1="-25" y1="${ripY}" x2="${sheetL + 25}" y2="${ripY}" stroke="#38bdf8" stroke-width="5" stroke-dasharray="22 12" />
            <text x="${sheetL - 16}" y="${ripY - 14}" text-anchor="end" font-family="ui-monospace, monospace" font-size="24" font-weight="700" fill="#38bdf8">PRIMARY RIP @ ${rip} mm</text>
          </g>
        `;
      } else if (typeof rip === 'object') {
        const pos = rip.pos ?? rip.y ?? rip.x;
        const axis = rip.axis || (rip.y !== undefined ? 'y' : 'x');
        if (typeof pos === 'number') {
          if (axis === 'y') {
            ripSvg = `
              <g opacity="${ripOp}">
                <line x1="-25" y1="${pos}" x2="${sheetL + 25}" y2="${pos}" stroke="#38bdf8" stroke-width="5" stroke-dasharray="22 12" />
                <text x="${sheetL - 16}" y="${pos - 14}" text-anchor="end" font-family="ui-monospace, monospace" font-size="24" font-weight="700" fill="#38bdf8">${escapeHtml(rip.label || `PRIMARY RIP @ ${pos} mm`)}</text>
              </g>
            `;
          } else {
            ripSvg = `
              <g opacity="${ripOp}">
                <line x1="${pos}" y1="-25" x2="${pos}" y2="${sheetW + 25}" stroke="#38bdf8" stroke-width="5" stroke-dasharray="22 12" />
                <text x="${pos + 14}" y="36" text-anchor="start" font-family="ui-monospace, monospace" font-size="24" font-weight="700" fill="#38bdf8">${escapeHtml(rip.label || `PRIMARY RIP @ ${pos} mm`)}</text>
              </g>
            `;
          }
        }
      }
    }

    // Lumberyard Cuts overlay (bold dashed amber/orange guillotine segments + collision-free Cut 1..N badges)
    let roughCutsSvg = '';
    if (hasRoughCuts && this.showRoughCuts) {
      const placedBadges = [];
      const padX = 10;
      const padY = 8;
      const overlapsBox = (a, b, mx = padX, my = padY) =>
        !(a.x2 + mx < b.x1 || a.x1 - mx > b.x2 || a.y2 + my < b.y1 || a.y1 - my > b.y2);

      // Softly penalize overlapping the center label band of placed wooden parts
      const partTextZones = placements.map((pl) => ({
        x1: pl.x + pl.w * 0.22,
        y1: pl.y + pl.h * 0.34,
        x2: pl.x + pl.w * 0.78,
        y2: pl.y + pl.h * 0.66,
      }));

      const isDense = roughCuts.length >= 5;
      const baseFont = isDense ? 18 : 21;
      const badgeH = isDense ? 34 : 38;
      const circleR = badgeH / 2;

      roughCutsSvg = roughCuts.map((rc, rIdx) => {
        const axis = (rc.axis || 'x').toLowerCase();
        const pos = Number(rc.posMm ?? rc.pos ?? 0);
        const from = Number(rc.fromMm ?? rc.from ?? 0);
        const to = Number(rc.toMm ?? rc.to ?? (axis === 'x' ? sheetW : sheetL));
        const span = Math.max(1, to - from);
        const stepNum = rc.step ?? rIdx + 1;
        const dimMatch = String(rc.label || '').match(/(\d+(?:\.\d+)?\s*(?:cm|mm))/i);
        const dimLabel = dimMatch
          ? dimMatch[1].replace(/\s+/g, ' ')
          : `${(pos / 10).toFixed(1)} cm`;

        const x1 = axis === 'x' ? pos : from;
        const y1 = axis === 'x' ? from : pos;
        const x2 = axis === 'x' ? pos : to;
        const y2 = axis === 'x' ? to : pos;

        const textW = dimLabel.length * baseFont * 0.62;
        const badgeW = Math.max(isDense ? 118 : 138, badgeH + textW + 20);
        const clampX = (v) => Math.max(8, Math.min(sheetL - badgeW - 8, v));
        const clampY = (v) => Math.max(8, Math.min(sheetW - badgeH - 8, v));

        // Build ordered candidate anchor points along the cut line (+ slight perpendicular fallbacks)
        const cands = [];
        if (axis === 'x') {
          const bxCenter = clampX(pos - badgeW / 2);
          const bxRight = clampX(pos + 10);
          const bxLeft = clampX(pos - badgeW - 10);
          const yTop = clampY(from + 14);
          const yBot = clampY(to - badgeH - 14);
          const yQ1 = clampY(from + span * 0.22 - badgeH / 2);
          const yQ3 = clampY(from + span * 0.78 - badgeH / 2);
          const yMid = clampY((from + to) / 2 - badgeH / 2);

          if (from <= 40) {
            cands.push([bxCenter, yTop], [bxCenter, yBot], [bxCenter, yQ1], [bxCenter, yQ3], [bxCenter, yMid]);
          } else {
            cands.push([bxCenter, yBot], [bxCenter, yTop], [bxCenter, yQ3], [bxCenter, yQ1], [bxCenter, yMid]);
          }
          cands.push([bxRight, yTop], [bxLeft, yTop], [bxRight, yBot], [bxLeft, yBot], [bxRight, yMid], [bxLeft, yMid]);
        } else {
          const byCenter = clampY(pos - badgeH / 2);
          const byAbove = clampY(pos - badgeH - 8);
          const byBelow = clampY(pos + 8);
          const xLeft = clampX(from + 16);
          const xRight = clampX(to - badgeW - 16);
          const xQ1 = clampX(from + span * 0.22 - badgeW / 2);
          const xQ3 = clampX(from + span * 0.78 - badgeW / 2);
          const xMid = clampX((from + to) / 2 - badgeW / 2);

          cands.push(
            [xLeft, byCenter], [xRight, byCenter], [xQ1, byCenter], [xQ3, byCenter], [xMid, byCenter],
            [xLeft, byAbove], [xLeft, byBelow], [xRight, byAbove], [xRight, byBelow],
            [xMid, byAbove], [xMid, byBelow]
          );
        }

        let best = null;
        let bestScore = Infinity;
        for (let ci = 0; ci < cands.length; ci++) {
          const [cxB, cyB] = cands[ci];
          const box = { x1: cxB, y1: cyB, x2: cxB + badgeW, y2: cyB + badgeH };
          const hitBadge = placedBadges.some((o) => overlapsBox(box, o, padX, padY));
          if (hitBadge) continue;
          const partHits = partTextZones.reduce((acc, pz) => acc + (overlapsBox(box, pz, 2, 2) ? 1 : 0), 0);
          const score = partHits * 20 + ci;
          if (score < bestScore) {
            bestScore = score;
            best = box;
            if (partHits === 0) break;
          }
        }
        if (!best) {
          const [fx, fy] = cands[0];
          best = { x1: fx, y1: fy, x2: fx + badgeW, y2: fy + badgeH };
        }
        placedBadges.push(best);

        const circCx = best.x1 + circleR;
        const circCy = best.y1 + circleR;
        const textCenterX = best.x1 + badgeH + (badgeW - badgeH) / 2 - 2;
        const textBaseY = circCy + baseFont * 0.34;
        const numFont = baseFont + 1;

        return `
          <g class="rough-cut-group" data-rough-step="${escapeHtml(stepNum)}">
            <line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#0e1116" stroke-width="10" stroke-linecap="butt" opacity="0.82" />
            <line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="#f97316" stroke-width="5.5" stroke-dasharray="26 13" stroke-linecap="butt" />
            <rect x="${best.x1.toFixed(1)}" y="${best.y1.toFixed(1)}" width="${badgeW.toFixed(1)}" height="${badgeH}" rx="${circleR.toFixed(1)}"
                  fill="#18120c" stroke="#fb923c" stroke-width="2.6" />
            <circle cx="${circCx.toFixed(1)}" cy="${circCy.toFixed(1)}" r="${(circleR - 2.2).toFixed(1)}" fill="#f97316" />
            <text x="${circCx.toFixed(1)}" y="${(circCy + numFont * 0.35).toFixed(1)}" text-anchor="middle"
                  font-family="ui-monospace, monospace" font-size="${numFont}" font-weight="800" fill="#140c04">${escapeHtml(stepNum)}</text>
            <text x="${textCenterX.toFixed(1)}" y="${textBaseY.toFixed(1)}" text-anchor="middle"
                  font-family="ui-monospace, monospace" font-size="${baseFont}" font-weight="700" fill="#fed7aa">${escapeHtml(dimLabel)}</text>
          </g>
        `;
      }).join('');
    }

    // Ruler ticks along top & left
    let rulersSvg = '';
    for (let x = 0; x <= sheetL; x += 200) {
      rulersSvg += `<line x1="${x}" y1="-16" x2="${x}" y2="0" stroke="#64748b" stroke-width="2" />`;
      rulersSvg += `<text x="${x}" y="-24" text-anchor="middle" font-family="ui-monospace, monospace" font-size="22" fill="#94a3b8">${x}</text>`;
    }
    for (let y = 0; y <= sheetW; y += 200) {
      rulersSvg += `<line x1="-16" y1="${y}" x2="0" y2="${y}" stroke="#64748b" stroke-width="2" />`;
      rulersSvg += `<text x="-22" y="${y + 7}" text-anchor="end" font-family="ui-monospace, monospace" font-size="22" fill="#94a3b8">${y}</text>`;
    }

    this.els.stage.innerHTML = `
      <svg viewBox="${-margin} ${-margin} ${vbW} ${vbH}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Sheet ${sheet.sheetNumber ?? idx + 1} nesting layout">
        <!-- Sheet outer stock -->
        <rect x="0" y="0" width="${sheetL}" height="${sheetW}" fill="#242c38" stroke="#94a3b8" stroke-width="4" />
        <!-- Edge trim perimeter -->
        <rect x="${trim}" y="${trim}" width="${sheetL - trim * 2}" height="${sheetW - trim * 2}"
              fill="#1a202a" stroke="#f87171" stroke-width="2.5" stroke-dasharray="10 8" />
        ${offcutsSvg}
        ${partRectsSvg}
        ${ripSvg}
        ${roughCutsSvg}
        ${rulersSvg}
        <text x="${sheetL / 2}" y="${sheetW + 46}" text-anchor="middle" font-family="ui-monospace, monospace" font-size="24" fill="#94a3b8">
          Sheet Length: ${sheetL} mm (Primary Grain Direction →) · Kerf: ${kerf} mm · Trim: ${trim} mm
        </text>
      </svg>
    `;

    // Hover & click handlers on SVG parts
    const resolvePartId = (pl) => {
      if (pl.id) return pl.id;
      if (pl.partId) return pl.partId;
      const found = (this.project.parts || []).find((p) => !p.isHardware && p.code === pl.code);
      return found ? found.id : null;
    };

    this.els.stage.querySelectorAll('.sheet-part-rect').forEach((g) => {
      const pl = placements[Number(g.dataset.plIdx)];
      g.addEventListener('mouseenter', () => {
        if (this.els.hoverBar) {
          const shortName = resolvePartShortName(pl, this.labelMap);
          const fullName = pl.name && pl.name !== shortName ? ` — ${pl.name}` : '';
          this.els.hoverBar.textContent = `${shortName} (${pl.label || pl.code})${fullName} | Cut: ${Math.round(pl.w)} × ${Math.round(pl.h)} mm | Sheet Pos: (${Math.round(pl.x)}, ${Math.round(pl.y)}) mm${pl.rotated ? ' [Rotated]' : ''}`;
        }
      });
      g.addEventListener('click', () => {
        const pid = resolvePartId(pl);
        if (pid && this.callbacks.onFocusPart3D) this.callbacks.onFocusPart3D(pid);
      });
    });

    // Sidebar Lumberyard Cuts card (shown only when project sheet carries roughCuts/transportChunks)
    if (this.els.roughCard) {
      if (!hasRoughCuts && !hasTransport) {
        this.els.roughCard.classList.add('hidden');
        this.els.roughCard.innerHTML = '';
      } else {
        this.els.roughCard.classList.remove('hidden');
        const cardTitle = sheet.lumberyardTitle || 'Lumberyard Cuts & Breakdown';
        const cutsHtml = hasRoughCuts
          ? `<ol class="rough-cuts-steps">
              ${roughCuts.map((rc, i) => {
                const stepNum = rc.step ?? i + 1;
                const axisLabel = (rc.axis || 'x').toLowerCase() === 'x' ? 'Crosscut' : 'Rip';
                const txt = rc.label || `Cut ${stepNum} · ${(Number(rc.posMm || 0) / 10).toFixed(1)} cm`;
                return `<li><span class="rough-step-circle">${escapeHtml(stepNum)}</span><span><strong>${escapeHtml(txt)}</strong> <span class="muted-meta">(${axisLabel} ${Math.round(rc.fromMm ?? 0)}–${Math.round(rc.toMm ?? 0)} mm)</span></span></li>`;
              }).join('')}
            </ol>`
          : '';

        const resolveFitBadge = (rawFit) => {
          const f = String(rawFit || '').toLowerCase();
          if (f === 'finished' || f.includes('ready')) return { label: 'Finished', cls: 'fit-flat' };
          if (f === 'strip' || f.includes('home')) return { label: 'Home Cuts', cls: 'fit-passenger' };
          if (f.includes('pass')) return { label: 'Passenger Side', cls: 'fit-passenger' };
          if (f === 'flat') return { label: 'Flat', cls: 'fit-flat' };
          return { label: rawFit || 'Blank', cls: 'fit-flat' };
        };

        const chunksHtml = hasTransport
          ? `<div class="transport-chunks">
              ${sheet.transportChunks.map((ch) => {
                const badge = resolveFitBadge(ch.fit);
                return `
                  <div class="transport-chunk-row">
                    <div class="transport-chunk-top">
                      <span class="chunk-id">${escapeHtml(ch.id || '')}</span>
                      <span class="mono chunk-size">${escapeHtml(ch.sizeCm || '')}</span>
                      <span class="fit-badge ${badge.cls}">${escapeHtml(badge.label)}</span>
                    </div>
                    ${ch.contents ? `<div class="chunk-contents">${escapeHtml(ch.contents)}</div>` : ''}
                  </div>
                `;
              }).join('')}
            </div>`
          : '';

        this.els.roughCard.innerHTML = `
          <div class="rough-card-head">
            <h3>${escapeHtml(cardTitle)}</h3>
            ${hasRoughCuts ? `<span class="rough-count-badge">${roughCuts.length} cut${roughCuts.length === 1 ? '' : 's'}</span>` : ''}
          </div>
          ${sheet.transportSummary ? `<p class="rough-summary">${escapeHtml(sheet.transportSummary)}</p>` : ''}
          ${cutsHtml}
          ${chunksHtml}
        `;
      }
    }

    // Cut steps (annotating cryptic codes with explicit human-readable names!)
    const steps = sheet.shopSteps || sheet.cutSequence || [];
    if (this.els.steps) {
      this.els.steps.innerHTML = steps.length
        ? steps.map((st) => `<li>${formatInlineMarkdown(annotateStepWithPartNames(st, this.labelMap))}</li>`).join('')
        : '<li class="muted-meta">Rip full sheet along primary rip line first, then crosscut parts to exact length.</li>';
    }

    // Sidebar Parts-on-This-Sheet reference legend table (grouped by code: Part Name, Code, Qty, Size)
    if (this.els.partsList) {
      const grouped = [];
      const groupMap = new Map();
      for (const pl of placements) {
        const key = `${pl.code || pl.label}|${Math.round(Math.max(pl.w, pl.h))}x${Math.round(Math.min(pl.w, pl.h))}`;
        if (!groupMap.has(key)) {
          const entry = {
            code: pl.code || pl.label,
            shortName: resolvePartShortName(pl, this.labelMap),
            fullName: pl.name || '',
            qty: 0,
            L: Math.round(Math.max(pl.w, pl.h)),
            W: Math.round(Math.min(pl.w, pl.h)),
            firstPl: pl,
          };
          groupMap.set(key, entry);
          grouped.push(entry);
        }
        groupMap.get(key).qty += 1;
      }

      this.els.partsList.innerHTML = `
        <table class="sheet-parts-table">
          <thead>
            <tr>
              <th>Part Name</th>
              <th>Code</th>
              <th class="col-qty">Qty</th>
              <th class="col-size">Size (mm)</th>
            </tr>
          </thead>
          <tbody>
            ${grouped.map((g, gi) => `
              <tr data-grp-idx="${gi}" title="${escapeHtml(g.fullName || g.shortName)} — Click to highlight in 3D">
                <td><strong>${escapeHtml(g.shortName)}</strong></td>
                <td><span class="code-pill">${escapeHtml(g.code)}</span></td>
                <td class="col-qty">${g.qty}</td>
                <td class="col-size">${g.L}×${g.W}</td>
              </tr>
            `).join('')}
          </tbody>
        </table>
      `;

      this.els.partsList.querySelectorAll('tr[data-grp-idx]').forEach((row) => {
        const g = grouped[Number(row.dataset.grpIdx)];
        row.addEventListener('click', () => {
          const pid = resolvePartId(g.firstPl);
          if (pid && this.callbacks.onFocusPart3D) this.callbacks.onFocusPart3D(pid);
        });
      });
    }
  }
}
