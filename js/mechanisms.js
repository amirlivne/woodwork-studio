/**
 * Interactive Kinematics & Exploded View Controller
 * Supports hinged doors, sliding drawers (with optional telescoping half-travel rails),
 * and radial/directional exploded views driven purely by `project.json`.
 */

import * as THREE from 'three';

export class MechanismController {
  constructor() {
    this.mechanisms = new Map();
    this.orderedList = [];
    this.explodableMeshes = [];
    this.targetExplode = 0;
    this.currentExplode = 0;
    this.explodeScaleMm = 260;
    this.onChangeCallback = null;
  }

  onChange(cb) {
    this.onChangeCallback = cb;
  }

  clear() {
    this.mechanisms.clear();
    this.orderedList = [];
    this.explodableMeshes = [];
    this.targetExplode = 0;
    this.currentExplode = 0;
  }

  /**
   * Registers a mechanism and creates its Three.js transform group(s).
   * Returns `{ primaryGroup, halfTravelGroup }` to be attached to the model root.
   */
  registerMechanism(def) {
    const rawType = (def.type || '').toLowerCase();
    const kind = rawType === 'hinge' || rawType === 'door' ? 'door' : 'drawer';

    const primaryGroup = new THREE.Group();
    primaryGroup.name = `mech_${def.id}`;

    let halfTravelGroup = null;
    const pivot = Array.isArray(def.pivot) ? new THREE.Vector3(...def.pivot) : new THREE.Vector3();
    const axisArr = def.axis || def.slideAxis || (kind === 'door' ? [0, 1, 0] : [0, 0, 1]);
    const axis = new THREE.Vector3(...axisArr).normalize();

    if (kind === 'door') {
      primaryGroup.position.copy(pivot);
    } else if (Array.isArray(def.halfTravelPartIds) && def.halfTravelPartIds.length > 0) {
      halfTravelGroup = new THREE.Group();
      halfTravelGroup.name = `mech_half_${def.id}`;
    }

    const entry = {
      id: def.id,
      label: def.label || def.id,
      kind,
      rawDef: def,
      pivot,
      axis,
      direction: typeof def.direction === 'number' ? def.direction : 1,
      maxAngleRad: THREE.MathUtils.degToRad(typeof def.maxAngleDeg === 'number' ? def.maxAngleDeg : 105),
      maxTravel: typeof def.maxTravel === 'number' ? def.maxTravel : 450,
      primaryGroup,
      halfTravelGroup,
      partIds: new Set(def.partIds || []),
      halfTravelPartIds: new Set(def.halfTravelPartIds || []),
      target: 0,
      current: 0,
    };

    this.mechanisms.set(def.id, entry);
    this.orderedList.push(entry);
    return { primaryGroup, halfTravelGroup, entry };
  }

  /**
   * Registers any part mesh for exploded-view displacement.
   */
  registerExplodable(mesh, basePosition, explodeDir, dims) {
    const dir = new THREE.Vector3();
    if (Array.isArray(explodeDir) && explodeDir.length === 3) {
      dir.set(explodeDir[0], explodeDir[1], explodeDir[2]);
    } else if (dims) {
      // Fallback: radial direction from cabinet center
      const cx = (dims.width || 1000) / 2;
      const cy = (dims.height || 1000) / 2;
      const cz = (dims.overallDepth || dims.carcassDepth || 600) / 2;
      dir.set(basePosition.x - cx, basePosition.y - cy, basePosition.z - cz);
      if (dir.lengthSq() > 1e-4) dir.normalize();
    }

    this.explodableMeshes.push({
      mesh,
      basePosition: basePosition.clone(),
      dir,
    });
  }

  setExplodeScale(maxDimMm) {
    this.explodeScaleMm = Math.max(140, Math.min(360, maxDimMm * 0.16));
  }

  getList() {
    return this.orderedList;
  }

  getById(id) {
    return this.mechanisms.get(id) || null;
  }

  toggle(id) {
    const m = this.mechanisms.get(id);
    if (!m) return null;
    m.target = m.target > 0.5 ? 0 : 1;
    this._emitChange();
    return m.target;
  }

  setTarget(id, value) {
    const m = this.mechanisms.get(id);
    if (!m) return;
    m.target = THREE.MathUtils.clamp(value, 0, 1);
    this._emitChange();
  }

  setKindTarget(kind, value) {
    const v = THREE.MathUtils.clamp(value, 0, 1);
    for (const m of this.orderedList) {
      if (m.kind === kind) m.target = v;
    }
    this._emitChange();
  }

  openAll() {
    for (const m of this.orderedList) m.target = 1;
    this._emitChange();
  }

  closeAll() {
    for (const m of this.orderedList) m.target = 0;
    this._emitChange();
  }

  setExplode(value) {
    this.targetExplode = THREE.MathUtils.clamp(value, 0, 1);
  }

  getAverageTarget(kind) {
    const items = this.orderedList.filter((m) => m.kind === kind);
    if (!items.length) return 0;
    return items.reduce((acc, m) => acc + m.target, 0) / items.length;
  }

  _emitChange() {
    if (this.onChangeCallback) this.onChangeCallback(this);
  }

  /**
   * Frame update with smooth framerate-independent exponential easing.
   */
  update(dt) {
    const safeDt = Math.min(dt, 0.05);
    const alpha = 1 - Math.exp(-10 * safeDt);
    let moved = false;

    for (const m of this.orderedList) {
      const diff = m.target - m.current;
      if (Math.abs(diff) > 0.0005) {
        m.current += diff * alpha;
        moved = true;
      } else if (m.current !== m.target) {
        m.current = m.target;
        moved = true;
      }

      if (m.kind === 'door') {
        const angle = m.direction * m.current * m.maxAngleRad;
        m.primaryGroup.quaternion.setFromAxisAngle(m.axis, angle);
      } else {
        const dist = m.current * m.maxTravel;
        m.primaryGroup.position.copy(m.axis).multiplyScalar(dist);
        if (m.halfTravelGroup) {
          m.halfTravelGroup.position.copy(m.axis).multiplyScalar(dist * 0.5);
        }
      }
    }

    const expDiff = this.targetExplode - this.currentExplode;
    if (Math.abs(expDiff) > 0.0005 || this.currentExplode !== this.targetExplode) {
      this.currentExplode = Math.abs(expDiff) > 0.0005
        ? this.currentExplode + expDiff * alpha
        : this.targetExplode;
      moved = true;

      const offsetAmt = this.currentExplode * this.explodeScaleMm;
      for (const item of this.explodableMeshes) {
        item.mesh.position.set(
          item.basePosition.x + item.dir.x * offsetAmt,
          item.basePosition.y + item.dir.y * offsetAmt,
          item.basePosition.z + item.dir.z * offsetAmt
        );
      }
    }

    return moved;
  }
}
