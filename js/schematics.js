/**
 * Geometrically Registered 3D Schematic Overlays, Ergonomic Zone Bands, & Outer Dimension Callouts
 * Driven 100% by `project.schematics`, `project.parts`, and `project.meta` — zero hardcoded dimensions.
 */

import * as THREE from 'three';

const CYAN = '#38bdf8';
const CYAN_SOFT = 'rgba(56, 189, 248, 0.35)';
const CYAN_LINE = 'rgba(56, 189, 248, 0.85)';
const AMBER = '#f59e0b';
const TEXT_LIGHT = '#e0f2fe';

function drawArrowhead(ctx, x, y, angle, size = 10) {
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(angle);
  ctx.beginPath();
  ctx.moveTo(0, 0);
  ctx.lineTo(-size, -size * 0.38);
  ctx.lineTo(-size, size * 0.38);
  ctx.closePath();
  ctx.fill();
  ctx.restore();
}

function drawDimensionLine(ctx, x1, y1, x2, y2, label, color = CYAN) {
  const dx = x2 - x1;
  const dy = y2 - y1;
  const len = Math.hypot(dx, dy);
  if (len < 2) return;
  const angle = Math.atan2(dy, dx);

  ctx.save();
  ctx.strokeStyle = color;
  ctx.fillStyle = color;
  ctx.lineWidth = 2.4;

  ctx.beginPath();
  ctx.moveTo(x1, y1);
  ctx.lineTo(x2, y2);
  ctx.stroke();

  drawArrowhead(ctx, x2, y2, angle, 11);
  drawArrowhead(ctx, x1, y1, angle + Math.PI, 11);

  // Label pill centered on the line
  const mx = (x1 + x2) / 2;
  const my = (y1 + y2) / 2;
  ctx.font = '700 22px ui-monospace, SFMono-Regular, Menlo, monospace';
  const text = String(label || '');
  const metrics = ctx.measureText(text);
  const padX = 10;
  const boxW = metrics.width + padX * 2;
  const boxH = 30;

  ctx.translate(mx, my);
  // Keep vertical dimension text readable
  let textAngle = angle;
  if (textAngle > Math.PI / 2) textAngle -= Math.PI;
  if (textAngle < -Math.PI / 2) textAngle += Math.PI;
  ctx.rotate(textAngle);

  ctx.fillStyle = 'rgba(10, 16, 26, 0.88)';
  ctx.strokeStyle = color;
  ctx.lineWidth = 1.6;
  ctx.beginPath();
  ctx.roundRect(-boxW / 2, -boxH / 2, boxW, boxH, 6);
  ctx.fill();
  ctx.stroke();

  ctx.fillStyle = TEXT_LIGHT;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(text, 0, 1);
  ctx.restore();
}

function rectFromPts(a, b) {
  return {
    x: Math.min(a.x, b.x),
    y: Math.min(a.y, b.y),
    w: Math.abs(b.x - a.x),
    h: Math.abs(b.y - a.y),
  };
}

/**
 * Projects wooden parts onto the schematic 2D plane as crisp blueprint outlines.
 */
function drawProjectedParts(ctx, viewKey, parts, toCanvas) {
  if (!Array.isArray(parts)) return;
  ctx.save();

  for (const p of parts) {
    if (p.isHardware) continue;
    const [x, y, z, dx, dy, dz] = p.box;
    const cat = (p.category || '').toLowerCase();
    const isFront = p.opacityGroup === 'front' || cat === 'door' || cat === 'drawer_front';

    if (viewKey === 'front_elevation') {
      // Draw exterior fronts, carcass frame, plinth
      if (!isFront && !['carcass', 'plinth', 'top', 'bottom', 'side'].includes(cat)) continue;
      const r = rectFromPts(toCanvas(x, y + dy), toCanvas(x + dx, y));
      ctx.strokeStyle = isFront ? CYAN_LINE : CYAN_SOFT;
      ctx.lineWidth = isFront ? 2.5 : 1.6;
      ctx.fillStyle = isFront ? 'rgba(56, 189, 248, 0.06)' : 'transparent';
      ctx.fillRect(r.x, r.y, r.w, r.h);
      ctx.strokeRect(r.x, r.y, r.w, r.h);
    } else if (viewKey === 'internal_layout') {
      // Skip overlay doors/fronts so internal structure, dividers, shelves, and drawer boxes shine
      if (isFront || cat === 'back') continue;
      const r = rectFromPts(toCanvas(x, y + dy), toCanvas(x + dx, y));
      const isDrawer = cat.includes('drawer');
      ctx.strokeStyle = isDrawer ? 'rgba(245, 158, 11, 0.72)' : CYAN_LINE;
      ctx.setLineDash(isDrawer ? [8, 6] : []);
      ctx.lineWidth = isDrawer ? 2 : 2.4;
      ctx.strokeRect(r.x, r.y, r.w, r.h);
    } else if (viewKey === 'side_section') {
      // Project onto (Z, Y) plane
      const r = rectFromPts(toCanvas(z, y + dy), toCanvas(z + dz, y));
      const isDrawer = cat.includes('drawer');
      ctx.strokeStyle = isFront
        ? '#7dd3fc'
        : isDrawer
          ? 'rgba(245, 158, 11, 0.72)'
          : CYAN_LINE;
      ctx.setLineDash(isDrawer ? [8, 6] : []);
      ctx.lineWidth = isFront ? 2.6 : 2.0;
      ctx.strokeRect(r.x, r.y, r.w, r.h);
    }
  }

  ctx.restore();
}

/**
 * Generates a high-resolution transparent blueprint CanvasTexture for a single schematic view.
 */
function buildSchematicPlaneMesh(viewKey, viewDef, project) {
  const dims = project.meta?.dimensions || {};
  const planeInfo = viewDef.plane || {};
  const isSide = viewKey === 'side_section' || planeInfo.axis === 'x' || viewDef.plane === 'side';

  const widthMm = viewDef.widthMm || planeInfo.widthMm ||
    (isSide ? (dims.overallDepth || dims.carcassDepth || 600) : (dims.width || 1000));
  const heightMm = viewDef.heightMm || planeInfo.heightMm || (dims.height || 2000);

  // Generous padding in mm around the cabinet footprint so external dimension chains never clip!
  const padMm = 280;
  const totalW = widthMm + padMm * 2;
  const totalH = heightMm + padMm * 2;

  const pxPerMm = Math.min(1.0, 2048 / Math.max(totalW, totalH));
  const canvas = document.createElement('canvas');
  canvas.width = Math.round(totalW * pxPerMm);
  canvas.height = Math.round(totalH * pxPerMm);
  const ctx = canvas.getContext('2d');

  // Map schematic mm to canvas px:
  // - Front/Internal (+Z facing): u=0..W runs left->right (X=0..W)
  // - Side Section (+X facing, rotation.y = +PI/2): u=widthMm (front +Z) sits left, u=0 (wall Z=0) sits right
  //   so text reads un-mirrored from both right Side view and default Iso (+X,+Y,+Z) view!
  const toCanvas = (u, v) => ({
    x: (isSide ? (widthMm - u + padMm) : (u + padMm)) * pxPerMm,
    y: (heightMm - v + padMm) * pxPerMm,
  });

  // Subtle translucent blueprint backing inside cabinet footprint
  const footprint = rectFromPts(toCanvas(0, heightMm), toCanvas(widthMm, 0));
  ctx.fillStyle = 'rgba(8, 22, 36, 0.24)';
  ctx.fillRect(footprint.x, footprint.y, footprint.w, footprint.h);

  // Blueprint grid (every 100 mm)
  ctx.save();
  ctx.strokeStyle = 'rgba(56, 189, 248, 0.12)';
  ctx.lineWidth = 1;
  for (let u = 0; u <= widthMm; u += 100) {
    const p1 = toCanvas(u, 0);
    const p2 = toCanvas(u, heightMm);
    ctx.beginPath();
    ctx.moveTo(p1.x, p1.y);
    ctx.lineTo(p2.x, p2.y);
    ctx.stroke();
  }
  for (let v = 0; v <= heightMm; v += 100) {
    const p1 = toCanvas(0, v);
    const p2 = toCanvas(widthMm, v);
    ctx.beginPath();
    ctx.moveTo(p1.x, p1.y);
    ctx.lineTo(p2.x, p2.y);
    ctx.stroke();
  }
  ctx.restore();

  // Optional zone bands defined in the schematic view
  if (Array.isArray(viewDef.zones)) {
    for (const z of viewDef.zones) {
      const yMin = z.yMin ?? z.y ?? 0;
      const yMax = z.yMax ?? (yMin + (z.h || 0));
      const xMin = z.x ?? 0;
      const xMax = z.w ? xMin + z.w : widthMm;
      const zr = rectFromPts(toCanvas(xMin, yMax), toCanvas(xMax, yMin));
      ctx.fillStyle = z.color ? `${z.color}22` : 'rgba(56, 189, 248, 0.08)';
      ctx.fillRect(zr.x, zr.y, zr.w, zr.h);
    }
  }

  // Project parts from project.parts for 1:1 CAD registration
  drawProjectedParts(ctx, viewKey, project.parts, toCanvas);

  // Outer perimeter border
  ctx.strokeStyle = CYAN;
  ctx.lineWidth = 3;
  ctx.strokeRect(footprint.x, footprint.y, footprint.w, footprint.h);

  // Optional custom lines from viewDef
  if (Array.isArray(viewDef.lines)) {
    for (const ln of viewDef.lines) {
      const p1 = toCanvas(ln.x1, ln.y1);
      const p2 = toCanvas(ln.x2, ln.y2);
      ctx.save();
      ctx.strokeStyle = ln.color || CYAN;
      ctx.lineWidth = ln.width || 2.2;
      if (ln.dashed) ctx.setLineDash([10, 6]);
      ctx.beginPath();
      ctx.moveTo(p1.x, p1.y);
      ctx.lineTo(p2.x, p2.y);
      ctx.stroke();
      ctx.restore();
    }
  }

  // Reference horizontal datum lines (e.g. plinth, mid-shelf, ergonomic reach lines)
  if (Array.isArray(viewDef.referenceLines)) {
    for (const ref of viewDef.referenceLines) {
      const yVal = ref.y;
      if (typeof yVal !== 'number') continue;
      const p1 = toCanvas(-40, yVal);
      const p2 = toCanvas(widthMm + 40, yVal);
      const rightX = Math.max(p1.x, p2.x);
      ctx.save();
      ctx.strokeStyle = ref.color || AMBER;
      ctx.lineWidth = 2;
      ctx.setLineDash([12, 8]);
      ctx.beginPath();
      ctx.moveTo(p1.x, p1.y);
      ctx.lineTo(p2.x, p2.y);
      ctx.stroke();
      ctx.setLineDash([]);

      if (ref.label) {
        ctx.font = '600 18px -apple-system, BlinkMacSystemFont, sans-serif';
        const txt = ref.label;
        const tw = ctx.measureText(txt).width;
        const lx = rightX + 8;
        ctx.fillStyle = 'rgba(10, 16, 26, 0.88)';
        ctx.beginPath();
        ctx.roundRect(lx, p2.y - 13, tw + 14, 26, 5);
        ctx.fill();
        ctx.strokeStyle = ref.color || AMBER;
        ctx.lineWidth = 1.4;
        ctx.stroke();
        ctx.fillStyle = ref.color || AMBER;
        ctx.textAlign = 'left';
        ctx.textBaseline = 'middle';
        ctx.fillText(txt, lx + 7, p2.y);
      }
      ctx.restore();
    }
  }

  // Dimension chains from schema (supporting perpendicular `offset` + witness lines)
  if (Array.isArray(viewDef.dimensions)) {
    for (const d of viewDef.dimensions) {
      const off = typeof d.offset === 'number' ? d.offset : 0;
      const isVert = Math.abs(d.x2 - d.x1) < 1e-3;
      const isHoriz = Math.abs(d.y2 - d.y1) < 1e-3;
      const ax1 = isVert ? d.x1 + off : d.x1;
      const ay1 = isHoriz ? d.y1 + off : d.y1;
      const ax2 = isVert ? d.x2 + off : d.x2;
      const ay2 = isHoriz ? d.y2 + off : d.y2;

      const p1 = toCanvas(ax1, ay1);
      const p2 = toCanvas(ax2, ay2);

      // Draw subtle witness/extension lines if offset != 0
      if (off !== 0) {
        const w1 = toCanvas(d.x1, d.y1);
        const w2 = toCanvas(d.x2, d.y2);
        ctx.save();
        ctx.strokeStyle = 'rgba(56, 189, 248, 0.45)';
        ctx.lineWidth = 1.4;
        ctx.setLineDash([5, 5]);
        ctx.beginPath();
        ctx.moveTo(w1.x, w1.y);
        ctx.lineTo(p1.x, p1.y);
        ctx.moveTo(w2.x, w2.y);
        ctx.lineTo(p2.x, p2.y);
        ctx.stroke();
        ctx.restore();
      }

      drawDimensionLine(ctx, p1.x, p1.y, p2.x, p2.y, d.label, d.color || CYAN);
    }
  }

  // Callout labels from schema
  if (Array.isArray(viewDef.callouts)) {
    for (const c of viewDef.callouts) {
      const pt = toCanvas(c.x, c.y);
      const text = String(c.text || c.label || '');
      if (!text) continue;
      ctx.save();
      ctx.font = '600 19px -apple-system, BlinkMacSystemFont, sans-serif';
      const tw = ctx.measureText(text).width;
      const bw = tw + 18;
      const bh = 28;
      ctx.fillStyle = 'rgba(10, 17, 28, 0.9)';
      ctx.strokeStyle = c.color || CYAN;
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.roundRect(pt.x - bw / 2, pt.y - bh / 2, bw, bh, 5);
      ctx.fill();
      ctx.stroke();
      ctx.fillStyle = TEXT_LIGHT;
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';
      ctx.fillText(text, pt.x, pt.y + 1);
      ctx.restore();
    }
  }

  // Schematic title badge above top edge
  const titleText = (viewDef.title || viewKey.replace(/_/g, ' ')).toUpperCase();
  const titlePt = toCanvas(widthMm / 2, heightMm + 165);
  ctx.save();
  ctx.font = '700 24px ui-monospace, SFMono-Regular, Menlo, monospace';
  const tw = ctx.measureText(titleText).width;
  ctx.fillStyle = 'rgba(12, 24, 38, 0.92)';
  ctx.strokeStyle = CYAN;
  ctx.lineWidth = 2;
  ctx.beginPath();
  ctx.roundRect(titlePt.x - tw / 2 - 18, titlePt.y - 19, tw + 36, 38, 8);
  ctx.fill();
  ctx.stroke();
  ctx.fillStyle = CYAN;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.fillText(titleText, titlePt.x, titlePt.y + 1);
  ctx.restore();

  const texture = new THREE.CanvasTexture(canvas);
  texture.colorSpace = THREE.SRGBColorSpace;
  texture.anisotropy = 4;

  const geometry = new THREE.PlaneGeometry(totalW, totalH);
  const material = new THREE.MeshBasicMaterial({
    map: texture,
    transparent: true,
    opacity: 0.85,
    side: THREE.DoubleSide,
    depthWrite: false,
  });

  const mesh = new THREE.Mesh(geometry, material);
  mesh.name = `schematic_${viewKey}`;
  mesh.renderOrder = 10;
  mesh.visible = false;

  // Register exact 3D placement in model coordinates (0..W, 0..H, 0..D)
  if (isSide) {
    // Rotate +90 deg around Y so front normal faces +X (right side & Iso view!),
    // local +X -> -Z (so front +Z sits left and wall Z=0 sits right, 1:1 matched by toCanvas!)
    mesh.rotation.y = Math.PI / 2;
    const rawOffset = typeof planeInfo.offsetMm === 'number'
      ? planeInfo.offsetMm
      : typeof viewDef.planeOffsetMm === 'number'
        ? viewDef.planeOffsetMm
        : (dims.width || 1000) + 16;
    const resolvedX = Math.max(rawOffset, (dims.width || 1000) + 16);
    mesh.position.set(resolvedX, heightMm / 2, widthMm / 2);
  } else {
    let zPos = typeof planeInfo.offsetMm === 'number'
      ? planeInfo.offsetMm
      : typeof viewDef.planeOffsetMm === 'number'
        ? viewDef.planeOffsetMm
        : viewKey === 'front_elevation'
          ? (dims.overallDepth || dims.carcassDepth || 600) + 18
          : (dims.carcassDepth || 600) + 6;
    if (viewKey === 'front_elevation' && zPos <= (dims.overallDepth || 0)) {
      zPos = (dims.overallDepth || 600) + 18;
    }
    mesh.position.set(widthMm / 2, heightMm / 2, zPos);
  }

  return { mesh, material, texture, geometry };
}

/**
 * Helper: crisp floating text sprite for 3D dimension callouts and zone labels.
 */
function createLabelSprite(text, bgColor = 'rgba(14, 19, 27, 0.92)', borderColor = CYAN, textColor = '#eef2f6') {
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
  const mat = new THREE.SpriteMaterial({ map: tex, transparent: true, depthTest: false });
  const sprite = new THREE.Sprite(mat);
  const scaleMm = 1.12;
  sprite.scale.set(canvas.width * scaleMm, canvas.height * scaleMm, 1);
  sprite.renderOrder = 20;
  return sprite;
}

/**
 * Builds outer 3D dimension lines (W, H, D) purely from `project.meta.dimensions`.
 */
function buildOuterDimensionsGroup(dims) {
  const group = new THREE.Group();
  group.name = 'outer_dimensions';
  const W = dims.width || 1000;
  const H = dims.height || 2000;
  const D = dims.overallDepth || dims.carcassDepth || 640;
  const cD = dims.carcassDepth || D;

  const lineMat = new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.75 });
  const tickMat = new THREE.LineBasicMaterial({ color: 0x38bdf8, transparent: true, opacity: 0.45 });

  const addDim = (pA, pB, extA, extB, label, labelOffset) => {
    const geom = new THREE.BufferGeometry().setFromPoints([pA, pB]);
    group.add(new THREE.Line(geom, lineMat));

    if (extA) {
      group.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([extA, pA]), tickMat));
    }
    if (extB) {
      group.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints([extB, pB]), tickMat));
    }

    const mid = pA.clone().add(pB).multiplyScalar(0.5).add(labelOffset);
    const sprite = createLabelSprite(label);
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

  // Overall Height along right front edge
  addDim(
    new THREE.Vector3(W + gap, 0, D),
    new THREE.Vector3(W + gap, H, D),
    new THREE.Vector3(W + 10, 0, D),
    new THREE.Vector3(W + 10, H, D),
    `H ${H} mm`,
    new THREE.Vector3(145, 0, 0)
  );

  // Overall Depth along right floor edge
  addDim(
    new THREE.Vector3(W + gap, 0, 0),
    new THREE.Vector3(W + gap, 0, D),
    new THREE.Vector3(W + 10, 0, 0),
    new THREE.Vector3(W + 10, 0, D),
    cD !== D ? `D ${D} mm (carcass ${cD})` : `D ${D} mm`,
    new THREE.Vector3(175, 22, 0)
  );

  return group;
}

/**
 * Builds translucent 3D zone highlight boxes + labels from `project.meta.zones`.
 */
function buildZonesGroup(zones, dims) {
  const group = new THREE.Group();
  group.name = 'ergonomic_zones';
  group.visible = false;

  if (!Array.isArray(zones) || !zones.length) return group;

  const W = dims.width || 1000;
  const D = dims.overallDepth || dims.carcassDepth || 640;
  const pad = 22;

  for (const z of zones) {
    const yMin = z.yMin ?? 0;
    const yMax = z.yMax ?? 1000;
    const h = Math.max(10, yMax - yMin);
    const colHex = z.color || '#38bdf8';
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
    const sprite = createLabelSprite(label, 'rgba(12, 17, 25, 0.92)', colHex, '#f8fafc');
    sprite.position.set(-185, yMin + h / 2, D / 2);
    group.add(sprite);
  }

  return group;
}

export class SchematicsOverlayManager {
  constructor() {
    this.rootGroup = new THREE.Group();
    this.rootGroup.name = 'schematics_root';
    this.planes = new Map();
    this.zonesGroup = null;
    this.dimsGroup = null;
    this.opacity = 0.85;
  }

  build(project) {
    this.dispose();

    const views = project.schematics?.views || project.schematics || {};
    const viewKeys = ['front_elevation', 'internal_layout', 'side_section'];

    for (const key of viewKeys) {
      const def = views[key];
      if (!def || typeof def !== 'object') continue;
      const built = buildSchematicPlaneMesh(key, def, project);
      built.material.opacity = this.opacity;
      this.planes.set(key, built);
      this.rootGroup.add(built.mesh);
    }

    const dims = project.meta?.dimensions || {};
    this.zonesGroup = buildZonesGroup(project.meta?.zones || [], dims);
    this.rootGroup.add(this.zonesGroup);

    this.dimsGroup = buildOuterDimensionsGroup(dims);
    this.rootGroup.add(this.dimsGroup);

    return this.rootGroup;
  }

  setPlaneVisible(key, visible) {
    const entry = this.planes.get(key);
    if (entry) entry.mesh.visible = !!visible;
  }

  isPlaneVisible(key) {
    return !!this.planes.get(key)?.mesh.visible;
  }

  getAvailablePlanes() {
    return Array.from(this.planes.keys());
  }

  setOpacity(value) {
    this.opacity = THREE.MathUtils.clamp(value, 0, 1);
    for (const entry of this.planes.values()) {
      entry.material.opacity = this.opacity;
    }
  }

  setZonesVisible(visible) {
    if (this.zonesGroup) this.zonesGroup.visible = !!visible;
  }

  setDimsVisible(visible) {
    if (this.dimsGroup) this.dimsGroup.visible = !!visible;
  }

  dispose() {
    for (const entry of this.planes.values()) {
      entry.geometry.dispose();
      entry.material.dispose();
      entry.texture.dispose();
    }
    this.planes.clear();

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
    this.dimsGroup = null;
  }
}
