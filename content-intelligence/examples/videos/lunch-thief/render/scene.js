import * as THREE from "three";
import { RoomEnvironment } from "three/addons/environments/RoomEnvironment.js";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
await Promise.all([document.fonts.load("100px Lucky"), document.fonts.load("600 56px Oswald")]);

const W = 1080, H = 1920;
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
renderer.toneMapping = THREE.ACESFilmicToneMapping;
document.getElementById("wrap").prepend(renderer.domElement);
const scene = new THREE.Scene();
scene.environment = new THREE.PMREMGenerator(renderer).fromScene(new RoomEnvironment(), 0.04).texture;
const camera = new THREE.PerspectiveCamera(40, W / H, 0.03, 200);

// ------------------------------------------------------------ helpers
const rand = (() => { let s = 4242; return () => (s = (s * 16807) % 2147483647) / 2147483647; })();
const lerp = (a, b, x) => a + (b - a) * x, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); }, easeOut = x => 1 - Math.pow(1 - clamp(x), 3);
const back = x => { x = clamp(x); return 1 + 2.7 * Math.pow(x - 1, 3) + 1.7 * Math.pow(x - 1, 2); };
const V = (x, y, z) => new THREE.Vector3(x, y, z);
const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.6, ...o });
const glow = (color, o = {}) => new THREE.MeshBasicMaterial({ color, toneMapped: false, ...o });
function mesh(geo, mat, x, y, z, parent = scene, shadow = true) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = shadow; m.receiveShadow = true; parent.add(m); return m; }
const box = (w, h, d, mat, x, y, z, p, s) => mesh(new THREE.BoxGeometry(w, h, d), mat, x, y, z, p, s);
const rbox = (w, h, d, r, mat, x, y, z, p, s) => mesh(new RoundedBoxGeometry(w, h, d, 3, r), mat, x, y, z, p, s);
const cyl = (a, b, h, mat, x, y, z, p, s, n = 24) => mesh(new THREE.CylinderGeometry(a, b, h, n), mat, x, y, z, p, s);
const group = (x, y, z, p = scene) => { const g = new THREE.Group(); g.position.set(x, y, z); p.add(g); return g; };
function ctex(w, h, draw, rep) { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } return t; }
function label(w, h, bg, fg, lines, size, extra) { return ctex(w, h, g => { g.fillStyle = bg; g.fillRect(0, 0, w, h); g.fillStyle = fg; g.textAlign = "center"; g.textBaseline = "middle"; g.font = `${size}px Lucky`;
  lines.forEach((l, i) => g.fillText(l, w / 2, h / 2 + (i - (lines.length - 1) / 2) * size * 1.08 + size * 0.07)); extra && extra(g); }); }
const plane = (w, h, tex, x, y, z, p, o = {}) => mesh(new THREE.PlaneGeometry(w, h), std(0xffffff, { map: tex, roughness: 0.8, ...o }), x, y, z, p, false);

// ------------------------------------------------------------ lights
const hemi = new THREE.HemisphereLight(0xffffff, 0x888888, 1); scene.add(hemi);
const key = new THREE.DirectionalLight(0xffffff, 2); key.castShadow = true; key.shadow.mapSize.set(2048, 2048);
Object.assign(key.shadow.camera, { left: -6, right: 6, top: 6, bottom: -6, near: 1, far: 40 }); key.shadow.bias = -0.0005; key.shadow.normalBias = 0.02; key.shadow.radius = 5;
scene.add(key, key.target);
const fill = new THREE.PointLight(0xffffff, 0, 12, 1.6); scene.add(fill);
const LIGHT = {
  morning: { bg: 0x22303a, key: [0xffd9a8, 2.6, [4, 6, 5]], hemi: [0xcfe0ff, 0x8a6a50, 0.75], env: 0.35, exp: 1.0 },
  noon:    { bg: 0x22303a, key: [0xfff4e2, 2.5, [-3, 7, 5]], hemi: [0xdfeaff, 0x8a7a66, 0.85], env: 0.4, exp: 1.0 },
  dread:   { bg: 0x10161c, key: [0xb8d2ff, 1.5, [-3, 7, 4]], hemi: [0xa8c4e6, 0x4a4048, 0.75], env: 0.22, exp: 1.0 },
  feed:    { bg: 0x000000, key: [0xffffff, 0.0, [0, 5, 5]], hemi: [0xbfe8d8, 0x406058, 0.5], env: 0.25, exp: 1.0 },
  heaven:  { bg: 0x2a1c4a, key: [0xfff0c8, 3.2, [2, 7, 5]], hemi: [0xffe6b8, 0x5a3a8a, 0.9], env: 0.5, exp: 1.05 },
};
function light(name, c) { const L = LIGHT[name]; scene.background = new THREE.Color(L.bg); key.color.setHex(L.key[0]); key.intensity = L.key[1];
  key.position.set(c.x + L.key[2][0], L.key[2][1], c.z + L.key[2][2]); key.target.position.copy(c); hemi.color.setHex(L.hemi[0]); hemi.groundColor.setHex(L.hemi[1]); hemi.intensity = L.hemi[2];
  scene.environmentIntensity = L.env; renderer.toneMappingExposure = L.exp; fill.intensity = 0; }

// ------------------------------------------------------------ people
const DARK = std(0x141414, { roughness: 0.35 }), WHITE = std(0xffffff, { roughness: 0.3 }), MOUTH = std(0x4a0f14, { roughness: 0.8 }), TEETH = std(0xfffdf5, { roughness: 0.4 });
const RED = new THREE.Color(0xe2483a);
function person(o) {
  const g = new THREE.Group(), skinC = new THREE.Color(o.skin), skin = std(o.skin, { roughness: 0.5 }), shirt = std(o.shirt, { roughness: 0.85 }), pants = std(o.pants ?? 0x2f3547, { roughness: 0.9 }), shoe = std(o.shoe ?? 0x2a1a12, { roughness: 0.4 });
  const wd = o.wide ?? 1, legs = [], arms = [];
  for (const s of [-1, 1]) { const hip = group(s * 0.13 * wd, 0.88, 0, g); mesh(new THREE.CapsuleGeometry(0.105 * wd, 0.58, 6, 14), pants, 0, -0.42, 0, hip); rbox(0.2, 0.13, 0.33, 0.055, shoe, 0, -0.82, 0.05, hip); legs.push(hip); }
  const torso = group(0, 0, 0, g);
  mesh(new THREE.CapsuleGeometry(0.26, 0.4, 10, 24), shirt, 0, 1.2, 0, torso).scale.set(wd, 1, 0.72 * (wd > 1 ? 1.15 : 1));
  const dz = wd > 1 ? 0.215 : 0.187;
  if (o.tie) { const t = std(o.tie, { roughness: 0.6 }); const a = box(0.075, 0.36, 0.02, t, 0.012, 1.22, dz, torso); a.rotation.z = 0.06; rbox(0.075, 0.06, 0.04, 0.015, t, 0, 1.42, dz - 0.02, torso); }
  if (o.lanyard) { for (const s of [-1, 1]) { const l = box(0.018, 0.3, 0.012, std(0x2a6fdb), s * 0.055, 1.33, dz, torso); l.rotation.z = -s * 0.33; } rbox(0.1, 0.13, 0.015, 0.01, WHITE, 0, 1.12, dz + 0.01, torso); }
  for (const s of [-1, 1]) { const sh = group(s * 0.31 * wd, 1.44, 0, g); mesh(new THREE.SphereGeometry(0.098, 18, 14), shirt, 0, 0, 0, sh); mesh(new THREE.CapsuleGeometry(0.083, 0.26, 6, 14), shirt, 0, -0.17, 0, sh);
    const el = group(0, -0.36, 0, sh); mesh(new THREE.SphereGeometry(0.078, 16, 12), o.rolled ? shirt : shirt, 0, 0, 0, el); mesh(new THREE.CapsuleGeometry(0.066, 0.24, 6, 14), o.rolled ? skin : shirt, 0, -0.14, 0, el); mesh(new THREE.SphereGeometry(0.086, 18, 14), skin, 0, -0.33, 0, el); arms.push({ sh, el }); }
  cyl(0.085, 0.095, 0.14, skin, 0, 1.58, 0, g);
  const head = group(0, 1.62, 0, g), hd = group(0, 0.21, 0, head);
  mesh(new THREE.SphereGeometry(0.24, 40, 30), skin, 0, 0, 0, hd).scale.set(o.thin ? 0.86 : 0.97, 1.08, 0.95);
  for (const s of [-1, 1]) mesh(new THREE.SphereGeometry(0.055, 14, 12), skin, s * (o.thin ? 0.2 : 0.228), -0.02, 0, hd).scale.set(0.5, 1, 0.8);
  mesh(new THREE.SphereGeometry(0.045, 18, 14), skin, 0, -0.025, 0.23, hd).scale.set(0.9, 1.15, 1.2);
  const eyes = [], pup = [], brow = [], lids = [];
  for (const s of [-1, 1]) { const e = group(s * 0.085, 0.045, 0.187, hd); const w = mesh(new THREE.SphereGeometry(0.062, 20, 16), WHITE, 0, 0, 0, e, false); w.scale.set(0.86, 1.1, 0.6);
    pup.push(mesh(new THREE.SphereGeometry(0.03, 16, 12), DARK, 0, 0, 0.03, e, false)); pup[pup.length - 1].scale.set(0.9, 1.1, 0.5);
    const lid = mesh(new THREE.SphereGeometry(0.069, 20, 10, 0, Math.PI * 2, 0, Math.PI / 2), skin, 0, 0, 0, e, false); lid.scale.set(0.9, 1.1, 0.68); lids.push(lid); eyes.push(e);
    brow.push(rbox(0.125, 0.036, 0.045, 0.016, std(o.hair ?? 0x2a1d16, { roughness: 0.9 }), s * 0.088, 0.14, 0.2, hd, false)); }
  const mouth = group(0, -0.115, 0.195, hd); const mo = mesh(new THREE.SphereGeometry(0.062, 24, 16), MOUTH, 0, 0, 0, mouth, false); const te = rbox(0.075, 0.02, 0.02, 0.008, TEETH, 0, 0.03, 0.017, mouth, false);
  const arc = mesh(new THREE.TorusGeometry(0.06, 0.011, 8, 24, Math.PI), MOUTH, 0, -0.1, 0.224, hd, false);
  const hm = std(o.hair ?? 0x2a1d16, { roughness: 0.9 }); if (o.beard) mouth.position.z = 0.222;
  if (o.style === "messy") { mesh(new THREE.SphereGeometry(0.252, 30, 16, 0, 6.3, 0, Math.PI * 0.4), hm, 0, 0.03, -0.02, hd).rotation.x = -0.28; for (let i = 0; i < 9; i++) { const c = mesh(new THREE.ConeGeometry(0.05, 0.15, 8), hm, Math.sin(i * 2.1) * 0.13, 0.25 + (i % 3) * 0.012, 0.06 - (i % 4) * 0.055, hd); c.rotation.set(0.5 - (i % 3) * 0.5, 0, Math.sin(i * 3.3) * 0.7); } }
  if (o.style === "bob") { mesh(new THREE.SphereGeometry(0.27, 30, 18, 0, 6.3, 0, Math.PI * 0.42), hm, 0, 0.03, -0.02, hd).rotation.x = -0.25; rbox(0.52, 0.36, 0.22, 0.09, hm, 0, -0.06, -0.12, hd); }
  if (o.style === "part") { const h = mesh(new THREE.SphereGeometry(0.25, 30, 16, 0, 6.3, 0, Math.PI * 0.4), hm, 0, 0.035, -0.02, hd); h.scale.set(o.thin ? 0.9 : 1, 1.05, 1); h.rotation.x = -0.25; rbox(0.22, 0.07, 0.1, 0.03, hm, 0.03, 0.225, 0.09, hd).rotation.z = -0.2; }
  if (o.style === "curly") for (let i = 0; i < 34; i++) { const a = i * 2.4, r = Math.sqrt(i / 34) * 0.23; mesh(new THREE.SphereGeometry(0.068, 10, 8), hm, Math.cos(a) * r, 0.05 + Math.sqrt(Math.max(0, 0.052 - r * r * 0.75)), Math.sin(a) * r - 0.03, hd); }
  if (o.beard) { const b = mesh(new THREE.SphereGeometry(0.232, 30, 16, 0, 6.3, Math.PI * 0.62, Math.PI * 0.38), hm, 0, -0.022, 0.016, hd); b.scale.set(1.02, 1.12, 1); }
  if (o.stache) for (const s of [-1, 1]) { const m = mesh(new THREE.CapsuleGeometry(0.02, 0.055, 6, 10), hm, s * 0.042, -0.072, 0.222, hd, false); m.rotation.z = s * 1.2; }
  if (o.glasses) { for (const s of [-1, 1]) mesh(new THREE.TorusGeometry(0.073, 0.01, 8, 28), DARK, s * 0.088, 0.045, 0.232, hd, false); box(0.04, 0.012, 0.012, DARK, 0, 0.05, 0.236, hd, false); }
  g.userData = { legs, arms, head, hd, eyes, pup, brow, lids, mo, te, arc, mouth, skin, skinC, torso }; scene.add(g); g.visible = false; return g;
}
// mood 1 angry .. -1 shocked; open 0..1 mouth; o: look, lookY, lid (0 open, 1 shut), smile (1 smile, -1 frown), red
function face(p, mood, open, o = {}) { const u = p.userData;
  u.brow.forEach((b, i) => { const s = i ? 1 : -1; b.rotation.z = s * 0.45 * mood; b.position.y = 0.14 + (mood < 0 ? -mood * 0.045 : -mood * 0.034); b.position.z = 0.2 + Math.max(0, mood) * 0.02; b.position.x = s * (0.088 - Math.max(0, mood) * 0.008); });
  u.pup.forEach(q => { q.position.x = (o.look ?? 0) * 0.026; q.position.y = (o.lookY ?? 0) * 0.026; const k = mood < -0.5 ? 0.72 : 1; q.scale.set(0.9 * k, 1.1 * k, 0.5); });
  u.eyes.forEach(e => e.scale.setScalar(mood < -0.5 ? 1.2 : 1));
  const lid = o.lid ?? 0; u.lids.forEach(l => { l.visible = lid > 0.22; l.rotation.x = lerp(-0.75, 1.15, lid); });
  const useArc = o.smile && open < 0.12; u.arc.visible = !!useArc; if (useArc) { u.arc.rotation.z = o.smile > 0 ? Math.PI : 0; u.arc.position.y = o.smile > 0 ? -0.085 : -0.14; }
  u.mouth.visible = !useArc; const op = clamp(open); u.mo.scale.set(0.95 + 0.3 * op, 0.1 + 1.25 * op, 0.4); u.te.visible = op > 0.22; u.te.position.y = 0.062 * (0.1 + 1.25 * op) * 0.5; u.te.scale.y = clamp(op * 1.5, 0.3, 1); u.mouth.position.y = -0.115 - 0.025 * op; u.te.scale.x = 0.72 + 0.35 * op;
  u.skin.color.copy(u.skinC).lerp(RED, (o.red ?? 0) * 0.55);
}
const DOWN = V(0, -1, 0), _q = new THREE.Quaternion();
function reach(p, side, x, y, z, bend = 1) { // two-bone IK in the person's local space; side 0 = -x, 1 = +x
  const a = p.userData.arms[side], S = a.sh.position, d = V(x, y, z).sub(S), L1 = 0.36, L2 = 0.33; let D = d.length(); const mx = L1 + L2 - 0.005; if (D > mx) { d.multiplyScalar(mx / D); D = mx; } D = Math.max(D, 0.12);
  const dir = d.clone().normalize(), pole = V((side ? 1 : -1) * 0.55 * bend, -1, -0.25); pole.addScaledVector(dir, -pole.dot(dir)).normalize();
  const ca = clamp((L1 * L1 + D * D - L2 * L2) / (2 * L1 * D), -1, 1), E = dir.clone().multiplyScalar(L1 * ca).addScaledVector(pole, L1 * Math.sqrt(1 - ca * ca));
  a.sh.quaternion.setFromUnitVectors(DOWN, E.clone().normalize()); _q.setFromUnitVectors(DOWN, d.clone().sub(E).normalize()); a.el.quaternion.copy(a.sh.quaternion).invert().multiply(_q);
}
function rest(p) { for (const s of [0, 1]) reach(p, s, (s ? 1 : -1) * 0.38, 0.79, 0.06, 0.4); p.userData.legs.forEach(l => l.rotation.set(0, 0, 0)); p.userData.head.rotation.set(0, 0, 0); p.rotation.set(0, 0, 0); p.scale.set(1, 1, 1); }
function walk(p, t, a = 0.5, sp = 9) { const s = Math.sin(t * sp); p.userData.legs[0].rotation.x = s * a; p.userData.legs[1].rotation.x = -s * a; reach(p, 0, -0.37, 0.86, s * a * 0.6 + 0.05); reach(p, 1, 0.37, 0.86, -s * a * 0.6 + 0.05); p.position.y = Math.abs(Math.cos(t * sp)) * 0.035 * a * 2; }
function rage(p, t, k = 1) { const j = Math.sin(t * 47) * 0.025, j2 = Math.cos(t * 41) * 0.025; reach(p, 0, -0.44 + j, lerp(0.8, 1.86, k) + j2, 0.24, 1.6); reach(p, 1, 0.44 + j2, lerp(0.8, 1.86, k) + j, 0.24, 1.6); p.userData.head.rotation.z = Math.sin(t * 38) * 0.03 * k; p.userData.head.rotation.x = -0.08 * k; }
const put = (p, x, y, z, ry = 0) => { p.visible = true; p.position.set(x, y, z); p.rotation.set(0, ry, 0); };
const dave = person({ skin: 0xf0b58e, shirt: 0xf3f1ea, tie: 0xd63a2f, hair: 0x3a2417, style: "messy", stache: true, rolled: true, pants: 0x39425c });
const kevin = person({ skin: 0xf2cbb0, shirt: 0x3f9b57, hair: 0xb8763a, style: "part", glasses: true, thin: true, pants: 0x7a6a50 });
const linda = person({ skin: 0xd99a6c, shirt: 0xf26ca7, hair: 0x7a2318, style: "bob", rolled: true, pants: 0x3d2a5a });
const greg = person({ skin: 0xe8a47c, shirt: 0x6b8fc9, tie: 0xf0b429, hair: 0x1f1712, beard: true, wide: 1.22 });
const newguy = person({ skin: 0x8a5637, shirt: 0xf4b52e, hair: 0x17100c, style: "curly", lanyard: true });
const everyone = [dave, kevin, linda, greg, newguy];

// ------------------------------------------------------------ food & props
function sandwich(kind = 0) { const g = new THREE.Group(), mold = kind === 1, L = [];
  const bread = std(mold ? 0x9fb06a : 0xe2a85c, { roughness: 0.9 }), crumb = std(mold ? 0xb9c98a : 0xf7dfae, { roughness: 0.95 });
  const slice = y => { const s = group(0, y, 0, g); rbox(0.27, 0.034, 0.25, 0.016, bread, 0, 0, 0, s); rbox(0.25, 0.036, 0.23, 0.016, crumb, 0, 0, 0, s); return s; };
  L.push(slice(0.02)); const tk = group(0, 0.05, 0, g); for (let i = 0; i < 4; i++) { const m = rbox(0.25, 0.012, 0.22, 0.006, std(i % 2 ? 0xe9a58c : 0xdd8d76, { roughness: 0.6 }), 0.008 * (i % 2), i * 0.009, 0.006 * (i % 3), tk); m.rotation.y = i * 0.12 - 0.15; } L.push(tk);
  const ch = group(0, 0.092, 0, g); const c = rbox(0.24, 0.012, 0.24, 0.004, std(0xffb91f, { roughness: 0.45 }), 0, 0, 0, ch); c.rotation.y = 0.5; L.push(ch);
  const tm = group(0, 0.108, 0, g); for (const [x, z] of [[-0.06, 0.06], [0.06, 0.07], [0, -0.05]]) cyl(0.062, 0.062, 0.016, std(0xe33b2c, { roughness: 0.35 }), x, 0, z, tm); L.push(tm);
  const le = group(0, 0.126, 0, g); const lm = std(mold ? 0x4c5a2a : 0x62c23c, { roughness: 0.7 }); for (let i = 0; i < 12; i++) { const a = i / 12 * 6.283; const q = mesh(new THREE.SphereGeometry(0.05, 10, 8), lm, Math.cos(a) * 0.115, Math.sin(i * 2) * 0.006, Math.sin(a) * 0.105, le); q.scale.set(1, 0.22, 1); } cyl(0.11, 0.11, 0.012, lm, 0, 0, 0, le); L.push(le);
  L.push(slice(0.153)); g.userData.layers = L; g.userData.y = L.map(l => l.position.y);
  if (mold) for (let i = 0; i < 26; i++) { const f = mesh(new THREE.SphereGeometry(0.014 + rand() * 0.02, 8, 6), std([0x6f9a52, 0x8fb5a0, 0xdfe8d8][i % 3], { roughness: 1 }), (rand() - 0.5) * 0.25, 0.168 + rand() * 0.012, (rand() - 0.5) * 0.23, g); f.scale.y = 0.7; }
  cyl(0.19, 0.15, 0.014, std(0xf4f6fa, { roughness: 0.25 }), 0, -0.006, 0, g); return g; }
function flag(g, txt) { cyl(0.004, 0.004, 0.17, std(0xe8d3a0), 0, 0.24, 0.02, g, false, 6); const p = plane(0.2, 0.085, label(320, 136, "#ffffff", "#d62222", [txt], 104), 0.1, 0.29, 0.024, g, { side: THREE.DoubleSide }); return p; }
const TAPE = (w, s) => label(400, 110, "#fff6a8", "#1b1b1b", [w], s);
const kevTape = TAPE("KEVIN", 84), kevTape2 = label(400, 150, "#fff6a8", "#c21a1a", ["KEVIN'S!!"], 78);
function burrito() { const g = new THREE.Group(); const b = mesh(new THREE.CapsuleGeometry(0.062, 0.17, 10, 20), std(0xefc88a, { roughness: 0.85 }), 0, 0.05, 0, g); b.rotation.z = 0; const f = cyl(0.071, 0.066, 0.17, std(0xcfd4da, { roughness: 0.25, metalness: 0.75 }), 0, -0.035, 0, g); plane(0.12, 0.034, kevTape, 0, -0.035, 0.0735, g); return g; }
function pasta() { const g = new THREE.Group(); const c = rbox(0.3, 0.13, 0.22, 0.03, std(0x8fd3ff, { transparent: true, opacity: 0.45, roughness: 0.1 }), 0, 0, 0, g); const n = std(0xf6cf6a, { roughness: 0.6 }); for (let i = 0; i < 26; i++) { const t = mesh(new THREE.TorusGeometry(0.03 + rand() * 0.02, 0.008, 6, 14), n, (rand() - 0.5) * 0.2, 0.035 + rand() * 0.045, (rand() - 0.5) * 0.12, g); t.rotation.set(rand() * 3, rand() * 3, rand() * 3); } for (let i = 0; i < 5; i++) mesh(new THREE.SphereGeometry(0.024, 12, 10), std(0x8a3a1e), (rand() - 0.5) * 0.17, 0.085, (rand() - 0.5) * 0.1, g); plane(0.2, 0.055, kevTape, 0, -0.005, 0.1135, g); return g; }
function sushi() { const g = new THREE.Group(); rbox(0.4, 0.035, 0.22, 0.012, std(0x1c1c22, { roughness: 0.3 }), 0, 0, 0, g); for (let i = 0; i < 8; i++) { const x = -0.14 + (i % 4) * 0.093, z = i < 4 ? -0.045 : 0.045; cyl(0.036, 0.036, 0.05, std(0x16301f), x, 0.042, z, g); cyl(0.032, 0.032, 0.053, WHITE, x, 0.042, z, g); cyl(0.015, 0.015, 0.056, std(i % 2 ? 0xff7a4a : 0x7ccf4a), x, 0.042, z, g); } const l = plane(0.34, 0.1275, kevTape2, 0, -0.045, 0.118, g); l.rotation.x = -0.1; return g; }
function yogurt() { const g = new THREE.Group(); cyl(0.06, 0.045, 0.12, std(0xf7f7ff, { roughness: 0.3 }), 0, 0, 0, g); cyl(0.061, 0.058, 0.03, std(0xf26ca7), 0, 0.045, 0, g); const t = mesh(new THREE.CylinderGeometry(0.0565, 0.05, 0.052, 24, 1, true, -0.95, 1.9), std(0xffffff, { map: kevTape }), 0, -0.004, 0, g, false); t.scale.setScalar(1.04); const s = cyl(0.007, 0.007, 0.16, std(0xdddddd, { metalness: 0.8, roughness: 0.2 }), 0.02, 0.1, 0, g); s.rotation.z = -0.3; return g; }
function lunchbox() { const g = new THREE.Group(); const m = std(0x2f7fd1, { roughness: 0.4 }); box(0.36, 0.015, 0.24, m, 0, 0, 0, g); for (const s of [-1, 1]) { box(0.015, 0.11, 0.24, m, s * 0.175, 0.055, 0, g); box(0.36, 0.11, 0.015, m, 0, 0.055, s * 0.115, g); } const l = rbox(0.36, 0.24, 0.02, 0.008, m, 0, 0.2, -0.15, g); l.rotation.x = -0.35; plane(0.22, 0.06, kevTape, 0, 0.055, 0.124, g); return g; }
function note() { return plane(0.3, 0.3, label(420, 420, "#ffe95c", "#c21a1a", ["TOUCH MY", "LUNCH &", "WE FIGHT.", "- DAVE"], 80), 0, 0, 0, scene, { side: THREE.DoubleSide }); }
const cam3 = group(0, 0, 0); rbox(0.09, 0.075, 0.06, 0.015, DARK, 0, 0, 0, cam3); cyl(0.024, 0.024, 0.03, std(0x4a6a9a, { roughness: 0.05, metalness: 0.6 }), 0, 0, 0.035, cam3).rotation.x = Math.PI / 2; const camLed = mesh(new THREE.SphereGeometry(0.007, 8, 6), glow(0xff2020), 0.03, 0.024, 0.031, cam3, false);

// ------------------------------------------------------------ BREAK ROOM (one set, dressed as 3A or 3B)
const R = V(0, 0, 0), room = group(0, 0, 0);
{
  const chk = ctex(256, 256, g => { g.fillStyle = "#e9dcc0"; g.fillRect(0, 0, 256, 256); g.fillStyle = "#c96f4a"; g.fillRect(0, 0, 128, 128); g.fillRect(128, 128, 128, 128); }, [5, 5]);
  const fl = mesh(new THREE.PlaneGeometry(9, 9), std(0xffffff, { map: chk, roughness: 0.45 }), 0, 0, 1.5, room, false); fl.rotation.x = -Math.PI / 2;
  const wall = std(0x2b8c8c, { roughness: 0.95 }), wall2 = std(0x237474, { roughness: 0.95 }), trim = std(0xf3e6c8, { roughness: 0.7 });
  room.userData.back = box(9, 3.4, 0.1, wall, 0, 1.7, -2.55, room, false); box(0.1, 3.4, 9, wall2, -3.4, 1.7, 1.5, room, false); box(0.1, 3.4, 9, wall2, 3.9, 1.7, 1.5, room, false);
  box(9, 3.4, 0.1, wall, 0, 1.7, 4.6, room, false); box(9, 0.14, 0.04, trim, 0, 0.07, -2.48, room, false); box(9, 0.08, 9, std(0xe8e4da), 0, 3.4, 1.5, room, false);
  // counter, cabinets, machines
  box(3.1, 0.86, 0.65, std(0xe58f3c, { roughness: 0.6 }), 0.5, 0.43, -2.17, room); box(3.16, 0.06, 0.7, trim, 0.5, 0.89, -2.15, room);
  for (let i = 0; i < 4; i++) { box(0.72, 0.7, 0.02, std(0xf0a251, { roughness: 0.6 }), -0.66 + i * 0.775, 0.44, -1.835, room); box(0.16, 0.025, 0.03, std(0xdddddd, { metalness: 0.8, roughness: 0.25 }), -0.66 + i * 0.775, 0.72, -1.815, room); }
  box(2.3, 0.62, 0.36, std(0xe58f3c, { roughness: 0.6 }), 0.9, 2.42, -2.32, room); for (let i = 0; i < 3; i++) box(0.72, 0.56, 0.02, std(0xf0a251), 0.14 + i * 0.76, 2.42, -2.13, room);
  rbox(0.55, 0.34, 0.36, 0.03, std(0x2b2f3a, { roughness: 0.3 }), 0.0, 1.09, -2.2, room); box(0.36, 0.24, 0.01, std(0x0c1016, { roughness: 0.1 }), -0.06, 1.09, -2.015, room); 
  const cm = group(0.95, 0.92, -2.2, room); rbox(0.3, 0.42, 0.3, 0.03, std(0xc9302c, { roughness: 0.35 }), 0, 0.21, 0, cm); box(0.22, 0.17, 0.05, DARK, 0, 0.14, 0.14, cm); cyl(0.07, 0.06, 0.13, std(0x3a1d0e, { transparent: true, opacity: 0.85, roughness: 0.1 }), 0, 0.09, 0.17, cm);
  for (let i = 0; i < 4; i++) cyl(0.045, 0.04, 0.1, std([0xffd23f, 0x4fb0e8, 0xf26ca7, 0xffffff][i], { roughness: 0.3 }), 1.45 + i * 0.13, 0.97, -2.15, room);
  plane(0.62, 0.82, label(420, 560, "#f7efe0", "#e0632f", ["TEAM", "WORK!"], 120), 2.75, 1.95, -2.49, room);
}
const signs = { A: label(700, 220, "#ffffff", "#1b1b22", ["BREAK ROOM 3A"], 84), B: label(700, 220, "#ffffff", "#1b1b22", ["BREAK ROOM 3B"], 84) };
const sign = plane(0.95, 0.3, signs.A, -1.9, 2.72, -2.485, room), clockG = group(-0.62, 2.4, -2.48, room);
cyl(0.2, 0.2, 0.04, DARK, 0, 0, 0, clockG).rotation.x = Math.PI / 2; cyl(0.175, 0.175, 0.042, WHITE, 0, 0, 0.003, clockG, false).rotation.x = Math.PI / 2;
const hr = group(0, 0, 0.03, clockG), mn = group(0, 0, 0.033, clockG); box(0.018, 0.09, 0.004, DARK, 0, 0.045, 0, hr, false); box(0.012, 0.14, 0.004, DARK, 0, 0.07, 0, mn, false);
const plant = group(-2.95, 0, -1.9, room); cyl(0.19, 0.14, 0.36, std(0xf3e6c8), 0, 0.18, 0, plant); for (let i = 0; i < 14; i++) { const l = mesh(new THREE.SphereGeometry(0.13, 10, 8), std(i % 2 ? 0x3f9b46 : 0x57b956, { roughness: 0.8 }), Math.cos(i * 2.4) * 0.17, 0.6 + (i / 14) * 0.75, Math.sin(i * 2.4) * 0.17, plant); l.scale.set(0.55, 1.5, 0.55); l.rotation.z = Math.cos(i * 2.4) * -0.6; }
// fridge
const F = group(-1.9, 0, -2.05, room), fm = std(0xf5efe2, { roughness: 0.3 }), fin = std(0xbcd6e6, { roughness: 0.6 });
for (const s of [-1, 1]) { box(0.05, 2.08, 0.78, fm, s * 0.525, 1.05, 0, F); box(0.012, 1.95, 0.72, fin, s * 0.494, 1.06, 0.01, F, false); }
box(1.1, 0.06, 0.78, fm, 0, 2.1, 0, F); box(1.1, 0.12, 0.78, fm, 0, 0.06, 0, F); const fback = box(1.0, 1.96, 0.03, fin, 0, 1.08, -0.37, F, false);
for (const y of [0.52, 0.92, 1.32]) box(0.97, 0.018, 0.64, std(0xd3e8f7, { transparent: true, opacity: 0.75, roughness: 0.1 }), 0, y, 0.0, F, false);
const door = group(-0.55, 0, 0.41, F); rbox(1.1, 2.06, 0.08, 0.03, fm, 0.55, 1.08, 0.02, door); box(1.0, 1.94, 0.02, fin, 0.55, 1.08, -0.03, door, false); rbox(0.04, 0.62, 0.06, 0.015, std(0xc9ccd2, { metalness: 0.8, roughness: 0.25 }), 1.0, 1.3, 0.09, door);
for (const [x, y, c] of [[0.3, 1.7, 0xf26ca7], [0.62, 1.55, 0xffd23f], [0.42, 1.35, 0x4fb0e8]]) cyl(0.035, 0.035, 0.02, std(c), x, y, 0.065, door).rotation.x = Math.PI / 2;
const fl = new THREE.PointLight(0xeaf6ff, 0, 2.6, 1.3); fl.position.set(0, 1.95, 0.1); F.add(fl);
// standing fridge clutter
for (const [x, y, z, c, r, h] of [[-0.38, 0.13, -0.1, 0xd9362c, 0.045, 0.24], [0.36, 0.13, -0.15, 0xf2c230, 0.045, 0.22], [0.22, 0.53, -0.2, 0x4fae5a, 0.05, 0.2], [-0.3, 0.53, -0.2, 0xf2f2f2, 0.06, 0.24]]) { cyl(r, r, h, std(c, { roughness: 0.35 }), x, y + h / 2, z, F); cyl(r * 0.5, r * 0.5, 0.04, WHITE, x, y + h + 0.02, z, F); }
// Dave's five sandwiches (3B) – local fridge coords
const daves = [sandwich(1), sandwich(), sandwich(), sandwich(), sandwich()]; flag(daves[1], "DAVE"); flag(daves[2], "DAVE"); flag(daves[3], "DAVE"); flag(daves[4], "DAVE");
const fresh = sandwich(); F.add(fresh); const SLOT = [[-0.27, 0.945, 0.05], [0.27, 0.945, 0.05], [-0.27, 1.345, 0.0], [0.27, 1.345, -0.14], [0.13, 1.345, 0.12]]; daves.forEach((s, i) => { F.add(s); s.position.set(...SLOT[i]); });
const theNote = note(); theNote.scale.setScalar(0.62); F.add(theNote); theNote.position.set(-0.27, 1.25, 0.33); theNote.rotation.x = -0.05;
F.add(cam3); cam3.position.set(-0.4, 1.38, 0.24); cam3.rotation.y = 0.9;
// Kevin's food in 3A
const kfood = [burrito(), pasta(), sushi(), yogurt()]; kfood.forEach(k => { F.add(k); k.visible = false; });
// table
const T = group(0.75, 0, 0.35, room); cyl(0.72, 0.72, 0.05, std(0xf7efe0, { roughness: 0.35 }), 0, 0.76, 0, T, true, 40); cyl(0.05, 0.05, 0.74, std(0x8a8f99, { metalness: 0.7, roughness: 0.3 }), 0, 0.37, 0, T); cyl(0.32, 0.34, 0.04, std(0x8a8f99, { metalness: 0.7, roughness: 0.3 }), 0, 0.02, 0, T);
const heldItems = { burrito: burrito(), pasta: pasta(), sushi: sushi(), yogurt: yogurt(), box: lunchbox(), sand: sandwich(), chips: sandwich() }; Object.values(heldItems).forEach(h => { scene.add(h); h.visible = false; });
const fork = group(0, 0, 0); cyl(0.006, 0.006, 0.2, std(0xdddddd, { metalness: 0.8, roughness: 0.2 }), 0, 0, 0, fork, true, 8);
// mug for new guy
const mug = group(0, 0, 0); cyl(0.05, 0.045, 0.11, std(0xffffff, { roughness: 0.3 }), 0, 0, 0, mug); const mh = mesh(new THREE.TorusGeometry(0.03, 0.009, 8, 16), WHITE, 0.055, 0, 0, mug);
function dress(which, hour, o = {}) { // which: "A"|"B"; o: door 0..1, sand: indices shown, note, cam, food
  sign.material.map = signs[which]; plant.visible = which === "B"; hr.rotation.z = -((hour % 12) / 12) * 6.283; mn.rotation.z = -(hour % 1) * 6.283;
  door.rotation.y = -(o.door ?? 0) * 1.95; fl.intensity = (o.door ?? 0) > 0.03 || o.lit ? 0.8 : 0; daves.forEach((s, i) => { s.visible = which === "B" && (o.sand ?? []).includes(i); s.position.set(...SLOT[i]); s.scale.setScalar(1); s.rotation.set(0, 0, 0); });
  fresh.visible = !!o.fresh; theNote.visible = which === "B" && !!o.note; cam3.visible = which === "B" && !!o.cam; kfood.forEach((k, i) => (k.visible = which === "A" && o.food === i)); fback.visible = room.userData.back.visible = !o.pov; }
kfood[0].position.set(0.3, 1.42, -0.05); kfood[0].rotation.set(0, 0, 1.4); kfood[1].position.set(0.26, 1.4, 0.0); kfood[2].position.set(0.22, 1.42, 0.02); kfood[3].position.set(0.3, 1.4, 0.05);

// ------------------------------------------------------------ OFFICE
const O = V(40, 0, 0), office = group(40, 0, 0);
{
  const carpet = ctex(256, 256, g => { g.fillStyle = "#4c5a86"; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 5000; i++) { g.fillStyle = rand() > 0.5 ? "rgba(255,255,255,.07)" : "rgba(0,0,0,.09)"; g.fillRect(rand() * 256, rand() * 256, 3, 3); } }, [8, 8]);
  mesh(new THREE.PlaneGeometry(20, 16), std(0xffffff, { map: carpet, roughness: 1 }), 0, 0, -2, office, false).rotation.x = -Math.PI / 2;
  box(20, 3.6, 0.1, std(0xf0c987, { roughness: 0.95 }), 0, 1.8, -6, office, false); box(20, 0.1, 16, std(0xe8e4da), 0, 3.6, -2, office, false);
  for (let i = -3; i <= 3; i++) { box(1.9, 1.7, 0.04, glow(0x9fd4ff), i * 2.6, 2.0, -5.94, office, false); for (let b = 0; b < 4; b++) box(0.3 + (b % 2) * 0.12, 0.5 + ((i + 5 + b * 3) % 4) * 0.22, 0.02, glow([0x6fa8d8, 0x86bce6][b % 2]), i * 2.6 - 0.7 + b * 0.46, 1.4 + ((i + 5 + b * 3) % 4) * 0.11, -5.91, office, false); box(0.05, 1.7, 0.08, WHITE, i * 2.6, 2.0, -5.9, office, false); }
  const part = std(0x7d6bb0, { roughness: 0.95 }), desk = std(0xe9d3ab, { roughness: 0.6 });
  for (const [x, z] of [[-3, -3.6], [0, -3.6], [3, -3.6], [-3, -0.9], [3, -0.9]]) { const d = group(x, 0, z, office); box(1.8, 0.05, 0.8, desk, 0, 0.74, 0, d); for (const s of [-1, 1]) box(0.05, 0.74, 0.75, desk, s * 0.86, 0.37, 0, d); box(1.9, 1.15, 0.07, part, 0, 0.58, -0.46, d);
    rbox(0.62, 0.4, 0.04, 0.015, DARK, 0.25, 1.06, -0.2, d); box(0.56, 0.34, 0.005, glow(0x7fc7ff), 0.25, 1.06, -0.177, d, false); box(0.06, 0.14, 0.05, DARK, 0.25, 0.83, -0.2, d); box(0.42, 0.02, 0.15, WHITE, 0.25, 0.775, 0.12, d); }
  for (let i = -2; i <= 2; i++) box(1.3, 0.02, 0.35, glow(0xfffbe8), i * 3, 3.54, -2, office, false);
  // water cooler
  const wc = group(1.2, 0, -5.2, office); rbox(0.36, 1.0, 0.36, 0.03, WHITE, 0, 0.5, 0, wc); cyl(0.15, 0.15, 0.4, std(0x6fc3f5, { transparent: true, opacity: 0.7, roughness: 0.05 }), 0, 1.24, 0, wc);
}
const partition = box(1.6, 1.0, 0.07, std(0x7d6bb0, { roughness: 0.95 }), 40, 0.6, 2.35);
const deskF = group(40, 0, 1.2); box(2.0, 0.05, 0.8, std(0xe9d3ab), 0, 0.74, 0, deskF);
// ------------------------------------------------------------ HALL
const HL = group(80, 0, 0);
{
  const w = std(0x2b8c8c, { roughness: 0.95 }), cr = std(0xf3e6c8, { roughness: 0.9 }); const f = mesh(new THREE.PlaneGeometry(2.6, 18), std(0xc9b48c, { roughness: 0.3 }), 0, 0, -5, HL, false); f.rotation.x = -Math.PI / 2;
  for (const s of [-1, 1]) { box(0.1, 1.2, 18, w, s * 1.35, 0.6, -5, HL, false); box(0.1, 2, 18, cr, s * 1.35, 2.2, -5, HL, false); for (let i = 0; i < 3; i++) { box(0.06, 2.1, 0.95, std(0x8a5530, { roughness: 0.6 }), s * 1.29, 1.05, 0.5 - i * 3.4, HL); mesh(new THREE.SphereGeometry(0.04, 12, 10), std(0xe2b33c, { metalness: 0.9, roughness: 0.25 }), s * 1.22, 1.02, 0.85 - i * 3.4, HL); } }
  box(2.7, 3.2, 0.1, w, 0, 1.6, -9, HL, false); box(2.7, 0.1, 18, std(0xe8e4da), 0, 3.2, -5, HL, false); for (let i = 0; i < 4; i++) box(0.9, 0.02, 0.3, glow(i === 2 ? 0x9aa0a8 : 0xfff6da), 0, 3.14, 1 - i * 3, HL, false);
  box(1.15, 2.2, 0.06, std(0xf3e6c8), 0, 1.1, -8.93, HL, false); box(0.98, 2.1, 0.06, std(0xc9302c, { roughness: 0.5 }), 0, 1.05, -8.9, HL); mesh(new THREE.SphereGeometry(0.045, 12, 10), std(0xe2b33c, { metalness: 0.9, roughness: 0.25 }), 0.38, 1.02, -8.84, HL);
  plane(1.15, 0.36, signs.B, 0, 2.52, -8.93, HL, { emissive: 0xffffff, emissiveMap: signs.B, emissiveIntensity: 0.5 });
}
// ------------------------------------------------------------ HEAVEN (sandwich build)
const HV = group(120, 0, 0), hero = sandwich(); HV.add(hero); hero.scale.setScalar(2.4); hero.position.y = 1;
cyl(0.7, 0.8, 1, std(0xffe9b0, { roughness: 0.35 }), 0, 0.47, 0, HV, true, 48); mesh(new THREE.CircleGeometry(20, 40), std(0x4a3080), 0, 0, 0, HV, false).rotation.x = -Math.PI / 2;
const rays = group(0, 1.4, -2.2, HV); for (let i = 0; i < 12; i++) { const s = new THREE.Shape(); s.moveTo(0, 0); s.lineTo(-0.7, 6); s.lineTo(0.7, 6); const r = mesh(new THREE.ShapeGeometry(s), glow(0xffd76a, { transparent: true, opacity: 0.3, side: THREE.DoubleSide, depthWrite: false }), 0, 0, 0, rays, false); r.rotation.z = i / 12 * 6.283; }
// ------------------------------------------------------------ phone with live feed
const feedRT = new THREE.WebGLRenderTarget(540, 960, { samples: 4, type: THREE.HalfFloatType }); const feedCam = new THREE.PerspectiveCamera(62, 540 / 960, 0.02, 20);
const phone = group(0, 0, 0); rbox(0.4, 0.76, 0.035, 0.04, DARK, 0, 0, 0, phone); mesh(new THREE.PlaneGeometry(0.36, 0.64), new THREE.MeshBasicMaterial({ map: feedRT.texture }), 0, -0.01, 0.019, phone, false);
plane(0.17, 0.05, label(340, 100, "#e02020", "#ffffff", ["LIVE NOW"], 66), 0, 0.268, 0.0205, phone, { emissive: 0xffffff, emissiveIntensity: 0.0 });
const thumb = mesh(new THREE.CapsuleGeometry(0.04, 0.12, 8, 14), dave.userData.skin, 0.215, -0.2, 0.03, phone); thumb.rotation.z = 0.6; const palm = mesh(new THREE.SphereGeometry(0.13, 20, 16), dave.userData.skin, 0.1, -0.4, -0.06, phone);
function setFeedCam(c, asp) { c.position.set(-1.9 - 0.36, 1.78, -2.05 - 0.33); c.lookAt(-1.9 + 0.12, 1.45, -2.05 + 0.13); c.fov = 72; c.aspect = asp; c.updateProjectionMatrix(); }

// ------------------------------------------------------------ shots
let TL = null; const el = id => document.getElementById(id), $live = el("live"), $rage = el("rage"), $day = el("day"), $cnt = el("cnt"), $sus = el("sus"), $end = el("end"), $cap = el("cap");
const FR = V(-1.9, 0, -2.05); // fridge
const shot = (from, look, to, look2, fov) => ({ from, look, to: to ?? from, look2: look2 ?? look, fov: fov ?? 38 });
const POV = shot(V(-1.88, 1.6, -2.36), V(-1.9, 1.62, -0.9), V(-1.88, 1.6, -2.32), V(-1.9, 1.62, -0.9), 66); // from inside the fridge
const HERO_F = V(-1.9, 0, -0.92);
// each entry: [cut time (s, absolute function of line)], camera, setup(c) with c = {t, lt, k (0..1 inside shot), st (time in shot), env, w (word index)}
const ws = (l, i) => l.words[i].s - 0.03;
const talk = (c, g = 1) => clamp(c.env * g);
function seat(p, item, y, tilt = 0) { put(p, 0.75, -0.36, -0.52, 0); if (item) { item.visible = true; item.position.set(0.75, y, -0.52 + 0.4); item.rotation.set(tilt, 0, 0); } }
const SH = {
  hook: l => [
    [0, shot(V(-1.88, 1.6, -2.3), V(-1.9, 1.6, -0.9), V(-1.88, 1.62, -2.0), V(-1.9, 1.62, -0.9), 60), c => { light("noon", R); dress("A", 12.05, { door: 1, pov: 1 }); put(dave, -1.9, 0, -0.95, Math.PI); rage(dave, c.t, 1); face(dave, 1, Math.max(talk(c), 0.75 * (1 - c.lt / 0.25)), { red: 0.35 + 0.5 * clamp(c.lt / 1.2) }); c.shake = c.lt < 0.4 ? 1 : 0.3; }],
    [ws(l, 4), shot(V(-0.4, 1.75, 1.6), V(-1.75, 1.35, -1.6), V(-0.6, 1.7, 1.2), V(-1.8, 1.35, -1.6), 40), c => { light("noon", R); dress("A", 12.05, { door: 1 }); put(dave, -1.75, 0, -0.8, 0.45); rage(dave, c.t); face(dave, 1, talk(c), { red: 0.8 }); }],
    [ws(l, 7), shot(V(-1.88, 1.68, -1.95), V(-1.9, 1.7, -0.9), V(-1.88, 1.7, -1.7), V(-1.9, 1.72, -0.9), 56), c => { light("noon", R); dress("A", 12.05, { door: 1, pov: 1 }); put(dave, -1.9, 0, -0.95, Math.PI); rage(dave, c.t); face(dave, 1, talk(c, 1.2), { red: 1 }); c.shake = 1; }]],
  promise: l => [
    [0, shot(V(-1.9, 1.5, 0.2), V(-1.9, 1.2, -2.0), V(-1.9, 1.45, -0.3), V(-1.9, 1.2, -2.0), 44), c => { light("dread", R); dress("A", 12.05, { door: easeOut(c.st / 0.5) }); }],
    [ws(l, 4), shot(V(40.0, 1.55, 3.6), V(40, 1.3, 1.0), V(40.15, 1.55, 3.0), V(40, 1.34, 1.0), 36), c => { light("dread", O); put(dave, 40, -0.36, 0.6); reach(dave, 0, -0.16, 1.3, 0.42); reach(dave, 1, 0.2, 1.3, 0.42); face(dave, 0.2, talk(c, 0.7), { look: Math.sin(c.t * 2.2), lid: 0.2 }); }],
    [ws(l, 12), shot(V(-1.88, 1.62, -1.9), V(-1.9, 1.62, -0.9), V(-1.88, 1.65, -1.62), V(-1.9, 1.67, -0.9), 50), c => { light("dread", R); dress("A", 12.05, { door: 1, pov: 1 }); put(dave, -1.9, 0, -0.95, Math.PI); face(dave, -1, talk(c, 0.4), { lid: 0 }); }]],
  mon: l => [
    [0, shot(V(120, 2.1, 3.1), V(120, 1.0, 0), V(120, 1.7, 2.3), V(120, 1.05, 0), 36), c => { light("heaven", HV.position); hero.rotation.y = 0.5 + c.t * 0.5; rays.rotation.z = c.t * 0.3; hero.userData.layers.forEach((L, i) => { const q = clamp((c.st - 0.45 - i * 0.3) / 0.32); L.visible = q > 0; L.position.y = hero.userData.y[i] + (1 - back(q)) * 0.5; }); }],
    [ws(l, 9) - 0.25, shot(V(-1.7, 1.62, -2.38), V(-1.9, 1.52, -0.9), V(-1.75, 1.6, -2.36), V(-1.9, 1.52, -0.9), 66), c => { light("morning", R); const a = easeOut(c.st / 0.35), cl = ease((c.st - 1.55) / 0.35); dress("B", 7.1, { door: a - cl * 0.95, pov: 1, sand: [], fresh: 1 }); put(dave, -1.9, 0, -0.98, Math.PI);
      const q = easeOut((c.st - 0.45) / 0.6); fresh.position.set(-0.02, lerp(1.28, 1.345, q), lerp(0.62, 0.3, q)); const o = 1 - ease((c.st - 1.15) / 0.3); reach(dave, 0, -0.12 * o - 0.36 * (1 - o), lerp(0.85, 1.4, o), 0.62 * o + 0.05); reach(dave, 1, 0.12 * o + 0.36 * (1 - o), lerp(0.85, 1.4, o), 0.62 * o + 0.05); face(dave, -0.2, talk(c, 0.6), { lid: 0.62, smile: 1 }); }]],
  noon: l => [[0, shot(V(-0.55, 1.6, 1.7), V(-1.8, 1.3, -1.6), V(-0.75, 1.6, 1.25), V(-1.85, 1.3, -1.6), 42), c => { light("noon", R); dress("A", 12.0, { door: easeOut((c.st - 1.0) / 0.4) * 0.9 }); put(dave, -1.75, 0, -0.75, Math.PI - 0.12); reach(dave, 1, -0.25, 1.35, 0.5); face(dave, -0.2, talk(c, 0.6)); walkIn(c, 0.6); }]],
  gone1: l => [[0, POV, c => { light("noon", R); dress("A", 12.0, { door: 1, pov: 1, food: 0 }); put(dave, -1.9, 0, -0.95, Math.PI); rage(dave, c.t, easeOut((c.st - 0.2) / 0.2)); face(dave, c.w < 1 ? -1 : 1, talk(c, 1.1), { red: clamp(c.st * 1.5) }); c.shake = 1; }]],
  burrito: l => [
    [0, shot(V(0.75, 1.42, 1.55), V(0.75, 1.12, -0.5), V(0.75, 1.42, 1.3), V(0.75, 1.14, -0.5), 38), c => { light("noon", R); dress("A", 12.1); const b = heldItems.burrito; const bite = Math.sin(c.st * 7) * 0.5 + 0.5; seat(dave, b, 1.13 + bite * 0.05, -0.05); reach(dave, 0, -0.13, 1.42 + bite * 0.05, 0.36); reach(dave, 1, 0.13, 1.42 + bite * 0.05, 0.36); face(dave, 0.5, talk(c)); }],
    [ws(l, 7), shot(V(0.95, 1.5, 0.75), V(0.75, 1.33, -0.5), V(0.92, 1.5, 0.6), V(0.75, 1.34, -0.5), 36), c => { light("noon", R); dress("A", 12.1); seat(dave, heldItems.burrito, 1.06, -0.05); reach(dave, 0, -0.13, 1.35, 0.36); reach(dave, 1, 0.13, 1.35, 0.36); face(dave, c.w > 7 ? 0.8 : -0.8, talk(c), { look: 0.4 }); }]],
  tue: l => [
    [0, shot(V(-1.62, 1.64, -2.38), V(-1.9, 1.5, -0.9), V(-1.68, 1.62, -2.36), V(-1.9, 1.5, -0.9), 66), c => { light("morning", R); dress("B", 7.1, { door: 1, pov: 1, sand: [1], fresh: 1 }); put(dave, -1.9, 0, -0.98, Math.PI); const q = easeOut((c.st - 0.1) / 0.6); fresh.position.set(0.36, 1.345, 0.2); daves[1].position.set(0.0, lerp(1.28, 1.345, q), lerp(0.62, 0.3, q)); daves[1].rotation.y = Math.PI; reach(dave, 0, -0.12, 1.4, 0.62); reach(dave, 1, 0.12, 1.4, 0.62); face(dave, 0.1, talk(c, 0.7), { lid: 0.66 }); }],
    [ws(l, 6) - 0.05, shot(V(120.1, 1.9, 2.3), V(120.16, 1.35, 0), V(120.1, 1.85, 1.9), V(120.2, 1.42, 0), 38), c => { light("heaven", HV.position); hero.rotation.y = 0; rays.rotation.z = c.t * 0.3; hero.userData.layers.forEach((L, i) => { L.visible = true; L.position.y = hero.userData.y[i]; }); heroFlag.visible = true; const s = back(c.st / 0.25); heroFlag.scale.setScalar(Math.max(0.01, s)); }]],
  gone2: l => [
    [0, POV, c => { light("noon", R); dress("A", 12.0, { door: 1, pov: 1, food: 1 }); put(dave, -1.9, 0, -0.95, Math.PI); reach(dave, 0, -0.3, 1.2, 0.35); reach(dave, 1, 0.3, 1.2, 0.35); face(dave, -1, talk(c, 1.1), { red: 0.3 }); c.shake = 0.7; }],
    [ws(l, 1), shot(V(-1.55, 1.7, 0.35), V(-1.75, 1.62, -0.9), V(-1.6, 1.72, 0.0), V(-1.75, 1.66, -0.9), 38), c => { light("noon", R); dress("A", 12.0, { door: 1, food: 1 }); put(dave, -1.75, 0, -0.95, 0.12); rage(dave, c.t); face(dave, 1, talk(c, 1.2), { red: 1 }); c.shake = 1; }]],
  pasta: l => [[0, shot(V(0.5, 1.42, 1.45), V(0.75, 1.1, -0.5), V(0.6, 1.42, 1.15), V(0.75, 1.13, -0.5), 38), c => { light("noon", R); dress("A", 12.1); seat(dave, heldItems.pasta, 0.93, 0.12); fork.visible = true; const b = Math.sin(c.st * 6) * 0.5 + 0.5; fork.position.set(0.86, lerp(1.1, 1.28, b), -0.17); fork.rotation.set(0.5, 0, 0.5); reach(dave, 0, -0.17, 1.27, 0.38); reach(dave, 1, 0.16, lerp(1.46, 1.62, b), 0.36); face(dave, 0.7, talk(c, 0.9), { look: -0.5, lid: 0.35 }); }]],
  wed: l => [
    [0, shot(V(-1.62, 1.66, -2.38), V(-1.9, 1.52, -0.9), V(-1.68, 1.64, -2.36), V(-1.9, 1.52, -0.9), 66), c => { light("morning", R); dress("B", 7.1, { door: 1, pov: 1, sand: [1, 2], fresh: 1 }); put(dave, -1.9, 0, -0.98, Math.PI); fresh.position.set(0.4, 1.345, 0.18); daves[1].position.set(-0.42, 1.345, 0.2); daves[1].rotation.y = Math.PI; daves[2].position.set(0.0, 1.345, 0.32); daves[2].rotation.y = Math.PI; reach(dave, 0, -0.12, 1.4, 0.55); reach(dave, 1, 0.12, 1.4, 0.55); face(dave, 0.6, talk(c, 0.7), { lid: 0.55 }); }],
    [ws(l, 4) + 0.1, shot(V(-2.0, 1.5, -0.55), V(-2.1, 1.32, -1.85), V(-2.05, 1.42, -0.95), V(-2.14, 1.3, -1.85), 36), c => { light("morning", R); dress("B", 7.1, { door: 1, sand: [2], note: 1 }); const s = back(c.st / 0.22); theNote.scale.setScalar(0.8 * Math.max(0.05, s)); }]],
  gone3: l => [
    [0, POV, c => { light("noon", R); dress("A", 12.0, { door: 1, pov: 1, food: 2 }); put(dave, -1.9, 0, -0.95, Math.PI); reach(dave, 0, -0.42, 1.55, 0.3, 1.6); reach(dave, 1, 0.42, 1.55, 0.3, 1.6); face(dave, 0.9, talk(c, 1.1), { red: 0.7 }); c.shake = 0.6; }],
    [ws(l, 4), shot(V(-1.88, 1.68, -1.85), V(-1.9, 1.7, -0.9), V(-1.88, 1.7, -1.6), V(-1.9, 1.72, -0.9), 54), c => { light("noon", R); dress("A", 12.0, { door: 1, pov: 1, food: 2 }); put(dave, -1.9, 0, -0.95, Math.PI); rage(dave, c.t); face(dave, 1, talk(c, 1.25), { red: 1 }); c.shake = 1.2; }]],
  sushi: l => [[0, shot(V(0.95, 1.42, 1.35), V(0.75, 1.1, -0.5), V(0.88, 1.42, 1.1), V(0.75, 1.12, -0.5), 38), c => { light("noon", R); dress("A", 12.1); seat(dave, heldItems.sushi, 0.95, 0.25); reach(dave, 0, -0.22, 1.28, 0.38); reach(dave, 1, 0.22, 1.28, 0.38); dave.userData.head.rotation.z = 0.12 * Math.sin(c.t * 5); face(dave, -0.4, talk(c, 0.8), { smile: 1, lid: 0.45 }); }]],
  thu: l => [
    [0, shot(V(40, 1.5, 5.2), V(40, 1.2, 1.9), V(40, 1.5, 4.5), V(40, 1.25, 1.9), 36), c => { light("noon", O); partition.visible = true; const up = back(c.st / 0.5); put(dave, 40, lerp(-1.1, -0.28, up), 1.95); const hz = 0.34 * (1 - clamp((c.st - 0.2) / 0.2)); const y = heldItems.yogurt; y.visible = true; y.position.set(40.17, 1.2 + dave.position.y + 0.28, 2.42 - hz); reach(dave, 1, 0.17, 1.42, 0.38 - hz); reach(dave, 0, -0.25, 1.42, 0.38 - hz); dave.userData.head.rotation.y = Math.sin(c.t * 2.6) * 0.4; face(dave, 0.9, talk(c, 0.9), { look: Math.sin(c.t * 2.6) }); }],
    [ws(l, 6), shot(V(40.35, 1.62, 3.5), V(40, 1.45, 1.95), V(40.25, 1.62, 3.0), V(40, 1.5, 1.95), 34), c => { light("noon", O); partition.visible = true; put(dave, 40, -0.28, 1.95); face(dave, 1, talk(c), { look: Math.sin(c.t * 7), lid: 0.5 }); }]],
  sus1: l => [[0, shot(V(41.7, 1.75, -2.4), V(42.0, 1.5, -4.9), V(41.8, 1.8, -3.2), V(42.0, 1.62, -4.9), 36), c => { light("noon", O); put(linda, 42, 0, -4.8, -0.1); reach(linda, 1, 0.46 + Math.sin(c.t * 14) * 0.09, 1.86, 0.2, 1.6); face(linda, -0.6, c.st > 0.9 ? 0.55 + 0.25 * Math.sin(c.t * 16) : 0, { smile: 1, lid: 0 }); linda.userData.head.rotation.z = Math.sin(c.t * 6) * 0.12; c.sus = "SUSPECT 1: LINDA"; }]],
  sus2: l => [[0, shot(V(37.35, 1.5, 0.9), V(37.0, 1.2, -1.4), V(37.2, 1.52, 0.1), V(37.0, 1.36, -1.4), 36), c => { light("noon", O); deskGreg.visible = true; put(greg, 37, -0.34, -1.35); const s = heldItems.sand; s.visible = true; s.position.set(37, 1.0, -0.93); s.rotation.set(0.35, 0, 0); reach(greg, 0, -0.2, 1.37, 0.42); reach(greg, 1, 0.2, 1.37, 0.42); const ch = Math.sin(c.t * 21); face(greg, 0.1, 0.45 + 0.45 * ch, { look: -0.3 }); greg.userData.hd.rotation.z = Math.sin(c.t * 10.5) * 0.1; greg.userData.hd.position.y = 0.21 + ch * 0.012; c.sus = "SUSPECT 2: GREG"; }]],
  sus3: l => [[0, shot(V(0.75, 1.5, 2.3), V(0.75, 1.05, -0.5), V(0.75, 1.45, 1.35), V(0.75, 1.12, -0.5), 38), c => { light("dread", R); fill.position.set(0.75, 2.6, 0.6); fill.intensity = 5; dress("A", 12.3); seat(kevin, heldItems.box, 0.79, 0); heldItems.box.position.z = 0.12; reach(kevin, 0, -0.24, 1.17, 0.45); reach(kevin, 1, 0.24, 1.17, 0.45); kevin.userData.head.rotation.x = 0.16; face(kevin, -0.4, 0, { smile: -1, lid: 0.3, lookY: c.st > 1.3 ? 0.4 : -0.9 }); kevin.userData.brow.forEach((b, i) => (b.rotation.z = (i ? -1 : 1) * 0.4)); c.sus = "SUSPECT 3: KEVIN"; }]],
  fri: l => [
    [0, shot(V(-1.78, 1.62, -2.36), V(-1.9, 1.55, -0.9), V(-1.8, 1.6, -2.36), V(-1.9, 1.55, -0.9), 66), c => { light("morning", R); dress("B", 7.1, { door: 1, pov: 1, sand: [3, 4], cam: 1 }); put(dave, -1.9, 0, -0.95, Math.PI); daves[3].position.set(-0.42, 1.345, 0.2); daves[3].rotation.y = Math.PI; daves[4].position.set(0.36, 1.345, 0.24); daves[4].rotation.y = Math.PI; const q = easeOut((c.st - 0.55) / 0.5); cam3.position.set(-0.02, lerp(1.46, 1.38, q), lerp(0.62, 0.34, q)); cam3.rotation.y = Math.PI - 0.2; cam3.scale.setScalar(1.3); reach(dave, 0, 0.0, 1.4, 0.6); reach(dave, 1, 0.14, 1.36, 0.6); face(dave, 1, talk(c), { look: c.st > 1.1 ? Math.sin(c.t * 9) * 0.8 : 0 }); }],
    [ws(l, 5), shot(V(-1.9, 1.6, -0.6), V(-2.03, 1.33, -1.85), V(-1.95, 1.56, -0.8), V(-2.05, 1.34, -1.85), 42), c => { light("morning", R); dress("B", 7.1, { door: 1, sand: [4], cam: 1 }); camLed.material.color.setHex(Math.floor(c.t * 5) % 2 ? 0xff2020 : 0x400000); cam3.position.x = -0.3; cam3.rotation.y = lerp(0.1, 1.0, easeOut(c.st / 0.5)); cam3.scale.setScalar(1.35); }],
    [ws(l, 11), shot(V(40.0, 1.45, 3.2), V(40, 1.2, 1.0), V(40, 1.45, 2.7), V(40, 1.25, 1.0), 36), c => { light("noon", O); deskF.visible = true; put(dave, 40, -0.36, 0.6); phoneInHand(c); face(dave, 0.9, talk(c), { lookY: -0.7, lid: 0.35 }); }]],
  watch: l => [
    [0, { feed: 1 }, c => feedFull(c, "10:00 AM", 10)],
    [ws(l, 2) - 0.02, shot(V(40.15, 1.5, 2.5), V(40, 1.36, 0.8), V(40.1, 1.5, 2.3), V(40, 1.36, 0.8), 34), c => { light("noon", O); deskF.visible = true; put(dave, 40, -0.36, 0.6); phoneInHand(c); face(dave, 0.7, talk(c), { lookY: -0.7 }); }],
    [ws(l, 3) - 0.02, { feed: 1 }, c => feedFull(c, "11:00 AM", 11)],
    [ws(l, 4) - 0.02, shot(V(40.1, 1.5, 2.05), V(40, 1.4, 0.8), V(40.05, 1.5, 1.85), V(40, 1.41, 0.8), 34), c => { light("noon", O); deskF.visible = true; put(dave, 40, -0.36, 0.6); phoneInHand(c); face(dave, 0.9, talk(c), { lookY: -0.7, lid: 0.05, red: 0.2 }); }],
    [ws(l, 5) - 0.02, { feed: 1 }, c => feedFull(c, "12:00 PM", 12)],
    [ws(l, 7) - 0.02, shot(V(40.05, 1.5, 1.7), V(40, 1.42, 0.8), V(40.02, 1.5, 1.5), V(40, 1.43, 0.8), 34), c => { light("noon", O); deskF.visible = true; put(dave, 40, -0.36, 0.6); phoneInHand(c); face(dave, -1, talk(c), { lookY: -0.4, lid: 0 }); }]],
  run: l => [
    [0, shot(V(80, 1.5, 3.4), V(80, 1.2, 0), V(80, 1.5, 4.6), V(80, 1.25, 1.2), 44), c => { light("noon", HL.position); put(dave, 80, 0, lerp(-3.4, 1.7, c.k)); walk(dave, c.t, 0.8, 17); dave.rotation.x = 0.12; face(dave, 0.8, talk(c), { red: 0.3 }); c.shake = 0.6; }],
    [ws(l, 7), shot(V(-0.3, 1.6, 1.6), V(-1.75, 1.3, -1.5), V(-0.5, 1.6, 1.1), V(-1.8, 1.35, -1.6), 42), c => { light("noon", R); dress("A", 12.05, { door: ease((c.st - 0.35) / 0.3) }); put(dave, -1.65, 0, -0.75, Math.PI - 0.15); reach(dave, 1, -0.3 + ease((c.st - 0.35) / 0.3) * 0.7, 1.35, 0.5); face(dave, 1, talk(c)); c.shake = 0.4; }]],
  empty: l => [
    [0, shot(V(-1.9, 1.5, -0.35), V(-1.9, 1.25, -2.1), V(-1.9, 1.48, -0.75), V(-1.9, 1.25, -2.1), 48), c => { light("dread", R); dress("A", 12.05, { door: 1 }); c.shake = 0.6; }],
    [ws(l, 2) - 0.02, shot(V(-1.88, 1.68, -1.8), V(-1.9, 1.7, -0.9), V(-1.88, 1.7, -1.52), V(-1.9, 1.71, -0.9), 56), c => { light("noon", R); dress("A", 12.05, { door: 1, pov: 1 }); put(dave, -1.9, 0, -0.95, Math.PI); rage(dave, c.t); face(dave, 1, talk(c, 1.3), { red: 1 }); c.shake = 1.6; }]],
  phone: l => [
    [0, shot(V(-1.88, 1.6, -1.9), V(-1.9, 1.55, -0.9), V(-1.88, 1.6, -1.75), V(-1.9, 1.55, -0.9), 50), c => { light("dread", R); fl.intensity = 1; dress("A", 12.05, { door: 1, pov: 1 }); put(dave, -1.9, 0, -0.95, Math.PI); reach(dave, 0, -0.1, 1.25, 0.32); reach(dave, 1, 0.1, 1.25, 0.32); dave.userData.head.rotation.x = 0.2 * ease((c.st - 0.2) / 0.4); face(dave, -0.7, talk(c, 0.6), { lookY: -0.8 * ease((c.st - 0.2) / 0.4), lid: 0.1 }); }],
    [ws(l, 4) - 0.25, shot(V(-1.9, 1.5, 0.3), V(-1.9, 1.3, -2), V(-1.9, 1.5, 0.18), V(-1.9, 1.32, -2), 46), c => { c.feedPhone = 1; light("dread", R); dress("A", 12.05, { door: 1 }); phone.visible = true; const u = easeOut(c.st / 0.4); phone.position.set(-1.93, lerp(0.7, 1.45, u) + Math.sin(c.t * 5) * 0.004, -0.95); phone.rotation.set(-0.06, 0.06, 0.04); }]],
  newguy: l => [
    [0, shot(V(-1.3, 1.62, 2.75), V(-1.32, 1.4, -0.8), V(-1.3, 1.62, 2.5), V(-1.32, 1.42, -0.8), 42), c => { light("noon", R); dress("A", 12.05, { door: 1 }); put(dave, -1.95, 0, -0.9, 0.9); face(dave, -0.8, 0, { look: 0.9, lid: 0 }); put(newguy, lerp(-0.2, -1.0, easeOut(c.st / 0.35)), 0, -0.55, -0.35); holdMug(c); face(newguy, -0.4, talk(c, 1.2), { look: -0.5 }); }],
    [ws(l, 2) - 0.03, shot(V(-0.75, 1.62, 0.95), V(-0.95, 1.45, -0.55), V(-0.78, 1.62, 0.7), V(-0.95, 1.48, -0.55), 36), c => { light("noon", R); dress("A", 12.05, { door: 1 }); put(newguy, -0.95, 0, -0.55, 0.1); holdMug(c); face(newguy, -0.5, talk(c, 1.2), { look: c.w > 6 ? 0.3 : -0.1 }); newguy.userData.head.rotation.z = 0.1; }]],
  two: l => [
    [0, shot(V(-1.7, 1.62, 0.6), V(-1.9, 1.5, -0.9), V(-1.75, 1.64, 0.1), V(-1.9, 1.6, -0.9), 38), c => { light("dread", R); dress("A", 12.05, { door: 1 }); put(dave, -1.9, 0, -0.9, 0.1); face(dave, -1, talk(c, 0.7), { lid: 0, look: c.w >= 1 ? Math.sin(c.t * 9) * 0.4 : 0 }); }],
    [ws(l, 2) - 0.03, shot(V(-1.86, 1.72, -0.15), V(-1.9, 1.68, -0.9), V(-1.86, 1.72, -0.24), V(-1.9, 1.69, -0.9), 38), c => { light("dread", R); dress("A", 12.05, { door: 1 }); put(dave, -1.9, 0, -0.9, 0.05); face(dave, -1, talk(c, 0.7), { lid: c.st > 0.25 && c.st < 0.36 ? 1 : 0 }); }]],
  hall: l => [
    [0, shot(V(80, 1.75, 0.6), V(80, 1.5, -8.9), V(80, 1.7, -2.4), V(80, 1.6, -8.9), 48), c => { light("dread", V(80, 0, -5)); put(dave, 80, 0, lerp(-1.4, -4.8, c.k), Math.PI); walk(dave, c.t, 0.32, 6); fill.position.set(80, 2.6, -7.4); fill.intensity = 5; }],
    [ws(l, 5) - 0.05, shot(V(80, 1.5, -4.8), V(80, 1.85, -8.9), V(80, 1.5, -5.6), V(80, 1.9, -8.9), 46), c => { light("dread", V(80, 0, -7)); fill.position.set(80, 2.6, -7.4); fill.intensity = 5; }],
    [ws(l, 7) - 0.05, shot(V(-1.75, 1.55, 2.4), V(-1.9, 1.5, -2), V(-1.85, 1.5, 1.3), V(-1.9, 1.5, -2), 46), c => { light("dread", R); dress("B", 12.2, { door: 0.05 * ease((c.st - 0.8) / 0.4), sand: [0, 1, 2, 3, 4], note: 1, cam: 1 }); }],
    [ws(l, 10) - 0.08, shot(V(-1.2, 1.5, 0.2), V(-1.5, 1.3, -1.7), V(-1.25, 1.46, -0.1), V(-1.5, 1.28, -1.7), 42), c => { light("dread", R); dress("B", 12.2, { door: 0.05 + 0.08 * ease(c.st / 0.8), sand: [0, 1, 2, 3, 4], note: 1, cam: 1 }); }]],
  five: l => [
    [0, shot(V(-1.9, 1.5, 0.25), V(-1.9, 1.02, -2.05), V(-1.9, 1.48, 0.0), V(-1.9, 1.04, -2.05), 46), c => { light("noon", R); dress("B", 12.2, { door: lerp(0.13, 1, easeOut(c.st / 0.22)), sand: [0, 1, 2, 3, 4], note: 1, cam: 1 }); fl.intensity = 1.2; c.shake = 1.2; c.calm = 1; }],
    [ws(l, 1) - 0.02, shot(V(-2.05, 1.3, -0.75), V(-2.14, 0.9, -2.0), V(-2.08, 1.26, -0.95), V(-2.17, 0.9, -2.0), 40), c => { light("noon", R); dress("B", 12.2, { door: 1, sand: [0, 1, 2, 3, 4], note: 0, cam: 1 }); fl.intensity = 1.2; c.shake = 1.2; c.calm = 1; }],
    [ws(l, 2) - 0.02, shot(V(-1.84, 1.66, -1.72), V(-1.9, 1.7, -0.9), V(-1.86, 1.68, -1.5), V(-1.9, 1.71, -0.9), 56), c => { light("noon", R); dress("B", 12.2, { door: 1, pov: 1 }); put(dave, -1.9, 0, -0.95, Math.PI); rage(dave, c.t); face(dave, 1, talk(c, 1.3), { red: 1 }); c.shake = 1.8; }]],
  every: l => [
    [0, shot(V(-1.45, 1.62, -2.36), V(-1.88, 1.5, -0.9), V(-1.6, 1.6, -2.34), V(-1.88, 1.5, -0.9), 70), c => { light("morning", R); dress("B", 7.1, { door: 1, pov: 1, sand: [0, 1, 2, 3] }); put(dave, -1.9, 0, -0.98, Math.PI); const p = [[0.3, 1.345, 0.12], [-0.42, 1.345, 0.12], [0.1, 1.345, 0.36], [-0.22, 1.345, 0.34]]; daves.slice(0, 4).forEach((s, i) => { s.position.set(...p[i]); s.rotation.y = Math.PI; }); reach(dave, 0, -0.12, 1.4, 0.55); reach(dave, 1, 0.12, 1.4, 0.55); face(dave, -0.1, 0.5 * (0.5 + 0.5 * Math.sin(c.st * 3)), { lid: 0.85 }); }],
    [ws(l, 7) - 0.03, shot(V(-1.6, 1.66, 0.5), V(-1.9, 1.5, -0.9), V(-1.65, 1.7, 0.1), V(-1.9, 1.6, -0.9), 40), c => { light("noon", R); dress("B", 12.2, { door: 1, sand: [0, 1, 2, 3, 4], cam: 1, note: 1 }); put(dave, -1.9, 0, -0.95, 0.12); const j = Math.sin(c.t * 44) * 0.02; reach(dave, 0, -0.2 + j, 1.98, 0.08, 1.8); reach(dave, 1, 0.2 + j, 1.98, 0.08, 1.8); face(dave, 0.9, talk(c, 1.2), { red: 1 }); c.shake = 1; }]],
  wait: l => [
    [0, shot(V(-1.7, 1.6, 0.9), V(-1.9, 1.35, -0.9), V(-1.75, 1.6, 0.6), V(-1.9, 1.4, -0.9), 38), c => { light("noon", R); dress("B", 12.2, { door: 1, sand: [0, 1, 2, 3, 4], cam: 1, note: 1 }); put(dave, -1.9, 0, -0.95, 0.1); face(dave, -0.3, talk(c, 0.8), { smile: 1, lid: 0.25 }); }],
    [ws(l, 6) - 0.03, shot(V(-1.8, 1.62, 0.4), V(-1.9, 1.5, -0.9), V(-1.83, 1.66, -0.1), V(-1.9, 1.62, -0.9), 38), c => { light("dread", R); dress("B", 12.2, { door: 1, sand: [0, 1, 2, 3, 4], cam: 1, note: 1 }); put(dave, -1.9, 0, -0.95, 0.07); face(dave, c.st > 0.35 ? -1 : -0.3, talk(c, 0.7), { lid: 0.02, look: c.st > 0.35 && c.st < 0.8 ? 0.8 : 0 }); }],
    [ws(l, 11) - 0.25, shot(V(0.75, 1.3, 0.98), V(0.75, 0.93, -0.12), V(0.75, 1.18, 0.62), V(0.75, 0.9, -0.12), 38), c => { light("dread", R); fill.position.set(0.75, 2.4, 0.9); fill.intensity = 6; dress("A", 12.1); seat(dave, heldItems.pasta, 0.98, 0); reach(dave, 0, -0.19, 1.33, 0.38); reach(dave, 1, 0.19, 1.33, 0.38); face(dave, 0.2, 0.3 * (0.5 + 0.5 * Math.sin(c.t * 12))); }]],
  kevin: l => [
    [0, shot(V(-1.88, 1.6, -2.3), V(-1.9, 1.6, -0.9), V(-1.88, 1.62, -2.0), V(-1.9, 1.62, -0.9), 60), c => { light("noon", R); dress("A", 12.05, { door: 1, pov: 1 }); put(kevin, -1.9, 0, -0.95, Math.PI); rage(kevin, c.t, 1); face(kevin, 1, Math.max(talk(c), 0.75 * (1 - c.lt / 0.25)), { red: 0.35 + 0.5 * clamp(c.lt / 1.2) }); c.shake = c.lt < 0.4 ? 1 : 0.3; }],
    [ws(l, 4), shot(V(-0.4, 1.75, 1.6), V(-1.75, 1.35, -1.6), V(-0.6, 1.7, 1.2), V(-1.8, 1.35, -1.6), 40), c => { light("noon", R); dress("A", 12.05, { door: 1 }); put(kevin, -1.75, 0, -0.8, 0.45); rage(kevin, c.t); face(kevin, 1, talk(c), { red: 0.8 }); put(dave, -0.55, 0, -1.3, 0.1); face(dave, -1, 0, { look: -0.9, lid: 0 }); }],
    [ws(l, 7), shot(V(-1.88, 1.68, -1.95), V(-1.9, 1.7, -0.9), V(-1.88, 1.7, -1.7), V(-1.9, 1.72, -0.9), 56), c => { light("noon", R); dress("A", 12.05, { door: 1, pov: 1 }); put(kevin, -1.9, 0, -0.95, Math.PI); rage(kevin, c.t); face(kevin, 1, talk(c, 1.2), { red: 1 }); c.shake = c.st < 0.6 ? 1 : 0; }]],
};
const heroFlag = group(0, 0, 0, hero); flag(heroFlag, "DAVE");
const deskGreg = group(37, 0, -0.75); box(1.7, 0.05, 0.7, std(0xe9d3ab), 0, 0.74, 0, deskGreg);
function walkIn(c, d) { if (c.st < d) { const q = 1 - easeOut(c.st / d); dave.position.z += q * 0.7; dave.userData.legs[0].rotation.x = Math.sin(c.t * 12) * 0.4 * q; dave.userData.legs[1].rotation.x = -Math.sin(c.t * 12) * 0.4 * q; } }
function holdMug(c) { mug.visible = true; const p = newguy; reach(p, 1, 0.24, 1.28, 0.34); mug.position.copy(V(0.24, 1.33, 0.41).applyAxisAngle(V(0, 1, 0), p.rotation.y).add(p.position)); }
function phoneInHand(c) { phoneSm.visible = true; phoneSm.position.set(40, 1.0, 1.02); reach(dave, 0, -0.08, 1.32, 0.38); reach(dave, 1, 0.08, 1.32, 0.38); dave.userData.head.rotation.x = 0.1; }
const phoneSm = group(0, 0, 0); rbox(0.13, 0.25, 0.018, 0.015, DARK, 0, 0, 0, phoneSm); cyl(0.014, 0.014, 0.004, std(0x3a3f4a), -0.035, 0.09, -0.01, phoneSm, false).rotation.x = Math.PI / 2; for (const x of [-0.035, 0.01]) cyl(0.013, 0.013, 0.005, std(0x59616e, { metalness: 0.5 }), x, 0.09, 0.01, phoneSm, false).rotation.x = Math.PI / 2; phoneSm.rotation.x = -0.35;
function feedScene(t, hour) { light("feed", R); dress("B", hour, { door: 0, lit: 1, sand: [3, 4], cam: 0 }); fl.intensity = 0.9; daves[4].position.set(0.12, 1.345, 0.13); daves[4].rotation.y = Math.PI + 0.7; daves[3].position.set(0.42, 1.345, -0.2); }
function feedFull(c, clock, hour) { feedScene(c.t, hour); c.live = clock; if (c.st > 0.25) kfoodFly(c); }
const fly = mesh(new THREE.SphereGeometry(0.006, 8, 6), DARK, 0, 0, 0); function kfoodFly(c) { fly.visible = true; fly.position.set(-1.8 + Math.sin(c.t * 5) * 0.12, 1.6 + Math.sin(c.t * 7.3) * 0.05, -1.95 + Math.cos(c.t * 4) * 0.08); }

// ------------------------------------------------------------ HUD state
const DAY = { mon: "DAY 1", tue: "DAY 2", wed: "DAY 3", thu: "DAY 4", fri: "DAY 5" };
function hud(k, t, c) { const L = n => TL.by[n]; let day = ""; for (const d of Object.keys(DAY)) if (t >= L(d).start - 0.05) day = DAY[d]; if (t < L("mon").start - 0.05 || t >= L("kevin").start - 0.05) day = "";
  $day.style.display = day ? "" : "none"; $day.textContent = day;
  const ticks = [["gone1", 2], ["gone2", 0], ["gone3", 7], ["thu", 1], ["empty", 2]].map(([a, i]) => L(a).words[i].s); let n = 0, last = -9; ticks.forEach(x => { if (t >= x) { n++; last = x; } });
  let txt = `STOLEN: ${n}`, bg = "#d92b2b"; const f = L("five").words[2].s, me = L("wait").words[11].s; if (t >= f) { n = Math.max(0, 5 - Math.floor((t - f) / 0.11)); txt = `STOLEN: ${n}`; if (!n) bg = "#22a24a"; last = Math.max(last, f + Math.min(5, Math.floor((t - f) / 0.11)) * 0.11); }
  if (t >= me) { txt = "STOLEN BY ME: 4"; bg = "#d92b2b"; last = me; }
  $cnt.style.display = day ? "" : "none"; $cnt.textContent = txt; $cnt.style.background = bg; const p = clamp((t - last) / 0.25); $cnt.style.transform = `scale(${(1 + 0.45 * (1 - easeOut(p))).toFixed(3)}) rotate(${(-5 * (1 - easeOut(p))).toFixed(2)}deg)`;
  $sus.textContent = c.sus ?? ""; $sus.style.transform = `scale(${c.sus ? lerp(1.7, 1, easeOut(c.st / 0.18)).toFixed(3) : 1})`;
  $live.style.display = c.live ? "" : "none"; if (c.live) { $live.querySelector(".b").textContent = c.live; $live.querySelector("i").style.opacity = Math.floor(t * 3) % 2 ? 1 : 0.25; }
  const e0 = L("kevin").words[8].s + 0.25; const eo = clamp((t - e0) / 0.2); $end.style.opacity = eo; $end.innerHTML = eo > 0 ? "HIS NAME WAS ON<br><b>EVERYTHING</b> DAVE ATE.<br>WHEN DID YOU NOTICE?" : ""; $end.style.transform = `scale(${lerp(0.8, 1, back(eo)).toFixed(3)})`;
}
function caption(t, li) { let w = null, l0 = null; for (const l of [TL.lines[li - 1], TL.lines[li]]) if (l) l.words.forEach((x, i) => { const nx = l.words[i + 1]; if (t >= x.s - 0.02 && t < (nx ? Math.min(nx.s - 0.02, x.e + 0.3) : x.e + 0.18)) { w = x; l0 = l; } });
  if (!w) { $cap.textContent = ""; return; } $cap.textContent = w.w; const big = l0.int === "max" || l0.int === "scream" || l0.int === "kevin"; $cap.className = l0.int === "puck" ? "b" : w.y ? (big ? "r" : "y") : "";
  const base = (l0.int === "max" ? 1.3 : big ? 1.15 : l0.int === "quiet" ? 0.85 : 1) * Math.min(1, 7.6 / Math.max(1, w.w.length)) ** 0.8; const p = clamp((t - w.s + 0.02) / 0.1); const sh = l0.int === "max" ? Math.sin(t * 90) * 5 : 0; $cap.style.transform = `translate(${sh}px,0) scale(${(base * lerp(0.7, 1, back(p))).toFixed(3)})`; }

window.setup = async tl => { TL = tl; TL.by = Object.fromEntries(tl.lines.map(l => [l.key, l]));
  TL.cuts = []; tl.lines.forEach((l, i) => { const end = i + 1 < tl.lines.length ? tl.lines[i + 1].start - 0.04 : tl.duration; const s = SH[l.key](l); s.forEach((x, j) => TL.cuts.push({ li: i, af: AF[l.key + j], key: l.key, a: j ? x[0] : (i ? l.start - 0.04 : 0), b: j + 1 < s.length ? s[j + 1][0] : end, ls: l.start, cam: x[1], fn: x[2] })); });
  return TL.cuts.map(c => [c.key, +c.a.toFixed(3), +c.b.toFixed(3)]); };
const AF = { "hook0": [dave, .36, .36, .42], "hook2": [dave, .4, .5, .6], "promise1": [dave, .36, .3, .36], "promise2": [dave, .4, .46, .58], "gone10": [dave, .36, .33, .38], "burrito0": [dave, .3, .36, .4], "burrito1": [dave, .37, .48, .54], "gone20": [dave, .38, .33, .37], "gone21": [dave, .39, .42, .54],
  "pasta0": [dave, .3, .36, .41], "gone30": [dave, .36, .33, .37], "gone31": [dave, .4, .5, .62], "sushi0": [dave, .3, .36, .4], "thu0": [dave, .36, .28, .33], "thu1": [dave, .4, .42, .52], "sus10": [linda, .44, .33, .42], "sus20": [greg, .42, .34, .42], "sus30": [kevin, .4, .3, .37], "fri2": [dave, .36, .34, .4],
  "watch1": [dave, .38, .42, .46], "watch3": [dave, .39, .5, .55], "watch5": [dave, .4, .58, .7], "empty1": [dave, .4, .48, .66], "phone0": [dave, .38, .34, .4], "newguy1": [newguy, .38, .38, .44], "two0": [dave, .38, .36, .46], "two1": [dave, .4, .54, .62], "five2": [dave, .4, .5, .64], "every1": [dave, .4, .36, .46], "wait0": [dave, .37, .34, .39], "wait1": [dave, .39, .38, .54],
  "kevin0": [kevin, .36, .36, .42], "kevin2": [kevin, .5, .42, .46] };
function autoframe(af, p, look, fov, q) { const h = V(0, 0.24, 0).applyMatrix4((af[0].updateWorldMatrix(true, true), af[0].userData.head.matrixWorld)); const vis = 0.56 / lerp(af[2], af[3], q), D = vis / (2 * Math.tan(fov * Math.PI / 360)); const d = p.clone().sub(h); d.y = clamp(d.y, -0.1, 0.12) ; d.normalize(); p.copy(h).addScaledVector(d, D); look.copy(h); look.y -= (0.5 - af[1]) * vis; }
function reset() { everyone.forEach(p => { p.visible = false; rest(p); p.userData.hd.rotation.set(0, 0, 0); p.userData.hd.position.y = 0.21; }); Object.values(heldItems).forEach(h => (h.visible = false)); [fork, mug, phone, phoneSm, partition, deskF, deskGreg, fly].forEach(x => (x.visible = false)); heroFlag.visible = false; theNote.scale.setScalar(0.62); cam3.scale.setScalar(1); cam3.position.set(-0.4, 1.38, 0.24); cam3.rotation.y = 0.9; }
window.renderAt = t => {
  let cut = TL.cuts[0]; for (const c of TL.cuts) if (t >= c.a - 1e-6) cut = c;
  const l = TL.lines[cut.li], env = TL.env[Math.min(TL.env.length - 1, Math.max(0, Math.round(t * 30)))] || 0; let w = -1; l.words.forEach((x, i) => { if (t >= x.s - 0.03) w = i; });
  const c = { t, lt: t - cut.a, st: t - cut.a, k: clamp((t - cut.a) / Math.max(0.01, cut.b - cut.a)), env, w, shake: 0 }; const first = TL.cuts.find(x => x.li === cut.li); c.lt = t - first.a;
  if (cut.key === "phone" && cut.cam.fov === 46) { reset(); feedScene(t, 12); setFeedCam(feedCam, 540 / 960); renderer.setRenderTarget(feedRT); renderer.render(scene, feedCam); renderer.setRenderTarget(null); }
  reset(); cut.fn(c);
  if (cut.cam.feed) setFeedCam(camera, W / H); else { const s = cut.cam, q = easeOut(c.k) * 0.6 + c.k * 0.4; const p = s.from.clone().lerp(s.to, q), k2 = s.look.clone().lerp(s.look2, q); if (cut.af) autoframe(cut.af, p, k2, s.fov, q); const a = c.shake * (0.006 + 0.016 * env); p.x += 0.006 * Math.sin(t * 1.9) + a * Math.sin(t * 73); p.y += 0.005 * Math.sin(t * 2.6) + a * Math.sin(t * 59 + 1); camera.aspect = W / H; camera.fov = s.fov + 3 * (1 - easeOut(c.st / 0.18)); camera.position.copy(p); camera.updateProjectionMatrix(); camera.lookAt(k2); }
  renderer.render(scene, camera); $rage.style.opacity = c.calm ? 0 : clamp((c.shake - 0.5) * 0.9) * (0.35 + 0.5 * env); hud(cut.key, t, c); caption(t, cut.li); return cut.key; };
window.ready = true;
