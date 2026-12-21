import * as THREE from "three";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";

const W = 1080, H = 1920;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1);
renderer.setSize(W, H);
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = 1.0;
renderer.outputColorSpace = THREE.SRGBColorSpace;
document.getElementById("wrap").prepend(renderer.domElement);

const scene = new THREE.Scene();
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
const camera = new THREE.PerspectiveCamera(40, W / H, 0.05, 400);

// ------------------------------------------------------------------ helpers
const rand = (() => { let s = 12345; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
const lerp = (a, b, x) => a + (b - a) * x;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = x => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const easeOut = x => 1 - Math.pow(1 - clamp(x), 3);

function canvasTex(w, h, draw, repeat) {
  const c = document.createElement("canvas"); c.width = w; c.height = h;
  draw(c.getContext("2d"), w, h);
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.anisotropy = 8;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  return t;
}
function noiseTex(base, varAmt, n, repeat, w = 512) {
  return canvasTex(w, w, (g) => {
    g.fillStyle = base; g.fillRect(0, 0, w, w);
    for (let i = 0; i < n; i++) {
      const v = (rand() - 0.5) * varAmt;
      g.fillStyle = `rgba(${v > 0 ? 255 : 0},${v > 0 ? 255 : 0},${v > 0 ? 255 : 0},${Math.abs(v)})`;
      const r = rand() * 6 + 1;
      g.beginPath(); g.arc(rand() * w, rand() * w, r, 0, 6.3); g.fill();
    }
  }, repeat);
}
const std = (color, opts = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.7, metalness: 0, ...opts });
function mesh(geo, mat, x = 0, y = 0, z = 0, parent = scene) {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z);
  m.castShadow = true; m.receiveShadow = true; parent.add(m); return m;
}

// ------------------------------------------------------------------ lights
const hemi = new THREE.HemisphereLight(0xbfd8ff, 0x8a6a4a, 0.6); scene.add(hemi);
const sun = new THREE.DirectionalLight(0xffffff, 2.5);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
sun.shadow.camera.left = -14; sun.shadow.camera.right = 14; sun.shadow.camera.top = 14; sun.shadow.camera.bottom = -14;
sun.shadow.camera.near = 1; sun.shadow.camera.far = 80; sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.02;
scene.add(sun); scene.add(sun.target);

// sky backgrounds
function skyTex(top, mid, bot) {
  return canvasTex(16, 512, (g, w, h) => {
    const gr = g.createLinearGradient(0, 0, 0, h);
    gr.addColorStop(0, top); gr.addColorStop(0.55, mid); gr.addColorStop(1, bot);
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
  });
}
const SKIES = {
  night: skyTex("#05070f", "#0b1226", "#141a30"),
  dawn: skyTex("#3a5c9a", "#f0a58a", "#ffd2a0"),
  day: skyTex("#3f8fe0", "#8cc4f2", "#d9ecfa"),
  noon: skyTex("#2f86e6", "#7fc0f5", "#d4ebfb"),
  sunset: skyTex("#3b2a6a", "#e8705a", "#ffc070"),
};
const LIGHT = {
  night: { sky: "night", sun: [0x6f86c8, 0.25], hemi: [0x334466, 0x110d08, 0.25], pos: [5, 10, 4], exp: 1.0, fog: [0x0b1226, 10, 60] },
  dawn: { sky: "dawn", sun: [0xffc29a, 2.2], hemi: [0xa8c0ff, 0x6a4a3a, 0.55], pos: [-12, 6, 6], exp: 1.0, fog: [0xe8b090, 30, 140] },
  day: { sky: "day", sun: [0xfff2dc, 3.0], hemi: [0xbfd8ff, 0x8a6a4a, 0.7], pos: [8, 14, 6], exp: 1.0, fog: [0xc9e2f7, 40, 160] },
  noon: { sky: "noon", sun: [0xfff6e6, 3.3], hemi: [0xbfd8ff, 0x8a6a4a, 0.75], pos: [2, 18, 3], exp: 1.0, fog: [0xc9e2f7, 40, 160] },
  sunset: { sky: "sunset", sun: [0xff8a50, 2.6], hemi: [0x8a70c0, 0x7a4a3a, 0.5], pos: [-14, 3.5, -6], exp: 1.05, fog: [0xe0805a, 25, 120] },
};
function applyLight(name, center) {
  const L = LIGHT[name];
  scene.background = SKIES[L.sky];
  sun.color.setHex(L.sun[0]); sun.intensity = L.sun[1];
  hemi.color.setHex(L.hemi[0]); hemi.groundColor.setHex(L.hemi[1]); hemi.intensity = L.hemi[2];
  sun.position.set(center.x + L.pos[0], center.y + L.pos[1], center.z + L.pos[2]);
  sun.target.position.copy(center);
  renderer.toneMappingExposure = L.exp;
  scene.fog = new THREE.Fog(L.fog[0], L.fog[1], L.fog[2]);
  scene.environmentIntensity = name === "night" ? 0.15 : 0.6;
}

// ------------------------------------------------------------------ materials & textures
const dirtTex = noiseTex("#a8875f", 0.25, 9000, [14, 14]);
const concreteTex = noiseTex("#9c9ea3", 0.18, 9000, [6, 6]);
const woodTex = canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = "#b07a45"; g.fillRect(0, 0, w, h);
  for (let i = 0; i < 70; i++) { g.strokeStyle = `rgba(80,45,20,${0.1 + rand() * 0.25})`; g.lineWidth = 1 + rand() * 3;
    g.beginPath(); const y = rand() * h; g.moveTo(0, y); g.bezierCurveTo(w / 3, y + 8, 2 * w / 3, y - 8, w, y + 4); g.stroke(); }
}, [2, 1]);
const blockTex = canvasTex(512, 512, (g, w, h) => {
  g.fillStyle = "#b9b9b5"; g.fillRect(0, 0, w, h);
  for (let r = 0; r < 8; r++) for (let c = 0; c < 4; c++) {
    const off = (r % 2) * 64; const v = 170 + Math.floor(rand() * 30);
    g.fillStyle = `rgb(${v},${v},${v - 4})`; g.fillRect(c * 128 + off + 3, r * 64 + 3, 122, 58);
    g.fillStyle = `rgb(${v},${v},${v - 4})`; g.fillRect(c * 128 + off - 512 + 3, r * 64 + 3, 122, 58);
  }
}, [4, 2]);
const vestTex = canvasTex(256, 256, (g, w, h) => {
  g.fillStyle = "#c6ff2e"; g.fillRect(0, 0, w, h);
  for (const y of [120, 175]) { g.fillStyle = "#ff8a1f"; g.fillRect(0, y - 14, w, 28); g.fillStyle = "#dfe3ea"; g.fillRect(0, y - 5, w, 10); }
  for (const x of [70, 186]) { g.fillStyle = "#ff8a1f"; g.fillRect(x - 12, 0, 24, 120); g.fillStyle = "#dfe3ea"; g.fillRect(x - 4, 0, 8, 120); }
});
const M = {
  dirt: std(0xffffff, { map: dirtTex, roughness: 0.95 }),
  concrete: std(0xffffff, { map: concreteTex, roughness: 0.9 }),
  wetConcrete: std(0x8e9096, { map: concreteTex, roughness: 0.35, metalness: 0.05 }),
  wood: std(0xffffff, { map: woodTex, roughness: 0.6 }),
  block: std(0xffffff, { map: blockTex, roughness: 0.9 }),
  rebar: std(0x8a4a2a, { roughness: 0.55, metalness: 0.6 }),
  hat: std(0xff9a1a, { roughness: 0.32 }),
  hatTrim: std(0xe07b00, { roughness: 0.4 }),
  vest: std(0xffffff, { map: vestTex, roughness: 0.6 }),
  skin: std(0xe8b38f, { roughness: 0.55 }),
  shirt: std(0x3f6ea8, { roughness: 0.8 }),
  jeans: std(0x2c3e5e, { roughness: 0.85 }),
  boot: std(0x6b4223, { roughness: 0.6 }),
  sole: std(0x1d1a18, { roughness: 0.8 }),
  black: std(0x18181a, { roughness: 0.4 }),
  white: std(0xf2f2f2, { roughness: 0.5 }),
  yellow: std(0xf6c22a, { roughness: 0.45, metalness: 0.2 }),
  red: std(0xd8432f, { roughness: 0.4 }),
  steel: std(0xb8bcc4, { roughness: 0.35, metalness: 0.8 }),
  drum: std(0xd9dce2, { roughness: 0.3, metalness: 0.5 }),
  tire: std(0x1c1c1e, { roughness: 0.9 }),
  glass: std(0x9fc7e8, { roughness: 0.1, metalness: 0.2 }),
  truckBlue: std(0x2f5da8, { roughness: 0.35, metalness: 0.3 }),
};

// ------------------------------------------------------------------ worker character
function makeWorker(opts = {}) {
  const g = new THREE.Group();
  const shirt = opts.shirt ? std(opts.shirt, { roughness: 0.8 }) : M.shirt;
  const skin = opts.skin ? std(opts.skin, { roughness: 0.55 }) : M.skin;
  for (const s of [-1, 1]) {
    const leg = mesh(new THREE.CapsuleGeometry(0.11, 0.62, 6, 12), M.jeans, s * 0.13, 0.5, 0, g);
    const boot = mesh(new RoundedBoxGeometry(0.22, 0.16, 0.34, 3, 0.05), M.boot, s * 0.13, 0.08, 0.05, g);
    mesh(new THREE.BoxGeometry(0.23, 0.04, 0.36), M.sole, s * 0.13, 0.015, 0.05, g);
  }
  mesh(new THREE.CapsuleGeometry(0.26, 0.5, 8, 16), shirt, 0, 1.22, 0, g).scale.set(1, 1, 0.72);
  const vest = mesh(new THREE.CylinderGeometry(0.285, 0.30, 0.62, 24, 1, true), M.vest, 0, 1.2, 0, g);
  vest.scale.set(1, 1, 0.74);
  const arms = [];
  for (const s of [-1, 1]) {
    const pivot = new THREE.Group(); pivot.position.set(s * 0.33, 1.48, 0); g.add(pivot);
    mesh(new THREE.CapsuleGeometry(0.085, 0.5, 6, 12), shirt, 0, -0.3, 0, pivot);
    mesh(new THREE.SphereGeometry(0.09, 16, 12), skin, 0, -0.62, 0, pivot);
    pivot.rotation.z = s * 0.12;
    arms.push(pivot);
  }
  mesh(new THREE.CylinderGeometry(0.08, 0.09, 0.12, 12), skin, 0, 1.62, 0, g);
  const head = mesh(new THREE.SphereGeometry(0.21, 32, 24), skin, 0, 1.84, 0, g);
  head.scale.set(0.95, 1.05, 0.98);
  for (const s of [-1, 1]) mesh(new THREE.SphereGeometry(0.025, 12, 8), M.black, s * 0.075, 1.87, 0.185, g);
  mesh(new THREE.BoxGeometry(0.09, 0.018, 0.02), std(0x8a4a3a), 0, 1.76, 0.19, g);
  if (opts.beard) mesh(new THREE.SphereGeometry(0.17, 20, 12, 0, Math.PI * 2, Math.PI * 0.55, Math.PI * 0.45), std(0x4a3426, { roughness: 0.9 }), 0, 1.86, 0.02, g);
  if (opts.hat !== false) {
    const hat = new THREE.Group(); hat.position.set(0, 1.93, 0); g.add(hat);
    mesh(new THREE.SphereGeometry(0.245, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2), opts.hatMat || M.hat, 0, 0, 0, hat);
    mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.025, 32), opts.hatMat || M.hatTrim, 0, 0.0, 0.03, hat);
    mesh(new THREE.BoxGeometry(0.05, 0.03, 0.48), opts.hatMat || M.hatTrim, 0, 0.22, 0, hat).rotation.x = 0;
    g.userData.hat = hat;
  }
  g.userData.arms = arms;
  return g;
}

// ------------------------------------------------------------------ BEDROOM (x = -60)
const BED = new THREE.Vector3(-60, 0, 0);
{
  const room = new THREE.Group(); room.position.copy(BED); scene.add(room);
  mesh(new THREE.BoxGeometry(8, 0.1, 8), M.wood, 0, -0.05, 0, room);
  mesh(new THREE.BoxGeometry(8, 4, 0.1), std(0x2a3550, { roughness: 0.9 }), 0, 2, -1.2, room);
  mesh(new RoundedBoxGeometry(0.7, 0.6, 0.5, 3, 0.03), M.wood, 0, 0.3, -0.85, room);       // nightstand
  mesh(new RoundedBoxGeometry(3, 0.5, 2.2, 4, 0.12), std(0x51607f, { roughness: 0.95 }), 1.95, 0.25, 0.1, room); // bed
  mesh(new RoundedBoxGeometry(0.9, 0.22, 0.5, 4, 0.1), std(0xe8e8f0, { roughness: 0.95 }), 1.2, 0.6, -0.6, room); // pillow
  mesh(new THREE.CylinderGeometry(0.08, 0.12, 0.35, 16), M.yellow, -0.2, 0.78, -0.95, room);
  mesh(new THREE.CylinderGeometry(0.18, 0.12, 0.2, 16, 1, true), std(0xf5e6c8, { side: THREE.DoubleSide, emissive: 0x000000 }), -0.2, 1.02, -0.95, room);
}
const phoneScreenCanvas = document.createElement("canvas"); phoneScreenCanvas.width = 360; phoneScreenCanvas.height = 760;
const phoneScreenTex = new THREE.CanvasTexture(phoneScreenCanvas); phoneScreenTex.colorSpace = THREE.SRGBColorSpace;
let phoneScreenState = "";
function drawAlarmScreen(ring) {
  const key = "alarm" + ring.toFixed(1);
  if (key === phoneScreenState) return; phoneScreenState = key;
  const g = phoneScreenCanvas.getContext("2d");
  const gr = g.createLinearGradient(0, 0, 0, 760); gr.addColorStop(0, "#1b2a55"); gr.addColorStop(1, "#0a0f24");
  g.fillStyle = gr; g.fillRect(0, 0, 360, 760);
  g.fillStyle = "#fff"; g.textAlign = "center"; g.font = "700 140px Oswald"; g.fillText("5:30", 180, 300);
  g.font = "500 38px Oswald"; g.fillStyle = "#c8d4ff"; g.fillText("ALARM", 180, 360);
  g.globalAlpha = 0.4 + 0.6 * ring; g.fillStyle = "#ff8a1f";
  g.beginPath(); g.arc(180, 470, 70, 0, 6.3); g.fill(); g.globalAlpha = 1;
  g.fillStyle = "#fff"; g.font = "700 44px Oswald"; g.fillText("STOP", 180, 485);
  phoneScreenTex.needsUpdate = true;
}
const phone = new THREE.Group(); scene.add(phone);
mesh(new RoundedBoxGeometry(0.36, 0.035, 0.76, 4, 0.03), M.black, 0, 0, 0, phone);
const phoneScreen = mesh(new THREE.PlaneGeometry(0.33, 0.72), new THREE.MeshBasicMaterial({ map: phoneScreenTex, toneMapped: false }), 0, 0.019, 0, phone);
phoneScreen.rotation.x = -Math.PI / 2;
const phoneLight = new THREE.PointLight(0x8fb0ff, 2.5, 3.0); phone.add(phoneLight); phoneLight.position.set(0, 0.25, 0);
phone.position.set(BED.x + 0.05, 0.63, BED.z - 0.8);

// ------------------------------------------------------------------ GEAR BENCH (x = 30)
const BENCH = new THREE.Vector3(30, 0, 0);
const gear = {};
{
  const b = new THREE.Group(); b.position.copy(BENCH); scene.add(b);
  mesh(new THREE.PlaneGeometry(30, 30), M.concrete, 0, 0, 0, b).rotation.x = -Math.PI / 2;
  mesh(new THREE.BoxGeometry(10, 4, 0.2), std(0xd8d2c4, { roughness: 0.9 }), 0, 2, -1.3, b);
  mesh(new THREE.BoxGeometry(3.2, 0.08, 1.2), M.wood, 0, 0.9, -0.5, b);
  for (const x of [-1.5, 1.5]) for (const z of [-1, 0]) mesh(new THREE.BoxGeometry(0.08, 0.9, 0.08), M.steel, x, 0.45, z, b);
  // hard hat
  const hat = new THREE.Group(); hat.position.set(-0.9, 0.94, -0.45); b.add(hat);
  mesh(new THREE.SphereGeometry(0.24, 40, 20, 0, Math.PI * 2, 0, Math.PI / 2), M.hat, 0, 0, 0, hat);
  mesh(new THREE.CylinderGeometry(0.31, 0.31, 0.03, 40), M.hatTrim, 0, 0.01, 0.04, hat);
  mesh(new THREE.BoxGeometry(0.05, 0.035, 0.48), M.hatTrim, 0, 0.225, 0, hat);
  gear.hat = hat;
  // vest (folded)
  const vest = mesh(new RoundedBoxGeometry(0.6, 0.09, 0.45, 3, 0.03), M.vest, 0.05, 0.98, -0.5, b);
  vest.rotation.y = 0.15; gear.vest = vest;
  // boots
  const boots = new THREE.Group(); boots.position.set(0.95, 0.94, -0.45); b.add(boots);
  for (const s of [-1, 1]) {
    const bt = new THREE.Group(); bt.position.set(s * 0.16, 0, 0); boots.add(bt);
    mesh(new RoundedBoxGeometry(0.2, 0.32, 0.22, 3, 0.05), M.boot, 0, 0.16, -0.04, bt);
    mesh(new RoundedBoxGeometry(0.2, 0.12, 0.36, 3, 0.05), M.boot, 0, 0.06, 0.04, bt);
    mesh(new THREE.BoxGeometry(0.21, 0.035, 0.37), M.sole, 0, 0.0, 0.04, bt);
    mesh(new THREE.SphereGeometry(0.1, 16, 8, 0, Math.PI * 2, 0, Math.PI / 2), M.steel, 0, 0.06, 0.16, bt).scale.set(1, 0.6, 0.9);
  }
  gear.boots = boots;
}

// ------------------------------------------------------------------ SITE (origin)
const SITE = new THREE.Vector3(0, 0, 0);
mesh(new THREE.PlaneGeometry(120, 120), M.dirt, 0, 0, 0).rotation.x = -Math.PI / 2;
// formwork boards around the 8x6 slab area
const SLAB = { x0: -4, x1: 4, z0: -3, z1: 3 };
for (const [x, z, w, d] of [[0, SLAB.z0, 8.3, 0.08], [0, SLAB.z1, 8.3, 0.08], [SLAB.x0, 0, 0.08, 6], [SLAB.x1, 0, 0.08, 6]])
  mesh(new THREE.BoxGeometry(w, 0.25, d), M.wood, x, 0.125, z);
// rebar grid
const rebar = new THREE.Group(); scene.add(rebar);
for (let x = SLAB.x0 + 0.3; x <= SLAB.x1 - 0.2; x += 0.3) {
  const r = mesh(new THREE.CylinderGeometry(0.012, 0.012, 5.6, 6), M.rebar, x, 0.08, 0, rebar); r.rotation.x = Math.PI / 2;
}
for (let z = SLAB.z0 + 0.3; z <= SLAB.z1 - 0.2; z += 0.3) {
  const r = mesh(new THREE.CylinderGeometry(0.012, 0.012, 7.6, 6), M.rebar, 0, 0.1, z, rebar); r.rotation.z = Math.PI / 2;
}
// concrete layer (rises / spreads)
const slabRough = mesh(new THREE.BoxGeometry(7.9, 0.2, 5.9), M.wetConcrete, 0, -0.2, 0);
slabRough.material = M.wetConcrete.clone();
// pour blob
const blob = mesh(new THREE.CylinderGeometry(1, 1.1, 0.16, 48), M.wetConcrete.clone(), 2.6, 0.08, 1.2);
blob.visible = false;
// back walls + crane
for (const [x, z, ry] of [[0, -9, 0], [-9, -2, Math.PI / 2]]) {
  const w = mesh(new THREE.BoxGeometry(14, 3.2, 0.4), M.block, x, 1.6, z); w.rotation.y = ry;
}
const crane = new THREE.Group(); crane.position.set(10, 0, -16); scene.add(crane);
for (let i = 0; i < 12; i++) {
  mesh(new THREE.BoxGeometry(0.7, 1.6, 0.7), std(0xf2c230, { roughness: 0.5, metalness: 0.3, wireframe: false }), 0, 0.8 + i * 1.6, 0, crane);
}
mesh(new THREE.BoxGeometry(18, 0.6, 0.6), M.yellow, 4, 19.5, 0, crane);
mesh(new THREE.BoxGeometry(2, 1.2, 1.4), std(0xe8e8e8), -1.5, 18.5, 0, crane);
// crew
const crew = [];
const crewSpots = [[-1.3, -4.6, 0.3], [0, -5.0, 0], [1.3, -4.6, -0.3], [2.4, -3.9, -0.7], [-2.4, -3.9, 0.7]];
crewSpots.forEach(([x, z, ry], i) => {
  const w = makeWorker({ shirt: [0x3f6ea8, 0x9a3b34, 0x3b6b4a, 0x5a5a68, 0x8a6a3a][i], skin: [0xe8b38f, 0xc68a62, 0x8d5a3b, 0xf0c2a0, 0xa86e4a][i], beard: i === 1 });
  w.position.set(x, 0, z); w.rotation.y = ry; scene.add(w); crew.push(w);
});
// foreman faces crew
const foreman = makeWorker({ shirt: 0xffffff, skin: 0xd9a07a, beard: true, hatMat: M.white });
foreman.position.set(0, 0, -7.0); foreman.rotation.y = 0; scene.add(foreman);
const clipboard = mesh(new THREE.BoxGeometry(0.3, 0.4, 0.02), M.wood, 0.25, 1.2, 0.3, foreman);
clipboard.rotation.x = -0.6;
mesh(new THREE.PlaneGeometry(0.26, 0.34), M.white, 0, 0, 0.012, clipboard);

// mixer truck
const truck = new THREE.Group(); scene.add(truck);
{
  mesh(new RoundedBoxGeometry(7.2, 0.5, 2.3, 3, 0.08), M.steel, 0, 0.95, 0, truck);
  mesh(new RoundedBoxGeometry(2.0, 2.0, 2.4, 4, 0.2), M.red, 3.0, 2.0, 0, truck);
  mesh(new THREE.BoxGeometry(0.05, 0.9, 2.0), M.glass, 4.02, 2.35, 0, truck);
  for (const s of [-1, 1]) mesh(new THREE.BoxGeometry(1.2, 0.7, 0.05), M.glass, 3.1, 2.35, s * 1.21, truck);
  for (const x of [3.0, 0.2, -1.6, -2.8]) for (const s of [-1, 1]) {
    const t = mesh(new THREE.CylinderGeometry(0.55, 0.55, 0.45, 28), M.tire, x, 0.55, s * 1.1, truck); t.rotation.x = Math.PI / 2;
    const hub = mesh(new THREE.CylinderGeometry(0.25, 0.25, 0.47, 20), M.steel, x, 0.55, s * 1.1, truck); hub.rotation.x = Math.PI / 2;
  }
}
const drum = new THREE.Group(); drum.position.set(-0.9, 2.35, 0); drum.rotation.z = 0.22; truck.add(drum);
{
  const pts = []; for (let i = 0; i <= 20; i++) { const u = i / 20; pts.push(new THREE.Vector2(0.35 + Math.sin(u * Math.PI) * 0.95 + u * 0.1, (u - 0.5) * 4.2)); }
  const dr = mesh(new THREE.LatheGeometry(pts, 48), M.drum, 0, 0, 0, drum); dr.rotation.z = Math.PI / 2;
  for (let i = 0; i < 6; i++) { const f = mesh(new THREE.TorusGeometry(1.0, 0.04, 8, 48, Math.PI * 0.8), M.red, (i - 2.5) * 0.6, 0, 0, drum); f.rotation.y = Math.PI / 2; f.rotation.x = i * 0.9; }
}
const chute = mesh(new THREE.CylinderGeometry(0.22, 0.22, 2.4, 16, 1, true, 0, Math.PI), std(0x9aa0a8, { side: THREE.DoubleSide, metalness: 0.6, roughness: 0.3 }), -3.9, 1.2, 0, truck);
chute.rotation.z = -1.0;
const stream = mesh(new THREE.CylinderGeometry(0.16, 0.22, 1.2, 16), M.wetConcrete.clone(), 0, 0, 0);
stream.visible = false;
// screed board + trowel
const screed = mesh(new THREE.BoxGeometry(0.16, 0.14, 6.2), M.wood, 0, 0.3, 0);
const trowel = new THREE.Group(); scene.add(trowel);
mesh(new RoundedBoxGeometry(0.5, 0.02, 0.18, 2, 0.01), M.steel, 0, 0, 0, trowel);
mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.25, 10), M.wood, 0, 0.12, 0, trowel).rotation.z = Math.PI / 2;
// standing worker on site (used for screed, sunset)
const hero = makeWorker({ shirt: 0x3f6ea8 }); scene.add(hero);

// ------------------------------------------------------------------ TAILGATE (x = -30, z = 30)
const TG = new THREE.Vector3(-30, 0, 30);
const lunch = {};
{
  const g = new THREE.Group(); g.position.copy(TG); scene.add(g);
  mesh(new RoundedBoxGeometry(5.6, 0.9, 2.2, 3, 0.12), M.truckBlue, 0, 1.0, 0, g);
  mesh(new RoundedBoxGeometry(2.2, 1.2, 2.2, 4, 0.2), M.truckBlue, 1.6, 1.9, 0, g);
  mesh(new THREE.BoxGeometry(1.8, 0.9, 0.05), M.glass, 1.4, 2.0, 1.11, g);
  for (const x of [1.8, -1.8]) for (const s of [-1, 1]) { const t = mesh(new THREE.CylinderGeometry(0.48, 0.48, 0.4, 24), M.tire, x, 0.48, s * 1.0, g); t.rotation.x = Math.PI / 2; }
  const gate = mesh(new THREE.BoxGeometry(0.08, 0.7, 2.1), M.truckBlue, -2.85, 1.42, 0, g); gate.rotation.z = Math.PI / 2; gate.position.set(-3.15, 1.42, 0);
  const sand = new THREE.Group(); sand.position.set(-3.1, 1.52, 0.35); g.add(sand);
  mesh(new RoundedBoxGeometry(0.34, 0.06, 0.24, 2, 0.02), std(0xe6b56b), 0, 0, 0, sand);
  mesh(new THREE.BoxGeometry(0.36, 0.02, 0.26), std(0x6fbf4a), 0, 0.04, 0, sand);
  mesh(new THREE.BoxGeometry(0.34, 0.03, 0.24), std(0xd94a3a), 0, 0.065, 0, sand);
  mesh(new RoundedBoxGeometry(0.34, 0.06, 0.24, 2, 0.02), std(0xe6b56b), 0, 0.1, 0, sand);
  lunch.sandwich = sand;
  mesh(new RoundedBoxGeometry(0.5, 0.36, 0.34, 3, 0.04), std(0xd94a3a), -3.0, 1.65, -0.55, g);
  mesh(new THREE.CylinderGeometry(0.05, 0.05, 0.22, 16), std(0x2a8adf, { roughness: 0.25 }), -2.85, 1.58, 0.75, g);
  const sitter = makeWorker({ shirt: 0x9a3b34, skin: 0xc68a62, beard: true });
  sitter.position.set(-3.5, 0, -1.55); sitter.rotation.y = -0.5; g.add(sitter);
  lunch.sitter = sitter;
}

// ------------------------------------------------------------------ CTA phone (floats in front of camera)
const cta = new THREE.Group(); scene.add(cta);
const ctaCanvas = document.createElement("canvas"); ctaCanvas.width = 540; ctaCanvas.height = 1140;
const ctaTex = new THREE.CanvasTexture(ctaCanvas); ctaTex.colorSpace = THREE.SRGBColorSpace;
mesh(new RoundedBoxGeometry(0.75, 1.55, 0.06, 6, 0.08), M.black, 0, 0, 0, cta);
const ctaScreen = mesh(new THREE.PlaneGeometry(0.69, 1.46), new THREE.MeshBasicMaterial({ map: ctaTex, toneMapped: false }), 0, 0, 0.032, cta);
let ctaState = "";
function drawCTA(n, highlight) {
  const key = n + "_" + highlight.toFixed(2);
  if (key === ctaState) return; ctaState = key;
  const g = ctaCanvas.getContext("2d");
  g.fillStyle = "#101218"; g.fillRect(0, 0, 540, 1140);
  g.fillStyle = "#fff"; g.textAlign = "center"; g.font = "700 52px Oswald";
  g.fillText("WHICH JOB IS NEXT?", 270, 120);
  g.font = "400 30px Oswald"; g.fillStyle = "#9aa3b5"; g.fillText("comments", 270, 170);
  const items = [["@you", "Electrician ⚡"], ["@you", "Crane operator 🏗️"], ["@you", "Deep-sea welder 🌊"], ["@you", "Firefighter 🚒"]];
  items.slice(0, n).forEach(([u, t], i) => {
    const y = 340 + i * 165;
    g.fillStyle = "#1d212b"; roundRect(g, 30, y, 480, 140, 28); g.fill();
    g.fillStyle = ["#ff8a1f", "#4fe3c1", "#ffd23f", "#ff6b57"][i]; g.beginPath(); g.arc(95, y + 70, 38, 0, 6.3); g.fill();
    g.textAlign = "left"; g.fillStyle = "#9aa3b5"; g.font = "500 28px Oswald"; g.fillText(u, 150, y + 52);
    g.fillStyle = "#fff"; g.font = "700 40px Oswald"; g.fillText(t, 150, y + 102);
    g.textAlign = "center";
  });
  if (highlight > 0) {
    g.globalAlpha = highlight; g.fillStyle = "#ffd23f"; roundRect(g, 30, 195, 480, 120, 30); g.fill();
    g.fillStyle = "#101218"; g.font = "700 44px Oswald"; g.fillText("YOUR NAME IN EP. 2", 270, 270); g.globalAlpha = 1;
  }
  ctaTex.needsUpdate = true;
}
function roundRect(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }

// ------------------------------------------------------------------ shots
const V = (x, y, z) => new THREE.Vector3(x, y, z);
// Each line can have several sub-shots: [fraction_start, {from:{pos,look}, to:{pos,look}, fov, light, setup(t,k)}]
let TL = null;
const SHOTS = {
  alarm: [
    [0, { light: "night", center: BED, from: [V(-58.6, 1.5, 1.6), V(-59.95, 0.62, -0.8)], to: [V(-59.0, 1.35, 1.0), V(-59.95, 0.62, -0.8)], fov: 40 }],
    [0.5, { light: "night", center: BED, from: [V(-59.93, 1.85, -0.62), V(-59.95, 0.62, -0.8)], to: [V(-59.94, 1.62, -0.7), V(-59.95, 0.62, -0.8)], fov: 40 }],
  ],
  gear: [
    [0, { light: "dawn", center: BENCH, from: [V(29.45, 1.75, 0.95), V(29.1, 1.02, -0.45)], to: [V(29.3, 1.6, 0.7), V(29.1, 1.04, -0.45)], fov: 38 }],
    [0.36, { light: "dawn", center: BENCH, from: [V(30.4, 1.8, 0.9), V(30.05, 0.98, -0.5)], to: [V(30.25, 1.65, 0.65), V(30.05, 0.98, -0.5)], fov: 38 }],
    [0.7, { light: "dawn", center: BENCH, from: [V(31.55, 1.5, 0.95), V(30.95, 1.05, -0.45)], to: [V(31.35, 1.4, 0.7), V(30.95, 1.08, -0.45)], fov: 38 }],
  ],
  talk: [
    [0, { light: "dawn", center: SITE, from: [V(-5.5, 4.2, 2.5), V(0, 1.0, -5.6)], to: [V(5.0, 4.0, 2.2), V(0, 1.0, -5.6)], fov: 40 }],
    [0.55, { light: "dawn", center: SITE, from: [V(0.6, 1.9, -4.4), V(0.0, 1.6, -7.0)], to: [V(0.45, 1.85, -4.8), V(0.0, 1.65, -7.0)], fov: 38 }],
  ],
  rebar: [
    [0, { light: "day", center: SITE, from: [V(-3.6, 0.35, 2.6), V(0, 0.05, -1)], to: [V(-2.2, 0.3, 2.5), V(1.0, 0.05, -1)], fov: 42 }],
    [0.5, { light: "day", center: SITE, from: [V(1.8, 1.9, 2.2), V(1.0, 0.08, 0.6)], to: [V(1.5, 1.5, 1.8), V(1.0, 0.08, 0.6)], fov: 40 }],
  ],
  forever: [[0, { light: "day", center: SITE, from: [V(1.5, 0.9, 2.2), V(0.5, 0.0, 0)], to: [V(1.1, 0.7, 1.6), V(0.5, 0.0, 0)], fov: 40 }]],
  truck: [
    [0, { light: "day", center: SITE, from: [V(5.0, 1.2, 12.0), V(10, 1.8, 1)], to: [V(4.5, 1.3, 11.0), V(8.8, 1.8, 1)], fov: 45 }],
    [0.55, { light: "day", center: SITE, from: [V(6.5, 0.45, 4.2), V(9.5, 0.6, 2.0)], to: [V(6.8, 0.45, 4.0), V(9.0, 0.6, 2.0)], fov: 40 }],
  ],
  secret: [[0, { light: "day", center: SITE, from: [V(12.5, 3.0, 6.2), V(8.0, 2.4, 1)], to: [V(11.2, 2.8, 4.8), V(7.9, 2.4, 1)], fov: 38 }]],
  pour: [
    [0, { light: "day", center: SITE, from: [V(1.0, 1.6, 4.6), V(3.8, 0.7, 1.0)], to: [V(1.4, 1.4, 4.0), V(3.8, 0.6, 1.0)], fov: 42 }],
    [0.5, { light: "day", center: SITE, from: [V(2.6, 5.2, 1.6), V(3.3, 0, 1.0)], to: [V(2.7, 4.4, 1.5), V(3.3, 0, 1.0)], fov: 42 }],
  ],
  smooth: [
    [0, { light: "day", center: SITE, from: [V(-1.0, 1.6, 5.0), V(-1.5, 0.3, 0)], to: [V(-0.6, 1.5, 4.6), V(-0.8, 0.3, 0)], fov: 42 }],
    [0.35, { light: "day", center: SITE, from: [V(3.6, 1.3, 2.2), V(-0.6, 0.2, 0)], to: [V(3.2, 1.2, 1.9), V(0.4, 0.2, 0)], fov: 42 }],
    [0.7, { light: "day", center: SITE, from: [V(-0.4, 0.8, 1.7), V(-1.2, 0.15, 0.6)], to: [V(-0.6, 0.7, 1.45), V(-1.2, 0.15, 0.6)], fov: 38 }],
  ],
  lunch: [
    [0, { light: "noon", center: TG, from: [V(-36.6, 2.2, 33.6), V(-33.2, 1.4, 30.0)], to: [V(-36.0, 2.0, 32.9), V(-33.2, 1.45, 30.0)], fov: 40 }],
    [0.5, { light: "noon", center: TG, from: [V(-33.9, 1.95, 31.3), V(-33.1, 1.55, 30.35)], to: [V(-33.7, 1.85, 31.0), V(-33.1, 1.56, 30.35)], fov: 38 }],
  ],
  sunset: [
    [0, { light: "sunset", center: SITE, from: [V(6.5, 1.4, 6.5), V(0, 1.0, 0)], to: [V(5.5, 1.6, 5.8), V(0, 1.1, 0)], fov: 42 }],
    [0.5, { light: "sunset", center: SITE, from: [V(0, 0.6, 3.6), V(0, 1.4, 0)], to: [V(0, 4.0, 6.5), V(0, 1.2, 0)], fov: 40 }],
  ],
  next: [[0, { light: "sunset", center: SITE, from: [V(0, 1.62, 5.9), V(0, 1.5, 2.6)], to: [V(0, 1.62, 5.4), V(0, 1.5, 2.6)], fov: 36 }]],
};

function lineAt(t) {
  let idx = 0;
  TL.lines.forEach((l, i) => { if (t >= l.start - 0.08) idx = i; });
  const l = TL.lines[idx];
  const end = idx + 1 < TL.lines.length ? TL.lines[idx + 1].start - 0.08 : TL.duration;
  return { l, idx, st: l.start - 0.08, end };
}

function setupScene(key, lt, k, t) {
  // defaults
  rebar.visible = true; slabRough.position.y = -0.2; slabRough.material.roughness = 0.35;
  blob.visible = false; stream.visible = false; screed.visible = false; trowel.visible = false;
  hero.visible = false; truck.visible = false; cta.visible = false;
  crew.forEach(w => (w.visible = true)); foreman.visible = true;
  phoneLight.intensity = 0;
  if (key === "alarm") {
    const ring = 0.5 + 0.5 * Math.sin(t * 14);
    drawAlarmScreen(ring);
    phone.position.y = 0.63 + (lt < 1.6 ? 0.004 * Math.sin(t * 90) : 0);
    phone.rotation.y = lt < 1.6 ? 0.04 * Math.sin(t * 70) : 0;
    phoneLight.intensity = 1.6 + 1.0 * ring;
  }
  if (key === "gear") {
    gear.hat.rotation.y = t * 0.3;
  }
  if (["rebar", "forever", "truck", "secret", "pour", "smooth", "sunset", "next"].includes(key)) {
    crew.forEach(w => (w.visible = false)); foreman.visible = false;
  }
  if (key === "forever") {
    slabRough.position.y = lerp(-0.12, 0.06, easeOut(k));
  }
  if (["truck", "secret", "pour"].includes(key)) {
    truck.visible = true;
    const drive = key === "truck" ? easeOut(lt / 1.6) : 1;
    truck.position.set(lerp(18, 8.6, drive), 0, 1.0);
    truck.rotation.y = 0;
    drum.rotation.x = t * 2.2;
    slabRough.position.y = -0.2;
  }
  if (key === "pour") {
    // chute end in world space
    const end = new THREE.Vector3(); chute.updateWorldMatrix(true, false);
    end.set(0, -1.2, 0).applyMatrix4(chute.matrixWorld);
    stream.visible = true;
    const top = end.clone(), bottom = new THREE.Vector3(end.x, 0.12, end.z);
    stream.position.copy(top.clone().add(bottom).multiplyScalar(0.5));
    stream.scale.set(1, (top.y - bottom.y) / 1.2, 1);
    blob.visible = true; blob.position.set(end.x, 0.07, end.z);
    const s = lerp(0.3, 2.4, easeOut(lt / 2.6)); blob.scale.set(s, 1, s * 0.85);
  }
  if (key === "smooth") {
    rebar.visible = false;
    slabRough.position.y = 0.06;
    slabRough.material.roughness = lerp(0.55, 0.22, k);
    screed.visible = true; screed.position.set(lerp(-3.2, 3.2, clamp(lt / 2.8)), 0.23 + 0.015 * Math.sin(t * 20), 0);
    trowel.visible = true; trowel.position.set(-1.2 + 0.25 * Math.cos(t * 4), 0.18, 0.6 + 0.15 * Math.sin(t * 4)); trowel.rotation.y = t * 4;
    hero.visible = true; hero.position.set(-1.25, 0.16, -0.35); hero.rotation.y = 0.1;
    hero.userData.arms[1].rotation.x = -0.7 + 0.15 * Math.sin(t * 4);
  }
  if (key === "sunset" || key === "next") {
    rebar.visible = false; slabRough.position.y = 0.06;
    slabRough.material.roughness = 0.6;
    hero.visible = true; hero.position.set(0, 0.16, 0); hero.rotation.y = key === "next" ? 0 : -0.4;
    if (key === "next") hero.position.set(0, 0.16, -0.3);
  }
  if (key === "lunch") {
    lunch.sandwich.position.y = 1.52 + 0.01 * Math.sin(t * 3);
    const a = lunch.sitter.userData.arms[1]; a.rotation.x = -0.9 + 0.2 * Math.sin(t * 2.5);
  }
  if (key === "next") {
    cta.visible = true;
    cta.position.set(0, 1.6, 2.6);
    cta.rotation.set(0, 0, 0.02 * Math.sin(t * 2));
    const n = Math.min(3, Math.floor(lt / 0.55));
    drawCTA(n, clamp((lt - 2.5) / 0.3));
  }
}

const capEl = document.getElementById("cap");
function titleCase(s) { return s.replace(/(^|\s)([a-z])/g, (m, a, b) => a + b.toUpperCase()); }
function setCaption(t) {
  const { l } = lineAt(t);
  if (t < l.start - 0.05 || t > l.end + 0.2) { capEl.textContent = ""; return; }
  const words = l.text.split(" ");
  const chunks = []; let cur = [];
  words.forEach((w, i) => { cur.push(w); if (cur.length === 3 || /[.,?!]$/.test(w)) { chunks.push(cur); cur = []; } });
  if (cur.length) chunks.push(cur);
  const weights = chunks.map(c => c.join(" ").length + 3); const tot = weights.reduce((a, b) => a + b, 0);
  let acc = l.start, k = 0;
  for (let i = 0; i < chunks.length; i++) { const d = (l.end - l.start) * weights[i] / tot; if (t >= acc) k = i; acc += d; }
  capEl.textContent = titleCase(chunks[k].join(" "));
}

window.setup = async (timeline) => { TL = timeline; await document.fonts.load("700 84px Oswald"); await document.fonts.ready; return true; };
window.renderAt = (t) => {
  const { l, st, end } = lineAt(t);
  const shots = SHOTS[l.key];
  const frac = clamp((t - st) / Math.max(0.01, end - st));
  let si = 0; shots.forEach(([f], i) => { if (frac >= f) si = i; });
  const s0 = shots[si][0], s1 = si + 1 < shots.length ? shots[si + 1][0] : 1;
  const k = (frac - s0) / Math.max(0.001, s1 - s0);
  const shot = shots[si][1];
  applyLight(shot.light, shot.center);
  setupScene(l.key, t - st, ease(clamp((t - st) / Math.max(0.01, end - st))), t);
  const kk = ease(k);
  const pos = shot.from[0].clone().lerp(shot.to[0], kk);
  const look = shot.from[1].clone().lerp(shot.to[1], kk);
  // subtle handheld drift
  pos.x += 0.012 * Math.sin(t * 1.7); pos.y += 0.01 * Math.sin(t * 2.3);
  camera.position.copy(pos); camera.fov = shot.fov; camera.updateProjectionMatrix(); camera.lookAt(look);
  renderer.render(scene, camera);
  setCaption(t);
  return true;
};
window.ready = true;
