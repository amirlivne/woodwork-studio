/**
 * Three.js Interactive 3D Woodworking Viewport Engine
 * Right-handed Y-up coordinate system (1 unit = 1 mm), front facing +Z.
 * 100% project-agnostic: all geometry, materials, camera framing, and kinematics come from `project.json`.
 */

import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { MaterialFactory } from './textures.js';
import { MechanismController } from './mechanisms.js';
import { SchematicsOverlayManager } from './schematics.js';
import { createToddlerScaleFigure, computeScaleFigurePosition } from './scale-figure.js';

export class WoodworkScene {
  constructor(containerEl, callbacks = {}) {
    this.container = containerEl;
    this.callbacks = callbacks;

    this.project = null;
    this.dims = { width: 1000, height: 1000, carcassDepth: 600, overallDepth: 600 };
    this.materialFactory = null;
    this.mechanisms = new MechanismController();
    this.schematics = new SchematicsOverlayManager(callbacks.overlayEl || null);

    this.partMeshes = [];
    this.partMap = new Map(); // partId -> record
    this.edgesVisible = true;
    this.hardwareVisible = true;
    this.scaleFigureVisible = true;
    this.scaleFigure = null;
    this.hiddenPartIds = new Set();
    this.bodyOpacity = 1.0;
    this.frontOpacity = 1.0;

    this.hoveredRecord = null;
    this.pinnedRecord = null;
    this.isOrtho = false;

    this.camTransition = null;
    this.pointerDownPos = { x: 0, y: 0 };
    this.raycaster = new THREE.Raycaster();
    this.pointerNDC = new THREE.Vector2();

    this._initRendererAndScene();
    this._initEvents();

    this._clock = new THREE.Clock();
    this._rafId = null;
    this._animate();
  }

  _initRendererAndScene() {
    const w = this.container.clientWidth || 800;
    const h = this.container.clientHeight || 600;

    this.scene = new THREE.Scene();

    this.renderer = new THREE.WebGLRenderer({
      antialias: true,
      alpha: true,
      powerPreference: 'high-performance',
    });
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    this.renderer.setSize(w, h);
    this.renderer.shadowMap.enabled = true;
    this.renderer.shadowMap.type = THREE.PCFSoftShadowMap;
    this.renderer.toneMapping = THREE.ACESFilmicToneMapping;
    this.renderer.toneMappingExposure = 1.08;
    this.renderer.outputColorSpace = THREE.SRGBColorSpace;
    this.container.appendChild(this.renderer.domElement);

    // Dual cameras (Perspective + Orthographic)
    this.perspCamera = new THREE.PerspectiveCamera(38, w / h, 10, 30000);
    const frustum = 2600;
    const aspect = w / h;
    this.orthoCamera = new THREE.OrthographicCamera(
      (-frustum * aspect) / 2,
      (frustum * aspect) / 2,
      frustum / 2,
      -frustum / 2,
      -10000,
      30000
    );
    this.activeCamera = this.perspCamera;

    this.controls = new OrbitControls(this.activeCamera, this.renderer.domElement);
    this.controls.enableDamping = true;
    this.controls.dampingFactor = 0.08;
    this.controls.maxPolarAngle = Math.PI * 0.52;
    this.controls.minDistance = 300;
    this.controls.maxDistance = 12000;

    // Studio 3-point + hemisphere lighting
    this.hemiLight = new THREE.HemisphereLight(0xf6f8fc, 0x2b303a, 0.95);
    this.scene.add(this.hemiLight);

    this.keyLight = new THREE.DirectionalLight(0xfff7ec, 1.45);
    this.keyLight.position.set(1900, 3200, 2400);
    this.keyLight.castShadow = true;
    this.keyLight.shadow.mapSize.set(2048, 2048);
    this.keyLight.shadow.camera.near = 200;
    this.keyLight.shadow.camera.far = 9000;
    this.keyLight.shadow.camera.left = -2200;
    this.keyLight.shadow.camera.right = 2200;
    this.keyLight.shadow.camera.top = 2600;
    this.keyLight.shadow.camera.bottom = -1200;
    this.keyLight.shadow.bias = -0.0005;
    this.scene.add(this.keyLight);

    this.fillLight = new THREE.DirectionalLight(0xcbe2ff, 0.52);
    this.fillLight.position.set(-2200, 1500, 1600);
    this.scene.add(this.fillLight);

    this.rimLight = new THREE.DirectionalLight(0xffe9d2, 0.38);
    this.rimLight.position.set(400, 2000, -2400);
    this.scene.add(this.rimLight);

    // Shadow-receiving ground plane & millimeter grid
    const floorGeom = new THREE.PlaneGeometry(14000, 14000);
    const floorMat = new THREE.ShadowMaterial({ opacity: 0.34 });
    this.floorMesh = new THREE.Mesh(floorGeom, floorMat);
    this.floorMesh.rotation.x = -Math.PI / 2;
    this.floorMesh.position.y = -0.6;
    this.floorMesh.receiveShadow = true;
    this.scene.add(this.floorMesh);

    this.gridHelper = new THREE.GridHelper(4800, 48, 0x3b495e, 0x202836);
    this.gridHelper.position.y = -0.3;
    this.scene.add(this.gridHelper);

    // Root container for loaded project (centered horizontally at X=0, Z=0; floor at Y=0)
    this.projectRoot = new THREE.Group();
    this.projectRoot.name = 'project_root';
    this.scene.add(this.projectRoot);
  }

  _initEvents() {
    const dom = this.renderer.domElement;
    this.isPointerDown = false;

    this._onPointerDown = (e) => {
      this.isPointerDown = true;
      if (e.button !== 0) return;
      this.pointerDownPos.x = e.clientX;
      this.pointerDownPos.y = e.clientY;
    };

    this._onPointerMove = (e) => {
      // Avoid hover flicker while orbiting/panning with mouse button held
      if (this.isPointerDown || e.buttons !== 0) return;

      this._updatePointerNDC(e);
      const hit = this._raycastVisiblePart();
      if (hit !== this.hoveredRecord) {
        this.hoveredRecord = hit;
        this._refreshHighlights();
        dom.style.cursor = hit ? 'pointer' : 'grab';
        this._emitInspectState();
      }
    };

    this._onPointerLeave = () => {
      this.isPointerDown = false;
      if (this.hoveredRecord !== null) {
        this.hoveredRecord = null;
        this._refreshHighlights();
        dom.style.cursor = 'grab';
        this._emitInspectState();
      }
    };

    this._onPointerUp = (e) => {
      this.isPointerDown = false;
      if (e.button !== 0) return;
      const dist = Math.hypot(e.clientX - this.pointerDownPos.x, e.clientY - this.pointerDownPos.y);
      if (dist > 5) return; // Was an orbit drag, not a click

      this._updatePointerNDC(e);
      const hit = this._raycastVisiblePart();
      if (!hit) {
        this.clearSelection();
        return;
      }

      // Shift+Click or Alt+Click hides the clicked piece immediately without triggering doors/drawers
      if (e.shiftKey || e.altKey) {
        this.hidePart(hit.part.id);
        return;
      }

      // Clicking a moving door/drawer toggles it smoothly
      if (hit.part.mechanismId) {
        this.mechanisms.toggle(hit.part.mechanismId);
      }

      this.pinnedRecord = hit;
      this.hoveredRecord = hit;
      this._refreshHighlights();
      this._emitInspectState();
    };

    dom.addEventListener('pointerdown', this._onPointerDown);
    dom.addEventListener('pointermove', this._onPointerMove);
    dom.addEventListener('pointerleave', this._onPointerLeave);
    dom.addEventListener('pointerup', this._onPointerUp);

    this._resizeObserver = new ResizeObserver(() => this.resize());
    this._resizeObserver.observe(this.container);
  }

  _emitInspectState() {
    if (!this.callbacks.onInspect) return;
    if (this.hoveredRecord) {
      const mode = this.hoveredRecord === this.pinnedRecord ? 'selected' : 'hover';
      this.callbacks.onInspect(this.hoveredRecord.part, mode);
    } else if (this.pinnedRecord) {
      this.callbacks.onInspect(this.pinnedRecord.part, 'selected');
    } else {
      this.callbacks.onInspect(null, 'idle');
    }
  }

  _updatePointerNDC(event) {
    const rect = this.renderer.domElement.getBoundingClientRect();
    this.pointerNDC.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
    this.pointerNDC.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
  }

  _raycastVisiblePart() {
    const candidates = this.partMeshes.filter((m) => m.visible && m.userData.record.currentOpacity >= 0.06);
    if (!candidates.length) return null;
    this.raycaster.setFromCamera(this.pointerNDC, this.activeCamera);
    const hits = this.raycaster.intersectObjects(candidates, false);
    if (!hits.length) return null;
    return hits[0].object.userData.record;
  }

  /**
   * Loads a complete `project.json` object into the 3D scene.
   */
  loadProject(project) {
    this._clearProject();
    this.project = project;

    const d = project.meta?.dimensions || {};
    this.dims = {
      width: d.width || 1000,
      height: d.height || 1800,
      carcassDepth: d.carcassDepth || 600,
      overallDepth: d.overallDepth || d.carcassDepth || 600,
    };

    const maxDim = Math.max(this.dims.width, this.dims.height, this.dims.overallDepth);
    this.mechanisms.setExplodeScale(maxDim);

    // Center model horizontally at X=0, Z=0 while resting on floor Y=0
    this.modelGroup = new THREE.Group();
    this.modelGroup.name = 'cabinet_model';
    this.modelGroup.position.set(-this.dims.width / 2, 0, -this.dims.overallDepth / 2);
    this.projectRoot.add(this.modelGroup);

    // Update floor grid scale dynamically to project size
    const gridSize = Math.ceil((maxDim * 2.4) / 400) * 400;
    this.scene.remove(this.gridHelper);
    this.gridHelper.geometry.dispose();
    this.gridHelper.material.dispose();
    this.gridHelper = new THREE.GridHelper(gridSize, Math.round(gridSize / 100), 0x3b495e, 0x1e2633);
    this.gridHelper.position.y = -0.3;
    this.scene.add(this.gridHelper);

    // Register mechanisms first so parts can mount directly into their transform groups
    const partToParent = new Map(); // partId -> { group, originOffset }
    for (const mechDef of project.mechanisms || []) {
      const { primaryGroup, halfTravelGroup, entry } = this.mechanisms.registerMechanism(mechDef);
      this.modelGroup.add(primaryGroup);
      if (halfTravelGroup) this.modelGroup.add(halfTravelGroup);

      const offset = entry.kind === 'door' ? entry.pivot : new THREE.Vector3(0, 0, 0);
      for (const pid of entry.partIds) {
        partToParent.set(pid, { group: primaryGroup, offset });
      }
      if (halfTravelGroup) {
        for (const pid of entry.halfTravelPartIds) {
          partToParent.set(pid, { group: halfTravelGroup, offset: new THREE.Vector3(0, 0, 0) });
        }
      }
    }

    // Build all part meshes from `project.parts`
    this.materialFactory = new MaterialFactory(project.materials || {});
    const edgeColorDefault = 0x261c12;
    const edgeColorHardware = 0x1a202c;

    for (const part of project.parts || []) {
      if (!Array.isArray(part.box) || part.box.length !== 6) continue;
      const [x, y, z, dx, dy, dz] = part.box;
      if (dx <= 0 || dy <= 0 || dz <= 0) continue;

      const geom = new THREE.BoxGeometry(dx, dy, dz);
      const { material, materialList } = this.materialFactory.createPartMaterials(part);
      const mesh = new THREE.Mesh(geom, material);
      mesh.castShadow = !part.isHardware;
      mesh.receiveShadow = true;
      mesh.name = part.id || part.code;

      // Subtle crisp panel seam outline
      const edgesGeom = new THREE.EdgesGeometry(geom, 28);
      const edgeMat = new THREE.LineBasicMaterial({
        color: part.isHardware ? edgeColorHardware : edgeColorDefault,
        transparent: true,
        opacity: part.isHardware ? 0.35 : 0.42,
      });
      const edgeLine = new THREE.LineSegments(edgesGeom, edgeMat);
      edgeLine.raycast = () => {}; // Never block mesh raycasting
      edgeLine.visible = this.edgesVisible;
      mesh.add(edgeLine);

      // Compute center in model space
      const centerModel = new THREE.Vector3(x + dx / 2, y + dy / 2, z + dz / 2);
      const mount = partToParent.get(part.id);
      const parentGroup = mount ? mount.group : this.modelGroup;
      const localPos = mount ? centerModel.clone().sub(mount.offset) : centerModel;

      mesh.position.copy(localPos);
      parentGroup.add(mesh);

      // Classify opacity group cleanly
      const cat = (part.category || '').toLowerCase();
      let opacityGroup = part.opacityGroup;
      if (!opacityGroup) {
        if (cat === 'door' || cat === 'drawer_front' || cat === 'front') opacityGroup = 'front';
        else opacityGroup = 'body';
      }

      const record = {
        part,
        mesh,
        edgeLine,
        edgeMat,
        materialList,
        opacityGroup,
        isHardware: !!part.isHardware,
        currentOpacity: 1,
        baseEdgeOpacity: part.isHardware ? 0.35 : 0.42,
      };
      mesh.userData.record = record;

      this.partMeshes.push(mesh);
      this.partMap.set(part.id, record);
      this.mechanisms.registerExplodable(mesh, localPos, part.explodeDir, this.dims);
    }

    // Build 3D Rulers, Shelf Levels, Zone Overlays & Projected Piece Dimension Labels inside modelGroup
    const schemGroup = this.schematics.build(project, this.partMap);
    this.modelGroup.add(schemGroup);

    // Mount 3YO toddler scale figure (960 mm tall) collision-free on right side (non-raycasted!)
    this.scaleFigure = createToddlerScaleFigure();
    const sfPos = computeScaleFigurePosition(this.dims);
    this.scaleFigure.group.position.set(sfPos.x, sfPos.y, sfPos.z);
    this.scaleFigure.group.rotation.y = sfPos.rotationY;
    this.scaleFigure.group.visible = this.scaleFigureVisible;
    this.modelGroup.add(this.scaleFigure.group);
    this.schematics.setScaleFigureAnchor(sfPos.x, this.scaleFigure.heightMm, sfPos.z, '3YO · 96 cm');
    this.schematics.setScaleFigureVisible(this.scaleFigureVisible);

    // Apply current opacity/visibility settings & frame camera cleanly
    this._applyOpacityAndVisibility();
    this._emitHiddenChange();
    this.setCameraPreset('iso', false);
  }

  _clearProject() {
    this.hoveredRecord = null;
    this.pinnedRecord = null;
    this.hiddenPartIds.clear();
    this.mechanisms.clear();
    this.schematics.dispose();

    for (const rec of this.partMap.values()) {
      rec.mesh.geometry.dispose();
      rec.edgeLine.geometry.dispose();
      rec.edgeMat.dispose();
      for (const m of rec.materialList) m.dispose();
    }
    this.partMeshes = [];
    this.partMap.clear();

    if (this.materialFactory) {
      this.materialFactory.dispose();
      this.materialFactory = null;
    }

    if (this.scaleFigure) {
      this.scaleFigure.dispose();
      this.scaleFigure = null;
    }

    while (this.projectRoot.children.length > 0) {
      this.projectRoot.remove(this.projectRoot.children[0]);
    }
  }

  _applyOpacityAndVisibility() {
    for (const rec of this.partMap.values()) {
      if (this.hiddenPartIds.has(rec.part.id) || (rec.isHardware && !this.hardwareVisible)) {
        rec.mesh.visible = false;
        rec.edgeLine.visible = false;
        rec.currentOpacity = 0;
        continue;
      }

      const targetOpacity = rec.opacityGroup === 'front' ? this.frontOpacity : this.bodyOpacity;
      rec.currentOpacity = targetOpacity;
      const isVisible = targetOpacity > 0.015;
      rec.mesh.visible = isVisible;

      const transparent = targetOpacity < 0.995;
      for (const mat of rec.materialList) {
        mat.transparent = transparent;
        mat.opacity = targetOpacity;
        mat.depthWrite = targetOpacity > 0.88;
        mat.needsUpdate = true;
      }

      rec.edgeLine.visible = this.edgesVisible && isVisible;
      rec.edgeMat.opacity = rec.baseEdgeOpacity * targetOpacity;
    }
  }

  _refreshHighlights() {
    for (const rec of this.partMap.values()) {
      const isPinned = rec === this.pinnedRecord;
      const isHovered = rec === this.hoveredRecord;

      for (const mat of rec.materialList) {
        if (!mat.emissive) continue;
        if (isPinned) {
          mat.emissive.setHex(0x1f6f96);
          mat.emissiveIntensity = 0.55;
        } else if (isHovered) {
          mat.emissive.setHex(0x8a5b20);
          mat.emissiveIntensity = 0.35;
        } else {
          mat.emissive.setHex(0x000000);
          mat.emissiveIntensity = 0;
        }
      }
    }
  }

  setBodyOpacity(val) {
    this.bodyOpacity = THREE.MathUtils.clamp(val, 0, 1);
    this._applyOpacityAndVisibility();
  }

  setFrontOpacity(val) {
    this.frontOpacity = THREE.MathUtils.clamp(val, 0, 1);
    this._applyOpacityAndVisibility();
  }

  setSchematicsOpacity(val) {
    this.schematics.setOpacity(val);
  }

  setHardwareVisible(visible) {
    this.hardwareVisible = !!visible;
    this._applyOpacityAndVisibility();
  }

  setEdgesVisible(visible) {
    this.edgesVisible = !!visible;
    this._applyOpacityAndVisibility();
  }

  setGridVisible(visible) {
    this.gridHelper.visible = !!visible;
  }

  setZonesVisible(visible) {
    this.schematics.setZonesVisible(visible);
  }

  setDimsVisible(visible) {
    this.schematics.setDimsVisible(visible);
  }

  setPieceDimsVisible(visible) {
    this.schematics.setPieceDimsVisible(visible);
  }

  setShelfLevelsVisible(visible) {
    this.schematics.setShelfLevelsVisible(visible);
  }

  setScaleFigureVisible(visible) {
    this.scaleFigureVisible = !!visible;
    if (this.scaleFigure) this.scaleFigure.group.visible = this.scaleFigureVisible;
    this.schematics.setScaleFigureVisible(this.scaleFigureVisible);
  }

  getBackPartIds() {
    const ids = [];
    for (const rec of this.partMap.values()) {
      if (!rec.isHardware && String(rec.part.category || '').toLowerCase() === 'back') {
        ids.push(rec.part.id);
      }
    }
    return ids;
  }

  getHiddenSummary() {
    const backIds = this.getBackPartIds();
    const allBackHidden = backIds.length > 0 && backIds.every((id) => this.hiddenPartIds.has(id));
    return {
      count: this.hiddenPartIds.size,
      hasBackParts: backIds.length > 0,
      allBackHidden,
    };
  }

  _emitHiddenChange() {
    if (this.callbacks.onHiddenChange) {
      this.callbacks.onHiddenChange(this.getHiddenSummary());
    }
  }

  hidePart(partId) {
    if (!partId || !this.partMap.has(partId)) return;
    this.hiddenPartIds.add(partId);
    if (this.hoveredRecord?.part.id === partId) this.hoveredRecord = null;
    if (this.pinnedRecord?.part.id === partId) this.pinnedRecord = null;
    this._applyOpacityAndVisibility();
    this._refreshHighlights();
    this._emitInspectState();
    this._emitHiddenChange();
  }

  showPart(partId) {
    if (!partId) return;
    this.hiddenPartIds.delete(partId);
    this._applyOpacityAndVisibility();
    this._emitHiddenChange();
  }

  showAllParts() {
    if (this.hiddenPartIds.size === 0) return;
    this.hiddenPartIds.clear();
    this._applyOpacityAndVisibility();
    this._emitHiddenChange();
  }

  toggleHideBack() {
    const backIds = this.getBackPartIds();
    if (!backIds.length) return false;
    const allHidden = backIds.every((id) => this.hiddenPartIds.has(id));
    if (allHidden) {
      for (const id of backIds) this.hiddenPartIds.delete(id);
    } else {
      for (const id of backIds) {
        this.hiddenPartIds.add(id);
        if (this.hoveredRecord?.part.id === id) this.hoveredRecord = null;
        if (this.pinnedRecord?.part.id === id) this.pinnedRecord = null;
      }
    }
    this._applyOpacityAndVisibility();
    this._refreshHighlights();
    this._emitInspectState();
    this._emitHiddenChange();
    return !allHidden;
  }

  clearSelection() {
    this.pinnedRecord = null;
    this._refreshHighlights();
    this._emitInspectState();
  }

  selectPartById(partId, focusCamera = false) {
    const rec = this.partMap.get(partId);
    if (!rec) return null;
    this.pinnedRecord = rec;
    this._refreshHighlights();
    this._emitInspectState();

    if (focusCamera) {
      const worldPos = new THREE.Vector3();
      rec.mesh.getWorldPosition(worldPos);
      const maxDim = Math.max(this.dims.width, this.dims.height, this.dims.overallDepth);
      const offset = new THREE.Vector3(maxDim * 0.72, maxDim * 0.25, maxDim * 1.15);
      this._startCameraTransition(worldPos.clone().add(offset), worldPos);
    }
    return rec.part;
  }

  toggleProjection() {
    this.isOrtho = !this.isOrtho;
    const prevCam = this.activeCamera;
    const target = this.controls.target.clone();
    const pos = prevCam.position.clone();

    if (this.isOrtho) {
      const dist = pos.distanceTo(target);
      const halfH = Math.tan(THREE.MathUtils.degToRad(this.perspCamera.fov / 2)) * dist;
      const aspect = (this.container.clientWidth || 800) / (this.container.clientHeight || 600);
      this.orthoCamera.left = -halfH * aspect;
      this.orthoCamera.right = halfH * aspect;
      this.orthoCamera.top = halfH;
      this.orthoCamera.bottom = -halfH;
      this.orthoCamera.zoom = 1;
      this.orthoCamera.position.copy(pos);
      this.orthoCamera.lookAt(target);
      this.orthoCamera.updateProjectionMatrix();
      this.activeCamera = this.orthoCamera;
    } else {
      this.perspCamera.position.copy(pos);
      this.perspCamera.lookAt(target);
      this.perspCamera.updateProjectionMatrix();
      this.activeCamera = this.perspCamera;
    }

    this.controls.object = this.activeCamera;
    this.controls.target.copy(target);
    this.controls.update();
    return this.isOrtho;
  }

  setCameraPreset(preset, animate = true) {
    const W = this.dims.width;
    const H = this.dims.height;
    const D = this.dims.overallDepth;
    const maxDim = Math.max(W, H, D);
    const target = new THREE.Vector3(preset === 'iso' ? 110 : 0, H * 0.48, 0);
    const dist = maxDim * 2.0;

    let pos;
    switch (preset) {
      case 'front':
      case 'internal':
        pos = new THREE.Vector3(preset === 'front' ? 90 : 0, H * 0.49, dist);
        if (preset === 'front') target.x = 90;
        break;
      case 'side':
        // Right side (+X) looking toward -X so front (+Z) is left and back/wall (Z=0) is right (matching architectural side section & Iso +X view)
        pos = new THREE.Vector3(dist, H * 0.49, 0);
        break;
      case 'top':
        pos = new THREE.Vector3(0, H + dist * 0.95, 180);
        break;
      case 'iso':
      default:
        pos = new THREE.Vector3(maxDim * 1.18, H * 0.60, maxDim * 1.84);
        break;
    }

    if (this.isOrtho) {
      const halfH = maxDim * 0.72;
      const aspect = (this.container.clientWidth || 800) / (this.container.clientHeight || 600);
      this.orthoCamera.left = -halfH * aspect;
      this.orthoCamera.right = halfH * aspect;
      this.orthoCamera.top = halfH;
      this.orthoCamera.bottom = -halfH;
      this.orthoCamera.zoom = 1;
      this.orthoCamera.updateProjectionMatrix();
    }

    if (animate) {
      this._startCameraTransition(pos, target);
    } else {
      this.camTransition = null;
      this.activeCamera.position.copy(pos);
      this.controls.target.copy(target);
      this.activeCamera.lookAt(target);
      this.controls.update();
    }
  }

  _startCameraTransition(toPos, toTarget) {
    this.camTransition = {
      fromPos: this.activeCamera.position.clone(),
      toPos: toPos.clone(),
      fromTarget: this.controls.target.clone(),
      toTarget: toTarget.clone(),
      elapsed: 0,
      duration: 0.45,
    };
  }

  resize() {
    const w = this.container.clientWidth;
    const h = this.container.clientHeight;
    if (!w || !h) return;
    const aspect = w / h;

    this.perspCamera.aspect = aspect;
    this.perspCamera.updateProjectionMatrix();

    const halfH = (this.orthoCamera.top - this.orthoCamera.bottom) / 2;
    this.orthoCamera.left = -halfH * aspect;
    this.orthoCamera.right = halfH * aspect;
    this.orthoCamera.updateProjectionMatrix();

    this.renderer.setSize(w, h);
  }

  _animate() {
    this._rafId = requestAnimationFrame(() => this._animate());
    const dt = this._clock.getDelta();

    this.mechanisms.update(dt);

    if (this.camTransition) {
      this.camTransition.elapsed += Math.min(dt, 0.05);
      const t = Math.min(1, this.camTransition.elapsed / this.camTransition.duration);
      const ease = 1 - Math.pow(1 - t, 3);
      this.activeCamera.position.lerpVectors(this.camTransition.fromPos, this.camTransition.toPos, ease);
      this.controls.target.lerpVectors(this.camTransition.fromTarget, this.camTransition.toTarget, ease);
      if (t >= 1) this.camTransition = null;
    }

    this.controls.update();
    this.renderer.render(this.scene, this.activeCamera);

    if (this.modelGroup) {
      this.schematics.updateProjectedLabels(
        this.activeCamera,
        this.modelGroup,
        this.container.clientWidth,
        this.container.clientHeight,
        {
          mechanisms: this.mechanisms,
          frontOpacity: this.frontOpacity,
          bodyOpacity: this.bodyOpacity,
          hiddenCount: this.hiddenPartIds.size,
          hoveredRecord: this.hoveredRecord,
          pinnedRecord: this.pinnedRecord,
        }
      );
    }
  }

  dispose() {
    if (this._rafId) cancelAnimationFrame(this._rafId);
    if (this._resizeObserver) this._resizeObserver.disconnect();
    const dom = this.renderer.domElement;
    dom.removeEventListener('pointerdown', this._onPointerDown);
    dom.removeEventListener('pointermove', this._onPointerMove);
    dom.removeEventListener('pointerleave', this._onPointerLeave);
    dom.removeEventListener('pointerup', this._onPointerUp);
    this._clearProject();
    this.controls.dispose();
    this.renderer.dispose();
  }
}
