/**
 * Procedural CanvasTexture & Three.js Material Factory
 * 100% offline, project-agnostic: driven entirely by `project.materials` and part geometry.
 */

import * as THREE from 'three';

function mulberry32(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function hexToRgb(hex) {
  const clean = (hex || '#d8be98').replace('#', '');
  const full = clean.length === 3
    ? clean.split('').map((c) => c + c).join('')
    : clean.padEnd(6, '0');
  const n = parseInt(full, 16);
  return {
    r: (n >> 16) & 255,
    g: (n >> 8) & 255,
    b: n & 255,
  };
}

function adjustRgb(rgb, delta) {
  const clamp = (v) => Math.max(0, Math.min(255, Math.round(v)));
  return `rgb(${clamp(rgb.r + delta)}, ${clamp(rgb.g + delta)}, ${clamp(rgb.b + delta)})`;
}

/**
 * Generates a wood / plywood face grain texture.
 * @param {string} baseColorHex
 * @param {'u'|'v'} grainDir - 'u' runs horizontally across canvas, 'v' runs vertically
 * @param {number} seed
 */
function createWoodFaceTexture(baseColorHex, grainDir = 'u', seed = 101) {
  const size = 512;
  const canvas = document.createElement('canvas');
  canvas.width = size;
  canvas.height = size;
  const ctx = canvas.getContext('2d');
  const rng = mulberry32(seed);
  const rgb = hexToRgb(baseColorHex);

  ctx.fillStyle = baseColorHex || '#e0c7a0';
  ctx.fillRect(0, 0, size, size);

  if (grainDir === 'v') {
    ctx.translate(size / 2, size / 2);
    ctx.rotate(Math.PI / 2);
    ctx.translate(-size / 2, -size / 2);
  }

  // Broad warm tonal bands
  for (let i = 0; i < 18; i++) {
    const y = rng() * size;
    const h = 14 + rng() * 36;
    const delta = (rng() - 0.5) * 18;
    const grad = ctx.createLinearGradient(0, y, 0, y + h);
    grad.addColorStop(0, 'rgba(0,0,0,0)');
    grad.addColorStop(0.5, adjustRgb(rgb, delta));
    grad.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.globalAlpha = 0.32;
    ctx.fillStyle = grad;
    ctx.fillRect(0, y, size, h);
  }

  // Fine wavy grain fibers
  ctx.globalAlpha = 0.22;
  for (let i = 0; i < 150; i++) {
    const y0 = (i / 150) * size + (rng() - 0.5) * 4;
    const amp = 1.5 + rng() * 5.5;
    const freq = (1 + Math.floor(rng() * 3)) * ((Math.PI * 2) / size);
    const phase = rng() * Math.PI * 2;
    const dark = rng() > 0.35;

    ctx.strokeStyle = adjustRgb(rgb, dark ? -(12 + rng() * 18) : 10 + rng() * 10);
    ctx.lineWidth = 0.6 + rng() * 1.4;
    ctx.beginPath();
    for (let x = 0; x <= size; x += 16) {
      const y = y0 + Math.sin(x * freq + phase) * amp;
      if (x === 0) ctx.moveTo(x, y);
      else ctx.lineTo(x, y);
    }
    ctx.stroke();
  }

  // Subtle birch medullary flecks
  ctx.globalAlpha = 0.14;
  for (let i = 0; i < 95; i++) {
    const x = rng() * size;
    const y = rng() * size;
    const len = 8 + rng() * 26;
    ctx.fillStyle = adjustRgb(rgb, -24);
    ctx.fillRect(x, y, len, 1.1);
  }

  ctx.globalAlpha = 1;
  const tex = new THREE.CanvasTexture(canvas);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 4;
  return tex;
}

/**
 * Generates a realistic multi-ply laminated birch plywood edge texture.
 * @param {string} edgeColorHex
 * @param {'horizontal'|'vertical'} plyOrientation - direction the ply stripes run
 */
function createPlyEdgeTexture(edgeColorHex, plyOrientation = 'horizontal') {
  const size = 256;
  const canvas = document.createElement('canvas');
  canvas.width = size;
  canvas.height = size;
  const ctx = canvas.getContext('2d');
  const rgb = hexToRgb(edgeColorHex || '#caa779');
  const rng = mulberry32(77);

  ctx.fillStyle = edgeColorHex || '#caa779';
  ctx.fillRect(0, 0, size, size);

  if (plyOrientation === 'vertical') {
    ctx.translate(size / 2, size / 2);
    ctx.rotate(Math.PI / 2);
    ctx.translate(-size / 2, -size / 2);
  }

  const plies = 11;
  const step = size / plies;
  for (let i = 0; i < plies; i++) {
    const isDark = i % 2 === 1;
    const delta = isDark ? -22 : 12;
    ctx.fillStyle = adjustRgb(rgb, delta + (rng() - 0.5) * 6);
    ctx.fillRect(0, i * step, size, step);

    // Thin dark glue line between plies
    ctx.fillStyle = adjustRgb(rgb, -38);
    ctx.fillRect(0, i * step, size, 1.4);
  }

  // Subtle transverse pores
  ctx.globalAlpha = 0.12;
  for (let i = 0; i < 60; i++) {
    ctx.fillStyle = adjustRgb(rgb, -30);
    ctx.fillRect(rng() * size, rng() * size, 2 + rng() * 8, 1);
  }

  const tex = new THREE.CanvasTexture(canvas);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 4;
  return tex;
}

/**
 * Generates a subtle brushed steel texture for drawer rails and hinges.
 */
function createBrushedMetalTexture(baseColorHex) {
  const size = 256;
  const canvas = document.createElement('canvas');
  canvas.width = size;
  canvas.height = size;
  const ctx = canvas.getContext('2d');
  const rgb = hexToRgb(baseColorHex || '#9aa3ad');
  const rng = mulberry32(42);

  ctx.fillStyle = baseColorHex || '#9aa3ad';
  ctx.fillRect(0, 0, size, size);

  for (let i = 0; i < 320; i++) {
    const y = rng() * size;
    const delta = (rng() - 0.5) * 28;
    ctx.globalAlpha = 0.25;
    ctx.fillStyle = adjustRgb(rgb, delta);
    ctx.fillRect(0, y, size, 1);
  }

  const tex = new THREE.CanvasTexture(canvas);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

/**
 * Determine which broad face and grain/ply orientations apply to each of the 6 BoxGeometry faces.
 * Three.js BoxGeometry face order: [0: +X, 1: -X, 2: +Y, 3: -Y, 4: +Z, 5: -Z]
 * Face local U/V world axes:
 *   +X / -X: U = Z, V = Y
 *   +Y / -Y: U = X, V = Z
 *   +Z / -Z: U = X, V = Y
 */
const FACE_AXES = [
  { u: 'z', v: 'y', normal: 'x' }, // +X
  { u: 'z', v: 'y', normal: 'x' }, // -X
  { u: 'x', v: 'z', normal: 'y' }, // +Y
  { u: 'x', v: 'z', normal: 'y' }, // -Y
  { u: 'x', v: 'y', normal: 'z' }, // +Z
  { u: 'x', v: 'y', normal: 'z' }, // -Z
];

export class MaterialFactory {
  constructor(materialsSpec = {}) {
    this.spec = materialsSpec;
    this.textureCache = new Map();
  }

  getTexture(key, builder) {
    if (!this.textureCache.has(key)) {
      this.textureCache.set(key, builder());
    }
    return this.textureCache.get(key);
  }

  /**
   * Builds either a single Material or a 6-material array for a box part.
   * Returns `{ material, materialList }` where `materialList` is always an array of materials
   * belonging exclusively to this mesh so opacity & emissive highlights can be updated independently.
   */
  createPartMaterials(part) {
    const matKey = part.material || 'default';
    const def = this.spec[matKey] || {
      name: matKey,
      type: 'solid',
      color: '#d8be98',
      edgeColor: '#be9a6c',
      roughness: 0.72,
      metalness: 0.04,
    };

    const matType = (def.type || def.textureType || 'solid').toLowerCase();
    const roughness = typeof def.roughness === 'number' ? def.roughness : 0.72;
    const metalness = typeof def.metalness === 'number' ? def.metalness : 0.04;
    const baseColor = def.color || '#d8be98';
    const edgeColor = def.edgeColor || baseColor;

    // Metal / hardware / non-plywood solids -> single material
    if (matType === 'metal' || matType === 'steel') {
      const map = this.getTexture(`metal:${matKey}`, () => createBrushedMetalTexture(baseColor));
      const mat = new THREE.MeshStandardMaterial({
        map,
        roughness: typeof def.roughness === 'number' ? def.roughness : 0.34,
        metalness: typeof def.metalness === 'number' ? def.metalness : 0.82,
        transparent: false,
        opacity: 1,
      });
      return { material: mat, materialList: [mat] };
    }

    if (matType === 'rubber' || matType === 'silicone' || matType === 'solid') {
      const mat = new THREE.MeshStandardMaterial({
        color: new THREE.Color(baseColor),
        roughness,
        metalness,
        transparent: false,
        opacity: 1,
      });
      return { material: mat, materialList: [mat] };
    }

    if (matType === 'wood' || matType === 'hardwood') {
      const map = this.getTexture(`wood:${matKey}:u`, () => createWoodFaceTexture(baseColor, 'u', 303));
      const mat = new THREE.MeshStandardMaterial({
        map,
        roughness: typeof def.roughness === 'number' ? def.roughness : 0.58,
        metalness: 0.02,
        transparent: false,
        opacity: 1,
      });
      return { material: mat, materialList: [mat] };
    }

    // Plywood / sheet goods: 6-face material with face grain aligned to `part.grainAxis`
    // and multi-ply laminated texture on the 4 thickness edges!
    const [, , , dx, dy, dz] = part.box;
    let thinAxis = 'z';
    if (dx <= dy && dx <= dz) thinAxis = 'x';
    else if (dy <= dx && dy <= dz) thinAxis = 'y';

    const grainAxis = (part.grainAxis || 'y').toLowerCase();
    // Deterministic slight tonal variation per part so adjacent panels read crisply
    let hash = 0;
    const idStr = part.id || part.code || 'part';
    for (let i = 0; i < idStr.length; i++) hash = ((hash << 5) - hash + idStr.charCodeAt(i)) | 0;
    const tintShift = ((Math.abs(hash) % 11) - 5) * 0.008; // ±4% brightness variation
    const tintColor = new THREE.Color(1 + tintShift, 1 + tintShift * 0.9, 1 + tintShift * 0.7);

    const texFaceU = this.getTexture(`plyFace:${matKey}:u`, () => createWoodFaceTexture(baseColor, 'u', 101));
    const texFaceV = this.getTexture(`plyFace:${matKey}:v`, () => createWoodFaceTexture(baseColor, 'v', 202));
    const texEdgeH = this.getTexture(`plyEdge:${matKey}:h`, () => createPlyEdgeTexture(edgeColor, 'horizontal'));
    const texEdgeV = this.getTexture(`plyEdge:${matKey}:v`, () => createPlyEdgeTexture(edgeColor, 'vertical'));

    const materials = FACE_AXES.map((face) => {
      const isBroadFace = face.normal === thinAxis;
      if (isBroadFace) {
        const map = grainAxis === face.v ? texFaceV : texFaceU;
        return new THREE.MeshStandardMaterial({
          map,
          color: tintColor,
          roughness,
          metalness,
          transparent: false,
          opacity: 1,
        });
      }

      // Edge face: ply stripes run perpendicular to the thin axis!
      // If thinAxis is face.v, plies stack vertically -> horizontal stripes.
      // If thinAxis is face.u, plies stack horizontally -> vertical stripes.
      const edgeMap = face.u === thinAxis ? texEdgeV : texEdgeH;
      return new THREE.MeshStandardMaterial({
        map: edgeMap,
        color: new THREE.Color(0xf7efe4),
        roughness: Math.min(0.92, roughness + 0.12),
        metalness,
        transparent: false,
        opacity: 1,
      });
    });

    return { material: materials, materialList: materials };
  }

  dispose() {
    for (const tex of this.textureCache.values()) {
      tex.dispose();
    }
    this.textureCache.clear();
  }
}
