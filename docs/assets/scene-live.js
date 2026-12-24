// The living moss: a rendered scene at dawn, moved by wind, with stalks that grow on it
// and a small light that follows the cursor.
// If the browser can't do this, or the person prefers less motion, the still photograph stays.
{
const box = document.querySelector('.photo');
const still = box.querySelector('img');
const calm = matchMedia('(prefers-reduced-motion: reduce)');
const here = document.currentScript.src.replace(/[^/]*$/, '');
const kind = matchMedia('(max-width: 760px)').matches ? 'tall' : 'wide';
const S = SCENE[kind];
const [IW, IH] = kind === 'tall' ? [864, 1536] : [2240, 1260];
const AR = IH / IW;                      // everything below is measured in picture widths
const BLUR = [0, .018, .04, .08, .14, .24];

const WIND = `
float wind(float x, float t){
  float a = .5 + .5*sin(x*4.2 - t*.95 + 1.4*sin(t*.23));
  float b = .5 + .5*sin(x*9.7 - t*1.7 + 2.*sin(t*.37));
  return (.16 + .84*a*a)*(.72 + .28*b)*(.76 + .24*sin(t*.15));
}`;
const wind = (x, t) => {
  const a = .5 + .5 * Math.sin(x * 4.2 - t * .95 + 1.4 * Math.sin(t * .23));
  const b = .5 + .5 * Math.sin(x * 9.7 - t * 1.7 + 2 * Math.sin(t * .37));
  return (.16 + .84 * a * a) * (.72 + .28 * b) * (.76 + .24 * Math.sin(t * .15));
};
const ZOOM = 1.024, SWAY = .034;         // room at the edges for the view to shift with the cursor
const GLOW = kind === 'tall' ? [.74, .60] : [.76, .45];

const MOSS_V = `attribute vec2 p; varying vec2 uv; void main(){ uv = vec2(p.x, 1.-p.y); gl_Position = vec4(p*2.-1., 0, 1); }`;
const MOSS_F = `precision highp float; varying vec2 uv;
uniform sampler2D plate, depth, move, lamps; uniform float t, ar, lit, rush; uniform vec2 look, fly, glow; uniform vec4 lamp;
${WIND}
float h(vec2 p){ vec3 q = fract(vec3(p.xyx)*.1031); q += dot(q, q.yzx + 33.33); return fract((q.x+q.y)*q.z); }
float n(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f);
  return mix(mix(h(i),h(i+vec2(1,0)),f.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x), f.y); }
float fbm(vec2 p){ return .55*n(p) + .28*n(p*2.1+7.) + .17*n(p*4.3+3.); }
vec3 lampAt(vec2 u, vec2 cell){ return texture2D(lamps, (clamp(u, .004, .996) + cell)*.5).rgb; }
void main(){
  vec2 u0 = (uv - .5)/${ZOOM} + .5;
  vec3 g = texture2D(depth, u0).rgb;                    // exact distance, softened distance, is it moss
  float e = mix(.25, g.g, g.b);
  vec2 u = u0 - look*(e - .54)*${SWAY};                 // near things slide more than far ones
  g = texture2D(depth, u).rgb; e = mix(.25, g.g, g.b);
  float s = e*1.85, on = g.b;
  vec2 to = vec2(u.x - fly.x, (u.y - fly.y)*ar);
  float near = exp(-dot(to, to)/.018);
  // every shoot leans by its own height and timing: roots hold still, tips move
  vec3 m = texture2D(move, u).rgb;                      // height on the shoot, and its rhythm as a direction
  float x = (u.x - .5)/max(s, .3) + .5;
  float w = wind(x, t) + rush*near*1.3;
  float a0 = t*2.7 + x*11.;
  float beat = (sin(a0)*(m.g*2. - 1.) + cos(a0)*(m.b*2. - 1.))*1.3;
  float tip = m.r*m.r*1.5;
  vec2 d = vec2(.0030*w + .0015*w*beat, .0008*w + .0005*w*beat)*tip*s*on;
  vec2 q = u - vec2(d.x, d.y/ar);
  vec3 c = texture2D(plate, q).rgb;
  c *= 1. + on*tip*(.16*(w - .4) + .13*w*beat);
  // the light you carry: photographs of the same moss lit from four places, mixed by where you are
  vec3 l = lampAt(q, vec2(0,0))*lamp.x + lampAt(q, vec2(1,0))*lamp.y + lampAt(q, vec2(0,1))*lamp.z + lampAt(q, vec2(1,1))*lamp.w;
  l *= lit*(.22 + 1.1*exp(-dot(to, to)/.075));
  c = 1. - (1. - c)*(1. - min(l, 1.));
  // mist lying between the cushions, and slow shafts of light through it
  float far = clamp((3./max(e, .2) - 5.6)/6., 0., 1.);
  vec2 a = vec2(u.x*2.6, u.y*ar*7.);
  float fog = fbm(a + vec2(-t*.045, t*.012))*fbm(a*1.7 + vec2(-t*.08, 4.));
  float band = exp(-pow((u.y - glow.y - .02)/.17, 2.));
  float sun = exp(-(pow((u.x - glow.x)/.5, 2.) + pow((u.y - glow.y + .06)/.26, 2.)));
  vec3 dawn = vec3(.78, .78, .42);
  c = mix(c, dawn*(.16 + .66*sun), clamp(far*band*fog*(.35 + .75*sun), 0., .42));
  vec2 r = vec2(u.x - 1.02, (u.y + .16)*ar); float ang = atan(r.x, r.y);
  float ray = smoothstep(.34, .98, fbm(vec2(ang*9., t*.05)))*smoothstep(1.15, .15, length(r));
  c += dawn*ray*.17*(1. - on*.55);
  c += dawn*near*lit*.05*(1. - on);
  c = mix(vec3(dot(c, vec3(.25, .65, .10))), c, 1.05);   // a little more colour, deeper shadows
  c = mix(c, c*c*(3. - 2.*c), .38);
  gl_FragColor = vec4(c + (h(gl_FragCoord.xy + fract(t)*61.) - .5)/200., 1);
}`;
// one stalk: a bent ribbon (kind 0) or its tip (kind 1)
const STALK_V = `attribute vec2 p; uniform float ar, kind, len, lean, bend, half_, size; uniform vec2 base, tip, turn;
varying vec2 q, at;
void main(){
  vec2 c;
  if (kind < .5) {
    float a = lean + bend*p.y, k = abs(bend) < .001 ? .001 : bend;
    vec2 o = vec2(cos(lean) - cos(lean + k*p.y), sin(lean + k*p.y) - sin(lean))*len/k;
    c = base + vec2(o.x, -o.y) + vec2(cos(a), sin(a))*(p.x*2.-1.)*half_*(1.25 - .55*p.y);
    q = vec2(p.x*2.-1., p.y);
  } else {
    vec2 l = (p - .5)*2.*size + vec2(.015, .043)*turn.y;   // the capsule is drawn off centre
    c = tip + vec2(l.x*cos(turn.x) + l.y*sin(turn.x), l.x*sin(turn.x) - l.y*cos(turn.x));
    q = p;
  }
  at = vec2(c.x, c.y/ar);
  gl_Position = vec4(at.x*2.-1., 1.-at.y*2., 0, 1);
}`;
const STALK_F = `precision highp float; varying vec2 q, at; uniform float kind, dist, soft, cover, alpha, ar, lit; uniform vec2 cell, fly, look, glow; uniform sampler2D tips, depth;
void main(){
  vec2 u = (at - .5)/${ZOOM} + .5;
  float e = texture2D(depth, u - look*(3./dist - .54)*${SWAY}).r;
  float seen = e < .2 ? 1. : smoothstep(dist - .55, dist - .25, 3./e);
  vec4 c;
  if (kind < .5) {
    float x = abs(q.x), disc = sqrt(max(0., 1. - x*x))*1.273, bar = 1. - smoothstep(.5, 1., x);
    float a = cover*mix(bar, disc, soft)*smoothstep(0., .16, q.y)*(1. - soft*smoothstep(.72, 1., q.y));
    vec3 shade = vec3(.15,.07,.035), edge = vec3(.60,.42,.22);
    vec3 col = mix(shade, edge, smoothstep(.0, .75, q.x)); col = mix(col, vec3(.34,.22,.11), soft);
    c = vec4(mix(col*vec3(.75,.95,.6), col, smoothstep(.0, .5, q.y)), 1.)*min(a, 1.);
  } else c = texture2D(tips, (cell + vec2(q.x, 1.-q.y))/vec2(6., 3.));
  float sun = exp(-pow((u.x - glow.x)/.5, 2.));
  vec2 to = vec2(at.x - fly.x, (at.y - fly.y)*ar);
  c.rgb *= .82 + .55*sun*(1. + soft) + 1.5*lit*exp(-dot(to, to)/.022);
  c.rgb = mix(c.rgb, vec3(.70,.62,.34)*c.a, soft*.3*sun);
  gl_FragColor = min(c, vec4(c.a))*seen*alpha;
}`;
// drifting spores (hard 1: out of focus discs) and the light itself (hard 0)
const MOTE_V = `attribute vec2 p; uniform vec2 at; uniform float size, ar; varying vec2 q;
void main(){ q = p*2.-1.; vec2 c = at + q*vec2(size, size/ar); gl_Position = vec4(c.x*2.-1., 1.-c.y*2., 0, 1); }`;
const MOTE_F = `precision highp float; varying vec2 q; uniform float hard; uniform vec3 tint;
void main(){ float r = length(q); float a = hard > .5 ? (1. - smoothstep(.78, 1., r))*(.72 + .28*smoothstep(.45, .9, r)) : exp(-r*r*60.) + .22*exp(-r*r*5.)*(1. - smoothstep(.7, 1., r));
  gl_FragColor = vec4(tint*a, 0); }`;

const load = (src) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = here + src; });

async function live() {
  const cv = document.createElement('canvas');
  const gl = cv.getContext('webgl', { alpha: false, antialias: false, powerPreference: 'low-power' });
  if (!gl) throw 0;
  const prog = (v, f) => {
    const p = gl.createProgram();
    for (const [type, src] of [[gl.VERTEX_SHADER, v], [gl.FRAGMENT_SHADER, f]]) {
      const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); gl.attachShader(p, s);
      if (!gl.getShaderParameter(s, gl.COMPILE_STATUS)) throw new Error(gl.getShaderInfoLog(s));
    }
    gl.bindAttribLocation(p, 0, 'p'); gl.linkProgram(p);
    const u = {}; const n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
    for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(p, i); u[a.name] = gl.getUniformLocation(p, a.name); }
    return { p, u };
  };
  const moss = prog(MOSS_V, MOSS_F), stalk = prog(STALK_V, STALK_F), mote = prog(MOTE_V, MOTE_F);
  const imgs = await Promise.all([`moss-${kind}-bare.webp`, `depth-${kind}.png`, `move-${kind}.webp`, `lamps-${kind}.webp`, 'tips.png'].map(load));
  gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE);
  imgs.forEach((im, i) => {
    gl.activeTexture(gl.TEXTURE0 + i); gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, i === 4);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, im);
    for (const [k, v] of [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR]]) gl.texParameteri(gl.TEXTURE_2D, k, v);
  });
  const N = 24, strip = [0, 0, 1, 0, 0, 1, 1, 1];
  for (let i = 0; i <= N; i++) strip.push(0, i / N, 1, i / N);
  gl.generateMipmap(gl.TEXTURE_2D);                    // the tips atlas, still bound
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(strip), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 2, gl.FLOAT, false, 0, 0);
  gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);

  // places to grow
  const spots = [];
  for (let i = 0; i < S.p.length; i += 3) spots.push({ x: S.p[i], y: S.p[i + 1] * AR, d: S.p[i + 2] });
  const R = (a, b) => a + Math.random() * (b - a);
  const MAX = kind === 'tall' ? 40 : 76, up = [];
  const row = (d) => d < 6.7 ? 0 : d > 8.7 ? 2 : 1;        // in focus, middle, the blurred row at the back
  const free = (want) => {
    const kin = up.filter((o) => row(o.s.d) === want);
    const by = Math.random() < .72 && kin.length ? kin[Math.random() * kin.length | 0].s : null;   // they come up in groups
    let best, score = 9;
    for (let k = 0; k < 60; k++) {
      const s = spots[Math.random() * spots.length | 0];
      if (row(s.d) !== want || up.some((o) => o.s === s || Math.hypot(o.s.x - s.x, o.s.y - s.y) < .055 / s.d)) continue;
      if (!by) return s;
      const far = Math.hypot(by.x - s.x, by.y - s.y); if (far < score) { score = far; best = s; }
    }
    return best;
  };
  function sprout(t, age = 0) {
    const n = [0, 0, 0]; up.forEach((o) => n[row(o.s.d)]++);
    const lack = [.34, .24, .42].map((share, i) => share - n[i] / MAX);
    const s = free(lack.indexOf(Math.max(...lack))); if (!s) return;
    const px = S.f / s.d * ZOOM, scale = R(.62, 1.02), blur = S.a * Math.abs(s.d - S.z) / S.z / scale;
    let lvl = 0; BLUR.forEach((b, i) => { if (Math.abs(b - blur) < Math.abs(BLUR[lvl] - blur)) lvl = i; });
    up.push({ s, k: px * scale, H: R(.34, .74), v: Math.random() * 3 | 0, lvl, blur, lean: R(-.1, .1), curl: R(.02, .2), ph: R(0, 6.3),
      born: t - age, grow: R(4, 7.5), life: R(26, 70), b: 0, vb: 0, tip: [0, 0] });
    up.sort((a, b) => b.s.d - a.s.d);
  }
  const ease = (x) => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
  for (let i = 0; i < MAX * .5; i++) sprout(0, R(3, 20));

  // spores in the air
  const air = [];
  const drift = (o = {}) => Object.assign({ x: R(-.05, 1.05), y: R(.1, .8), z: Math.random(), vx: 0, vy: 0, ph: R(0, 6.3), age: R(0, 14), life: R(10, 22) }, o);
  for (let i = 0; i < (kind === 'tall' ? 26 : 46); i++) air.push(drift());

  // the light: follows the cursor or finger, and wanders by itself when left alone
  const fly = { x: .3, y: .5, vx: 0, vy: 0, lit: 0, rush: 0 }, aim = { x: .3, y: .5, at: -99 }, look = [0, 0];
  let t = 0, next = 1;
  const point = (e) => {
    const b = cv.getBoundingClientRect(), k = Math.max(b.width, b.height / AR), y = (e.clientY - b.top - b.height / 2) / (k * AR) + .5;
    if (y < -.25 || y > 1.05) return;
    aim.x = (e.clientX - b.left - b.width / 2) / k + .5; aim.y = y; aim.at = t;
  };
  addEventListener('pointermove', point, { passive: true });
  addEventListener('pointerdown', (e) => {
    point(e); if (aim.at !== t || e.target.closest?.('a,button,summary,label,pre')) return;
    // touch the moss and the nearest stalks let go of their spores
    up.filter((o) => o.g > .8).sort((a, b) => Math.hypot(a.tip[0] - aim.x, a.tip[1] / AR - aim.y) - Math.hypot(b.tip[0] - aim.x, b.tip[1] / AR - aim.y)).slice(0, 3)
      .forEach((o) => { for (let i = 0; i < 9 && air.length < 150; i++) air.push(drift({ x: o.tip[0], y: o.tip[1] / AR, z: R(.3, .6), vx: R(-.03, .06), vy: R(-.09, -.01), age: 0, life: R(4, 8), once: true })); });
  });

  const LAMP = kind === 'tall' ? [-.12, .65, 1.41, 2.2] : [-.09, .30, .70, 1.09];
  const set = (u, o) => { for (const k in o) { const v = o[k]; if (v.length) gl[`uniform${v.length}fv`](u[k], v); else gl.uniform1f(u[k], v); } };
  gl.useProgram(moss.p); ['plate', 'depth', 'move', 'lamps'].forEach((k, i) => gl.uniform1i(moss.u[k], i)); set(moss.u, { ar: AR, glow: GLOW });
  gl.useProgram(stalk.p); gl.uniform1i(stalk.u.depth, 1); gl.uniform1i(stalk.u.tips, 4); set(stalk.u, { ar: AR, glow: GLOW });
  gl.useProgram(mote.p); set(mote.u, { ar: AR });
  const shift = (x, y, e) => [(x + look[0] * (e - .54) * SWAY - .5) * ZOOM + .5, (y + look[1] * (e - .54) * SWAY - .5) * ZOOM + .5];

  function frame(dt) {
    t += dt;
    if (t > next && up.length < MAX) { sprout(t); next = t + (up.length < MAX * .85 ? R(.25, .8) : R(.9, 2.4)); }
    const idle = t - aim.at > 5;
    const ax = idle ? .5 + .36 * Math.sin(t * .17 + 4) : aim.x, ay = idle ? GLOW[1] + .07 + .05 * Math.sin(t * .41) : aim.y;
    fly.vx += ((ax - fly.x) * (idle ? 1.5 : 34) - fly.vx * (idle ? 2.4 : 9)) * dt; fly.vy += ((ay - fly.y) * (idle ? 1.5 : 34) - fly.vy * (idle ? 2.4 : 9)) * dt;
    fly.x += fly.vx * dt; fly.y += fly.vy * dt;
    fly.lit += ((idle ? .5 : .95) - fly.lit) * Math.min(1, dt * 1.6);
    fly.rush += (Math.min(1, Math.abs(fly.vx) * 1.3) - fly.rush) * Math.min(1, dt * 5);
    look[0] += ((idle ? .25 * Math.sin(t * .11) : (aim.x - .5) * 1.7) - look[0]) * Math.min(1, dt * 1.8);
    look[1] += ((idle ? 0 : (aim.y - .5) * .7) - look[1]) * Math.min(1, dt * 1.8);
    const flicker = fly.lit * (.93 + .07 * Math.sin(t * 2.7) * Math.sin(t * 1.3));
    const fu = [(fly.x - .5) / ZOOM + .5, (fly.y - .5) / ZOOM + .5];
    const lamp = LAMP.map((x, i) => Math.max(0, 1 - Math.abs(fly.x - x) / (LAMP[1] - LAMP[0])));

    gl.viewport(0, 0, cv.width, cv.height);
    gl.disable(gl.BLEND); gl.useProgram(moss.p);
    set(moss.u, { t, look, fly: fu, lit: flicker, rush: fly.rush, lamp });
    gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);

    gl.enable(gl.BLEND); gl.useProgram(stalk.p); set(stalk.u, { look, fly: [fly.x, fly.y], lit: flicker });
    const px = 1 / cv.width;
    for (let i = up.length - 1; i >= 0; i--) if (t - up[i].born > up[i].life + 6) up.splice(i, 1);
    for (const o of up) {
      const age = t - o.born, g = o.g = ease(age / o.grow) * (1 - ease((age - o.life) / 6));
      if (g < .01) continue;
      const e = 3 / o.s.d, [bx, by] = shift(o.s.x, o.s.y / AR, e);
      const w = wind((o.s.x - .5) / Math.max(e * 1.85, .3) + .56, t - .12);
      const dx = o.tip[0] - fly.x, dy = o.tip[1] - fly.y * AR, close = Math.exp(-(dx * dx + dy * dy) / .012);
      // a damped spring: gusts and the passing light push it over, it swings back
      const pull = o.curl + w * .24 + Math.sin(t * 3.1 + o.ph) * .035 * (.4 + w) + close * Math.max(-.7, Math.min(.7, fly.vx * 1.5));
      o.vb += ((pull - o.b) * 21 - o.vb * 2.7) * dt; o.b += o.vb * dt;
      const bend = o.b + (1 - g) * (1 - g) * 1.5;           // young stalks are hooked and straighten up
      const len = o.H * o.k * g, lean = o.lean * g, k = Math.abs(bend) < .001 ? .001 : bend;
      const base = [bx, by * AR + .014 * o.k];
      const tip = o.tip = [base[0] + (Math.cos(lean) - Math.cos(lean + k)) * len / k, base[1] - (Math.sin(lean + k) - Math.sin(lean)) * len / k];
      const wide = .0030 * o.k, r = Math.max(o.blur * o.k / 2, wide, .7 * px), soft = Math.min(1, Math.max(0, r / wide - 1) / 2);
      const cap = o.k * Math.min(1, .3 + .7 * Math.max(0, (g - .3) / .7)), alpha = Math.min(1, g * 6);
      set(stalk.u, { kind: 0, dist: o.s.d, len, lean, bend: k, half_: r * (1 + .4 * (1 - soft)), base, soft, cover: Math.min(1, wide / r * (1 + soft * 1.6)), alpha });
      gl.drawArrays(gl.TRIANGLE_STRIP, 4, (N + 1) * 2);
      set(stalk.u, { kind: 1, tip, soft: Math.min(1, o.blur * 5), turn: [lean + k * 1.12, cap], size: (.056 + BLUR[o.lvl] / 2) * cap, cell: [o.lvl, o.v] });
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }

    gl.blendFunc(gl.ONE, gl.ONE); gl.useProgram(mote.p);
    for (let i = air.length - 1; i >= 0; i--) {
      const o = air[i]; o.age += dt;
      if (o.age > o.life) { if (o.once) air.splice(i, 1); else Object.assign(o, drift({ age: 0 })); continue; }
      const w = wind(o.x + .3, t), dx = o.x - fly.x, dy = (o.y - fly.y) * AR, close = Math.exp(-(dx * dx + dy * dy) / .012);
      o.vx += ((.006 + .022 * w + .006 * Math.sin(t * .7 + o.ph)) - o.vx) * dt * .9 + close * fly.vx * dt * 1.6;
      o.vy += ((.006 * Math.sin(t * .5 + o.ph * 2) - .004) - o.vy) * dt * .9 + close * fly.vy * dt * 1.6;
      o.x += o.vx * dt; o.y += o.vy * dt;
      const off = Math.abs(o.z - .45) * 2, size = .0011 + .0105 * off * off;     // size of the blur
      const sun = Math.exp(-(((o.x - GLOW[0]) / .42) ** 2 + ((o.y - GLOW[1] + .04) / .3) ** 2));
      const fade = Math.min(1, o.age / 2, (o.life - o.age) / 2) * (.7 + .3 * Math.sin(t * 1.6 + o.ph * 3));
      const v = fade * (.05 + .62 * sun + 1.1 * close * flicker) / (1 + 26 * off * off);
      set(mote.u, { at: shift(o.x, o.y, .3 + .6 * o.z), size: Math.max(size, px * 1.6), hard: 1, tint: [v, v * .93, v * .62] });
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }
    const v = flicker * .9;
    set(mote.u, { at: [fly.x, fly.y], size: .034, hard: 0, tint: [v, v * .92, v * .60] }); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
  }
  let sharp = 1, slow = 0;                                // drops the resolution if the device can't keep up
  const fit = () => {
    const w = Math.min(IW, Math.round(still.clientWidth * Math.min(devicePixelRatio || 1, 1.75) * sharp));
    if (w && w !== cv.width) { cv.width = w; cv.height = Math.round(w * AR); }
  };
  fit(); frame(0); box.append(cv);
  new ResizeObserver(fit).observe(still);

  let id = 0, last = 0, seen = true;
  const tick = (now) => { id = requestAnimationFrame(tick); const ms = now - last; frame(Math.min(.04, ms / 1000 || 0)); last = now;
    slow = ms > 24 && ms < 200 ? slow + 1 : Math.max(0, slow - 2);
    if (slow > 30 && sharp > .5) { sharp *= .8; slow = 0; fit(); } };
  const run = () => {
    cancelAnimationFrame(id); id = 0;
    cv.hidden = calm.matches;
    if (seen && !document.hidden && !calm.matches) { last = performance.now(); id = requestAnimationFrame(tick); }
  };
  new IntersectionObserver((e) => { seen = e[0].isIntersecting; run(); }).observe(box);
  document.addEventListener('visibilitychange', run);
  calm.addEventListener('change', run);
  cv.addEventListener('webglcontextlost', () => { cancelAnimationFrame(id); cv.remove(); full(); });
  run();
}
// the still with its stalks
function full() { box.querySelectorAll('source').forEach((s) => s.remove()); still.src = `${here}moss-${kind}.webp`; }
if (!calm.matches) live().catch(full);
}
