import * as THREE from "three";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";

await document.fonts.load("100px Lucky");
const W = 1080, H = 1920;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H);
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.outputColorSpace = THREE.SRGBColorSpace;
document.getElementById("wrap").prepend(renderer.domElement);
const scene = new THREE.Scene();
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
const camera = new THREE.PerspectiveCamera(40, W / H, 0.05, 500);

// ---------------------------------------------------------------- helpers
const rand = (() => { let s = 777; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
const lerp = (a, b, x) => a + (b - a) * x;
const clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = x => { x = clamp(x); return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
const easeOut = x => 1 - Math.pow(1 - clamp(x), 3);
const V = (x, y, z) => new THREE.Vector3(x, y, z);
function canvasTex(w, h, draw, repeat) {
  const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  if (repeat) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat[0], repeat[1]); }
  t.userData.canvas = c; return t;
}
const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.6, metalness: 0, ...o });
function mesh(geo, mat, x = 0, y = 0, z = 0, parent = scene, shadow = true) {
  const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z);
  m.castShadow = shadow; m.receiveShadow = true; parent.add(m); return m;
}
function group(x = 0, y = 0, z = 0, parent = scene) { const g = new THREE.Group(); g.position.set(x, y, z); parent.add(g); return g; }
function roundRect(g, x, y, w, h, r) { g.beginPath(); g.moveTo(x + r, y); g.arcTo(x + w, y, x + w, y + h, r); g.arcTo(x + w, y + h, x, y + h, r); g.arcTo(x, y + h, x, y, r); g.arcTo(x, y, x + w, y, r); g.closePath(); }
function signTex(w, h, draw) { return canvasTex(w, h, draw); }
const basic = (map, o = {}) => new THREE.MeshBasicMaterial({ map, toneMapped: false, ...o });

// ---------------------------------------------------------------- lights
const hemi = new THREE.HemisphereLight(0xffffff, 0x888888, 0.8); scene.add(hemi);
const sun = new THREE.DirectionalLight(0xffffff, 2.5);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048);
Object.assign(sun.shadow.camera, { left: -22, right: 22, top: 22, bottom: -22, near: 1, far: 120 });
sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.03;
scene.add(sun); scene.add(sun.target);
const lamp = new THREE.PointLight(0xffc98a, 0, 14, 1.6); scene.add(lamp);
const spot = new THREE.SpotLight(0xffffff, 0, 20, 0.45, 0.6, 1.2); scene.add(spot); scene.add(spot.target);
function skyTex(stops) {
  return canvasTex(16, 512, (g, w, h) => { const gr = g.createLinearGradient(0, 0, 0, h); stops.forEach(([o, c]) => gr.addColorStop(o, c)); g.fillStyle = gr; g.fillRect(0, 0, w, h); });
}
const SKY = { day: skyTex([[0, "#3d8ae6"], [0.6, "#8ec6f4"], [1, "#e4f2fc"]]), store: new THREE.Color(0xdfe5ea), void: new THREE.Color(0x05060a), kitchen: new THREE.Color(0x1a1410) };
const LIGHTS = {
  day: { bg: "day", sun: [0xfff1d8, 3.0], hemi: [0xbfdcff, 0x8a7a66, 0.75], pos: [10, 18, 8], env: 0.6, exp: 1.0, fog: [0xcfe5f7, 60, 220] },
  store: { bg: "store", sun: [0xffffff, 1.5], hemi: [0xffffff, 0xb0aca0, 0.95], pos: [3, 22, 6], env: 0.75, exp: 0.95, fog: [0xdfe5ea, 40, 120] },
  void: { bg: "void", sun: [0xffffff, 0.0], hemi: [0x445066, 0x000000, 0.15], pos: [0, 10, 5], env: 0.1, exp: 1.1, fog: null },
  kitchen: { bg: "kitchen", sun: [0x8fa6ff, 0.35], hemi: [0x9aa6c8, 0x403020, 0.35], pos: [-4, 9, -6], env: 0.25, exp: 1.05, fog: null },
};
function applyLight(name, c) {
  const L = LIGHTS[name];
  scene.background = SKY[L.bg];
  sun.color.setHex(L.sun[0]); sun.intensity = L.sun[1];
  hemi.color.setHex(L.hemi[0]); hemi.groundColor.setHex(L.hemi[1]); hemi.intensity = L.hemi[2];
  sun.position.set(c.x + L.pos[0], c.y + L.pos[1], c.z + L.pos[2]); sun.target.position.copy(c);
  scene.environmentIntensity = L.env; renderer.toneMappingExposure = L.exp;
  scene.fog = L.fog ? new THREE.Fog(L.fog[0], L.fog[1], L.fog[2]) : null;
  lamp.intensity = 0; spot.intensity = 0;
}

// ---------------------------------------------------------------- characters
const SK = [0xe9bc98, 0xc98d64, 0x8c5a3c, 0xf2cdb0, 0xa8714d, 0x6b4430];
const M = {
  black: std(0x111111, { roughness: 0.4 }), white: std(0xf4f4f4, { roughness: 0.5 }), eye: std(0xffffff, { roughness: 0.25 }),
  mouth: std(0x3a0d0d, { roughness: 0.8 }), shoe: std(0xf6f6f6, { roughness: 0.5 }), jeans: std(0x2d4a7a, { roughness: 0.85 }),
  steel: std(0xc4c8cf, { roughness: 0.3, metalness: 0.85 }), red: std(0xd9342b, { roughness: 0.45 }), tire: std(0x18181a, { roughness: 0.9 }),
  glass: std(0x1d2a38, { roughness: 0.08, metalness: 0.6 }), gold: std(0xe2b33c, { roughness: 0.3, metalness: 0.9 }),
};
function makePerson(o = {}) {
  const g = new THREE.Group();
  const skin = std(o.skin ?? SK[0], { roughness: 0.5 });
  const shirt = std(o.shirt ?? 0x3d7fd6, { roughness: 0.8 });
  const pants = o.pants ? std(o.pants, { roughness: 0.85 }) : M.jeans;
  const legs = [];
  for (const s of [-1, 1]) {
    const hip = group(s * 0.12, 0.88, 0, g);
    mesh(new THREE.CapsuleGeometry(0.105, 0.58, 6, 12), pants, 0, -0.42, 0, hip);
    mesh(new RoundedBoxGeometry(0.2, 0.12, 0.32, 3, 0.05), M.shoe, 0, -0.82, 0.05, hip);
    legs.push(hip);
  }
  mesh(new THREE.CapsuleGeometry(0.25, 0.42, 8, 16), shirt, 0, 1.2, 0, g).scale.set(1, 1, 0.68);
  if (o.apron) mesh(new THREE.BoxGeometry(0.42, 0.7, 0.02), std(o.apron, { roughness: 0.8 }), 0, 1.05, 0.18, g);
  if (o.vest) { const v = mesh(new THREE.CylinderGeometry(0.265, 0.27, 0.55, 20, 1, true), std(o.vest, { roughness: 0.7, side: THREE.DoubleSide }), 0, 1.22, 0, g); v.scale.set(1, 1, 0.72); }
  const arms = [];
  for (const s of [-1, 1]) {
    const sh = group(s * 0.31, 1.47, 0, g);
    mesh(new THREE.CapsuleGeometry(0.08, 0.24, 6, 12), shirt, 0, -0.16, 0, sh);
    const el = group(0, -0.36, 0, sh);
    mesh(new THREE.CapsuleGeometry(0.07, 0.24, 6, 12), skin, 0, -0.14, 0, el);
    const hand = mesh(new THREE.SphereGeometry(0.085, 16, 12), skin, 0, -0.33, 0.0, el);
    sh.rotation.z = s * 0.1; arms.push({ sh, el, hand });
  }
  mesh(new THREE.CylinderGeometry(0.075, 0.085, 0.12, 12), skin, 0, 1.6, 0, g);
  const head = group(0, 1.83, 0, g);
  mesh(new THREE.SphereGeometry(0.235, 32, 24), skin, 0, 0, 0, head).scale.set(0.95, 1.06, 0.95);
  for (const s of [-1, 1]) mesh(new THREE.SphereGeometry(0.055, 12, 10), skin, s * 0.225, -0.01, 0, head).scale.set(0.5, 1, 0.8);
  mesh(new THREE.SphereGeometry(0.052, 16, 12), skin, 0, -0.02, 0.225, head).scale.set(0.9, 1.1, 1.2);
  const eyes = [], pupils = [], brows = [];
  for (const s of [-1, 1]) {
    const e = mesh(new THREE.SphereGeometry(0.058, 16, 12), M.eye, s * 0.085, 0.045, 0.19, head, false); e.scale.set(0.85, 1.1, 0.5); eyes.push(e);
    const p = mesh(new THREE.SphereGeometry(0.03, 12, 10), M.black, s * 0.083, 0.04, 0.214, head, false); p.scale.set(0.9, 1.1, 0.5); pupils.push(p);
    const b = mesh(new RoundedBoxGeometry(0.12, 0.034, 0.04, 2, 0.015), std(o.brow ?? 0x2a1d16, { roughness: 0.9 }), s * 0.085, 0.13, 0.2, head, false);
    brows.push(b);
  }
  const mouth = mesh(new THREE.SphereGeometry(0.06, 16, 12), M.mouth, 0, -0.105, 0.2, head, false);
  mouth.scale.set(1, 0.12, 0.35);
  if (o.hair) {
    const hc = std(o.hair, { roughness: 0.85 });
    mesh(new THREE.SphereGeometry(0.25, 28, 16, 0, Math.PI * 2, 0, Math.PI * 0.42), hc, 0, 0.02, -0.01, head).scale.set(0.97, 1.05, 0.98);
    if (o.long) { mesh(new RoundedBoxGeometry(0.44, 0.42, 0.14, 3, 0.06), hc, 0, -0.14, -0.13, head); }
    if (o.bun) mesh(new THREE.SphereGeometry(0.1, 16, 12), hc, 0, 0.18, -0.15, head);
  }
  if (o.hairnet) mesh(new THREE.SphereGeometry(0.262, 28, 16, 0, Math.PI * 2, 0, Math.PI * 0.45), std(0xffffff, { transparent: true, opacity: 0.55, roughness: 0.9 }), 0, 0.02, -0.01, head);
  if (o.cap) { const c = std(o.cap, { roughness: 0.7 }); mesh(new THREE.SphereGeometry(0.25, 28, 14, 0, Math.PI * 2, 0, Math.PI / 2), c, 0, 0.04, 0, head); mesh(new THREE.CylinderGeometry(0.17, 0.17, 0.02, 20, 1, false, -Math.PI / 2, Math.PI), c, 0, 0.05, 0.16, head); }
  if (o.glasses) for (const s of [-1, 1]) { const r = mesh(new THREE.TorusGeometry(0.05, 0.008, 6, 20), M.black, s * 0.085, 0.045, 0.225, head, false); }
  g.userData = { arms, legs, head, eyes, pupils, brows, mouth };
  setFace(g, o.mood ?? 0, 0);
  return g;
}
// mood: +1 angry, 0 neutral, -1 surprised
function setFace(p, mood, open, look = 0) {
  const u = p.userData;
  u.brows.forEach((b, i) => { const s = i ? 1 : -1; b.rotation.z = s * 0.38 * mood; b.position.y = 0.13 + (mood < 0 ? -mood * 0.03 : -mood * 0.015); });
  u.mouth.scale.set(1 + 0.25 * open, 0.12 + 1.1 * open, 0.35);
  u.eyes.forEach(e => e.scale.y = mood > 0.5 ? 0.85 : 1.1 + (mood < 0 ? 0.2 : 0));
  u.pupils.forEach((pp, i) => { pp.position.x = (i ? 1 : -1) * 0.083 + look * 0.018; });
}
function arm(p, side, fwd, out, elbow) { // side 0 = right(-x)... index 0 is x<0
  const a = p.userData.arms[side]; const s = side ? 1 : -1;
  a.sh.rotation.set(-fwd, 0, s * out); a.el.rotation.set(-elbow, 0, 0);
}
function rest(p) { arm(p, 0, 0.05, 0.1, 0.1); arm(p, 1, 0.05, 0.1, 0.1); p.userData.legs.forEach(l => l.rotation.set(0, 0, 0)); p.userData.head.rotation.set(0, 0, 0); }
function walk(p, t, amp = 0.45, speed = 7) {
  const s = Math.sin(t * speed);
  p.userData.legs[0].rotation.x = s * amp; p.userData.legs[1].rotation.x = -s * amp;
  arm(p, 0, -s * amp * 0.8, 0.1, 0.25); arm(p, 1, s * amp * 0.8, 0.1, 0.25);
}
function rage(p, t, k = 1) { // arms up shaking
  const sh = Math.sin(t * 30) * 0.08 * k;
  arm(p, 0, 2.6 * k + sh, 0.5, 0.5); arm(p, 1, 2.6 * k - sh, 0.5, 0.5);
}

// ---------------------------------------------------------------- props
const gridTex = canvasTex(256, 256, (g, w, h) => { g.clearRect(0, 0, w, h); g.strokeStyle = "#dfe3e8"; g.lineWidth = 10; for (let i = 0; i <= 8; i++) { g.beginPath(); g.moveTo(i * 32, 0); g.lineTo(i * 32, h); g.stroke(); g.beginPath(); g.moveTo(0, i * 32); g.lineTo(w, i * 32); g.stroke(); } });
const wireMat = new THREE.MeshStandardMaterial({ map: gridTex, transparent: true, alphaTest: 0.4, side: THREE.DoubleSide, metalness: 0.7, roughness: 0.3, color: 0xffffff });
function makeCart(rusty = false) {
  const g = new THREE.Group();
  const wm = rusty ? wireMat.clone() : wireMat; if (rusty) wm.color.setHex(0xb08060);
  const b = mesh(new THREE.BoxGeometry(0.62, 0.48, 0.95), wm, 0, 0.78, 0, g);
  mesh(new THREE.CylinderGeometry(0.025, 0.025, 0.64, 10), rusty ? std(0x7a3a20) : M.red, 0, 1.08, -0.52, g).rotation.z = Math.PI / 2;
  for (const s of [-1, 1]) {
    mesh(new THREE.CylinderGeometry(0.015, 0.015, 0.55, 8), M.steel, s * 0.3, 0.3, -0.42, g);
    mesh(new THREE.CylinderGeometry(0.015, 0.015, 0.55, 8), M.steel, s * 0.3, 0.3, 0.42, g);
    mesh(new THREE.CylinderGeometry(0.015, 0.015, 0.25, 8), M.steel, s * 0.31, 0.95, -0.47, g).rotation.x = 0.8;
  }
  mesh(new THREE.BoxGeometry(0.64, 0.03, 0.95), M.steel, 0, 0.07, 0, g);
  const wheels = [];
  for (const [x, z] of [[-0.28, -0.42], [0.28, -0.42], [-0.28, 0.42], [0.28, 0.42]]) {
    const w = group(x, 0.06, z, g);
    const wh = mesh(new THREE.CylinderGeometry(0.055, 0.055, 0.04, 16), M.tire, 0, 0, 0, w); wh.rotation.z = Math.PI / 2;
    wheels.push(w);
  }
  g.userData.wheels = wheels; return g;
}
const PALETTE = [0xe63946, 0xf4a261, 0x2a9d8f, 0x457b9d, 0xffd166, 0x06d6a0, 0xef476f, 0x8338ec, 0xff7b00, 0x3a86ff, 0xfb5607, 0x8ac926];
function productInstances(parent, count, place) {
  const im = new THREE.InstancedMesh(new THREE.BoxGeometry(1, 1, 1), std(0xffffff, { roughness: 0.55 }), count);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color();
  for (let i = 0; i < count; i++) { const r = place(i); m.compose(r.p, q, r.s); im.setMatrixAt(i, m); im.setColorAt(i, c.setHex(r.c)); }
  im.castShadow = true; im.receiveShadow = true; parent.add(im); return im;
}
function makeShelf(parent, x, z, len, rot = 0, kind = "mixed") {
  const g = group(x, 0, z, parent); g.rotation.y = rot;
  const metal = std(0xe8eaee, { roughness: 0.5, metalness: 0.3 });
  mesh(new THREE.BoxGeometry(0.1, 2.3, len), metal, 0, 1.15, 0, g);
  const levels = [0.12, 0.62, 1.12, 1.62, 2.1];
  for (const y of levels) mesh(new THREE.BoxGeometry(1.2, 0.05, len), metal, 0, y, 0, g);
  const per = Math.floor(len / 0.32);
  const n = per * 4 * 2;
  productInstances(g, n, i => {
    const side = i % 2 ? 1 : -1, j = Math.floor(i / 2), lvl = j % 4, col = Math.floor(j / 4);
    let hh = 0.3 + rand() * 0.14, ww = 0.26, dd = 0.2, c = PALETTE[Math.floor(rand() * PALETTE.length)];
    if (kind === "cereal") { hh = 0.42; ww = 0.28; dd = 0.1; c = [0xffcc00, 0xff4d4d, 0x4d8bff, 0xff8c1a][(col + lvl) % 4]; }
    return { p: V(side * 0.33, levels[lvl] + 0.025 + hh / 2, -len / 2 + 0.2 + col * 0.32), s: V(dd, hh, ww), c };
  });
  return g;
}
function makeCar(color) {
  const g = new THREE.Group();
  const paint = std(color, { roughness: 0.25, metalness: 0.4 });
  mesh(new RoundedBoxGeometry(1.9, 0.75, 4.2, 4, 0.22), paint, 0, 0.68, 0, g);
  mesh(new RoundedBoxGeometry(1.7, 0.65, 2.3, 4, 0.22), M.glass, 0, 1.25, -0.2, g);
  mesh(new RoundedBoxGeometry(1.72, 0.08, 2.0, 2, 0.04), paint, 0, 1.58, -0.2, g);
  for (const z of [-1.35, 1.35]) for (const s of [-1, 1]) { const w = mesh(new THREE.CylinderGeometry(0.38, 0.38, 0.3, 20), M.tire, s * 0.85, 0.38, z, g); w.rotation.z = Math.PI / 2; }
  for (const s of [-1, 1]) mesh(new THREE.BoxGeometry(0.35, 0.12, 0.05), std(0xfff6d0, { emissive: 0x554422 }), s * 0.6, 0.78, 2.1, g);
  return g;
}
function makeMilk(s = 1) {
  const g = new THREE.Group();
  const lab = canvasTex(256, 384, (c, w, h) => { c.fillStyle = "#ffffff"; c.fillRect(0, 0, w, h); c.fillStyle = "#1f6fe0"; c.fillRect(0, h * 0.55, w, h * 0.45);
    c.fillStyle = "#1f6fe0"; c.font = "900 92px Lucky"; c.textAlign = "center"; c.fillText("MILK", w / 2, h * 0.45); c.fillStyle = "#fff"; c.font = "44px Lucky"; c.fillText("WHOLE", w / 2, h * 0.82); });
  const mat = std(0xffffff, { map: lab, roughness: 0.4 });
  mesh(new THREE.BoxGeometry(0.5 * s, 0.75 * s, 0.5 * s), [M.white, M.white, M.white, M.white, mat, mat].map(x => x), 0, 0.375 * s, 0, g);
  const sh = new THREE.Shape(); sh.moveTo(-0.25 * s, 0); sh.lineTo(0.25 * s, 0); sh.lineTo(0, 0.2 * s); sh.closePath();
  const rg = new THREE.ExtrudeGeometry(sh, { depth: 0.5 * s, bevelEnabled: false }); rg.translate(0, 0, -0.25 * s); rg.rotateY(Math.PI / 2);
  mesh(rg, std(0xffffff, { roughness: 0.4 }), 0, 0.75 * s, 0, g);
  mesh(new THREE.BoxGeometry(0.04 * s, 0.08 * s, 0.5 * s), std(0x1f6fe0), 0, 0.98 * s, 0, g);
  return g;
}
function makeCandle(color, h = 0.28) {
  const g = new THREE.Group();
  mesh(new THREE.CylinderGeometry(0.07, 0.07, h, 16), std(color, { roughness: 0.6 }), 0, h / 2, 0, g);
  const f = mesh(new THREE.SphereGeometry(0.03, 10, 8), basic(null, { color: 0xffb030 }), 0, h + 0.045, 0, g, false); f.scale.set(1, 1.8, 1);
  g.userData.flame = f; return g;
}
function makeCereal() {
  const t = canvasTex(256, 360, (c, w, h) => { c.fillStyle = "#ffcc00"; c.fillRect(0, 0, w, h); c.fillStyle = "#e5322d"; c.font = "70px Lucky"; c.textAlign = "center"; c.fillText("CRUNCH", w / 2, 90); c.fillText("O's", w / 2, 160);
    for (let i = 0; i < 14; i++) { c.fillStyle = ["#ff5b5b", "#4dd2ff", "#8cff5b", "#ff9f1c"][i % 4]; c.beginPath(); c.arc(40 + (i * 53) % 190, 210 + Math.floor(i / 4) * 40, 16, 0, 6.3); c.fill(); } });
  const b = new THREE.Mesh(new THREE.BoxGeometry(0.34, 0.48, 0.1), [std(0xffcc00), std(0xffcc00), std(0xffcc00), std(0xffcc00), std(0xffffff, { map: t }), std(0xffffff, { map: t })]);
  b.castShadow = true; return b;
}
function makeSausage() {
  const g = new THREE.Group();
  mesh(new THREE.CapsuleGeometry(0.03, 0.06, 6, 10), std(0x9a4a28, { roughness: 0.45 }), 0, 0, 0, g).rotation.z = Math.PI / 2;
  mesh(new THREE.CylinderGeometry(0.004, 0.004, 0.14, 6), std(0xe8d3a0), 0, 0.05, 0, g);
  return g;
}

// ---------------------------------------------------------------- PARKING LOT (origin)
const LOT = V(0, 0, 0);
const asphalt = canvasTex(1024, 1024, (g, w, h) => { g.fillStyle = "#3b3e44"; g.fillRect(0, 0, w, h); for (let i = 0; i < 20000; i++) { const v = 40 + rand() * 40; g.fillStyle = `rgba(${v},${v},${v + 4},0.5)`; g.fillRect(rand() * w, rand() * h, 2, 2); } });
asphalt.wrapS = asphalt.wrapT = THREE.RepeatWrapping; asphalt.repeat.set(10, 10);
mesh(new THREE.PlaneGeometry(160, 160), std(0xffffff, { map: asphalt, roughness: 0.95 }), 0, 0, 0).rotation.x = -Math.PI / 2;
const lineMat = std(0xf2f2f2, { roughness: 0.8 });
const spots = [];
for (const row of [0, 9]) for (let i = -7; i <= 7; i++) { const x = i * 3; mesh(new THREE.BoxGeometry(0.12, 0.01, 5), lineMat, x - 1.5, 0.006, row, scene, false); spots.push([x, row]); }
for (const row of [0, 9]) mesh(new THREE.BoxGeometry(0.12, 0.01, 5), lineMat, 7 * 3 + 1.5, 0.006, row, scene, false);
const carColors = [0xd62828, 0x1d3557, 0xf1faee, 0x2a9d8f, 0x222222, 0xa8dadc, 0xe9c46a, 0x6d597a, 0xc0c0c0, 0x264653];
const EMPTY = [3, 0];
spots.forEach(([x, z], i) => { if (x === EMPTY[0] && z === EMPTY[1]) return; const c = makeCar(carColors[i % carColors.length]); c.position.set(x, 0, z); c.rotation.y = (i % 3 === 0 ? Math.PI : 0) + (rand() - 0.5) * 0.08; scene.add(c); });
const lonelyCart = makeCart(true); scene.add(lonelyCart);
// store facade
const STOREFRONT_Z = -14;
mesh(new THREE.BoxGeometry(60, 9, 24), std(0xe9dcc4, { roughness: 0.9 }), 0, 4.5, STOREFRONT_Z - 12);
mesh(new THREE.BoxGeometry(60.4, 0.8, 24.4), std(0x2a6f4a, { roughness: 0.6 }), 0, 9.2, STOREFRONT_Z - 12);
mesh(new THREE.BoxGeometry(12, 4, 0.2), std(0x223040, { roughness: 0.05, metalness: 0.7 }), 0, 2, STOREFRONT_Z + 0.05);
for (const x of [-18, 18]) mesh(new THREE.BoxGeometry(10, 3, 0.2), std(0x223040, { roughness: 0.05, metalness: 0.7 }), x, 2.2, STOREFRONT_Z + 0.05);
const neon = (txt, color, w = 1024, h = 256, size = 190) => canvasTex(w, h, (g) => { g.clearRect(0, 0, w, h); g.font = `${size}px Lucky`; g.textAlign = "center"; g.textBaseline = "middle"; g.shadowColor = color; g.shadowBlur = 40; g.fillStyle = color; g.fillText(txt, w / 2, h / 2 + 10); g.shadowBlur = 10; g.fillStyle = "#ffffff"; g.globalAlpha = 0.85; g.fillText(txt, w / 2, h / 2 + 10); });
const storeSign = mesh(new THREE.PlaneGeometry(22, 5.5), basic(neon("GROCERY", "#ff3355"), { transparent: true }), 0, 6.6, STOREFRONT_Z + 0.2, scene, false);
// cart corral by entrance
const corral = [];
for (let i = 0; i < 5; i++) { const c = makeCart(); c.position.set(9 + i * 0.32, 0, STOREFRONT_Z + 3); c.rotation.y = Math.PI / 2; scene.add(c); corral.push(c); }
const heroCart = makeCart(); scene.add(heroCart);
// trees/lamps for depth
for (const x of [-26, 26]) for (const z of [-4, 6, 16]) { mesh(new THREE.CylinderGeometry(0.08, 0.1, 6, 8), M.steel, x, 3, z); mesh(new THREE.BoxGeometry(1.2, 0.2, 0.4), M.white, x, 6, z); }

// ---------------------------------------------------------------- STORE INTERIOR (x = 200)
const S = V(200, 0, 0);
const tiles = canvasTex(512, 512, (g, w, h) => { g.fillStyle = "#f3f3ef"; g.fillRect(0, 0, w, h); g.strokeStyle = "#d7d7d0"; g.lineWidth = 4; for (let i = 0; i <= 4; i++) { g.beginPath(); g.moveTo(i * 128, 0); g.lineTo(i * 128, h); g.stroke(); g.beginPath(); g.moveTo(0, i * 128); g.lineTo(w, i * 128); g.stroke(); } }, [20, 24]);
const store = group(S.x, 0, S.z);
mesh(new THREE.PlaneGeometry(50, 60), std(0xffffff, { map: tiles, roughness: 0.25 }), 0, 0, 0, store).rotation.x = -Math.PI / 2;
const wallMat = std(0xf0ece4, { roughness: 0.9 });
mesh(new THREE.BoxGeometry(50, 7, 0.3), wallMat, 0, 3.5, -22, store, false);
for (const s of [-1, 1]) mesh(new THREE.BoxGeometry(0.3, 7, 60), wallMat, s * 25, 3.5, 0, store, false);
mesh(new THREE.BoxGeometry(50, 7, 0.3), wallMat, 0, 3.5, 26, store, false);
const ceil = mesh(new THREE.PlaneGeometry(50, 60), std(0xe6e6e6, { roughness: 1 }), 0, 7, 0, store, false); ceil.rotation.x = Math.PI / 2;
for (let x = -20; x <= 20; x += 5) for (let z = -20; z <= 22; z += 6) { const l = mesh(new THREE.PlaneGeometry(0.6, 3.2), basic(null, { color: 0xffffff }), x, 6.98, z, store, false); l.rotation.x = Math.PI / 2; }
// aisles: shelves at x = -12..12
const AISLES = [-15, -9, -3, 3, 9, 15];
AISLES.forEach((x, i) => makeShelf(store, x, -6, 18, 0, i === 3 || i === 2 ? "cereal" : "mixed"));
// aisle 7 sign between shelves x=-3 and x=3 (aisle centre x=0)
const aisleSign = (n, label) => canvasTex(512, 360, (g, w, h) => { g.fillStyle = "#1f6f4a"; roundRect(g, 0, 0, w, h, 30); g.fill(); g.fillStyle = "#fff"; g.textAlign = "center"; g.font = "200px Lucky"; g.fillText(n, w / 2, 210); g.font = "56px Lucky"; g.fillText(label, w / 2, 300); });
[[0, "7", "CEREAL"], [-6, "6", "SNACKS"], [6, "8", "PASTA"], [-12, "5", "CANNED"], [12, "9", "SOAP"]].forEach(([x, n, lab]) => {
  const sg = mesh(new THREE.PlaneGeometry(1.6, 1.12), basic(aisleSign(n, lab)), x, 4.2, 3.4, store, false);
  mesh(new THREE.CylinderGeometry(0.01, 0.01, 2.2, 4), M.steel, x, 5.9, 3.38, store, false);
});
// back wall: candles where dairy was
const candleSign = canvasTex(1024, 300, (g, w, h) => { g.fillStyle = "#1a1a1a"; roundRect(g, 0, 0, w, h, 30); g.fill();
  g.font = "120px Lucky"; g.textAlign = "center"; g.fillStyle = "#8ab4ff"; g.fillText("DAIRY", 240, 190); g.strokeStyle = "#ff2a2a"; g.lineWidth = 18; g.beginPath(); g.moveTo(80, 90); g.lineTo(400, 210); g.moveTo(80, 210); g.lineTo(400, 90); g.stroke();
  g.fillStyle = "#ffcf5a"; g.font = "150px Lucky"; g.fillText("CANDLES", 720, 200); });
mesh(new THREE.PlaneGeometry(9, 2.64), basic(candleSign), 0, 5.2, -21.8, store, false);
const candleWall = group(0, 0, -21.2, store);
{
  for (const y of [0.5, 1.2, 1.9, 2.6, 3.3]) mesh(new THREE.BoxGeometry(14, 0.06, 0.8), std(0xd8d8d8, { metalness: 0.3, roughness: 0.4 }), 0, y, 0, candleWall);
  const n = 5 * 40; const cols = [0xf6e7d0, 0xe85d75, 0x8fd3c7, 0xf4c542, 0xb48ee0, 0xffffff];
  const cg = new THREE.CylinderGeometry(0.07, 0.07, 1, 12);
  const candlesIM = new THREE.InstancedMesh(cg, std(0xffffff, { roughness: 0.6 }), n);
  const flamesIM = new THREE.InstancedMesh(new THREE.SphereGeometry(0.035, 8, 6), basic(null, { color: 0xffb030 }), n);
  const m = new THREE.Matrix4(), q = new THREE.Quaternion(), c = new THREE.Color();
  for (let i = 0; i < n; i++) { const lv = Math.floor(i / 40), col = i % 40; const h = 0.2 + rand() * 0.25; const x = -6.8 + col * 0.35 + (lv % 2) * 0.1, y = [0.5, 1.2, 1.9, 2.6, 3.3][lv] + 0.03;
    m.compose(V(x, y + h / 2, 0.1 + (col % 2) * 0.2), q, V(1, h, 1)); candlesIM.setMatrixAt(i, m); candlesIM.setColorAt(i, c.setHex(cols[i % cols.length]));
    m.compose(V(x, y + h + 0.05, 0.1 + (col % 2) * 0.2), q, V(1, 1.7, 1)); flamesIM.setMatrixAt(i, m); }
  candlesIM.castShadow = true; candleWall.add(candlesIM); candleWall.add(flamesIM); candleWall.userData.flames = flamesIM;
}
const candleGlow = new THREE.PointLight(0xffa040, 0, 10, 1.5); candleGlow.position.set(0, 2, -19.5); store.add(candleGlow);
// shoppers wandering in store
const shoppers = [];
[[-6, -10, 0x6a994e, 0x3a2a1a, false], [6, -2, 0xbc4749, 0x111111, true], [-12, 2, 0xf2cc8f, 0x5a3a1a, true], [12, -12, 0x81b29a, 0x222222, false]].forEach(([x, z, sh, hair, long], i) => {
  const p = makePerson({ shirt: sh, skin: SK[(i + 2) % 6], hair, long }); p.position.set(x, 0, z); p.rotation.y = i * 1.3; store.add(p); shoppers.push(p);
});
// cereal guy in aisle 7 (x=0)
const cerealGuy = makePerson({ shirt: 0xf28c28, skin: SK[3], hair: 0x6b4a2b, glasses: true, pants: 0x5a5a5a });
cerealGuy.position.set(0, 0, -6); cerealGuy.rotation.y = 0.2; store.add(cerealGuy);
const cgCart = makeCart(); cgCart.position.set(0.3, 0, -4.9); cgCart.rotation.y = Math.PI / 2; store.add(cgCart);
const cgBox = makeCereal(); cerealGuy.add(cgBox);
// sample station
const SAMPLE = V(8, 0, 8);
const sampleT = group(SAMPLE.x, 0, SAMPLE.z, store);
mesh(new THREE.BoxGeometry(1.6, 0.9, 0.8), std(0xffffff, { roughness: 0.9 }), 0, 0.45, 0, sampleT);
mesh(new THREE.CylinderGeometry(0.32, 0.3, 0.04, 24), M.steel, 0, 0.92, 0.05, sampleT);
for (let i = 0; i < 9; i++) { const s = makeSausage(); s.position.set(-0.18 + (i % 3) * 0.18, 0.97, -0.1 + Math.floor(i / 3) * 0.13); sampleT.add(s); }
const sampleSign = canvasTex(256, 128, (g, w, h) => { g.fillStyle = "#ffe14d"; roundRect(g, 0, 0, w, h, 16); g.fill(); g.fillStyle = "#c0262c"; g.font = "60px Lucky"; g.textAlign = "center"; g.fillText("FREE!", w / 2, 85); });
mesh(new THREE.PlaneGeometry(0.6, 0.3), basic(sampleSign), 0, 0.55, 0.41, sampleT, false);
const sampleLady = makePerson({ shirt: 0xffffff, apron: 0xd62839, skin: SK[4], hair: 0x2a1a10, bun: true, hairnet: true, mood: 0 });
sampleLady.position.set(SAMPLE.x, 0, SAMPLE.z - 0.75); store.add(sampleLady);
const handSausage = makeSausage(); scene.add(handSausage);
// checkout lanes along front (z = 16)
const lanes = [];
const laneNum = (n, on) => canvasTex(128, 128, (g, w, h) => { g.fillStyle = on ? "#22c55e" : "#3a3a3a"; g.beginPath(); g.arc(64, 64, 60, 0, 6.3); g.fill(); g.fillStyle = on ? "#fff" : "#777"; g.font = "80px Lucky"; g.textAlign = "center"; g.fillText(String(n), 64, 92); });
for (let i = 0; i < 10; i++) {
  const x = -18 + i * 4, on = i === 4;
  const l = group(x, 0, 16, store);
  mesh(new THREE.BoxGeometry(0.9, 0.9, 3.2), std(0x3b4350, { roughness: 0.5 }), 0, 0.45, 0, l);
  mesh(new THREE.BoxGeometry(0.7, 0.03, 2.6), std(0x111111, { roughness: 0.9 }), 0, 0.92, -0.2, l);
  mesh(new THREE.CylinderGeometry(0.04, 0.04, 2.4, 8), M.steel, 0.4, 1.2, 1.5, l);
  mesh(new THREE.CylinderGeometry(0.32, 0.32, 0.08, 24), basic(laneNum(i + 1, on)), 0.4, 2.5, 1.5, l, false).rotation.x = Math.PI / 2;
  lanes.push(l);
}
const OPEN = V(-18 + 4 * 4, 0, 16);
const cashier = makePerson({ shirt: 0x1d4ed8, vest: 0xf97316, skin: SK[2], hair: 0x111111, long: true });
cashier.position.set(OPEN.x + 1.0, 0, OPEN.z + 0.4); cashier.rotation.y = -Math.PI / 2; store.add(cashier);
const coinLady = makePerson({ shirt: 0xb983c4, skin: SK[3], hair: 0xd8d8d8, bun: true, glasses: true, pants: 0x6b5b7a });
coinLady.position.set(OPEN.x - 0.85, 0, OPEN.z + 0.6); coinLady.rotation.y = Math.PI / 2; store.add(coinLady);
const coins = [];
for (let i = 0; i < 40; i++) { const c = mesh(new THREE.CylinderGeometry(0.035, 0.035, 0.008, 16), M.gold, 0, 0, 0, store, false); c.visible = false; coins.push(c); }
const queue = [];
for (let i = 0; i < 9; i++) { const p = makePerson({ shirt: PALETTE[(i * 5) % 12], skin: SK[i % 6], hair: i % 3 ? [0x2a1a10, 0x6b4a2b, 0xc9a24a][i % 3] : undefined, long: i % 4 === 1, cap: i % 5 === 3 ? 0x222244 : undefined });
  p.position.set(OPEN.x - 0.9 + Math.sin(i * 1.7) * 0.15, 0, OPEN.z - 1.2 - i * 0.95); p.rotation.y = 0.1 * Math.sin(i); store.add(p); queue.push(p);
  if (i % 3 === 0) { const c = makeCart(); c.position.set(0.55, 0, 0.2); c.scale.setScalar(0.8); p.add(c); } }
// self checkout kiosk
const KIOSK = V(15, 0, 12);
const kiosk = group(KIOSK.x, 0, KIOSK.z, store); kiosk.rotation.y = -0.35;
mesh(new RoundedBoxGeometry(0.8, 1.0, 0.6, 3, 0.05), std(0xeeeeee, { roughness: 0.4 }), 0, 0.5, 0, kiosk);
mesh(new THREE.BoxGeometry(0.1, 0.6, 0.1), M.steel, 0, 1.3, -0.15, kiosk);
const kioskScreenC = document.createElement("canvas"); kioskScreenC.width = 512; kioskScreenC.height = 384;
const kioskTex = new THREE.CanvasTexture(kioskScreenC); kioskTex.colorSpace = THREE.SRGBColorSpace;
mesh(new RoundedBoxGeometry(0.66, 0.5, 0.06, 3, 0.02), M.black, 0, 1.65, -0.1, kiosk).rotation.x = -0.25;
const kScreen = mesh(new THREE.PlaneGeometry(0.6, 0.45), basic(kioskTex), 0, 1.65, -0.065, kiosk, false); kScreen.rotation.x = -0.25;
mesh(new THREE.BoxGeometry(0.7, 0.05, 0.6), std(0x8a8f99, { metalness: 0.5, roughness: 0.4 }), 0.85, 0.75, 0, kiosk);
mesh(new THREE.BoxGeometry(0.05, 0.75, 0.05), M.steel, 0.85, 0.37, 0, kiosk);
const kioskLight = new THREE.PointLight(0xff3030, 0, 3, 1.5); kioskLight.position.set(0, 1.7, 0.4); kiosk.add(kioskLight);
let kState = "";
function drawKiosk(state, blink) {
  const key = state + (blink ? 1 : 0); if (key === kState) return; kState = key;
  const g = kioskScreenC.getContext("2d"); const w = 512, h = 384;
  if (state === "scan") { g.fillStyle = "#0f62fe"; g.fillRect(0, 0, w, h); g.fillStyle = "#fff"; g.font = "64px Lucky"; g.textAlign = "center"; g.fillText("PLEASE SCAN", w / 2, 170); g.fillText("YOUR ITEM", w / 2, 250); }
  if (state === "error") { g.fillStyle = blink ? "#ff1f1f" : "#b80000"; g.fillRect(0, 0, w, h); g.fillStyle = "#fff"; g.textAlign = "center"; g.font = "120px Lucky"; g.fillText("⚠", w / 2, 130); g.font = "50px Lucky"; g.fillText("UNEXPECTED ITEM", w / 2, 215); g.fillText("IN BAGGING AREA", w / 2, 280); }
  if (state === "ok") { g.fillStyle = "#16a34a"; g.fillRect(0, 0, w, h); g.fillStyle = "#fff"; g.font = "76px Lucky"; g.textAlign = "center"; g.fillText("ALL GOOD :)", w / 2, 215); }
  kioskTex.needsUpdate = true;
}
drawKiosk("scan", false);
const employee = makePerson({ shirt: 0x1d4ed8, vest: 0x22c55e, skin: SK[1], hair: 0x2a1a10, cap: 0x15803d, mood: 0 });
store.add(employee);
// hero
const hero = makePerson({ shirt: 0x3d7fd6, skin: SK[0], mood: 1 });
scene.add(hero);
// MILK SHRINE (x = 400)
const VOID = V(400, 0, 0);
const shrine = group(VOID.x, 0, VOID.z);
mesh(new THREE.CylinderGeometry(0.7, 0.8, 1.0, 32), std(0xeeeeee, { roughness: 0.3 }), 0, 0.5, 0, shrine);
mesh(new THREE.CircleGeometry(30, 48), std(0x0b0c12, { roughness: 0.9 }), 0, 0, 0, shrine).rotation.x = -Math.PI / 2;
const shrineMilk = makeMilk(1.1); shrineMilk.position.set(0, 1.02, 0); shrine.add(shrineMilk);
const beam = mesh(new THREE.CylinderGeometry(0.6, 1.6, 9, 32, 1, true), new THREE.MeshBasicMaterial({ color: 0xfff6d8, transparent: true, opacity: 0.12, side: THREE.DoubleSide, depthWrite: false }), 0, 4.5, 0, shrine, false);
// KITCHEN (x = -200)
const K = V(-200, 0, 0);
const kitchen = group(K.x, 0, K.z);
const wood = canvasTex(512, 512, (g, w, h) => { g.fillStyle = "#9a6a42"; g.fillRect(0, 0, w, h); for (let i = 0; i < 8; i++) { g.fillStyle = i % 2 ? "#8d5f3a" : "#a37249"; g.fillRect(0, i * 64, w, 62); } }, [6, 6]);
mesh(new THREE.PlaneGeometry(14, 14), std(0xffffff, { map: wood, roughness: 0.6 }), 0, 0, 0, kitchen).rotation.x = -Math.PI / 2;
mesh(new THREE.BoxGeometry(14, 4, 0.2), std(0xd9cdb5, { roughness: 0.9 }), 0, 2, -3, kitchen, false);
mesh(new THREE.BoxGeometry(0.2, 4, 14), std(0xcfc2a8, { roughness: 0.9 }), -4, 2, 0, kitchen, false);
mesh(new THREE.BoxGeometry(1.6, 1.1, 0.05), std(0x0b1430, { emissive: 0x0a1230, roughness: 0.1 }), 1.5, 2.3, -2.88, kitchen, false);
mesh(new THREE.BoxGeometry(5, 0.95, 0.7), std(0x6d4c3d, { roughness: 0.6 }), 0.5, 0.475, -2.55, kitchen);
mesh(new THREE.BoxGeometry(5, 0.06, 0.72), std(0xe8e4dc, { roughness: 0.3 }), 0.5, 0.98, -2.55, kitchen);
mesh(new THREE.BoxGeometry(1.8, 0.06, 1.1), std(0x8b5a35, { roughness: 0.5 }), 0.3, 0.86, 0.3, kitchen);
for (const [x, z] of [[-0.5, -0.2], [1.1, -0.2], [-0.5, 0.8], [1.1, 0.8]]) mesh(new THREE.BoxGeometry(0.06, 0.84, 0.06), std(0x6b4423), x, 0.42, z, kitchen);
const fridge = group(-3.2, 0, -2.2, kitchen);
{ const fm = std(0xf2f2f2, { roughness: 0.3, metalness: 0.2 });
  for (const sx of [-1, 1]) mesh(new THREE.BoxGeometry(0.05, 2.0, 0.8), fm, sx * 0.475, 1.0, 0, fridge);
  mesh(new THREE.BoxGeometry(1.0, 0.05, 0.8), fm, 0, 1.975, 0, fridge); mesh(new THREE.BoxGeometry(1.0, 0.1, 0.8), fm, 0, 0.05, 0, fridge); }
mesh(new THREE.BoxGeometry(0.86, 1.86, 0.05), std(0xdde6ee, { roughness: 0.5 }), 0, 1.0, -0.36, fridge);
mesh(new THREE.CylinderGeometry(0.035, 0.04, 0.2, 12), std(0xc81e1e), 0.25, 1.12, 0.0, fridge);
for (const y of [0.5, 1.0, 1.5]) mesh(new THREE.BoxGeometry(0.84, 0.02, 0.6), std(0xddeeff, { transparent: true, opacity: 0.6 }), 0, y, 0.08, fridge);
const fridgeInside = new THREE.PointLight(0xe8f2ff, 0, 3, 1.5); fridgeInside.position.set(0, 1.2, 0.6); fridge.add(fridgeInside);
const door = group(-0.5, 0, 0.42, fridge);
mesh(new RoundedBoxGeometry(1.0, 2.0, 0.08, 3, 0.03), std(0xf5f5f5, { roughness: 0.25, metalness: 0.2 }), 0.5, 1.0, 0, door);
mesh(new THREE.BoxGeometry(0.04, 0.6, 0.05), M.steel, 0.9, 1.2, 0.06, door);
const bag = group(0.6, 0.89, 0.25, kitchen);
mesh(new THREE.BoxGeometry(0.42, 0.5, 0.28), std(0xb8875a, { roughness: 0.95, side: THREE.DoubleSide }), 0, 0.25, 0, bag);
const kitItems = group(0, 0.89, 0, kitchen);
const bundle = group(-0.25, 0, 0.45, kitItems);
for (let i = 0; i < 7; i++) { const c = makeCandle([0xe85d75, 0xf4c542, 0x8fd3c7, 0xb48ee0][i % 4], 0.22 + (i % 3) * 0.05); c.position.set((i % 4) * 0.15 - 0.2, 0, Math.floor(i / 4) * 0.15); c.userData.flame.visible = false; bundle.add(c); }
const kCereal = makeCereal(); kCereal.position.set(0.15, 0.24, 0.35); kCereal.rotation.y = -0.3; kitItems.add(kCereal);
const kSausage = makeSausage(); kSausage.position.set(0.55, 0.06, 0.55); kSausage.scale.setScalar(1.4); kitItems.add(kSausage);

// ---------------------------------------------------------------- shots
let TL = null;
const sp = (p) => V(p.x + S.x, p.y, p.z + S.z);
const ks = (x, y, z) => V(K.x + x, y, K.z + z);
const st = (x, y, z) => V(S.x + x, y, S.z + z);
const SH = {
  hook: [[0, { L: "day", c: LOT, from: [V(6.0, 1.7, -8.6), V(6.0, 1.55, -11.5)], to: [V(6.0, 1.72, -9.0), V(6.0, 1.55, -11.5)], fov: 34 }],
         [0.55, { L: "day", c: LOT, from: [V(0, 2.0, 14), V(0, 5.5, -14)], to: [V(0, 2.4, 10), V(0, 5.8, -14)], fov: 44 }]],
  hook2: [[0, { L: "day", c: LOT, from: [V(6.0, 1.78, -9.6), V(6.0, 1.62, -11.5)], to: [V(6.0, 1.78, -9.9), V(6.0, 1.62, -11.5)], fov: 34 }],
          [0.62, { L: "void", c: VOID, from: [V(400, 1.6, 3.4), V(400, 1.45, 0)], to: [V(400, 1.5, 2.6), V(400, 1.45, 0)], fov: 34 }]],
  park: [[0, { L: "day", c: LOT, from: [V(-22, 14, 22), V(0, 0, 3)], to: [V(-14, 13, 22), V(2, 0, 3)], fov: 42 }],
         [0.45, { L: "day", c: LOT, from: [V(-18, 1.4, 4.5), V(10, 1.0, 4.5)], to: [V(-6, 1.4, 4.5), V(14, 1.0, 4.5)], fov: 42 }]],
  park2: [[0, { L: "day", c: LOT, from: [V(3, 9, 9), V(3, 0, 0)], to: [V(3, 6, 6), V(3, 0, 0)], fov: 40 }],
          [0.4, { L: "day", c: LOT, from: [V(4.6, 0.5, 2.6), V(3, 0.7, 0)], to: [V(4.2, 0.45, 2.0), V(3, 0.7, 0)], fov: 38 }]],
  cart: [[0, { L: "day", c: LOT, from: [V(6.5, 1.8, -6.5), V(9.5, 1.0, -11)], to: [V(7.0, 1.7, -7.5), V(9.5, 1.0, -11)], fov: 40 }],
         [0.5, { L: "day", c: LOT, from: [V(8.45, 0.24, -8.1), V(7.88, 0.07, -8.95)], to: [V(8.35, 0.22, -8.25), V(7.88, 0.07, -8.95)], fov: 34 }]],
  cart2: [[0, { L: "day", c: LOT, from: [V(6.0, 1.7, -4.0), V(6.0, 1.3, -8)], to: [V(6.0, 1.7, -4.5), V(6.0, 1.3, -8)], fov: 38 }],
          [0.55, { L: "day", c: LOT, from: [V(6.0, 1.85, -6.0), V(6.0, 1.8, -8.4)], to: [V(6.0, 1.85, -6.3), V(6.0, 1.8, -8.4)], fov: 30 }]],
  moved: [[0, { L: "store", c: S, from: [st(0, 1.7, 22), st(0, 1.5, 10)], to: [st(0, 1.7, 20), st(0, 1.6, 10)], fov: 46 }],
          [0.45, { L: "store", c: S, from: [st(1.5, 1.85, 16.5), st(0, 1.8, 14.5)], to: [st(1.3, 1.85, 16.2), st(0, 1.8, 14.5)], fov: 32 }],
          [0.75, { L: "store", c: S, from: [st(0, 2.4, -12), st(0, 3.2, -21)], to: [st(0, 2.6, -14), st(0, 3.6, -21)], fov: 44 }]],
  candles: [[0, { L: "store", c: S, from: [st(-1.2, 2.0, -18.5), st(0.5, 1.8, -21)], to: [st(-0.9, 1.9, -19.2), st(0.5, 1.8, -21)], fov: 40 }],
            [0.5, { L: "store", c: S, from: [st(0, 1.9, -16.0), st(0, 1.7, -18.6)], to: [st(0, 1.9, -16.4), st(0, 1.7, -18.6)], fov: 36 }]],
  aisle: [[0, { L: "store", c: S, from: [st(0, 5.5, 4.5), st(0, 3.8, 3.4)], to: [st(0, 4.6, 6.0), st(0, 4.0, 3.4)], fov: 40 }],
          [0.3, { L: "store", c: S, from: [st(0, 1.7, 4.5), st(0, 1.2, -6)], to: [st(0, 1.7, 1.2), st(0, 1.2, -6)], fov: 42 }],
          [0.7, { L: "store", c: S, from: [st(0.9, 1.9, -3.9), st(0, 1.75, -6)], to: [st(0.8, 1.85, -4.2), st(0, 1.75, -6)], fov: 32 }]],
  excuse: [[0, { L: "store", c: S, from: [st(0.35, 1.85, -5.1), st(0, 1.82, -3.4)], to: [st(0.3, 1.85, -4.8), st(0, 1.82, -3.4)], fov: 32 }]],
  flip: [[0, { L: "store", c: S, from: [st(1.0, 1.8, -3.7), st(0.05, 1.55, -6.0)], to: [st(0.9, 1.78, -3.95), st(0.05, 1.55, -6.0)], fov: 36 }],
         [0.55, { L: "store", c: S, from: [st(-0.8, 1.6, -1.2), st(0, 1.6, -3.4)], to: [st(-0.6, 1.6, -1.6), st(0, 1.6, -3.4)], fov: 38 }]],
  sample: [[0, { L: "store", c: S, from: [st(6.3, 1.95, 11.0), st(8.2, 1.3, 7.7)], to: [st(6.6, 1.9, 10.6), st(8.2, 1.3, 7.7)], fov: 40 }],
           [0.55, { L: "store", c: S, from: [st(8.8, 1.45, 9.6), st(8.1, 1.2, 8.5)], to: [st(8.7, 1.4, 9.4), st(8.1, 1.2, 8.5)], fov: 34 }]],
  sample2: [[0, { L: "store", c: S, from: [st(8.7, 1.85, 11.2), st(8.7, 1.8, 9.2)], to: [st(8.7, 1.85, 10.9), st(8.7, 1.8, 9.2)], fov: 30 }]],
  checkout: [[0, { L: "store", c: S, from: [st(-2, 6.5, 26), st(0, 1, 15)], to: [st(2, 6.0, 25), st(0, 1, 15)], fov: 46 }],
             [0.4, { L: "store", c: S, from: [st(-14, 1.6, 21), st(-2, 2.3, 17.5)], to: [st(-9, 1.6, 21), st(-2, 2.3, 17.5)], fov: 40 }],
             [0.7, { L: "store", c: S, from: [st(-1.5, 2.6, 21.5), st(-2.5, 1.0, 9)], to: [st(-1.3, 2.4, 20.5), st(-2.6, 1.0, 9)], fov: 40 }]],
  coins: [[0, { L: "store", c: S, from: [st(-0.5, 1.75, 17.9), st(-2.7, 1.3, 16.5)], to: [st(-0.6, 1.7, 17.6), st(-2.7, 1.3, 16.5)], fov: 38 }],
          [0.45, { L: "store", c: S, from: [st(-1.75, 1.6, 17.3), st(-2.0, 0.93, 16.55)], to: [st(-1.8, 1.5, 17.15), st(-2.0, 0.93, 16.55)], fov: 34 }]],
  self: [[0, { L: "store", c: S, from: [st(10.5, 2.0, 16.5), st(14.5, 1.2, 12)], to: [st(11.5, 1.9, 16.0), st(14.8, 1.2, 12)], fov: 40 }]],
  robot: [[0, { L: "store", c: S, from: [st(15.5, 1.85, 13.25), st(15.0, 1.62, 11.92)], to: [st(15.42, 1.8, 13.05), st(15.0, 1.62, 11.92)], fov: 34 }]],
  scream: [[0, { L: "store", c: S, from: [st(14.05, 1.85, 11.75), st(14.73, 1.82, 12.75)], to: [st(14.15, 1.85, 11.9), st(14.73, 1.82, 12.75)], fov: 34 }]],
  employee: [[0, { L: "store", c: S, from: [st(12.0, 1.8, 15.5), st(15, 1.4, 12.5)], to: [st(12.4, 1.75, 15.2), st(15, 1.4, 12.5)], fov: 40 }],
             [0.6, { L: "store", c: S, from: [st(15.4, 1.78, 12.9), st(15.0, 1.62, 11.9)], to: [st(15.3, 1.72, 12.7), st(15.0, 1.62, 11.9)], fov: 34 }]],
  legend: [[0, { L: "store", c: S, from: [st(14.3, 1.85, 13.95), st(14.73, 1.82, 12.75)], to: [st(14.38, 1.85, 13.75), st(14.73, 1.82, 12.75)], fov: 32 }]],
  home: [[0, { L: "kitchen", c: K, from: [ks(3.5, 2.0, 4.5), ks(0.3, 1.0, 0.3)], to: [ks(3.0, 1.9, 3.9), ks(0.3, 1.0, 0.3)], fov: 42 }]],
  bag: [[0, { L: "kitchen", c: K, from: [ks(-0.6, 1.5, 1.6), ks(-0.25, 0.95, 0.5)], to: [ks(-0.2, 1.45, 1.6), ks(0.1, 0.95, 0.5)], fov: 36 }],
        [0.4, { L: "kitchen", c: K, from: [ks(0.2, 1.45, 1.4), ks(0.15, 1.05, 0.35)], to: [ks(0.35, 1.4, 1.35), ks(0.2, 1.05, 0.35)], fov: 36 }],
        [0.72, { L: "kitchen", c: K, from: [ks(0.75, 1.15, 1.05), ks(0.55, 0.96, 0.55)], to: [ks(0.7, 1.1, 0.95), ks(0.55, 0.96, 0.55)], fov: 30 }]],
  nomilk: [[0, { L: "kitchen", c: K, from: [ks(-1.0, 1.65, 0.7), ks(-3.2, 1.1, -1.9)], to: [ks(-1.15, 1.6, 0.45), ks(-3.2, 1.1, -1.9)], fov: 44 }],
           [0.45, { L: "kitchen", c: K, from: [ks(-2.7, 1.85, 0.5), ks(-3.2, 1.75, -0.95)], to: [ks(-2.75, 1.85, 0.3), ks(-3.2, 1.75, -0.95)], fov: 36 }]],
  cta: [[0, { L: "kitchen", c: K, from: [ks(0.0, 1.85, 3.0), ks(0, 1.75, 1.2)], to: [ks(0.0, 1.85, 2.7), ks(0, 1.75, 1.2)], fov: 34 }]],
};

function lineAt(t) {
  let idx = 0; TL.lines.forEach((l, i) => { if (t >= l.start - 0.06) idx = i; });
  const l = TL.lines[idx]; const end = idx + 1 < TL.lines.length ? TL.lines[idx + 1].start - 0.06 : TL.duration;
  return { l, idx, st: l.start - 0.06, end };
}
const envAt = t => { if (!TL.env) return 0; const i = Math.floor(t * 30); return TL.env[Math.min(TL.env.length - 1, Math.max(0, i))] || 0; };
function wordIdx(l, t) { let k = -1; l.words.forEach((w, i) => { if (t >= w.s - 0.02) k = i; }); return k; }

function place(p, x, y, z, ry) { p.position.set(x, y, z); p.rotation.y = ry; p.visible = true; }
let shakeAmt = 0;
function setupScene(key, lt, k, t, env, l) {
  const talk = l.int !== "robot" ? env : 0;
  const mood = l.int === "max" || l.int === "scream" ? 1 : 0.8;
  // defaults
  hero.visible = false; rest(hero); setFace(hero, mood, talk * 0.9, 0);
  heroCart.visible = false; handSausage.visible = false; shakeAmt = 0;
  coins.forEach(c => (c.visible = false)); kioskLight.intensity = 0; drawKiosk("scan", false);
  employee.visible = false; door.rotation.y = 0; fridgeInside.intensity = 0; candleGlow.intensity = 0;
  lonelyCart.position.set(EMPTY[0] + 0.3, 0, EMPTY[1] + 0.4); lonelyCart.rotation.y = 0.6;
  cgBox.position.set(0, 1.42, 0.32); cgBox.rotation.set(-0.3, 0, 0);
  arm(cerealGuy, 0, 1.1, 0.1, 1.0); arm(cerealGuy, 1, 1.1, -0.1, 1.0); setFace(cerealGuy, 0, 0, 0); cerealGuy.userData.head.rotation.x = 0.25;
  rest(sampleLady); setFace(sampleLady, 0, 0.15, 0); rest(coinLady); setFace(coinLady, 0, 0, 0);
  if (LIGHTS[SH[key][0][1].L] && SH[key][0][1].L === "store") { candleGlow.intensity = 3; const fl = candleWall.userData.flames; fl.material.color.setHSL(0.09, 1, 0.55 + 0.05 * Math.sin(t * 40)); }
  shoppers.forEach((p, i) => { walk(p, t + i, 0.3, 5); });
  queue.forEach((p, i) => { rest(p); setFace(p, 0.2, 0, 0); p.userData.head.rotation.y = 0.2 * Math.sin(t * 0.7 + i); });
  if (l.int === "scream" || l.int === "max") shakeAmt = 0.015 + 0.03 * env * (l.int === "max" ? 1.8 : 1);

  if (key === "hook" || key === "hook2") {
    place(hero, 6, 0, -11.5, 0); arm(hero, 1, 0.3, 0.3, 1.6);
    if (key === "hook2") { const w = wordIdx(l, t); arm(hero, 1, 1.9, 0.2, 0.6); if (w >= 2) rage(hero, t, 1); }
    lonelyCart.position.set(EMPTY[0] + 0.3, 0, EMPTY[1] + 0.4);
    shrineMilk.rotation.y = t * 0.8; spot.intensity = 0;
  }
  if (key === "hook2" && k > 0.62) { spot.position.set(VOID.x, 8, 1); spot.target.position.set(VOID.x, 1, 0); spot.intensity = 120; shrineMilk.position.y = 1.02 + 0.06 * Math.sin(t * 2.5); }
  if (key === "park" || key === "park2") {
    const r = key === "park2" ? lt : 0;
    lonelyCart.position.set(EMPTY[0] + 0.3 + 0.25 * Math.sin(r * 1.3), 0, EMPTY[1] + 0.4 + 0.15 * Math.sin(r * 0.9)); lonelyCart.rotation.y = 0.6 + r * 0.35;
  }
  if (key === "cart" || key === "cart2") {
    heroCart.visible = true;
    const push = key === "cart2" ? lt : 0;
    const z = key === "cart" ? -9.4 + (k > 0.4 ? 0.3 * (k - 0.4) : 0) : -8.4 + push * 0.6;
    heroCart.position.set(7.6, 0, z); heroCart.rotation.y = 0;
    heroCart.userData.wheels.forEach((w, i) => { w.rotation.y = i === 3 ? Math.sin(t * 38) * 0.9 : 0; w.position.y = 0.06 + (i === 3 ? 0.012 * Math.abs(Math.sin(t * 38)) : 0); });
    place(hero, 7.6, 0, z - 0.95, 0);
    arm(hero, 0, 1.25, 0.05, 0.4); arm(hero, 1, 1.25, -0.05, 0.4);
    if (key === "cart2") { walk(hero, t, 0.35, 8); arm(hero, 0, 1.2, 0.05, 0.4); arm(hero, 1, 1.2, -0.05, 0.4); heroCart.position.x = 6.0; hero.position.x = 6.0; heroCart.rotation.y = 0.06 * Math.sin(t * 9); }
    if (key === "cart" && k < 0.5) { heroCart.position.set(9.6, 0, -11); place(hero, 8.4, 0, -10.0, 1.6); arm(hero, 1, 1.4, 0.05, 0.3); heroCart.rotation.y = Math.PI / 2; }
  }
  if (key === "moved" || key === "candles") {
    const sub = key === "moved" ? k : 1;
    if (key === "moved") { place(hero, S.x, 0, S.z + lerp(16, 14.5, clamp(lt / 1.6)), Math.PI); walk(hero, t, clamp(1 - lt / 1.6) * 0.4, 7);
      if (lt > 1.6) { hero.rotation.y = Math.PI; hero.userData.head.rotation.y = 0.5 * Math.sin(t * 2.2); setFace(hero, -0.6, talk * 0.8, Math.sin(t * 2.2)); }
      if (sub >= 0.45 && sub < 0.75) { hero.rotation.y = 0; setFace(hero, -0.8, talk * 0.8, 0.8 * Math.sin(t * 3)); hero.userData.head.rotation.y = 0.3 * Math.sin(t * 3); } }
    if (key === "candles") { place(hero, S.x, 0, S.z - 18.6, Math.PI); if (k > 0.5) { hero.rotation.y = 0; rage(hero, t); } }
  }
  if (["aisle", "excuse", "flip"].includes(key)) {
    place(hero, S.x, 0, S.z - 3.4, Math.PI);
    if (key === "aisle" && k > 0.3 && k < 0.7) { hero.position.z = S.z + lerp(4.5, 1.6, (k - 0.3) / 0.4) - 1.4; walk(hero, t, 0.35, 7); hero.visible = false; }
    if (key === "excuse") { hero.rotation.y = Math.PI; arm(hero, 0, 0.9, 0.3, 1.2); arm(hero, 1, 0.9, -0.3, 1.2); if (wordIdx(l, t) >= 2) rage(hero, t, 0.9); }
    if (key === "flip") {
      const flipK = easeOut((lt - 0.6) / 0.5); cgBox.rotation.set(-0.3, flipK * Math.PI, 0);
      if (k > 0.55) { hero.rotation.y = 0; rage(hero, t); }
      if (k > 0.55) setFace(hero, 1, talk, 0);
    }
  }
  if (key === "sample" || key === "sample2") {
    place(hero, S.x + 8.7, 0, S.z + 9.2, Math.PI);
    const reach = key === "sample" ? easeOut((lt - 1.0) / 0.8) : 1;
    arm(sampleLady, 1, reach * 1.4, -0.1, 0.3);
    const h = sampleLady.userData.arms[1].hand; h.updateWorldMatrix(true, false);
    const hp = new THREE.Vector3(); h.getWorldPosition(hp);
    handSausage.visible = true; handSausage.position.copy(hp).add(V(0, 0.05, 0)); handSausage.rotation.set(0, 0, 0);
    setFace(sampleLady, -0.3, 0.2, 0);
    if (key === "sample2") {
      hero.rotation.y = 0; hero.position.z = S.z + 9.2;
      const w = wordIdx(l, t);
      handSausage.visible = false;
      if (w <= 2) setFace(hero, -1, talk * 0.7, 0); else setFace(hero, 1, talk, 0);
      if (w >= 9) { arm(hero, 1, 1.4, 0.0, 0.3); }
    }
  }
  if (key === "checkout") { /* queue visible by default */ }
  if (key === "coins") {
    arm(coinLady, 1, 1.0, 0.0, 0.9); arm(coinLady, 0, 0.6, 0.0, 1.3);
    const n = Math.min(coins.length, Math.floor(lt / 0.32));
    for (let i = 0; i < n; i++) { const c = coins[i]; c.visible = true; c.position.set(OPEN.x - 0.2 + (i % 6) * 0.075, 0.94 + Math.floor(i / 18) * 0.009, OPEN.z + 0.45 + Math.floor((i % 18) / 6) * 0.08); }
    setFace(cashier, 0.6, 0, 0);
  }
  if (["self", "robot", "scream", "employee", "legend"].includes(key)) {
    place(hero, S.x + 14.73, 0, S.z + 12.75 - (key === "self" ? lerp(-3.5, 0, easeOut(lt / 1.2)) : 0), Math.PI - 0.35);
    if (key === "self") walk(hero, t, clamp(1 - lt / 1.2) * 0.4, 7);
    if (key === "robot") { drawKiosk("error", Math.floor(t * 4) % 2 === 0); kioskLight.intensity = 3 + 2 * (Math.floor(t * 4) % 2); }
    if (key === "scream") { hero.rotation.y = -2.58; rage(hero, t, 1); drawKiosk("error", Math.floor(t * 4) % 2 === 0); kioskLight.intensity = 3; }
    if (key === "employee") {
      drawKiosk(k > 0.45 ? "ok" : "error", Math.floor(t * 4) % 2 === 0); kioskLight.intensity = k > 0.45 ? 0 : 3;
      const ex = k < 0.3 ? lerp(10.5, 14.0, k / 0.3) : k < 0.45 ? 14.0 : lerp(14.0, 9.5, (k - 0.45) / 0.55);
      place(employee, ex, 0, 12.2, k < 0.3 ? Math.PI / 2 : k < 0.45 ? Math.PI - 0.6 : -Math.PI / 2);
      if (k < 0.3 || k > 0.45) walk(employee, t, 0.35, 7); else { rest(employee); arm(employee, 0, 1.3, 0.0, 0.3); }
      setFace(employee, 0, 0, 0);
      hero.rotation.y = Math.PI + 0.35 - 0.5;
      setFace(hero, k > 0.45 ? -0.7 : 1, talk * 0.8, k > 0.45 ? -1 : 0.6);
    }
    if (key === "legend") { hero.rotation.y = -0.36; drawKiosk("ok", false); const w = wordIdx(l, t); setFace(hero, w === 1 ? 1 : 0.4, talk, 0); }
  }
  if (["home", "bag", "nomilk", "cta"].includes(key)) {
    lamp.position.set(K.x + 0.3, 2.6, K.z + 0.3); lamp.intensity = 9;
    place(hero, K.x + 0.3, 0, K.z + 1.3, Math.PI);
    if (key === "home") { const e = easeOut(lt / 1.6); hero.position.set(K.x + lerp(2.6, 0.6, e), 0, K.z + lerp(2.6, 1.2, e)); hero.rotation.y = Math.PI + 0.7 * (1 - e); walk(hero, t, (1 - e) * 0.4, 7); if (e > 0.95) arm(hero, 1, 1.0, 0.0, 0.5); }
    if (key === "bag") { hero.visible = false; }
    if (key === "nomilk") {
      const o = easeOut(lt / 0.7); door.rotation.y = -o * 1.9; fridgeInside.intensity = 3 * o;
      place(hero, K.x - 3.2, 0, K.z - 0.95, Math.PI);
      if (k > 0.45) { hero.rotation.y = 0.33; rage(hero, t, 1); }
    }
    if (key === "cta") { hero.position.set(K.x, 0, K.z + 1.2); hero.rotation.y = 0; arm(hero, 1, 1.5, -0.15, 0.1); }
  }
}

const capEl = document.getElementById("cap");
function setCaption(t) {
  const { l, idx } = lineAt(t);
  let w = null, ws = 0;
  for (const ln of [TL.lines[idx - 1], l].filter(Boolean)) for (let i = 0; i < ln.words.length; i++) { const x = ln.words[i]; if (t >= x.s - 0.02) { const nx = ln.words[i + 1]; const until = nx ? nx.s : x.e + 0.35; if (t < until) { w = x; ws = x.s; } } }
  if (!w) { capEl.textContent = ""; return; }
  capEl.textContent = w.w; capEl.className = w.y ? "y" : "";
  const p = clamp((t - ws) / 0.09); const sc = 0.72 + 0.28 * easeOut(p) + 0.06 * Math.sin(p * Math.PI);
  capEl.style.transform = `scale(${sc.toFixed(3)})`;
}

window.setup = async (timeline) => { TL = timeline; await document.fonts.load("132px Lucky"); await document.fonts.ready;
  return true; };
window.renderAt = (t) => {
  const { l, st: s0, end } = lineAt(t);
  const shots = SH[l.key];
  const frac = clamp((t - s0) / Math.max(0.01, end - s0));
  let si = 0; shots.forEach(([f], i) => { if (frac >= f) si = i; });
  const f0 = shots[si][0], f1 = si + 1 < shots.length ? shots[si + 1][0] : 1;
  const kk = ease((frac - f0) / Math.max(0.001, f1 - f0));
  const shot = shots[si][1];
  applyLight(shot.L, shot.c);
  const env = envAt(t);
  setupScene(l.key, t - s0, frac, t, env, l);
  const pos = shot.from[0].clone().lerp(shot.to[0], kk), look = shot.from[1].clone().lerp(shot.to[1], kk);
  pos.x += 0.01 * Math.sin(t * 1.7); pos.y += 0.008 * Math.sin(t * 2.3);
  if (shakeAmt) { pos.x += shakeAmt * Math.sin(t * 71); pos.y += shakeAmt * Math.sin(t * 53 + 1); }
  camera.position.copy(pos); camera.fov = shot.fov; camera.updateProjectionMatrix(); camera.lookAt(look);
  renderer.render(scene, camera);
  setCaption(t);
  return true;
};
window.ready = true;
