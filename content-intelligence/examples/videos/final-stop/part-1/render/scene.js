import * as THREE from "three";
import { RoundedBoxGeometry } from "three/addons/geometries/RoundedBoxGeometry.js";
await Promise.all(["800 90px M", "600 40px M", "italic 600 40px M", "600 90px CZ", "90px PM", "90px VT"].map(f => document.fonts.load(f)));
const W = 1080, H = 1920, D2 = Math.PI / 180, Q = s => document.querySelector(s);
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H); renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap; renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 1.15;
Q("#wrap").prepend(renderer.domElement);
const scene = new THREE.Scene(); scene.background = new THREE.Color(0x020306); scene.fog = new THREE.FogExp2(0x020306, 0.016);
const camera = new THREE.PerspectiveCamera(50, W / H, 0.12, 400);

// ------------------------------------------------------------ helpers
const lerp = (a, b, x) => a + (b - a) * x, clamp = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const ease = x => { x = clamp(x); return x * x * (3 - 2 * x); }, easeOut = x => 1 - Math.pow(1 - clamp(x), 3), back = x => { x = clamp(x); return 1 + 2.7 * Math.pow(x - 1, 3) + 1.7 * Math.pow(x - 1, 2); };
const V = (x, y, z) => new THREE.Vector3(x, y, z), hash = n => { const s = Math.sin(n * 127.1 + 11.7) * 43758.5453; return s - Math.floor(s); };
const std = (color, o = {}) => new THREE.MeshStandardMaterial({ color, roughness: 0.55, ...o }), glow = (color, o = {}) => new THREE.MeshBasicMaterial({ color, toneMapped: false, ...o });
function mesh(geo, mat, x, y, z, p = scene, sh = true) { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); m.castShadow = sh; m.receiveShadow = true; p.add(m); return m; }
const gc = {}, bg = (w, h, d) => gc[[w, h, d]] ??= new THREE.BoxGeometry(w, h, d);
const box = (w, h, d, mat, x, y, z, p, s) => mesh(bg(w, h, d), mat, x, y, z, p, s), rbox = (w, h, d, r, mat, x, y, z, p, s) => mesh(new RoundedBoxGeometry(w, h, d, 3, r), mat, x, y, z, p, s);
const cyl = (a, b, h, mat, x, y, z, p, s, n = 20) => mesh(new THREE.CylinderGeometry(a, b, h, n), mat, x, y, z, p, s), group = (x, y, z, p = scene) => { const g = new THREE.Group(); g.position.set(x, y, z); p.add(g); return g; };
function ctex(w, h, draw, rep) { const c = document.createElement("canvas"); c.width = w; c.height = h; draw(c.getContext("2d"), w, h); const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; if (rep) { t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(...rep); } return t; }
const plane = (w, h, mat, x, y, z, p) => mesh(new THREE.PlaneGeometry(w, h), mat, x, y, z, p, false);

// ------------------------------------------------------------ brick-game materials
const studTex = (c, rx, ry) => ctex(128, 128, g => { g.fillStyle = c; g.fillRect(0, 0, 128, 128); for (const [x, y] of [[32, 32], [96, 32], [32, 96], [96, 96]]) { g.fillStyle = "rgba(0,0,0,.28)"; g.beginPath(); g.arc(x + 3, y + 4, 20, 0, 7); g.fill(); g.fillStyle = c; g.beginPath(); g.arc(x, y, 19, 0, 7); g.fill(); g.strokeStyle = "rgba(255,255,255,.22)"; g.lineWidth = 3; g.beginPath(); g.arc(x, y, 17, 2.6, 5.2); g.stroke(); } }, [rx, ry]);
const woodTex = ctex(256, 256, (g) => { g.fillStyle = "#6b452a"; g.fillRect(0, 0, 256, 256); for (let i = 0; i < 90; i++) { g.fillStyle = `rgba(${hash(i) > .5 ? "30,14,6" : "160,110,70"},${.06 + .12 * hash(i + 9)})`; g.fillRect(0, hash(i * 3) * 256, 256, 1 + hash(i * 7) * 4); } }, [2, 1]);
const fabTex = ctex(128, 128, g => { g.fillStyle = "#8c2f2b"; g.fillRect(0, 0, 128, 128); g.fillStyle = "#a8453a"; for (let x = 0; x < 4; x++) for (let y = 0; y < 4; y++) if ((x + y) % 2) g.fillRect(x * 32 + 6, y * 32 + 6, 20, 20); g.fillStyle = "rgba(0,0,0,.12)"; for (let i = 0; i < 128; i += 4) g.fillRect(i, 0, 1, 128); }, [2, 1]);
const M = { floor: std(0xffffff, { map: studTex("#5a5148", 6, 27), roughness: 0.7 }), aisle: std(0xffffff, { map: studTex("#7a2e2a", 1.5, 27), roughness: 0.75 }), low: std(0x2f5a48), up: std(0xd8c9a2), trim: std(0xffffff, { map: woodTex }), ceil: std(0xcabd9c), fab: std(0xffffff, { map: fabTex, roughness: 0.85 }), dark: std(0x22242a), metal: std(0xb9bcc2, { metalness: 0.55, roughness: 0.35 }), brass: std(0xd0a24a, { metalness: 0.5, roughness: 0.35 }), out: std(0x7a1f24), outB: std(0x25282f), cream: std(0xe2d3a6), glass: new THREE.MeshStandardMaterial({ color: 0x0b1420, transparent: true, opacity: 0.3, roughness: 0.08, metalness: 0.2 }) };

// ------------------------------------------------------------ carriages (z = direction of travel)
const LEN = 54, PITCH = 58, ROWS = [-24, -18, -12, -6, 0, 6, 12, 18, 24], lampMats = [];
const speakers = [], signs = [];
function carriage(zc, idx) {
  const g = group(0, 0, zc), xs = [-1, 1];
  box(12.4, 0.5, LEN, M.floor, 0, -0.25, 0, g); box(3, 0.06, LEN, M.aisle, 0, 0.03, 0, g); box(12.4, 0.4, LEN, M.ceil, 0, 9.8, 0, g); box(12.9, 0.5, LEN + 0.4, M.outB, 0, 10.2, 0, g); box(9, 0.6, LEN + 0.4, M.outB, 0, 10.7, 0, g); box(11, 1.1, LEN - 6, M.outB, 0, -1.1, 0, g);
  for (const s of xs) {
    box(0.4, 3.6, LEN, M.low, s * 6, 1.8, 0, g); box(0.4, 3.0, LEN, M.up, s * 6, 8.1, 0, g); box(0.5, 0.35, LEN, M.trim, s * 5.92, 3.6, 0, g); box(0.5, 0.3, LEN, M.trim, s * 5.92, 6.75, 0, g);
    box(0.14, 4.2, LEN + 0.4, M.out, s * 6.27, 1.5, 0, g); box(0.16, 0.45, LEN + 0.4, M.cream, s * 6.29, 3.3, 0, g); box(0.14, 3.4, LEN + 0.4, M.out, s * 6.27, 8.3, 0, g);
    for (let i = 0; i <= ROWS.length; i++) { const z = -27 + i * 6; box(0.55, 3.2, i === 0 || i === 9 ? 1.2 : 1.6, M.up, s * 6, 5.2, clamp(z, -26.5, 26.5), g); box(0.14, 3.2, 1.6, M.out, s * 6.28, 5.2, clamp(z, -26.5, 26.5), g); }
    ROWS.forEach(z => { plane(4.5, 3.1, M.glass, s * 6.02, 5.15, z, g).rotation.y = -s * Math.PI / 2; box(0.12, 0.14, 4.5, M.trim, s * 5.95, 5.7, z, g, false);
      const b = group(s * 3.7, 0, z, g); rbox(3.7, 0.75, 2.9, 0.16, M.fab, 0, 1.55, 0.2, b); box(3.4, 1.1, 2.3, M.dark, 0, 0.6, 0.1, b); const k = rbox(3.7, 3.7, 0.55, 0.18, M.fab, 0, 3.35, -1.35, b); k.rotation.x = -0.09; box(3.8, 0.2, 0.65, M.trim, 0, 5.2, -1.52, b); cyl(0.09, 0.09, 1.0, M.brass, -s * 1.86, 2.4, -0.6, b); rbox(0.25, 0.25, 2.2, 0.08, M.trim, -s * 1.86, 2.9, 0.2, b); });
    for (const x of [4.5, 5.1, 5.6]) cyl(0.05, 0.05, LEN - 1, M.brass, s * x, 7.6, 0, g, false, 8).rotation.x = Math.PI / 2; ROWS.forEach(z => box(1.7, 0.1, 0.12, M.brass, s * 5.15, 7.52, z + 3, g, false));
  }
  for (const e of xs) { for (const s of xs) { box(4.2, 9.6, 0.5, M.low, s * 3.95, 4.8, e * 26.9, g); box(4.25, 5.4, 0.56, M.up, s * 3.95, 6.9, e * 26.9, g); box(0.25, 7.2, 0.75, M.trim, s * 1.9, 3.6, e * 26.9, g); } box(3.7, 2.4, 0.5, M.up, 0, 8.4, e * 26.9, g); box(4.0, 0.25, 0.75, M.trim, 0, 7.2, e * 26.9, g); if (idx === 1 && e > 0) continue; box(3.6, 0.3, 4, M.dark, 0, -0.1, e * 28.5, g); for (const s of xs) box(0.3, 7.6, 3.6, M.dark, s * 2, 3.6, e * 28.6, g); box(4.2, 0.3, 3.6, M.dark, 0, 7.4, e * 28.6, g);
    const sp = group(-3.6, 8.4, e * 26.5, g); sp.rotation.y = e > 0 ? Math.PI : 0; speakers.push(sp); rbox(2.0, 1.4, 0.3, 0.12, M.dark, 0, 0, 0, sp); for (let i = 0; i < 6; i++) box(1.5, 0.07, 0.06, M.metal, 0, -0.45 + i * 0.18, 0.17, sp, false); const led = mesh(new THREE.SphereGeometry(0.09, 10, 8), glow(0x401010), 0.8, 0.52, 0.17, sp, false); sp.userData.led = led; }
  [-18, 0, 18].forEach((z, j) => { const m = glow(0xffe6b0); m.fog = true; lampMats.push([m, idx, j]); rbox(1.8, 0.22, 4.4, 0.08, M.trim, 0, 9.5, z, g, false); box(1.4, 0.1, 4.0, m, 0, 9.36, z, g, false); });
  for (const e of xs) for (const z of [-3, 3]) { for (const s of xs) { const w = cyl(1.25, 1.25, 0.35, M.metal, s * 4.6, -2.5, e * 18 + z, g, true, 24); w.rotation.z = Math.PI / 2; const h = cyl(0.4, 0.4, 0.42, M.dark, s * 4.6, -2.5, e * 18 + z, g, false, 12); h.rotation.z = Math.PI / 2; } if (z > 0) box(8, 0.6, 8, M.dark, 0, -2.0, e * 18, g); }
  return g;
}
const cars = [-2, -1, 0, 1].map((k, i) => carriage(k * PITCH, k));
// front of the train
const nose = group(0, 0, PITCH + 27.4); box(12.9, 11, 0.6, M.out, 0, 4.6, 0, nose); box(12.95, 0.5, 0.7, M.cream, 0, 3.3, 0, nose); for (const s of [-1, 1]) { box(4.6, 2.7, 0.3, std(0x0a0f16, { roughness: 0.1, metalness: 0.4 }), s * 2.9, 6, 0.3, nose); cyl(0.75, 0.75, 0.4, M.metal, s * 4.4, 1.5, 0.4, nose).rotation.x = Math.PI / 2; const l = cyl(0.58, 0.58, 0.1, glow(0xfff1cc, { fog: false }), s * 4.4, 1.5, 0.63, nose, false); l.rotation.x = Math.PI / 2; const h = new THREE.Sprite(new THREE.SpriteMaterial({ map: ctex(128, 128, g => { const r = g.createRadialGradient(64, 64, 0, 64, 64, 64); r.addColorStop(0, "rgba(255,240,205,.8)"); r.addColorStop(.12, "rgba(255,225,170,.22)"); r.addColorStop(.35, "rgba(255,222,165,.05)"); r.addColorStop(.7, "rgba(255,220,160,.01)"); r.addColorStop(1, "rgba(255,220,160,0)"); g.fillStyle = r; g.fillRect(0, 0, 128, 128); }), blending: THREE.AdditiveBlending, depthWrite: false, fog: false })); h.scale.set(9, 9, 1); h.position.set(s * 4.4, 1.5, 1.2); nose.add(h); }
box(13, 1.2, 1, M.metal, 0, -1.6, 0.5, nose);
// luggage left behind
const bagM = std(0x7b5230), suitcase = group(-5, 8.05, 9.4); rbox(1.5, 1.0, 2.2, 0.15, bagM, 0, 0, 0, suitcase); box(1.55, 0.12, 0.2, M.brass, 0, 0, 0.6, suitcase); box(1.55, 0.12, 0.2, M.brass, 0, 0, -0.6, suitcase);
const umb = group(-2.1, 2.6, 6.5); umb.rotation.z = 0.25; cyl(0.05, 0.24, 2.6, std(0x23324d), 0, 0, 0, umb, true, 8); cyl(0.05, 0.05, 0.8, M.trim, 0, 1.6, 0, umb, true, 8);
// LED destination sign, forward end of the main carriage
const ledC = document.createElement("canvas"); ledC.width = 1024; ledC.height = 224; const ledT = new THREE.CanvasTexture(ledC); ledT.colorSpace = THREE.SRGBColorSpace;
rbox(5.6, 1.4, 0.35, 0.08, M.dark, 0, 8.45, 26.5, scene); const ledP = plane(5.2, 1.14, glow(0xffffff, { map: ledT }), 0, 8.45, 26.3, scene); ledP.rotation.y = Math.PI;
let ledTxt = ""; function led(txt, col = "#ffb02e") { if (ledTxt === txt) return; ledTxt = txt; const g = ledC.getContext("2d"); g.fillStyle = "#0a0805"; g.fillRect(0, 0, 1024, 224); g.fillStyle = col; g.textAlign = "center"; g.textBaseline = "middle"; const L = txt.split("|"); g.font = `${L.length > 1 ? 118 : 170}px VT`; L.forEach((l, i) => g.fillText(l, 512, 112 + (i - (L.length - 1) / 2) * 98)); g.fillStyle = "rgba(0,0,0,.35)"; for (let y = 0; y < 224; y += 6) g.fillRect(0, y, 1024, 2); ledT.needsUpdate = true; }

// ------------------------------------------------------------ outside
const outside = group(0, 0, 0); box(60, 0.5, 400, std(0x15161a, { roughness: 1 }), 0, -5.2, 0, outside, false); for (const s of [-1, 1]) box(0.3, 0.5, 400, M.metal, s * 4.6, -4, 0, outside, false);
const sleepers = Array.from({ length: 60 }, (_, i) => box(12.5, 0.45, 1.3, std(0x4a3626, { roughness: 0.95 }), 0, -4.55, 0, outside, false));
const poles = Array.from({ length: 5 }, () => { const p = group(13, 0, 0, outside); box(0.6, 20, 0.6, M.dark, 0, 4, 0, p, false); box(5, 0.4, 0.4, M.dark, -2, 12, 0, p, false); return p; });
const eyesFar = group(0, 0, 0); for (const s of [-1, 1]) mesh(new THREE.SphereGeometry(0.16, 12, 10), glow(0xffffff, { fog: false }), s * 0.42, 0, 0, eyesFar, false);
const plat = group(0, 0, 0); box(16, 3.4, 130, std(0xffffff, { map: studTex("#6f6d66", 5, 40), roughness: 0.9 }), 15, -2.1, 0, plat, false); box(1.0, 0.08, 130, std(0xd8b640), 7.9, -0.36, 0, plat, false); box(0.5, 26, 130, std(0x3f4a47, { roughness: 1 }), 23, 8, 0, plat, false);
for (let i = -5; i <= 5; i++) { box(1.1, 14, 1.1, std(0x394a45), 17.5, 6.5, i * 12 + 6, plat, false); }
const lampP = []; for (let i = -2; i <= 2; i++) { const m = glow(0x9fc7b8); lampP.push(m); box(0.7, 0.3, 4, m, 16, 12.5, i * 24, plat, false); }
const stSign = ctex(1024, 256, g => { g.fillStyle = "#1c2b3a"; g.fillRect(0, 0, 1024, 256); g.strokeStyle = "#d9d2bd"; g.lineWidth = 12; g.strokeRect(14, 14, 996, 228); g.fillStyle = "#d9d2bd"; g.font = "800 120px M"; g.textAlign = "center"; g.textBaseline = "middle"; g.fillText("S T A T   O N", 512, 134); g.fillStyle = "#1c2b3a"; for (let i = 0; i < 26; i++) { g.beginPath(); g.arc(hash(i) * 1024, hash(i + 40) * 256, 6 + 26 * hash(i + 80), 0, 7); g.fill(); } });
for (const z of [-30, 6, 42]) { const s = plane(12, 3, std(0xffffff, { map: stSign, emissive: 0xffffff, emissiveMap: stSign, emissiveIntensity: 0.25 }), 22.6, 7, z, plat); s.rotation.y = -Math.PI / 2; }

// ------------------------------------------------------------ blocky avatars
const faceTex = {}; function face(kind) { return faceTex[kind] ??= ctex(512, 512, g => { g.lineCap = "round"; g.strokeStyle = g.fillStyle = "#17120f"; const ey = 215, ex = [165, 347]; const E = (h, w = 25) => ex.forEach(x => { g.beginPath(); g.ellipse(x, ey, w, h, 0, 0, 7); g.fill(); g.fillStyle = "#fff"; if (h > 20) { g.beginPath(); g.arc(x + 8, ey - h * 0.42, 8, 0, 7); g.fill(); } g.fillStyle = "#17120f"; });
  const P = (w, ...p) => { g.lineWidth = w; g.beginPath(); g.moveTo(...p[0]); p.length === 3 ? g.quadraticCurveTo(...p[1], ...p[2]) : g.lineTo(...p[1]); g.stroke(); };
  if (kind === "sleep") { ex.forEach(x => P(13, [x - 36, ey], [x, ey + 26], [x + 36, ey])); P(11, [225, 345], [256, 352], [287, 345]); }
  if (kind === "groggy") { E(17, 27); ex.forEach(x => P(13, [x - 38, ey - 16], [x + 38, ey - 16])); P(12, [215, 350], [256, 342], [297, 350]); }
  if (kind === "neutral") { E(44); P(13, [208, 350], [256, 350], [304, 350]); }
  if (kind === "worry") { E(46); P(13, [122, 140], [160, 118], [200, 112]); P(13, [390, 140], [352, 118], [312, 112]); P(13, [198, 366], [256, 330], [314, 366]); }
  if (kind === "scared") { ex.forEach(x => { g.fillStyle = "#fff"; g.beginPath(); g.ellipse(x, ey, 48, 60, 0, 0, 7); g.fill(); g.lineWidth = 9; g.stroke(); g.fillStyle = "#17120f"; g.beginPath(); g.arc(x, ey, 17, 0, 7); g.fill(); }); P(13, [104, 128], [150, 96], [196, 100]); P(13, [408, 128], [362, 96], [316, 100]); g.fillStyle = "#3a1210"; g.beginPath(); g.ellipse(256, 365, 44, 36, 0, 0, 7); g.fill(); g.lineWidth = 9; g.stroke(); } }); }
function avatar(o) { const g = new THREE.Group(), skin = std(o.skin, { roughness: 0.45 }), sh = std(o.shirt, { roughness: 0.6 }), pa = std(o.pants, { roughness: 0.6 }), r = 0.06, legs = [], arms = [];
  for (const s of [-1, 1]) { const hip = group(s * 0.5, 2, 0, g); rbox(0.98, 1.6, 0.98, r, pa, 0, -0.8, 0, hip); rbox(1.0, 0.42, 1.04, r, std(o.shoe), 0, -1.8, 0.02, hip); legs.push(hip); }
  const torso = group(0, 2, 0, g); rbox(2, 2, 1, r, sh, 0, 1, 0, torso);
  for (const s of [-1, 1]) { const a = group(s * 1.5, 1.75, 0, torso); rbox(0.96, 1.15, 0.96, r, sh, 0, -0.32, 0, a); const el = group(0, -0.82, 0, a); rbox(0.92, 0.95, 0.92, 0.14, sh, 0, -0.18, 0, el); rbox(0.98, 0.16, 0.98, 0.05, sh, 0, -0.6, 0, el); rbox(0.86, 0.5, 0.86, 0.12, skin, 0, -0.85, 0, el); a.userData.el = el; arms.push(a); }
  const head = group(0, 2, 0, torso); const prof = [[0, 0], [0.5, 0], [0.62, 0.1], [0.64, 0.2], [0.64, 1.05], [0.62, 1.15], [0.5, 1.25], [0, 1.25]].map(p => new THREE.Vector2(...p)); mesh(new THREE.LatheGeometry(prof, 40), skin, 0, 0.02, 0, head);
  let fm = null; if (!o.shadow) { fm = new THREE.MeshStandardMaterial({ transparent: true, roughness: 0.6, map: face("sleep"), polygonOffset: true, polygonOffsetFactor: -2 }); mesh(new THREE.CylinderGeometry(0.652, 0.652, 1.12, 40, 1, true, -0.86, 1.72), fm, 0, 0.62, 0, head, false);
    rbox(1.1, 0.5, 0.45, 0.16, std(new THREE.Color(o.shirt).multiplyScalar(0.8)), 0, 1.95, -0.55, torso); for (const s of [-1, 1]) cyl(0.035, 0.035, 0.5, std(0xffffff), s * 0.25, 1.55, 0.53, torso, false, 8); rbox(1.2, 0.5, 0.06, 0.03, std(new THREE.Color(o.shirt).multiplyScalar(0.85)), 0, 0.5, 0.51, torso);
    const hm = std(o.hair, { roughness: 0.75 }); rbox(1.42, 0.5, 1.42, 0.2, hm, 0, 1.2, -0.04, head); rbox(1.4, 0.75, 0.55, 0.18, hm, 0, 0.8, -0.48, head); for (let i = 0; i < 7; i++) { const b = rbox(0.5, 0.42, 0.62, 0.12, hm, -0.52 + i * 0.175, 1.34 + 0.12 * hash(i), 0.25 - 0.55 * hash(i + 3), head); b.rotation.set(-0.5 + hash(i) * 0.7, hash(i + 5) - 0.5, 0.7 * (0.5 - i / 6)); } for (let i = 0; i < 4; i++) { const b = rbox(0.4, 0.34, 0.24, 0.09, hm, 0.56 * Math.sin(-0.72 + i * 0.48), 1.04 + 0.05 * (i % 2), 0.56 * Math.cos(-0.72 + i * 0.48), head); b.rotation.set(0, -0.72 + i * 0.48, 0.3 * (i % 2 ? 1 : -1), 'YXZ'); } }
  else { for (const s of [-1, 1]) mesh(new THREE.SphereGeometry(0.1, 12, 10), glow(0xffffff, { fog: false }), s * 0.24, 0.72, 0.6, head, false).scale.set(1, 1.25, 0.5); }
  scene.add(g); return { g, torso, head, legs, arms, set face(k) { if (fm) fm.map = face(k); } }; }
const me = avatar({ skin: 0xe7b48a, shirt: 0xe8742c, pants: 0x2c4a7c, shoe: 0xf0f0f0, hair: 0x3a2415 });
const it = avatar({ skin: 0x050506, shirt: 0x060608, pants: 0x050506, shoe: 0x050506, shadow: 1 }); it.g.scale.set(1.0, 1.42, 1.0); [...it.arms].forEach(a => (a.scale.y = 1.35));
const DN = V(0, -1, 0), qq = () => new THREE.Quaternion();
function reach(p, i, tx, ty, tz) { const a = p.arms[i], el = a.userData.el; p.g.updateWorldMatrix(true, true); const t = p.torso.worldToLocal(V(tx, ty, tz)).sub(a.position), A = 0.82, B = 0.85, d = clamp(t.length(), 0.35, A + B - 0.02), dir = t.normalize(); const x = (A * A - B * B + d * d) / (2 * d), h = Math.sqrt(Math.max(0, A * A - x * x)); const pole = V(i ? 0.55 : -0.55, -1, -0.25); pole.addScaledVector(dir, -pole.dot(dir)).normalize(); const E = dir.clone().multiplyScalar(x).addScaledVector(pole, h); const qu = qq().setFromUnitVectors(DN, E.clone().normalize()), ql = qq().setFromUnitVectors(DN, dir.clone().multiplyScalar(d).sub(E).normalize()); a.quaternion.copy(qu); el.quaternion.copy(qu.invert().multiply(ql)); }
const SEAT = V(4.35, -0.02, -0.35);
function sit(o = {}) { me.g.visible = true; me.g.position.copy(SEAT); me.g.rotation.set(0, 0, 0); me.torso.rotation.set(o.lean ?? -0.06, o.twist ?? 0, o.tilt ?? 0); me.legs.forEach(l => l.rotation.set(-Math.PI / 2, 0, 0)); me.torso.position.y = 2 + 0.018 * Math.sin((o.t ?? NOW) * 1.9); me.arms.forEach((a, i) => { a.position.set(i ? 1.5 : -1.5, 1.75, 0); a.rotation.set(-0.42, 0, (i ? 1 : -1) * 0.05); a.userData.el.rotation.set(-0.62, 0, (i ? -1 : 1) * 0.12); }); me.head.rotation.set(o.hx ?? 0, o.hy ?? 0, o.hz ?? 0, "YXZ"); { const f = o.face ?? "neutral", b = (NOW * 0.37 + 0.2) % 1; me.face = b < 0.045 && f !== "sleep" && f !== "scared" ? "sleep" : f; } }
// phone + note
const phoneC = document.createElement("canvas"); phoneC.width = 600; phoneC.height = 1200; const phoneT = new THREE.CanvasTexture(phoneC); phoneT.colorSpace = THREE.SRGBColorSpace; phoneT.anisotropy = 8; let phS = "";
function phoneScreen(st) { if (st === phS) return; phS = st; const g = phoneC.getContext("2d"); const gr = g.createLinearGradient(0, 0, 0, 1200); gr.addColorStop(0, "#1a2540"); gr.addColorStop(1, "#090b14"); g.fillStyle = gr; g.fillRect(0, 0, 600, 1200); g.fillStyle = "#fff"; g.font = "600 34px M"; g.textAlign = "left"; g.fillText("No service", 44, 70); g.textAlign = "right"; g.fillText("9%", 556, 70); g.textAlign = "center"; g.font = "800 150px M"; g.fillText("??:??", 300, 300); g.font = "600 38px M"; g.fillStyle = "#b9c3dd"; g.fillText("Date unavailable", 300, 372);
  for (let i = 0; i < 4; i++) { const h = 60 + i * 52; g.fillStyle = "#4a5470"; g.beginPath(); g.roundRect(170 + i * 70, 760 - h, 48, h, 10); g.fill(); } if (st === "x") { g.strokeStyle = "#ff3b30"; g.lineWidth = 30; g.lineCap = "round"; g.beginPath(); g.moveTo(180, 540); g.lineTo(425, 765); g.moveTo(425, 540); g.lineTo(180, 765); g.stroke(); g.fillStyle = "#ff5a50"; g.font = "800 62px M"; g.fillText("NO SIGNAL", 300, 880); } else { g.fillStyle = "#b9c3dd"; g.font = "600 44px M"; g.fillText("Searching...", 300, 880); } phoneT.needsUpdate = true; }
const phone = group(0, 0, 0); rbox(0.82, 1.6, 0.12, 0.05, M.dark, 0, 0, 0, phone); plane(0.74, 1.48, glow(0xffffff, { map: phoneT, fog: false }), 0, 0, 0.064, phone);
const noteTex = ctex(900, 720, (g, w, h) => { g.fillStyle = "#e9dcb6"; g.fillRect(0, 0, w, h); for (let i = 0; i < 260; i++) { g.fillStyle = `rgba(120,80,30,${0.03 + 0.05 * hash(i)})`; g.beginPath(); g.arc(hash(i * 2) * w, hash(i * 5) * h, 4 + 40 * hash(i * 9), 0, 7); g.fill(); } g.strokeStyle = "rgba(90,60,30,.35)"; g.lineWidth = 3; g.beginPath(); g.moveTo(w / 2, 0); g.lineTo(w / 2 + 8, h); g.moveTo(0, h / 2); g.lineTo(w, h / 2 - 6); g.stroke();
  g.fillStyle = "#1c1a22"; g.textAlign = "center"; g.font = "74px PM"; g.fillText("If you're reading this,", w / 2, 160); g.fillStyle = "#a8130c"; g.font = "118px PM"; g.fillText("DON'T GET OFF", w / 2, 345); g.fillStyle = "#1c1a22"; g.font = "78px PM"; g.fillText("at the next station.", w / 2, 500); g.strokeStyle = "#a8130c"; g.lineWidth = 9; g.beginPath(); g.moveTo(80, 385); g.quadraticCurveTo(450, 372, 815, 392); g.stroke(); });
const note = group(0, 0, 0); { const p = plane(1.35, 1.08, std(0xffffff, { map: noteTex, roughness: 0.95 }), 0, 0, 0, note); p.castShadow = true; plane(1.35, 1.08, std(0xcdbf98, { roughness: 0.95 }), 0, 0, -0.004, note).rotation.y = Math.PI; }

// ------------------------------------------------------------ light
const hemi = new THREE.HemisphereLight(0x8fa6c8, 0x3a2c22, 0.5); scene.add(hemi);
const spot = new THREE.SpotLight(0xffc987, 260, 40, 1.15, 0.7, 1.7); spot.castShadow = true; spot.shadow.mapSize.set(1024, 1024); spot.shadow.bias = -0.002; spot.shadow.normalBias = 0.09; spot.shadow.camera.near = 0.5; spot.position.set(0.5, 9.2, 2.5); spot.target.position.set(3.4, 1, -0.5); scene.add(spot, spot.target);
const pl = [-18, 0, 18, 40, -58].map(z => { const l = new THREE.PointLight(0xffbe78, 60, 34, 1.7); l.position.set(0, 8.6, z); scene.add(l); return l; });
const key2 = new THREE.PointLight(0xa9c4ff, 0, 20, 1.6); scene.add(key2); const moon = new THREE.DirectionalLight(0x8fb0e8, 0); moon.position.set(30, 25, 60); scene.add(moon);
const cool = new THREE.PointLight(0x9fc7ff, 0, 30, 1.6); scene.add(cool); const headL = new THREE.SpotLight(0xfff0cf, 0, 120, 0.5, 0.6, 1.1); scene.add(headL, headL.target);
const coneM = new THREE.ShaderMaterial({ transparent: true, depthWrite: false, side: THREE.DoubleSide, blending: THREE.AdditiveBlending, uniforms: { k: { value: 1 } }, vertexShader: "varying vec2 u; varying vec3 n, p; void main(){ u = uv; n = normalMatrix * normal; vec4 m = modelViewMatrix * vec4(position, 1.); p = m.xyz; gl_Position = projectionMatrix * m; }", fragmentShader: "varying vec2 u; varying vec3 n, p; uniform float k; void main(){ float f = pow(abs(dot(normalize(n), normalize(p))), 1.6); gl_FragColor = vec4(vec3(1., .78, .5) * k * f * pow(u.y, 1.8) * smoothstep(1.5, 7., length(p)) * .07, 1.); }" });
const cones = []; for (const z of [-18, 0, 18]) for (const f of [1, 0.72, 0.45]) { const m = new THREE.Mesh(new THREE.CylinderGeometry(1.2 * f, 4.2 * f, 9, 28, 1, true), coneM); m.position.set(0, 4.8, z); m.scale.z = 1.4; scene.add(m); cones.push(m); }
const dustG = new THREE.BufferGeometry(), DN0 = 700, dp = new Float32Array(DN0 * 3); dustG.setAttribute("position", new THREE.BufferAttribute(dp, 3)); const dustM = new THREE.PointsMaterial({ color: 0xffdca8, size: 0.05, map: ctex(32, 32, g => { const q = g.createRadialGradient(16, 16, 0, 16, 16, 16); q.addColorStop(0, '#fff'); q.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = q; g.fillRect(0, 0, 32, 32); }), transparent: true, opacity: 0.55, blending: THREE.AdditiveBlending, depthWrite: false }); const dust = new THREE.Points(dustG, dustM); dust.frustumCulled = false; scene.add(dust);
function dustAt(t, z0) { const w = (x, m) => ((x % m) + m) % m; for (let i = 0; i < DN0; i++) { dp[i * 3] = -5.6 + w(hash(i) * 11.2 + 0.12 * t * (hash(i + 5) - 0.5) + 0.15 * Math.sin(t * 0.5 + i), 11.2); dp[i * 3 + 1] = w(hash(i + 900) * 9.2 - 0.09 * t * (0.3 + hash(i + 3)), 9.2); dp[i * 3 + 2] = z0 - 12 + w(hash(i + 1800) * 24 - 0.25 * t, 24); if (Math.hypot(dp[i * 3] - camera.position.x, dp[i * 3 + 1] - camera.position.y, dp[i * 3 + 2] - camera.position.z) < 2.2) dp[i * 3 + 1] = -20; } dustG.attributes.position.needsUpdate = true; }
let NOW = 0, TL, T = {}; const at = (k, i = 0) => TL.by[k].words[i].s, end = k => TL.by[k].end;
// flicker: constant faint buzz, plus blackout windows on story beats
function power(t) { let p = 0.92 + 0.08 * Math.sin(t * 47) * Math.sin(t * 13); for (const [a, b] of T.dips) if (t >= a && t < b) p *= ((t - a) * (a === T.dips[1][0] ? 1.25 : 2.6)) % 1 < 0.42 ? 0.1 : 0.97; for (const [a, b] of T.off) if (t >= a && t < b) p = 0.0; return p; }
// distance travelled: 46 units/s, then braking to a stop
function dist(t) { const v = 46, a = T.brake, d = T.stop - T.brake; if (t < a) return v * t; const x = Math.min(t, T.stop) - a; return v * a + v * (x - x * x / (2 * d)); }
const speed = t => t < T.brake ? 1 : clamp(1 - (t - T.brake) / (T.stop - T.brake));

// ------------------------------------------------------------ shots: [from, look, to, look2, fov]
const WIDE = { wake0: 1.45, lights1: 1.65, look0: 1.5, phone0: 1.6, memory0: 1.55, crackle1: 1.7, pa0: 1.7, pa1: 1.5, pa2: 1.25, paper0: 1.5, paper1: 1.15, reads0: 1.6, note2: 1.6, slow0: 1.5, slow1: 1.25 };
const S = (a, b, a2, b2, fov) => ({ a, b, a2, b2, fov });
const HEAD = V(4.35, 4.6, -0.35);
const SH = {
  wake: () => [[0, S(V(3.55, 4.75, 2.6), V(4.5, 4.5, -0.3), V(3.8, 4.7, 2.1), V(4.45, 4.55, -0.3), 46), c => { const o = ease((c.t - at("wake", 2) - 0.1) / 0.5); sit({ face: c.t < at("wake", 2) + 0.12 ? "sleep" : c.t < at("wake", 4) + 0.15 ? "groggy" : "neutral", tilt: lerp(-0.12, 0, o), hz: lerp(-0.3, 0, o), hx: lerp(0.28, 0, o) + (c.t > at("wake", 4) + 0.15 && c.t < at("wake", 4) + 0.22 ? 0.05 : 0) }); }]],
  train: () => [
    [0, S(V(3.3, 5.2, -0.1), V(1.2, 3.2, 9), V(2.7, 5.9, 0.2), V(0.2, 5.0, 14), 74), c => { sit(); me.torso.visible = false; c.lid = c.st < 0.36 ? 0.5 * ease(c.st / 0.24) * (1 - 0.6 * ease((c.st - 0.24) / 0.12)) : lerp(0.2, 1, ease((c.st - 0.36) / 0.4)); c.focus = V(2, 4, lerp(1.2, 14, ease((c.st - 0.3) / 0.6))); }],
    [at("train", 4) - 0.05, S(V(-3.4, 7.6, 11.5), V(2.6, 3.0, -1.5), V(-1.6, 6.6, 9.2), V(3.1, 3.3, -1.0), 58), c => { sit({ hy: Math.sin(c.st * 2.2) * 0.5, face: "neutral" }); }]],
  dark: () => [
    [0, S(V(-3.0, 5.7, 1.8), V(6, 4.7, 0.5), V(-1.6, 5.6, 1.6), V(6, 4.8, 0.55), 52), c => { sit({ hy: 0.95, twist: 0.25 }); c.focus = HEAD; }],
    [at("dark", 3) - 0.05, S(V(32, 6, 24), V(4, 4.6, 0), V(26, 5.6, 14), V(4, 4.8, -4), 60), c => { sit({ hy: 0.9 }); c.ext = 1; c.ap = 0.5; }]],
  lights: () => [
    [0, S(V(0.2, 4.2, 5.8), V(0.2, 9.4, -1.5), V(0.2, 5.2, 4.8), V(0.2, 9.4, -1.5), 56), c => { sit(); }],
    [at("lights", 4) - 0.12, S(V(2.0, 4.0, 4.6), V(4.3, 4.6, -0.4), V(2.2, 4.0, 4.0), V(4.3, 4.7, -0.4), 46), c => { sit({ hx: -0.42, face: "worry" }); }],
    [at("lights", 7) - 0.05, S(V(0, 4.4, -20), V(0, 4.3, -44), V(0, 4.4, -45), V(0, 4.3, -70), 62), c => { c.wob = 1; }],
    [at("lights", 14) - 0.05, S(V(0, 5.0, -18), V(0, 4.6, 4), V(0, 5.2, -13), V(0, 4.6, 6), 60), c => { sit(); c.wob = 1; }]],
  look: () => [
    [0, S(V(2.7, 5.0, 4.6), V(4.3, 4.4, -0.3), V(3.0, 4.9, 3.6), V(4.35, 4.5, -0.3), 44), c => { const s = c.st; sit({ hy: s < 0.75 ? -0.8 * ease(s / 0.55) : lerp(-0.8, 0.7, ease((s - 0.75) / 0.65)), twist: 0.15 * Math.sin(s * 2 + 3), face: "worry" }); }],
    [at("look", 3) - 0.05, S(V(2.1, 5.6, 3.8), V(0.3, 4.2, -20), V(1.8, 5.5, 2.6), V(0.0, 4.2, -20), 50), c => { sit({ hy: -1.0, twist: -0.75, face: "worry" }); c.focus = V(0, 4, -22); c.ap = 0.8; if (c.t > T.ghost && c.t < T.ghost + 0.5) { it.g.visible = true; it.g.position.set(0, 0, -26.2); it.g.rotation.y = 0; cool.position.set(0, 7, -29.5); cool.intensity = 90; } }]],
  phone: () => [
    [0, S(V(1.5, 5.4, 4.3), V(4.1, 4.0, 0.2), V(1.9, 5.1, 3.8), V(4.2, 4.1, 0.2), 48), c => { const q = ease(c.st / 0.35); sit({ hx: 0.22 * q, face: "neutral" }); holdPhone(q); phoneScreen("s"); }],
    [at("phone", 4) - 0.05, S(V(4.35, 5.5, -0.75), V(4.35, 3.75, 1.85), V(4.35, 5.35, -0.4), V(4.35, 3.78, 1.85), 56), c => { sit({}); me.head.visible = false; pov(); phone.visible = true; phone.scale.setScalar(0.85); const py = 4.0 + 0.02 * Math.sin(c.t * 2.2); phone.position.set(4.35, py, 1.8); phone.rotation.set(-0.55, Math.PI, 0.03 * Math.sin(c.t * 1.3), "YXZ"); reach(me, 0, 4.05, py - 0.95, 1.35); reach(me, 1, 4.98, py - 0.62, 1.5); phoneScreen(c.t > at("phone", 6) ? "x" : "s"); cool.position.set(4.35, 4.6, 1.2); cool.intensity = 3; }]],
  memory: () => [
    [0, S(V(3.6, 4.9, 3.4), V(4.35, 4.6, -0.3), V(4.0, 4.75, 2.1), V(4.35, 4.65, -0.3), 44), c => { sit({ face: "worry", hy: -0.12 + 0.1 * Math.sin(c.st * 2), hx: 0.1 }); reach(me, 0, 3.5, 5.25 + 0.03 * Math.sin(c.st * 5), 0.25); }],
    [at("memory", 8) - 0.05, S(V(-17, 3.5, 122), V(-1, 3.8, 82), V(-11, 2.0, 112), V(-0.5, 4.4, 82), 50), c => { c.ext = 1; c.front = 1; c.ap = 0.5; }]],
  crackle: () => [
    [0, S(V(1.0, 5.6, -0.5), V(-2.0, 7.6, 26), V(-0.5, 6.4, 9), V(-3.0, 8.0, 26), 46), c => { sit({ hx: -0.2, hy: -0.35, face: "neutral" }); c.spk = c.t > at("crackle", 3) ? 1 : 0; }],
    [at("crackle", 3) - 0.03, S(V(-2.4, 7.3, 21.8), V(3.6 - 7.2, 8.35, 26.5), V(-2.9, 7.7, 23.2), V(-3.6, 8.38, 26.5), 40), c => { c.spk = 1; c.shake = 1; }]],
  pa: () => [
    [0, S(V(-3.0, 7.3, 21.5), V(-3.4, 8.3, 26.5), V(-3.3, 7.7, 23.0), V(-3.5, 8.38, 26.5), 42), c => { c.spk = 1; }],
    [at("pa", 2) - 0.06, S(V(1.8, 3.6, 4.4), V(4.3, 4.6, -0.3), V(2.6, 3.8, 3.4), V(4.3, 4.65, -0.3), 46), c => { sit({ hx: -0.25, hy: -0.3, face: "worry" }); c.spk = 1; }],
    [at("pa", 7) - 0.06, S(V(0, 6.2, 11), V(0, 8.3, 26.4), V(0, 7.0, 17.5), V(0, 8.42, 26.4), 40), c => { c.spk = 1; }]],
  paper: () => [
    [0, S(V(2.0, 5.2, 4.2), V(3.9, 3.8, -0.2), V(2.3, 5.3, 3.4), V(3.7, 3.6, 0), 50), c => { const q = ease((c.st - 0.1) / 0.45); sit({ hy: -0.95 * q, hx: 0.35 * q, twist: -0.15 * q, face: "neutral" }); noteOnSeat(); }],
    [at("paper", 4) - 0.05, S(V(2.35, 6.4, 3.0), V(2.6, 2.5, 0.4), V(2.4, 5.4, 2.3), V(2.55, 2.2, 0.4), 50), c => { sit({ hy: -0.95, hx: 0.35, face: "neutral" }); noteOnSeat(); const g = ease((c.t - T.pick + 0.42) / 0.45); if (g > 0) reach(me, 0, ...lp(g, [3.85, 2.95, 0.7], [2.75, 2.35, 0.72])); }]],
  reads: () => [[0, S(V(2.2, 4.7, 3.9), V(4.1, 4.1, 0.1), V(2.6, 4.7, 3.2), V(4.25, 4.2, 0.2), 48), c => { sit({ hx: 0.3, face: "neutral" }); holdNote(ease(c.st / 0.35)); }]],
  note: () => [
    [0, S(V(4.35, 5.3, -0.45), V(4.35, 3.98, 1.9), V(4.35, 5.2, -0.2), V(4.35, 4.0, 1.9), 50), c => { noteHands(c); }],
    [at("note", 4) - 0.05, S(V(4.35, 5.08, 0.1), V(4.35, 4.03, 1.9), V(4.35, 5.02, 0.2), V(4.35, 4.04, 1.9), 49), c => { noteHands(c); c.shake = 0.5; }],
    [at("note", 10) + 0.55, S(V(3.9, 4.75, 2.2), V(4.35, 4.65, -0.3), V(4.1, 4.7, 1.7), V(4.35, 4.68, -0.3), 46), c => { sit({ hx: 0.12, face: "scared" }); }]],
  slow: () => [
    [0, S(V(3.2, 4.9, 3.6), V(4.3, 4.5, -0.2), V(3.5, 4.8, 3.0), V(4.3, 4.55, -0.2), 46), c => { sit({ hx: 0.3 * (1 - ease((c.st - 0.6) / 0.3)), hy: 0.0, face: "scared" }); holdNote(1); }],
    [T.brake, S(V(13, -2.0, 24), V(4, -2.4, 14), V(11.5, -2.2, 21), V(4, -2.4, 13), 50), c => { c.ext = 1; c.spark = 1; c.shake = 0.8; }],
    [at("slow", 11) - 0.05, S(V(-2.4, 5.7, 1.8), V(6, 4.8, 0.5), V(-1.0, 5.6, 1.6), V(6, 4.9, 0.55), 54), c => { sit({ hy: 1.0, twist: 0.3, face: "scared", lean: lerp(0.12, -0.06, ease(c.st / 1.6)) }); plat.visible = true; }],
    [T.stop - 0.5, S(V(-1.0, 4.9, 3.3), V(5.4, 4.6, 0.12), V(-0.7, 4.9, 3.1), V(5.4, 4.65, 0.02), 55), c => { plat.visible = true; const tr = c.t > T.dark + 0.36; sit({ hy: -0.62, twist: -0.3, face: tr ? "scared" : "worry", lean: 0.05 * (1 - ease(c.st / 0.6)) - 0.05 }); if (tr) { it.g.visible = true; it.g.position.set(8.3, -1.4, 0.75); it.g.rotation.y = -Math.PI / 2 + 0.25; cool.position.set(15, 9, -1); cool.intensity = 130; key2.position.set(-0.5, 7, 4.5); key2.intensity = 14; c.shake = 0.7 * (1 - clamp((c.t - T.dark - 0.36) / 0.7)); } c.focus = tr ? HEAD.clone().lerp(V(8.3, 5, 0.75), ease((c.t - T.dark - 0.75) / 0.6)) : HEAD; c.ap = 1.5; }]],
};
const lp = (q, a, b) => a.map((v, i) => lerp(v, b[i], q));
function holdPhone(q) { phone.visible = true; phone.scale.setScalar(0.72); const p = lp(q, [3.5, 2.5, 0.9], [3.85, 3.95, 1.05]); phone.position.set(...p); phone.rotation.set(-0.35, Math.PI - 0.1, 0, "YXZ"); reach(me, 0, p[0] - 0.05, p[1] - 0.72, p[2] - 0.08); }
function noteOnSeat() { reach(me, 0, 3.85, 2.95, 0.7); note.visible = true; note.position.set(2.5, 1.97, 0.45); note.rotation.set(-Math.PI / 2 + 0.03, 0, 0.22, "YXZ"); note.scale.setScalar(0.85); }
function holdNote(q) { note.visible = true; note.scale.setScalar(0.72); const y = lerp(2.5, 3.45, q); note.position.set(4.35, y, 1.0); note.rotation.set(-0.45, Math.PI, 0, "YXZ"); reach(me, 0, 3.72, y - 0.28, 0.82); reach(me, 1, 4.98, y - 0.28, 0.82); }
function pov() { sit({}); me.head.visible = false; me.arms.forEach((a, i) => a.position.set(i ? 1.15 : -1.15, 1.2, 0.35)); }
function noteHands(c) { pov(); note.visible = true; note.scale.setScalar(0.66); const y = 4.1 + 0.02 * Math.sin(c.t * 2.1); note.position.set(4.35, y, 1.75); note.rotation.set(-0.5, Math.PI, 0.025 * Math.sin(c.t * 1.7), "YXZ"); reach(me, 0, 3.62, y - 0.5, 1.55); reach(me, 1, 5.08, y - 0.5, 1.55); cool.color.setHex(0xffd9a8); cool.position.set(3.2, 6.4, 0.4); cool.intensity = 7; }

// ------------------------------------------------------------ titles and subtitles
const $ = Object.fromEntries(["cap", "ttl", "end", "blk", "lidT", "lidB"].map(k => [k, Q("#" + k)]));
function titles(t, c) {
  const to = 1 - clamp((t - end("wake") + 0.1) / 0.7); $.ttl.style.display = to > 0 ? "" : "none"; $.ttl.style.opacity = to; $.ttl.innerHTML = "THE FINAL<br>STOP<small>PART ONE</small>"; $.ttl.style.transform = `scale(${1 + 0.012 * t})`;
  const e1 = clamp((t - T.black - 0.12) / 0.4), e2 = clamp((t - T.black - 0.75) / 0.4); $.end.style.display = e1 > 0 ? "" : "none"; $.end.innerHTML = `<span style="opacity:${e1}">WOULD YOU<br>GET OFF?</span><small style="opacity:${e2}">PART TWO: THE STATION</small>`;
  const l = c.lid ?? 1; $.lidT.style.display = $.lidB.style.display = l < 1 ? "" : "none"; $.lidT.style.transform = `translateY(${-l * 112}%)`; $.lidB.style.transform = `translateY(${l * 112}%)`;
}
const SUB = { wake: "You slowly open your eyes.", train: "You're sitting inside|an old passenger train.", dark: "Outside the windows,|there's nothing but darkness.", lights: "The lights above you flicker,|and the sound of the train moving|echoes through the empty carriages.", look: "You look around.|Nobody else is there.", phone: "You check your phone,|but there's no signal.", memory: "You don't remember|getting on the train,|and you have no idea|where you're going.", crackle: "Suddenly, the speakers crackle.", pa: "Welcome aboard.|We apologize for the delay.|Your destination will be|announced shortly.", paper: "You notice a small piece of paper|on the seat next to you.", reads: "It reads:", note: "If you're reading this,|don't get off|at the next station.", slow: "Before you can think|about what it means,|the train begins slowing down." };
function buildCaps() { TL.caps = []; for (const l of TL.lines) { const q = l.int !== "narr", P = SUB[l.key].split("|"); let n = 0; P.forEach((x, i) => { const k = x.split(" ").length, a = l.words[n], b = l.words[n + k - 1]; n += k; TL.caps.push({ a: a.s, b: b.e, q, x: (q && !i ? "\u201C" : "") + x + (q && i === P.length - 1 ? "\u201D" : "") }); }); if (n !== l.words.length) throw new Error("subtitle mismatch " + l.key); } }
function caption(t) { let k = null, a = 0; TL.caps.forEach((c, i) => { const nx = TL.caps[i + 1], A = c.a - 0.06, B = Math.min(c.b + 0.45, nx ? nx.a - 0.08 : 1e9); if (t >= A && t < B) { k = c; a = Math.min(clamp((t - A) / 0.1), clamp((B - t) / 0.08 + 0.2)); } }); $.cap.style.display = k ? "" : "none"; if (k) { $.cap.className = k.q ? "q" : ""; $.cap.textContent = k.x; $.cap.style.opacity = a; } }

window.setup = tl => { TL = tl; TL.by = Object.fromEntries(tl.lines.map(l => [l.key, l])); buildCaps();
  T.brake = at("slow", 8) - 0.05; T.stop = end("slow") + 1.7; T.dark = end("slow") + 2.0; T.black = tl.duration - 1.8; T.pick = end("paper") + 0.25; T.ghost = at("look", 6) + 0.55;
  T.dips = [[0.5, 0.75], [at("lights", 4) - 0.05, at("lights", 4) + 0.75], [at("lights", 14), at("lights", 15) + 0.3], [T.ghost - 0.1, T.ghost + 0.12], [at("crackle", 3), at("crackle", 3) + 0.45], [at("note", 4), at("note", 6) + 0.2], [T.stop - 0.1, T.dark]]; T.off = [[T.ghost + 0.38, T.ghost + 0.6], [T.dark, 999]];
  TL.cuts = []; tl.lines.forEach((l, i) => { const e = i + 1 < tl.lines.length ? tl.lines[i + 1].start - 0.06 : tl.duration; const s = SH[l.key](); s.forEach((x, j) => TL.cuts.push({ key: l.key + j, a: j ? x[0] : i ? l.start - 0.06 : 0, b: j + 1 < s.length ? s[j + 1][0] : e, cam: x[1], fn: x[2] })); });
  return TL.cuts.map(c => [c.key, +c.a.toFixed(3), +c.b.toFixed(3)]); };
const sparks = Array.from({ length: 46 }, () => box(0.05, 0.05, 0.5, glow(0xffc65a, { fog: false }), 0, 0, 0, scene, false));
window.renderAt = t => { NOW = t;
  let cut = TL.cuts[0]; for (const c of TL.cuts) if (t >= c.a - 1e-6) cut = c; const c = { key: cut.key, t, st: t - cut.a, k: clamp((t - cut.a) / Math.max(0.01, cut.b - cut.a)), shake: 0 };
  me.g.visible = it.g.visible = phone.visible = note.visible = plat.visible = eyesFar.visible = false; me.torso.visible = me.head.visible = true; cool.intensity = key2.intensity = moon.intensity = 0; scene.fog.density = 0.016; M.glass.emissive.setHex(0); M.glass.opacity = 0.3; cool.color.setHex(0x9fc7ff); headL.intensity = 0; sparks.forEach(s => (s.visible = false));
  const pw = power(t); cut.fn(c); const D = dist(t), v = speed(t);
  outside.visible = true; sleepers.forEach((s, i) => (s.position.z = ((((i * 6 - D) % 360) + 360) % 360) - 180)); poles.forEach((p, i) => (p.position.z = ((((i * 90 - D) % 450) + 450) % 450) - 225));
  plat.position.z = 6 + (dist(T.stop) - D); lampP.forEach((m, i) => m.color.setHex(0x9fc7b8).multiplyScalar(t > T.dark ? 0.12 : 0.55 + 0.45 * (hash(Math.floor(t * 2.4) + i) > 0.25 ? 1 : 0)));
  lampMats.forEach(([m, i, j]) => { const loc = i === 0 ? pw : pw * (hash(i * 7 + j) > 0.45 ? 0.75 : 0.06) * (hash(Math.floor(t * 2.4) + i * 5 + j) > 0.12 ? 1 : 0.2); m.color.setHex(0xffe6b0).multiplyScalar(0.05 + 0.95 * loc); });
  pl.forEach((l, i) => (l.intensity = [30, 30, 30, 18, 42][i] * pw)); spot.intensity = 150 * pw; hemi.intensity = 0.16 + 0.14 * pw; coneM.uniforms.k.value = pw; cones.forEach(m => (m.visible = !c.ext)); dust.visible = !c.ext; dustM.opacity = 0.12 + 0.5 * pw; if (!key2.intensity && !c.ext) { key2.position.set(10, 6.2, 1.6); key2.intensity = 24; }
  if (c.ext) { eyesFar.visible = !c.spark; eyesFar.position.set(-4, 6.4, -62); hemi.intensity = c.spark ? 0.9 : 2.6; moon.intensity = c.spark ? 0.8 : 2.4; scene.fog.density = 0.006; if (!c.spark) { M.glass.emissive.setHex(0xffb45a); M.glass.opacity = 0.42; } if (!c.front) { eyesFar.position.set(-26, 16, -52); eyesFar.lookAt(camera.position); } else { headL.position.set(0, 4, 88); headL.target.position.set(0, -6, 122); headL.intensity = 1500; moon.position.set(-30, 25, 90); eyesFar.position.set(20, 14, 40); } }
  if (c.spark) { headL.position.set(16, 6, 26); headL.target.position.set(4, -3, 14); headL.intensity = 150; sparks.forEach((s, i) => { const T0 = 0.28 + 0.2 * hash(i), n = Math.floor(t / T0 + hash(i + 7)), f = t / T0 + hash(i + 7) - n, r = k => hash(i * 13 + n * 3 + k); s.visible = true; s.position.set(4.9 + r(1) * 3.4 * f, -3.7 + r(2) * 5 * f - 5 * f * f, (r(5) > 0.5 ? 15 : 21) - f * (5 + 9 * r(3))); s.scale.setScalar(1.6 - f); s.lookAt(s.position.x + r(1), s.position.y + r(2) - 1.6 * f, s.position.z - 3); }); }
  speakers.forEach(s => { s.userData.led.material.color.setHex(c.spk ? 0xff2a1a : 0x401010); s.scale.setScalar(c.spk ? 1 + 0.02 * Math.sin(t * 90) : 1); });
  led(t < at("pa", 7) ? "THE FINAL STOP|LINE" : t < T.brake ? (Math.floor(t * 5) % 4 ? "NEXT STOP:|???????" : "NEXT STOP:|") : "NOW ARRIVING", t < T.brake ? "#ffb02e" : "#ff4030");
  const s = cut.cam, q = lerp(c.k, ease(c.k), 0.35), p = s.a.clone().lerp(s.a2, q), l = s.b.clone().lerp(s.b2, q);
  const hh = (a, b, c2) => Math.sin(t * a) * 0.5 + Math.sin(t * b + 1.3) * 0.3 + Math.sin(t * c2 + 2.1) * 0.2, amp = (c.ext ? 0.05 : 0.028) + c.shake * 0.02, sh = c.shake * 0.02;
  p.x += amp * hh(1.1, 2.3, 4.7) + sh * Math.sin(t * 61); p.y += amp * hh(1.4, 2.9, 5.3) + sh * Math.sin(t * 53) + (c.ext ? 0 : 0.012 * v * Math.exp(-(((t * 1.55) % 1) * 7))); l.x += amp * 0.7 * hh(0.9, 1.9, 3.7); l.y += amp * 0.7 * hh(1.2, 2.1, 4.1);
  camera.fov = 2 * Math.atan((WIDE[cut.key] ?? 1) * Math.tan(s.fov * D2 / 2)) / D2; camera.position.copy(p); camera.updateProjectionMatrix(); camera.up.set(0.008 * hh(0.7, 1.3, 2.2), 1, 0); camera.lookAt(l); camera.updateMatrixWorld(); if (!c.ext) dustAt(t, p.z + (l.z > p.z ? 6 : -6));
  const fd = V(0, 0, 0), fp = c.focus ?? l; camera.getWorldDirection(fd); const foc = Math.max(0.6, fp.clone().sub(p).dot(fd));
  $.blk.style.opacity = t >= T.black ? 1 : t >= T.dark && t < T.dark + 0.36 ? 1 : clamp(1 - t / 0.25) * 0.55; film(foc, c.ap ?? 1, t); titles(t, c); caption(t); return cut.key; };

// ------------------------------------------------------------ lens: depth of field, bloom, grade, grain
const HF = { type: THREE.HalfFloatType, minFilter: THREE.LinearFilter, magFilter: THREE.LinearFilter };
const rt = new THREE.WebGLRenderTarget(W, H, { ...HF, samples: 4 }); rt.depthTexture = new THREE.DepthTexture(W, H, THREE.UnsignedIntType);
const rB = new THREE.WebGLRenderTarget(W / 2, H / 2, HF), r1 = new THREE.WebGLRenderTarget(W / 4, H / 4, HF), r2 = new THREE.WebGLRenderTarget(W / 4, H / 4, HF);
const fsq = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), fsS = new THREE.Scene(), fsC = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1); fsq.frustumCulled = false; fsS.add(fsq);
const VS = "varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy, 0., 1.); }", COC = "uniform sampler2D tD; uniform float foc, ap; float coc(vec2 p){ float z = texture2D(tD, p).x * 2. - 1.; float d = 2. * .12 * 400. / (400.12 - z * 399.88); return clamp(abs(d - foc) / d * ap * 1.25 - .06, 0., 1.); }";
const mk = (fs, un) => new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: "varying vec2 u; uniform sampler2D tC;" + fs, uniforms: { tC: { value: null }, ...un }, depthTest: false, depthWrite: false, toneMapped: false });
const U = { tD: { value: rt.depthTexture }, foc: { value: 5 }, ap: { value: 1 } };
const mBok = mk(COC + `void main(){ float c0 = coc(u); vec3 s = texture2D(tC, u).rgb; float w = 1.; for (int i = 1; i < 26; i++) { float f = sqrt(float(i) / 25.), a = float(i) * 2.39996; vec2 o = vec2(cos(a), sin(a)) * f * 19. / vec2(${W}., ${H}.); vec2 q = u + o * max(c0, .25); float c = coc(q); float k = c + .03; vec3 x = min(texture2D(tC, q).rgb, vec3(6.)); s += x * k; w += k; } gl_FragColor = vec4(s / w, 1.); }`, U);
const mBr = mk("void main(){ vec3 c = min(texture2D(tC, u).rgb, vec3(4.)); float l = max(c.r, max(c.g, c.b)); gl_FragColor = vec4(c * smoothstep(.95, 2., l), 1.); }", {});
const mGs = mk("uniform vec2 d; void main(){ vec3 s = vec3(0.); float w = 0.; for (int i = -8; i <= 8; i++) { float k = exp(-float(i * i) / 26.); s += texture2D(tC, u + d * float(i)).rgb * k; w += k; } gl_FragColor = vec4(s / w, 1.); }", { d: { value: new THREE.Vector2() } });
const mOut = mk(COC + `uniform sampler2D tB, tG; uniform float t, ex; float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233)) + t * 17.13) * 43758.5453); }
  vec3 aces(vec3 x){ x *= ex; return clamp((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0., 1.); }
  void main(){ vec2 e = (u - .5); vec2 ca = e * dot(e, e) * .006; vec3 a = vec3(texture2D(tC, u + ca).r, texture2D(tC, u).g, texture2D(tC, u - ca).b); float k = smoothstep(.08, .4, coc(u)); vec3 c = mix(a, texture2D(tB, u).rgb, k) + texture2D(tG, u).rgb * .5; c *= 1. - smoothstep(.28, .82, length(e * vec2(.95, .8))) * .72; c = aces(c);
  float l = dot(c, vec3(.2126, .7152, .0722)); c = mix(vec3(l), c, .9); c += vec3(-.006, .004, .014) * (1. - l) ; c *= mix(vec3(.93, 1., 1.06), vec3(1.05, 1., .93), smoothstep(.05, .6, l)); c = pow(max(c, 0.), vec3(1. / 2.2)); c = mix(c, c * c * (3. - 2. * c), .28); c += (h(floor(gl_FragCoord.xy / 1.5)) - .5) * .045 * (1. - .6 * l); gl_FragColor = vec4(c, 1.); }`, { ...U, tB: { value: rB.texture }, tG: { value: r1.texture }, t: { value: 0 }, ex: { value: 0.92 } });
function pass(m, src, dst) { m.uniforms.tC.value = src.texture; fsq.material = m; renderer.setRenderTarget(dst); renderer.render(fsS, fsC); }
function film(foc, ap, t) { U.foc.value = foc; U.ap.value = ap; for (const m of [mBok, mOut]) { m.uniforms.foc.value = foc; m.uniforms.ap.value = ap; } mOut.uniforms.t.value = Math.floor(t * 24) % 97; renderer.toneMapping = THREE.NoToneMapping; renderer.setRenderTarget(rt); renderer.render(scene, camera); pass(mBok, rt, rB); pass(mBr, rB, r1); for (const s of [1, 2.2]) { mGs.uniforms.d.value.set(s * 4 / W, 0); pass(mGs, r1, r2); mGs.uniforms.d.value.set(0, s * 4 / H); pass(mGs, r2, r1); } pass(mOut, rt, null); }
window.ready = true;
