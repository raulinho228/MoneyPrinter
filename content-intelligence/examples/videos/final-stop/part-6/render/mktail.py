"""tail6.js.txt is made from Part 5's tail: same titles, light set-ups and renderer, without the monitor wall."""
s=open('../g11/tail.js.txt').read()
def r(a,b,n=1):
    global s
    assert a in s,a[:90]; s=s.replace(a,b,n)
def cut(a,z,b):
    global s
    i=s.index(a); j=s.index(z,i); s=s[:i]+b+s[j:]
r("PART FIVE</small><em>The Control Room</em>","${PT[0]}</small><em>${PT[1]}</em>"); r('TICKETS,<br>PLEASE.','${PT[2]}')
r("t - T.black - 0.12","t - T.black - (T.card ?? 0.12)"); r("t - T.black - 0.6)","t - T.black - (T.card ?? 0.12) - 0.5)")
cut("const SUB = {","function buildCaps","")
cut('T.ttl = at("follow"',"TL.cuts = []",'T.look = -1; T.miss = 0; times(); ')
r('const e = end("pa2");','')
r("i ? l.start - 0.06 : 0","i ? l.start - (LEAD[l.key] ?? 0.06) : 0"); r("tl.lines[i + 1].start - 0.06","tl.lines[i + 1].start - (LEAD[tl.lines[i + 1].key] ?? 0.06)")
r("const allL = [...pl,","const allL = [...psL.map(x => x[0]), ...pl,")
r("allL.forEach(l => (l.intensity = 0));","allL.forEach(l => (l.intensity = 0)); if (c.set === 'pass') { psL.forEach(([l, z]) => { l.intensity = 34 * lampK(c, z); }); pgMs.forEach(([m, z]) => { const k = lampK(c, z); m.color.setHex(0xffdca0).multiplyScalar(0.03 + 0.97 * k); m.userData.cm.uniforms.k.value = k; }); }")
r("shaft: [0x070605, 0.02],","shaft: [0x070605, 0.02], pass: [0x0b0a07, 0.016],")
r("scene.fog.color.setHex(F[0]);","if (c.void) { F[0] = 0x06070c; F[1] = 0.006; } if (c.fog) F[1] = c.fog; scene.fog.density = F[1]; scene.fog.color.setHex(F[0]);")
r("function hideAll() {","const lampK = (c, z) => (c.lampOn ? 1 : 0) * (c.lampZ !== undefined ? clamp((z - c.lampZ) / 0.8 + 0.5) : 1);\nfunction hideAll() { dblF.opacity = meF.opacity = 1; fade(it, 1); pas.forEach(p => fade(p, 1));")
r("of [con.g,","of [dbl.g, kitA.g, kitB.g, ticket, memG, pg, phone, note, con.g,")
cut('if (S0 === "cr") {','st.visible = S0','if (S0 === "cr") { cdoor.rotation.y = -1.75 * (c.door5 ?? 0); hallM.color.setHex(0xffb060).multiplyScalar(0.55 * (c.hall ?? 0)); setClock("321"); vled.material.color.setHex(0x7a1510); cled.material.color.setHex(0x301010); mons.forEach(m => (m.m.uniforms.on.value = 0)); bigM.uniforms.on.value = 0; }\n  conEyes.forEach(e => (e.visible = !!c.eyes)); conMouth.visible = c.mouth !== undefined; mthM.map = mthT[c.mouth ? 1 : 0]; pg.visible = S0 === "pass"; if (c.gx) torchG.visible = false;\n  ')
r('trip.visible = sky.visible = S0 === "train";','trip.visible = sky.visible = S0 === "train" && !c.void; outside.visible = outside.visible && !c.void;')
r("LL" if False else 'led(S0 === "train" ? "<  <  <"','led(c.led ?? S0 === "train" ? c.led ?? "<  <  <"')
cut("function feeds(","window.renderAt","function feeds() { if (fedDone || !TL.pics) return; fedDone = 1; FEEDS.forEach(([i, p, l, f, fn]) => snapTo(fRTs[i], [p, l, f], fn, newC(8), 8)); }\n")
r("const s = cut.cam; { hideAll(); const c0 = mk(); cut.fn(c0); if (c0.set === \"cr\") feeds(t, c0.big); }","const s = cut.cam; feeds();")
r("drawer.position.z = 12.2; pbtn.position.z = -0.9; ","")
cut("  { const u = bigM.uniforms;","  const hh =","")
r("$.blk.style.opacity = t >= T.black ? 1 : clamp(1 - t / 0.25) * 0.4;","$.blk.style.background = c.white ? '#fff' : '#000'; $.blk.style.opacity = t >= T.black ? 1 : Math.max(clamp(1 - t / 0.25) * 0.4, c.white ?? 0, c.dark ?? 0);")
r('st.visible = S0','moonM.uniforms.k.value = c.mk ?? 1; vines.visible = !c.novine; ferns.forEach(f => (f.visible = !c.nofern)); st.visible = S0')
open('tail6.js.txt','w').write(s)
