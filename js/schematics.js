/**
 * 3D Overlays, Outer Dimension Rulers, Ergonomic Zones, Shelf Elevation Guides,
 * and Projected 3D Piece Dimension Callouts (100% Project-Agnostic & Data-Driven).
 */

import * as THREE from 'three';
import { buildPartLabelMap, resolvePartShortName } from './part-labels.js';

const CYAN = '#38bdf8';
const AMBER = '#eab36b';

function escapeHtml(str) {
  return String(str ?? '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;');
}

/**
 * Crisp floating sprite for the 3 outer 3D overall rulers (W, H, D).
 */
function createRulerSprite(text, bgColor = 'rgba(14, 19, 27, 0.92)', borderColor = CYAN, textColor = '#eef2f6') {
  const canvas = document.createElement('canvas');
  const ctx = canvas.getContext('2d');
  ctx.font = '700 28px ui-monospace, SFMono-Regular, Menlo, monospace';
  const tw = ctx.measureText(text).width;
  const padX = 20;
  canvas.width = Math.ceil(tw + padX * 2 + 8);
  canvas.height = 52;

  ctx.font = '700 28px ui-monospace, SFMono-Regular, Menlo, monospace';
  ctx.fillStyle = bgColor;
  ctx.strokeStyle = borderColor;
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.roundRect(3, 3, canvas.width - 6, canvas.height - 6, 10);
  ctx.fill();
  ctx.stroke();

  ctx.fillStyle = textColor;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(text, canvas.width / 2, canvas.height / 2 + 1);

  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false, opacity: 0.95 });
  const sprite = new THREE.Sprite(mat);
  const scaleMm = 1.12;
  sprite.scale.set(canvas.width * scaleMm, canvas.height * scaleMm, 1);
  sprite.renderOrder = 20;
  return sprite;
}

/**
 * Builds outer 3D dimension rulers (W, H, D) purely from `project.meta.dimensions`.
 */
function buildOuterRulersGroup(dims) {
  const group = new THREE.Group();
  group.name = 'outer_rulers';
  const W = dims.width || 1000;
  const H = dims.height || 2000;
  const D = dims.overallDepth || dims.carcassDepth || 600;
  const cD = dims.carcassDepth || D;

  const lineMat = new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.75 });
  const tickMat = new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.42 });

  const addDim = (pA, pB, extA, extB, label, labelOffset) => {
    const geom = new THREE.BufferGeometry().setFromPoints([pA, pB]);
    group.add(new THREE.Line(geom, lineMat));
    if (extA) group.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([extA, pA]), tickMat));
    if (extB) group.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([extB, pB]), tickMat));

    const mid = pA.clone().add(pB).multiplyScalar(0.5).add(labelOffset);
    const sprite = createRulerSprite(label);
    sprite.position.copy(mid);
    group.add(sprite);
  };

  const gap = 110;

  // Overall Width along front floor
  addDim(
    new THREE.Vector3(0, 0, D + gap),
    new THREE.Vector3(W, 0, D + gap),
    new THREE.Vector3(0, 0, D + 10),
    new THREE.Vector3(W, 0, D + 10),
    `W ${W} mm`,
    new THREE.Vector3(0, 26, 36)
  );

  // Overall Height along right front edge (label placed near upper-right corner, well clear of C1 pill & 96 cm scale figure)
  addDim(
    new THREE.Vector3(W + gap, 0, D),
    new THREE.Vector3(W + gap, H, D),
    new THREE.Vector3(W + 10, 0, D),
    new THREE.Vector3(W + 10, H, D),
    `H ${H} mm`,
    new THREE.Vector3(128, H * 0.34, 0)
  );

  // Overall Depth along left floor edge (completely clear of right-side scale figure & front W ruler)
  addDim(
    new THREE.Vector3(-gap, 0, 0),
    new THREE.Vector3(-gap, 0, D),
    new THREE.Vector3(-10, 0, 0),
    new THREE.Vector3(-10, 0, D),
    cD !== D ? `D ${D} mm (carcass ${cD})` : `D ${D} mm`,
    new THREE.Vector3(-185, 22, 0)
  );

  return group;
}

/**
 * Builds translucent 3D ergonomic zone bands from `project.meta.zones`.
 */
function buildZonesGroup(zones, dims) {
  const group = new THREE.Group();
  group.name = 'ergonomic_zones';
  group.visible = false;
  if (!Array.isArray(zones) || !zones.length) return group;

  const W = dims.width || 1000;
  const D = dims.overallDepth || dims.carcassDepth || 600;
  const pad = 22;

  for (const z of zones) {
    const yMin = z.yMin ?? 0;
    const yMax = z.yMax ?? 1000;
    const h = Math.max(10, yMax - yMin);
    const colHex = z.color || CYAN;
    const color = new THREE.Color(colHex);

    const geom = new THREE.BoxGeometry(W + pad * 2, h, D + pad * 2);
    const mat = new THREE.MeshBasicMaterial({
      color,
      transparent: true,
      opacity: 0.12,
      depthWrite: false,
      side: THREE.DoubleSide,
    });
    const mesh = new THREE.Mesh(geom, mat);
    mesh.position.set(W / 2, yMin + h / 2, D / 2);
    mesh.renderOrder = 6;
    group.add(mesh);

    const edges = new THREE.EdgesGeometry(geom);
    const lineMat = new THREE.LineBasicMaterial({ color, transparent: true, opacity: 0.65 });
    const wire = new THREE.LineSegments(edges, lineMat);
    wire.position.copy(mesh.position);
    group.add(wire);

    const label = `${z.name || z.label} (${yMin}–${yMax} mm)`;
    const sprite = createRulerSprite(label, 'rgba(12, 17, 25, 0.92)', colHex, '#f8fafc');
    sprite.position.set(-185, yMin + h / 2, D / 2);
    group.add(sprite);
  }

  return group;
}

/**
 * Automatically derives horizontal structural & shelf levels from `project.parts`
 * (zero hardcoded elevations — works for any cabinet/bookcase/furniture project).
 */
function deriveHorizontalLevels(project) {
  const parts = (project.parts || []).filter((p) => !p.isHardware && Array.isArray(p.box));
  const buckets = [];

  for (const p of parts) {
    const [x, y, z, dx, dy, dz] = p.box;
    const cat = (p.category || '').toLowerCase();
    // Horizontal structural shelf or carcass deck: thin in Y, broad in X and Z
    const isHorizontalDeck = dy <= 40 && dx >= dy * 3 && dz >= dy * 3;
    if (!isHorizontalDeck) continue;
    if (cat !== 'shelf' && cat !== 'carcass') continue;

    let bucket = buckets.find((b) => Math.abs(b.y - y) <= 2.5);
    if (!bucket) {
      bucket = {
        y: Math.round(y),
        yTop: Math.round(y + dy),
        code: p.code || p.id,
        name: p.name || p.code,
        isShelf: cat === 'shelf',
        minX: x,
        maxX: x + dx,
        minZ: z,
        maxZ: z + dz,
        count: 1,
      };
      buckets.push(bucket);
    } else {
      bucket.minX = Math.min(bucket.minX, x);
      bucket.maxX = Math.max(bucket.maxX, x + dx);
      bucket.minZ = Math.min(bucket.minZ, z);
      bucket.maxZ = Math.max(bucket.maxZ, z + dz);
      bucket.count += 1;
      if (cat === 'shelf') {
        bucket.isShelf = true;
        bucket.code = p.code || bucket.code;
      }
    }
  }

  buckets.sort((a, b) => a.y - b.y);
  if (buckets.length < 2) return [];

  const minY = buckets[0].y;
  const maxY = buckets[buckets.length - 1].y;
  const results = [];

  for (let i = 0; i < buckets.length; i++) {
    const lv = buckets[i];
    // Skip very bottom floor deck and very top roof cap (already shown on outer H ruler)
    if (lv.y <= minY + 40 || lv.y >= maxY - 40) continue;

    const prev = buckets[i - 1];
    const next = buckets[i + 1];
    const gapBelow = prev ? Math.round(lv.y - prev.yTop) : 0;
    const gapAbove = next ? Math.round(next.y - lv.yTop) : 0;

    let gapText = '';
    if (lv.isShelf && gapBelow > 0) {
      gapText = `${gapBelow} gap`;
    } else if (!lv.isShelf && next && i + 1 === buckets.length - 1 && gapAbove > 0) {
      gapText = `${gapAbove} top`;
    } else if (gapBelow > 0) {
      gapText = `${gapBelow} bay`;
    }

    results.push({ ...lv, gapBelow, gapAbove, gapText });
  }

  return results;
}

/**
 * Builds crisp 3D elevation guide lines (vertical left datum axis + dashed horizontal leader ticks
 * + front-edge shelf indicator lines) for all derived horizontal levels.
 */
function buildShelfLevelsGroup(levels, dims) {
  const group = new THREE.Group();
  group.name = 'shelf_level_guides';
  if (!levels.length) return group;

  const H = dims.height || 2000;
  const cD = dims.carcassDepth || dims.overallDepth || 600;
  const tickX = -86;

  // Vertical elevation datum rail at left side (y=0..H)
  const railMat = new THREE.LineBasicMaterial({ color: 0x64748b, transparent: true, opacity: 0.4 });
  const railGeom = new THREE.BufferGeometry().setFromPoints([
    new THREE.Vector3(tickX, 0, cD),
    new THREE.Vector3(tickX, H, cD),
  ]);
  group.add(new THREE.Line(railGeom, railMat));

  for (const lv of levels) {
    const hex = lv.isShelf ? 0x38bdf8 : 0xeab36b;

    // Dashed leader from vertical datum rail to cabinet left outer edge
    const leaderGeom = new THREE.BufferGeometry().setFromPoints([
      new THREE.Vector3(tickX, lv.y, cD),
      new THREE.Vector3(0, lv.y, cD),
    ]);
    const leaderMat = new THREE.LineDashedMaterial({
      color: hex,
      dashSize: 14,
      gapSize: 8,
      transparent: true,
      opacity: 0.78,
    });
    const leaderLine = new THREE.Line(leaderGeom, leaderMat);
    leaderLine.computeLineDistances();
    group.add(leaderLine);

    // Subtle interior front-edge line aligned directly onto the shelf surface
    const shelfLineGeom = new THREE.BufferGeometry().setFromPoints([
      new THREE.Vector3(lv.minX, lv.y, lv.maxZ + 2),
      new THREE.Vector3(lv.maxX, lv.y, lv.maxZ + 2),
    ]);
    const shelfLineMat = new THREE.LineBasicMaterial({
      color: hex,
      transparent: true,
      opacity: 0.55,
    });
    group.add(new THREE.Line(shelfLineGeom, shelfLineMat));
  }

  return group;
}

/**
 * Formats compact dimension readout for a wooden part:
 * `L×W` for primary-thickness stock, or `L×W×T` when thickness differs (e.g. thin back panel).
 */
function formatPieceDimText(part, mainThickness) {
  const [, , , dx, dy, dz] = part.box;
  const thick = part.thickness ?? Math.round(Math.min(dx, dy, dz));
  if (typeof part.cutL === 'number' && typeof part.cutW === 'number') {
    const showThick = mainThickness && thick && Math.abs(thick - mainThickness) > 0.5;
    return showThick ? `${part.cutL}×${part.cutW}×${thick}` : `${part.cutL}×${part.cutW}`;
  }
  const sorted = [Math.round(dx), Math.round(dy), Math.round(dz)].sort((a, b) => b - a);
  const showThick = mainThickness && Math.abs(sorted[2] - mainThickness) > 0.5;
  return showThick ? `${sorted[0]}×${sorted[1]}×${sorted[2]}` : `${sorted[0]}×${sorted[1]}`;
}

/**
 * Computes the optimal local-space anchor & optional outward face normal for a part's 3D label.
 */
function computePartAnchor(part, dims) {
  const [x, y, z, dx, dy, dz] = part.box;
  const W = dims.width || 1000;
  const H = dims.height || 2000;
  const cat = (part.category || '').toLowerCase();

  // Front-facing overlay parts: ride smoothly right on the front face
  if (cat === 'door' || cat === 'drawer_front' || part.opacityGroup === 'front') {
    return { localOffset: new THREE.Vector3(0, 0, dz / 2 + 2), normal: null, kind: 'front' };
  }

  // Thin back panel: rear face (only shown when viewing from behind or exploded)
  if (cat === 'back') {
    return { localOffset: new THREE.Vector3(0, 0, -dz / 2 - 2), normal: new THREE.Vector3(0, 0, -1), kind: 'back' };
  }

  // Shelves: front-center edge
  if (cat === 'shelf') {
    return { localOffset: new THREE.Vector3(0, 0, dz / 2 + 2), normal: null, kind: 'shelf' };
  }

  // Outer vertical side panels: outward side face (upper-third so it stays clear of both Upper Door & H ruler)
  if (cat === 'carcass' && dx <= 40 && (x <= 20 || x + dx >= W - 20)) {
    const isLeft = x < W / 2;
    return {
      localOffset: new THREE.Vector3(isLeft ? -dx / 2 - 2 : dx / 2 + 2, dy * 0.26, 0),
      normal: new THREE.Vector3(isLeft ? -1 : 1, 0, 0),
      kind: 'outer_side',
    };
  }

  // Outer top deck: top face
  if (cat === 'carcass' && dy <= 40 && y + dy >= H - 20) {
    return { localOffset: new THREE.Vector3(0, dy / 2 + 2, 0), normal: new THREE.Vector3(0, 1, 0), kind: 'outer_top' };
  }

  // Plinth front rail vs internal plinth stretchers
  if (cat === 'plinth') {
    const isFrontRail = dz <= 40 && z > (dims.carcassDepth || 600) * 0.5;
    return {
      localOffset: new THREE.Vector3(0, 0, isFrontRail ? dz / 2 + 2 : 0),
      normal: isFrontRail ? new THREE.Vector3(0, 0, 1) : null,
      kind: isFrontRail ? 'plinth_front' : 'internal',
    };
  }

  // Drawer box sides: outer side face so open drawers display their box length/height cleanly
  if (cat === 'drawer_box' && dx <= 40) {
    return { localOffset: new THREE.Vector3(0, 0, 0), normal: null, kind: 'drawer_side' };
  }

  return { localOffset: new THREE.Vector3(0, 0, 0), normal: null, kind: 'internal' };
}

function rectsOverlap(a, b, margin) {
  return !(
    a.right + margin < b.left ||
    a.left - margin > b.right ||
    a.bottom + margin < b.top ||
    a.top - margin > b.bottom
  );
}

export class SchematicsOverlayManager {
  constructor(overlayDomEl = null) {
    this.overlayDom = overlayDomEl;
    this.rootGroup = new THREE.Group();
    this.rootGroup.name = 'overlays_root';

    this.zonesGroup = null;
    this.rulersGroup = null;
    this.levelsGroup = null;

    this.pieceDimsVisible = true;
    this.shelfLevelsVisible = true;
    this.rulersVisible = true;
    this.zonesVisible = false;
    this.scaleFigureVisible = true;
    this.opacity = 0.95;

    this.project = null;
    this.dims = { width: 1000, height: 2000, carcassDepth: 600, overallDepth: 600 };
    this.partEntries = [];
    this.levelEntries = [];
    this.scaleFigureTag = null;
    this.scaleFigureAnchor = null;

    // Scratch vectors to avoid per-frame allocations
    this._vWorld = new THREE.Vector3();
    this._vProj = new THREE.Vector3();
    this._vCam = new THREE.Vector3();
    this._vToCam = new THREE.Vector3();
    this._vModelCenter = new THREE.Vector3();
  }

  build(project, partMap) {
    this.dispose();
    this.project = project;

    const d = project.meta?.dimensions || {};
    this.dims = {
      width: d.width || 1000,
      height: d.height || 2000,
      carcassDepth: d.carcassDepth || 600,
      overallDepth: d.overallDepth || d.carcassDepth || 600,
    };
    const mainThickness = project.meta?.stock?.thickness || 16;

    // 1. 3D Outer Overall Rulers
    this.rulersGroup = buildOuterRulersGroup(this.dims);
    this.rulersGroup.visible = this.rulersVisible;
    this.rootGroup.add(this.rulersGroup);

    // 2. 3D Ergonomic Zones
    this.zonesGroup = buildZonesGroup(project.meta?.zones || [], this.dims);
    this.zonesGroup.visible = this.zonesVisible;
    this.rootGroup.add(this.zonesGroup);

    // 3. 3D Derived Shelf & Elevation Level Guides
    const levels = deriveHorizontalLevels(project);
    this.levelsGroup = buildShelfLevelsGroup(levels, this.dims);
    this.levelsGroup.visible = this.shelfLevelsVisible;
    this.rootGroup.add(this.levelsGroup);

    // 4. Build pooled HTML pills for Shelf Levels + Wooden Pieces (measured once -> 0 per-frame reflow!)
    const labelMap = buildPartLabelMap(project);
    if (this.overlayDom) {
      this.overlayDom.innerHTML = '';
      this.overlayDom.style.opacity = String(this.opacity);

      for (const lv of levels) {
        const el = document.createElement('div');
        el.className = `level-tag-pill ${lv.isShelf ? '' : 'is-fixed'}`;
        const lvLabel = resolvePartShortName({ name: lv.name, code: lv.code }, labelMap);
        el.innerHTML = `
          <span class="lt-code">${escapeHtml(lvLabel)}</span>
          <span class="lt-y">y=${lv.y}</span>
          ${lv.gapText ? `<span class="lt-gap">${escapeHtml(lv.gapText)}</span>` : ''}
        `;
        el.style.visibility = 'hidden';
        this.overlayDom.appendChild(el);
        this.levelEntries.push({
          level: lv,
          el,
          w: el.offsetWidth || 148,
          h: el.offsetHeight || 20,
        });
      }

      if (partMap) {
        for (const rec of partMap.values()) {
          const p = rec.part;
          if (p.isHardware) continue;
          const anchor = computePartAnchor(p, this.dims);
          const explicitName = resolvePartShortName(p, labelMap);
          const hasThickInName = p.thickness && explicitName.toLowerCase().includes(`${p.thickness} mm`);
          const dimText = formatPieceDimText(p, hasThickInName ? p.thickness : mainThickness);
          const isInternal = !['front', 'outer_side', 'outer_top', 'plinth_front', 'back'].includes(anchor.kind);

          const el = document.createElement('div');
          el.className = `part-dim-pill ${isInternal ? 'is-internal' : ''}`;
          el.dataset.partId = p.id;
          el.innerHTML = `<span class="pdp-code">${escapeHtml(explicitName)}</span><span class="pdp-sep">·</span><span class="pdp-dims">${escapeHtml(dimText)}</span>`;
          el.style.visibility = 'hidden';
          this.overlayDom.appendChild(el);

          this.partEntries.push({
            rec,
            part: p,
            anchor,
            isInternal,
            el,
            w: el.offsetWidth || 120,
            h: el.offsetHeight || 20,
          });
        }
      }

      // Scale figure height tag (`3YO · 96 cm`) positioned above toddler's head
      const sfEl = document.createElement('div');
      sfEl.className = 'scale-figure-pill';
      sfEl.textContent = '3YO · 96 cm';
      sfEl.style.visibility = 'hidden';
      this.overlayDom.appendChild(sfEl);
      this.scaleFigureTag = {
        el: sfEl,
        w: sfEl.offsetWidth || 86,
        h: sfEl.offsetHeight || 20,
      };
    }

    this._applyGuideOpacity();
    return this.rootGroup;
  }

  setScaleFigureAnchor(x, topY, z, label = '3YO · 96 cm') {
    this.scaleFigureAnchor = new THREE.Vector3(x, topY + 58, z);
    if (this.scaleFigureTag) {
      this.scaleFigureTag.el.textContent = label;
      this.scaleFigureTag.w = this.scaleFigureTag.el.offsetWidth || 86;
      this.scaleFigureTag.h = this.scaleFigureTag.el.offsetHeight || 20;
    }
  }

  setScaleFigureVisible(visible) {
    this.scaleFigureVisible = !!visible;
  }

  /**
   * Projects live 3D piece centers & shelf height ticks into crisp, collision-free screen pills.
   */
  updateProjectedLabels(camera, modelGroup, viewportW, viewportH, ctx) {
    if (!this.overlayDom || !modelGroup || viewportW <= 0 || viewportH <= 0) return;

    const showLevels = this.shelfLevelsVisible && this.opacity > 0.02;
    const showPieces = this.pieceDimsVisible && this.opacity > 0.02;

    if (!showLevels && !showPieces) {
      for (const e of this.levelEntries) e.el.style.visibility = 'hidden';
      for (const e of this.partEntries) e.el.style.visibility = 'hidden';
      if (this.scaleFigureTag) this.scaleFigureTag.el.style.visibility = 'hidden';
      return;
    }

    // Ensure transforms are current for swinging doors, sliding drawers & exploded view
    modelGroup.updateMatrixWorld(true);
    camera.getWorldPosition(this._vCam);

    // Model center in world space (cabinet is centered horizontally around X=0, Z=0)
    this._vModelCenter.set(0, this.dims.height / 2, 0);
    const camDir = this._vToCam.copy(this._vCam).sub(this._vModelCenter).normalize();
    const isSideRightView = camDir.x > 0.72;
    const isRearView = camDir.z < -0.25;

    // Pre-reserve safe zones for top toolbars, floating top-right Part Inspector & bottom hint bar
    const placedBoxes = [
      { left: 0, top: 0, right: viewportW, bottom: 64 },
      { left: Math.max(0, viewportW - 290), top: 56, right: viewportW, bottom: 340 },
      { left: 0, top: viewportH - 46, right: 470, bottom: viewportH },
    ];

    // 1. Place Shelf & Level Height Tags cleanly outside cabinet silhouette
    const cD = this.dims.carcassDepth;
    const oD = this.dims.overallDepth;
    for (const entry of this.levelEntries) {
      if (!showLevels) {
        entry.el.style.visibility = 'hidden';
        continue;
      }

      if (isSideRightView) {
        this._vWorld.set(this.dims.width + 20, entry.level.y, oD + 95);
      } else {
        this._vWorld.set(-96, entry.level.y, cD);
      }
      this._vWorld.applyMatrix4(modelGroup.matrixWorld);
      this._vProj.copy(this._vWorld).project(camera);

      if (this._vProj.z < -1 || this._vProj.z > 1) {
        entry.el.style.visibility = 'hidden';
        continue;
      }

      const sx = (this._vProj.x * 0.5 + 0.5) * viewportW;
      const sy = (-this._vProj.y * 0.5 + 0.5) * viewportH;
      // Right-align pill to the left of the tick mark so it stays cleanly in the margin
      const left = sx - entry.w - 4;
      const top = sy - entry.h / 2;
      const box = { left, top, right: left + entry.w, bottom: top + entry.h };

      const inBounds = box.left >= 6 && box.right <= viewportW - 6 && box.top >= 6 && box.bottom <= viewportH - 6;
      if (inBounds && !placedBoxes.some((b) => rectsOverlap(box, b, 3))) {
        entry.el.style.transform = `translate3d(${Math.round(left)}px, ${Math.round(top)}px, 0)`;
        entry.el.style.visibility = 'visible';
        placedBoxes.push(box);
      } else {
        entry.el.style.visibility = 'hidden';
      }
    }

    // 1b. Place Scale Figure height tag (`3YO · 96 cm`) above toddler's head when visible
    if (this.scaleFigureTag) {
      const showSfTag = this.scaleFigureVisible && this.scaleFigureAnchor && (showLevels || showPieces);
      if (!showSfTag) {
        this.scaleFigureTag.el.style.visibility = 'hidden';
      } else {
        this._vWorld.copy(this.scaleFigureAnchor).applyMatrix4(modelGroup.matrixWorld);
        this._vProj.copy(this._vWorld).project(camera);
        if (this._vProj.z >= -1 && this._vProj.z <= 1) {
          const sx = (this._vProj.x * 0.5 + 0.5) * viewportW;
          const sy = (-this._vProj.y * 0.5 + 0.5) * viewportH;
          const left = sx - this.scaleFigureTag.w / 2;
          const top = sy - this.scaleFigureTag.h / 2;
          const box = { left, top, right: left + this.scaleFigureTag.w, bottom: top + this.scaleFigureTag.h };
          const inBounds = box.left >= 6 && box.right <= viewportW - 6 && box.top >= 6 && box.bottom <= viewportH - 6;
          if (inBounds && !placedBoxes.some((b) => rectsOverlap(box, b, 5))) {
            this.scaleFigureTag.el.style.transform = `translate3d(${Math.round(left)}px, ${Math.round(top)}px, 0)`;
            this.scaleFigureTag.el.style.visibility = 'visible';
            placedBoxes.push(box);
          } else {
            this.scaleFigureTag.el.style.visibility = 'hidden';
          }
        } else {
          this.scaleFigureTag.el.style.visibility = 'hidden';
        }
      }
    }

    if (!showPieces) {
      for (const e of this.partEntries) e.el.style.visibility = 'hidden';
      return;
    }

    // 2. Context-aware visibility for Piece Dimensions
    const mechList = ctx.mechanisms.getList();
    const anyDoorOpen = mechList.some((m) => m.kind === 'door' && m.current > 0.15);
    const anyDrawerOpen = mechList.some((m) => m.kind === 'drawer' && m.current > 0.15);
    const frontsSeeThrough = ctx.frontOpacity < 0.65;
    const bodySeeThrough = ctx.bodyOpacity < 0.80;
    const isExploded = ctx.mechanisms.currentExplode > 0.05;
    const hasHiddenParts = (ctx.hiddenCount || 0) > 0;
    const revealUpperInternals = anyDoorOpen || frontsSeeThrough || bodySeeThrough || isExploded || isRearView || hasHiddenParts;

    const candidates = [];

    for (const entry of this.partEntries) {
      const { rec, part, anchor, el } = entry;
      const isHovered = rec === ctx.hoveredRecord;
      const isSelected = rec === ctx.pinnedRecord;

      el.classList.toggle('is-hovered', isHovered);
      el.classList.toggle('is-selected', isSelected);

      if (!rec.mesh.visible || rec.currentOpacity < 0.08) {
        el.style.visibility = 'hidden';
        continue;
      }

      // Check mechanism openness for this specific part
      const mech = part.mechanismId ? ctx.mechanisms.getById(part.mechanismId) : null;
      const isPartMovingOpen = mech && mech.current > 0.15;

      // Filter internal parts when cabinet is closed & opaque
      let eligible = false;
      let priority = 100;

      if (isHovered || isSelected) {
        eligible = true;
        priority = isSelected ? 1050 : 1000;
      } else if (anchor.kind === 'front') {
        eligible = true;
        priority = isPartMovingOpen ? 320 : 210;
      } else if (anchor.kind === 'outer_side') {
        // Show only the side panel facing the camera
        const dot = anchor.normal.x * camDir.x;
        eligible = dot > 0.08 || isExploded;
        priority = 175;
      } else if (anchor.kind === 'outer_top') {
        eligible = camDir.y > 0.28 || isExploded;
        priority = 150;
      } else if (anchor.kind === 'plinth_front') {
        eligible = camDir.z > 0.1 || isExploded;
        priority = 165;
      } else if (anchor.kind === 'back') {
        eligible = isRearView || isExploded || bodySeeThrough;
        priority = 160;
      } else if (anchor.kind === 'shelf') {
        eligible = revealUpperInternals;
        priority = 240;
      } else if (anchor.kind === 'drawer_side') {
        eligible = isPartMovingOpen || frontsSeeThrough || bodySeeThrough || isExploded;
        priority = isPartMovingOpen ? 280 : 120;
      } else {
        // Dividers, nailers, drawer backs/bottoms
        eligible = revealUpperInternals || anyDrawerOpen;
        priority = (part.category || '') === 'divider' ? 145 : 95;
      }

      if (!eligible) {
        el.style.visibility = 'hidden';
        continue;
      }

      // Project live world-space surface anchor
      this._vWorld.copy(anchor.localOffset).applyMatrix4(rec.mesh.matrixWorld);
      this._vProj.copy(this._vWorld).project(camera);

      if (this._vProj.z < -1 || this._vProj.z > 1) {
        el.style.visibility = 'hidden';
        continue;
      }

      const sx = (this._vProj.x * 0.5 + 0.5) * viewportW;
      const sy = (-this._vProj.y * 0.5 + 0.5) * viewportH;
      const left = sx - entry.w / 2;
      const top = sy - entry.h / 2;

      if (left < 6 || left + entry.w > viewportW - 6 || top < 6 || top + entry.h > viewportH - 6) {
        el.style.visibility = 'hidden';
        continue;
      }

      candidates.push({
        entry,
        priority,
        depth: this._vProj.z,
        left,
        top,
        box: { left, top, right: left + entry.w, bottom: top + entry.h },
      });
    }

    // Priority-first, nearest-to-camera tie-break
    candidates.sort((a, b) => (b.priority - a.priority) || (a.depth - b.depth));

    for (const c of candidates) {
      const isHighlighted = c.priority >= 1000;
      if (isHighlighted || !placedBoxes.some((b) => rectsOverlap(c.box, b, 6))) {
        c.entry.el.style.transform = `translate3d(${Math.round(c.left)}px, ${Math.round(c.top)}px, 0)`;
        c.entry.el.style.visibility = 'visible';
        placedBoxes.push(c.box);
      } else {
        c.entry.el.style.visibility = 'hidden';
      }
    }
  }

  _applyGuideOpacity() {
    if (this.overlayDom) {
      this.overlayDom.style.opacity = String(this.opacity);
    }
    const applyGroupOp = (grp, baseLineOp) => {
      if (!grp) return;
      grp.traverse((obj) => {
        if (obj.material) {
          obj.material.opacity = obj.isSprite ? this.opacity : baseLineOp * this.opacity;
        }
      });
    };
    applyGroupOp(this.levelsGroup, 0.72);
    applyGroupOp(this.rulersGroup, 0.72);
  }

  setOpacity(value) {
    this.opacity = THREE.MathUtils.clamp(value, 0, 1);
    this._applyGuideOpacity();
  }

  setPieceDimsVisible(visible) {
    this.pieceDimsVisible = !!visible;
  }

  setShelfLevelsVisible(visible) {
    this.shelfLevelsVisible = !!visible;
    if (this.levelsGroup) this.levelsGroup.visible = this.shelfLevelsVisible;
  }

  setDimsVisible(visible) {
    this.rulersVisible = !!visible;
    if (this.rulersGroup) this.rulersGroup.visible = this.rulersVisible;
  }

  setZonesVisible(visible) {
    this.zonesVisible = !!visible;
    if (this.zonesGroup) this.zonesGroup.visible = this.zonesVisible;
  }

  dispose() {
    if (this.overlayDom) this.overlayDom.innerHTML = '';
    this.partEntries = [];
    this.levelEntries = [];
    this.scaleFigureTag = null;
    this.scaleFigureAnchor = null;

    while (this.rootGroup.children.length > 0) {
      const child = this.rootGroup.children[0];
      this.rootGroup.remove(child);
      child.traverse((obj) => {
        if (obj.geometry) obj.geometry.dispose();
        if (obj.material) {
          if (obj.material.map) obj.material.map.dispose();
          obj.material.dispose();
        }
      });
    }
    this.zonesGroup = null;
    this.rulersGroup = null;
    this.levelsGroup = null;
  }
}
