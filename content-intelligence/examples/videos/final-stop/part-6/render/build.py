b=open('../g7/scene.js').read()
def cut(a,z): i=b.index(a); return b[i:b.index(z,i)]
head=b[:b.index("// ------------------------------------------------------------ outside")]
out=cut("// ------------------------------------------------------------ outside","const poles")
av=cut("// ------------------------------------------------------------ blocky avatars","const SEAT = V(")
lt=cut("// ------------------------------------------------------------ light","let NOW = 0,")
film=b[b.index("// ------------------------------------------------------------ lens"):]
def r(s,a,c):
    assert a in s,a[:100]; return s.replace(a,c,1)
# doorway on the platform side of the main carriage
head=r(head,"  for (const s of xs) {\n    box(0.4, 3.6, LEN, M.low","  for (const s of xs) { const DR = s > 0 && idx === 0, wz = (w, h, m, x, y, L = LEN) => { if (!DR) return box(w, h, L, m, x, y, 0, g); const a = 20.4, c = 25.2, e = L / 2; box(w, h, a + e, m, x, y, (a - e) / 2, g); box(w, h, e - c, m, x, y, (e + c) / 2, g); };\n    wz(0.4, 3.6, M.low, s * 6, 1.8); wz(0.5, 0.35, M.trim, s * 5.92, 3.6); wz(0.14, 4.2, M.out, s * 6.27, 1.5, LEN + 0.4); wz(0.16, 0.45, M.cream, s * 6.29, 3.3, LEN + 0.4); if (DR) { for (const z of [20.25, 25.35]) box(0.7, 6.8, 0.3, M.trim, s * 6.05, 3.3, z, g); box(0.8, 0.12, 4.9, M.metal, s * 6.2, 0.02, 22.8, g); }\n    if (0) box(0.4, 3.6, LEN, M.low")
i=head.index("    if (0) box("); j=head.index("\n",i); line=head[i:j]
# keep only the upper wall and upper trim from the original line
head=head[:i]+"    box(0.4, 3.0, LEN, M.up, s * 6, 8.1, 0, g); box(0.5, 0.3, LEN, M.trim, s * 5.92, 6.75, 0, g);"+head[j:]
i=head.index("    box(0.14, 4.2, LEN + 0.4, M.out, s * 6.27, 1.5, 0, g);"); j=head.index("\n",i); head=head[:i]+"    box(0.14, 3.4, LEN + 0.4, M.out, s * 6.27, 8.3, 0, g);"+head[j:]
head=r(head,"const z = -27 + i * 6; box(0.55","const z = -27 + i * 6; if (DR && i === 8) continue; box(0.55")
head=r(head,"ROWS.forEach(z => { plane(4.5, 3.1","ROWS.forEach(z => { if (DR && z === 24) return; plane(DR && z === 18 ? 4.4 : 4.5, 3.1")
head=r(head,"const led = mesh(new THREE.SphereGeometry(0.09","const led = mesh(new THREE.SphereGeometry(0.09")
# legs with knees
a=av.index("rbox(0.98, 1.6, 0.98, r, pa"); z=av.index("legs.push(hip);",a)
av=av[:a]+"rbox(0.98, 1.15, 0.98, r, pa, 0, -0.5, 0, hip); const kn = group(0, -0.95, 0, hip); rbox(0.96, 0.85, 0.96, 0.12, pa, 0, -0.28, 0, kn); rbox(1.0, 0.42, 1.06, r, std(o.shoe), 0, -0.84, 0.03, kn); hip.userData.kn = kn; "+av[z:]
train="""
const trainG = group(0, 0, 0); trainG.add(...cars, nose, suitcase, umb); { const kids = [...scene.children]; kids.forEach(k => { if (k !== trainG && k.isMesh) trainG.add(k); }); }
const doorsT = [0, 1].map(() => { const d = group(6.48, 0, 0, trainG); box(0.16, 3.2, 2.4, M.out, 0, 1.6, 0, d); box(0.18, 0.45, 2.4, M.cream, 0.01, 3.3, 0, d); box(0.16, 0.5, 2.4, M.out, 0, 6.4, 0, d); for (const s of [-1, 1]) box(0.16, 3, 0.4, M.out, 0, 4.7, s * 1.0, d); plane(1.7, 2.8, M.glass, 0, 4.8, 0, d).rotation.y = Math.PI / 2; return d; });
"""
s=head+train+out+av+cut('// phone + note','// ----')+lt+"trainG.add(...pl, ...cones);\n"+open('../g8/world.js.txt').read().replace('6.6, -21, -Math','6.6, -31, -Math')+open('../g9/room.js.txt').read()+open('../g10/sets.js.txt').read()+open('../g11/sets5.js.txt').read()+open('../g12/sets6.js.txt').read()+open('shots.js.txt').read()+open('../g12/tail6.js.txt').read()+film
s=r(s,"new THREE.WebGLRenderTarget(560, 420","new THREE.WebGLRenderTarget(880, 660")
s=r(s,'"90px VT"]','"90px VT", "60px HA", "60px LB", "700 60px UF", "700 60px OS", "60px OS"]')
s=r(s,'if (kind === "neutral")','if (kind === "talk") { E(44); P(13, [122, 146], [160, 128], [200, 124]); P(13, [390, 146], [352, 128], [312, 124]); g.fillStyle = "#3a1210"; g.beginPath(); g.ellipse(256, 352, 40, 24, 0, 0, 7); g.fill(); g.lineWidth = 8; g.stroke(); }\n  if (kind === "neutral")')
open('scene.js','w').write(s)
h=open('../g8/scene.html').read()
h=h.replace("  #endX { top: 800px;","  #ttl em { display: block; font-style: normal; font-size: 62px; letter-spacing: 5px; margin-top: 12px; }\n  #end { top: 800px;"); h=h.replace('  @font-face { font-family: "VT";','  @font-face { font-family: "HA"; src: url("fonts/HA.woff2"); }\n  @font-face { font-family: "LB"; src: url("fonts/LB.woff2"); }\n  @font-face { font-family: "UF"; src: url("fonts/UF.woff2"); font-weight: 700; }\n  @font-face { font-family: "OS"; src: url("fonts/OS7.woff2"); font-weight: 700; }\n  @font-face { font-family: "OS"; src: url("fonts/OS4.woff2"); font-weight: 400; }\n  @font-face { font-family: "VT";',1); assert '"HA"' in h
open('scene.html','w').write(h)
