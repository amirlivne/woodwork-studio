/**
 * Geometrically Accurate 3-Year-Old Toddler Scale Figure (960 mm / 96 cm tall)
 * 1 unit = 1 mm, standing flat on floor y = 0, sculpted blonde hair, friendly stylized proportions.
 * 100% project-agnostic: positions dynamically relative to `project.meta.dimensions`.
 */

import * as THREE from 'three';

export const TODDLER_TARGET_HEIGHT_MM = 960;

/**
 * Computes collision-free placement coordinates in model space (0..W, 0..H, 0..D)
 * to the right of the cabinet, leaving generous clearance for 110° swinging doors & extended drawers.
 */
export function computeScaleFigurePosition(dims = {}) {
  const W = dims.width || 1000;
  const cD = dims.carcassDepth || dims.overallDepth || 600;
  return {
    x: W + 390,
    y: 0,
    z: cD * 0.72,
    rotationY: THREE.MathUtils.degToRad(-28),
  };
}

/**
 * Helper to create a smooth limb segment between two 3D points with rounded joint caps.
 */
function createLimbSegment(pStart, pEnd, rStart, rEnd, material) {
  const group = new THREE.Group();
  const dir = new THREE.Vector3().subVectors(pEnd, pStart);
  const len = dir.length();
  if (len < 1e-3) return group;

  const cyl = new THREE.Mesh(new THREE.CylinderGeometry(rEnd, rStart, len, 18), material);
  cyl.castShadow = true;
  cyl.receiveShadow = true;
  const mid = new THREE.Vector3().addVectors(pStart, pEnd).multiplyScalar(0.5);
  cyl.position.copy(mid);
  cyl.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir.clone().normalize());
  group.add(cyl);

  const capA = new THREE.Mesh(new THREE.SphereGeometry(rStart, 14, 12), material);
  capA.position.copy(pStart);
  capA.castShadow = true;
  capA.receiveShadow = true;
  group.add(capA);

  const capB = new THREE.Mesh(new THREE.SphereGeometry(rEnd, 14, 12), material);
  capB.position.copy(pEnd);
  capB.castShadow = true;
  capB.receiveShadow = true;
  group.add(capB);

  return group;
}

/**
 * Builds the 3-year-old blonde toddler figure normalized to exact 960 mm height standing on y = 0.
 * Returns `{ group, heightMm, headTopLocalY, dispose }`.
 */
export function createToddlerScaleFigure() {
  const root = new THREE.Group();
  root.name = 'scale_figure_toddler';

  const body = new THREE.Group();
  root.add(body);

  // Soft matte toy/figurine materials (warm, friendly, zero uncanny valley)
  const matSkin = new THREE.MeshStandardMaterial({ color: 0xf4cfb0, roughness: 0.72, metalness: 0.02 });
  const matBlush = new THREE.MeshStandardMaterial({ color: 0xe69f8f, roughness: 0.85, metalness: 0.0 });
  const matHairBase = new THREE.MeshStandardMaterial({ color: 0xe8c252, roughness: 0.62, metalness: 0.04 });
  const matHairLight = new THREE.MeshStandardMaterial({ color: 0xf3d46d, roughness: 0.58, metalness: 0.04 });
  const matShirt = new THREE.MeshStandardMaterial({ color: 0x5d96be, roughness: 0.78, metalness: 0.02 });
  const matCollar = new THREE.MeshStandardMaterial({ color: 0x487ba0, roughness: 0.82, metalness: 0.02 });
  const matPants = new THREE.MeshStandardMaterial({ color: 0xc2a378, roughness: 0.84, metalness: 0.02 });
  const matShoe = new THREE.MeshStandardMaterial({ color: 0x3b4d63, roughness: 0.74, metalness: 0.05 });
  const matSole = new THREE.MeshStandardMaterial({ color: 0xedf2f7, roughness: 0.8, metalness: 0.02 });
  const matEye = new THREE.MeshStandardMaterial({ color: 0x262930, roughness: 0.25, metalness: 0.05 });
  const matEyeShine = new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 0.2, metalness: 0.0 });
  const matSmile = new THREE.MeshStandardMaterial({ color: 0xb06155, roughness: 0.7, metalness: 0.0 });

  const allMaterials = [
    matSkin, matBlush, matHairBase, matHairLight, matShirt,
    matCollar, matPants, matShoe, matSole, matEye, matEyeShine, matSmile,
  ];

  const addMesh = (geom, mat, pos, rot = null, scale = null) => {
    const m = new THREE.Mesh(geom, mat);
    m.position.set(pos[0], pos[1], pos[2]);
    if (rot) m.rotation.set(rot[0], rot[1], rot[2]);
    if (scale) m.scale.set(scale[0], scale[1], scale[2]);
    m.castShadow = true;
    m.receiveShadow = true;
    body.add(m);
    return m;
  };

  // --- 1. Sneakers resting flat at y = 0 ---
  const footSpecs = [
    { x: -54, z: 12, yaw: 0.1 },
    { x: 54, z: -2, yaw: -0.14 },
  ];
  for (const f of footSpecs) {
    const shoeGroup = new THREE.Group();
    shoeGroup.position.set(f.x, 0, f.z);
    shoeGroup.rotation.y = f.yaw;

    // Flat white rubber sole (y = 0..12)
    const sole = new THREE.Mesh(new THREE.BoxGeometry(62, 12, 128), matSole);
    sole.position.set(0, 6, 16);
    sole.castShadow = true;
    sole.receiveShadow = true;
    shoeGroup.add(sole);

    // Rounded sole toe cap
    const soleToe = new THREE.Mesh(new THREE.CylinderGeometry(31, 31, 12, 18), matSole);
    soleToe.position.set(0, 6, 76);
    soleToe.castShadow = true;
    soleToe.receiveShadow = true;
    shoeGroup.add(soleToe);

    // Shoe heel & midfoot upper
    const upper = new THREE.Mesh(new THREE.BoxGeometry(58, 34, 112), matShoe);
    upper.position.set(0, 29, 10);
    upper.castShadow = true;
    upper.receiveShadow = true;
    shoeGroup.add(upper);

    // Rounded toe dome
    const toeDome = new THREE.Mesh(new THREE.SphereGeometry(29, 16, 12, 0, Math.PI * 2, 0, Math.PI * 0.55), matShoe);
    toeDome.position.set(0, 12, 66);
    toeDome.scale.set(1.0, 0.95, 1.35);
    toeDome.castShadow = true;
    toeDome.receiveShadow = true;
    shoeGroup.add(toeDome);

    // White sneaker strap / tongue highlight
    const strap = new THREE.Mesh(new THREE.BoxGeometry(44, 10, 26), matSole);
    strap.position.set(0, 44, 34);
    strap.rotation.x = 0.25;
    shoeGroup.add(strap);

    body.add(shoeGroup);
  }

  // --- 2. Sturdy Toddler Legs & Khaki Pants (y = 44 .. 445 mm) ---
  body.add(createLimbSegment(new THREE.Vector3(-54, 52, 8), new THREE.Vector3(-52, 232, 6), 31, 36, matPants));
  body.add(createLimbSegment(new THREE.Vector3(-52, 232, 6), new THREE.Vector3(-48, 398, 2), 36, 44, matPants));
  body.add(createLimbSegment(new THREE.Vector3(54, 52, -4), new THREE.Vector3(52, 232, -2), 31, 36, matPants));
  body.add(createLimbSegment(new THREE.Vector3(52, 232, -2), new THREE.Vector3(48, 398, 0), 36, 44, matPants));

  // Rolled ankle cuffs
  addMesh(new THREE.TorusGeometry(32, 6, 10, 20), matPants, [-54, 52, 8], [Math.PI / 2, 0, 0]);
  addMesh(new THREE.TorusGeometry(32, 6, 10, 20), matPants, [54, 52, -4], [Math.PI / 2, 0, 0]);

  // Pelvis / hips
  addMesh(new THREE.SphereGeometry(88, 22, 16), matPants, [0, 412, 2], null, [1.08, 0.72, 0.84]);

  // --- 3. Cozy Sky-Blue Long-Sleeve Toddler Sweater (seamless LatheGeometry, y = 435 .. 746 mm) ---
  const torsoProfile = [
    new THREE.Vector2(0, 434),
    new THREE.Vector2(82, 438),
    new THREE.Vector2(93, 466),
    new THREE.Vector2(96, 520), // gentle natural toddler belly curve (seamless!)
    new THREE.Vector2(92, 595),
    new THREE.Vector2(90, 668),
    new THREE.Vector2(82, 712),
    new THREE.Vector2(54, 738),
    new THREE.Vector2(36, 744),
  ];
  const torsoGeom = new THREE.LatheGeometry(torsoProfile, 30);
  addMesh(torsoGeom, matShirt, [0, 0, 2], null, [1.04, 1.0, 0.84]);
  // Subtle ribbed hem & collar trim
  addMesh(new THREE.TorusGeometry(88, 6.5, 10, 28), matCollar, [0, 444, 2], [Math.PI / 2, 0, 0], [1.04, 0.84, 1.0]);
  addMesh(new THREE.TorusGeometry(39, 6.5, 10, 24), matCollar, [0, 742, 4], [Math.PI / 2, 0, 0]);

  // --- 4. Arms & Little Hands ---
  // Cabinet-side arm (local -X, gently reaching forward/upward toward kid drawer reach height!)
  const rShoulder = new THREE.Vector3(-96, 694, 4);
  const rElbow = new THREE.Vector3(-126, 646, 46);
  const rWrist = new THREE.Vector3(-118, 704, 108);
  body.add(createLimbSegment(rShoulder, rElbow, 28, 24, matShirt));
  body.add(createLimbSegment(rElbow, rWrist, 24, 21, matShirt));
  // Cute cuff & warm hand reaching toward kid drawer pulls (~y=720 mm)
  addMesh(new THREE.TorusGeometry(21, 4.5, 8, 16), matCollar, [rWrist.x, rWrist.y, rWrist.z], [0.6, 0.2, 0]);
  addMesh(new THREE.SphereGeometry(24, 16, 14), matSkin, [-116, 718, 126], null, [0.95, 0.86, 1.12]);
  addMesh(new THREE.SphereGeometry(10, 10, 10), matSkin, [-96, 728, 124]); // thumb

  // Outer arm (local +X, relaxed naturally at side)
  const lShoulder = new THREE.Vector3(96, 694, 2);
  const lElbow = new THREE.Vector3(114, 580, -4);
  const lWrist = new THREE.Vector3(106, 482, 18);
  body.add(createLimbSegment(lShoulder, lElbow, 28, 24, matShirt));
  body.add(createLimbSegment(lElbow, lWrist, 24, 21, matShirt));
  addMesh(new THREE.TorusGeometry(21, 4.5, 8, 16), matCollar, [lWrist.x, lWrist.y, lWrist.z], [Math.PI / 2, 0, 0]);
  addMesh(new THREE.SphereGeometry(23, 16, 14), matSkin, [104, 462, 22], null, [0.9, 1.05, 0.9]);

  // --- 5. Neck & Toddler Head (head center ~y = 866 mm, eye level ~862 mm, radius ~81 mm) ---
  addMesh(new THREE.CylinderGeometry(31, 35, 58, 18), matSkin, [0, 768, 4]);
  const headY = 864;
  addMesh(new THREE.SphereGeometry(81, 28, 22), matSkin, [0, headY, 6], null, [0.96, 1.0, 0.96]);

  // Cute ears
  addMesh(new THREE.SphereGeometry(15, 14, 12), matSkin, [-75, headY - 6, 2], null, [0.65, 1.0, 0.8]);
  addMesh(new THREE.SphereGeometry(15, 14, 12), matSkin, [75, headY - 6, 2], null, [0.65, 1.0, 0.8]);

  // Friendly stylized face: gentle eyes + catchlights, tiny button nose, rosy cheeks, warm smile
  addMesh(new THREE.SphereGeometry(7.2, 14, 12), matEye, [-27, headY - 2, 77]);
  addMesh(new THREE.SphereGeometry(7.2, 14, 12), matEye, [27, headY - 2, 77]);
  addMesh(new THREE.SphereGeometry(2.4, 10, 10), matEyeShine, [-24.5, headY + 0.8, 83]);
  addMesh(new THREE.SphereGeometry(2.4, 10, 10), matEyeShine, [29.5, headY + 0.8, 83]);

  // Subtle rosy cheeks
  addMesh(new THREE.SphereGeometry(12, 12, 10), matBlush, [-43, headY - 18, 66], null, [1.0, 0.65, 0.35]);
  addMesh(new THREE.SphereGeometry(12, 12, 10), matBlush, [43, headY - 18, 66], null, [1.0, 0.65, 0.35]);

  // Tiny button nose
  addMesh(new THREE.SphereGeometry(6.8, 12, 10), matSkin, [0, headY - 15, 83], null, [1.1, 0.9, 0.95]);

  // Warm curved smile
  addMesh(
    new THREE.TorusGeometry(15, 2.5, 8, 18, Math.PI * 0.72),
    matSmile,
    [0, headY - 22, 76],
    [0.12, 0, Math.PI * 1.14]
  );

  // --- 6. Sculpted Golden-Blonde Hair (smooth stylized figurine silhouette from Front, Iso, Side & Top!) ---
  // Smooth fuller crown helmet cap tilted back so face stays completely bright and open
  addMesh(
    new THREE.SphereGeometry(88, 30, 22, 0, Math.PI * 2, 0, Math.PI * 0.68),
    matHairBase,
    [0, headY + 6, -2],
    [-0.36, 0, 0],
    [1.01, 1.02, 1.02]
  );

  // Soft sweeping blonde side-parted bangs across forehead
  const fringeTufts = [
    [-46, headY + 46, 54, 28, matHairBase, [1.15, 0.72, 0.85]],
    [-16, headY + 56, 65, 31, matHairLight, [1.28, 0.72, 0.78]],
    [18, headY + 54, 62, 30, matHairBase, [1.22, 0.74, 0.8]],
    [48, headY + 42, 46, 26, matHairLight, [1.05, 0.78, 0.85]],
  ];
  for (const [x, y, z, r, mat, sc] of fringeTufts) {
    addMesh(new THREE.SphereGeometry(r, 18, 14), mat, [x, y, z], null, sc);
  }

  // Smooth layered crown volume + soft tousled side & back bob curls
  const backAndSideCurls = [
    [0, headY + 66, 2, 44, matHairLight, [1.38, 0.64, 1.18]],
    [12, headY + 80, 14, 24, matHairLight, [1.35, 0.56, 0.95]], // cute soft top wave
    [-68, headY + 14, -4, 34, matHairBase, [0.85, 1.18, 1.12]],
    [68, headY + 14, -4, 34, matHairLight, [0.85, 1.18, 1.12]],
    [-58, headY - 20, -34, 32, matHairLight, [0.95, 1.05, 1.0]],
    [58, headY - 20, -34, 32, matHairBase, [0.95, 1.05, 1.0]],
    [0, headY + 24, -60, 48, matHairBase, [1.32, 1.0, 0.82]],
    [0, headY - 18, -62, 42, matHairLight, [1.38, 0.88, 0.78]],
  ];
  for (const [x, y, z, r, mat, sc] of backAndSideCurls) {
    addMesh(new THREE.SphereGeometry(r, 18, 14), mat, [x, y, z], null, sc);
  }

  // Exact height normalization: guarantee minY === 0.0 and maxY === 960.0 mm!
  body.updateMatrixWorld(true);
  const rawBox = new THREE.Box3().setFromObject(body);
  const rawHeight = rawBox.max.y - rawBox.min.y;
  if (rawHeight > 10) {
    const k = TODDLER_TARGET_HEIGHT_MM / rawHeight;
    body.scale.setScalar(k);
    body.position.y = -rawBox.min.y * k;
  }

  const dispose = () => {
    body.traverse((obj) => {
      if (obj.geometry) obj.geometry.dispose();
    });
    for (const mat of allMaterials) mat.dispose();
  };

  return {
    group: root,
    heightMm: TODDLER_TARGET_HEIGHT_MM,
    headTopLocalY: TODDLER_TARGET_HEIGHT_MM,
    dispose,
  };
}
