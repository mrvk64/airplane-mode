// Airplane Mode: pictures with depth. A still channel (v_<scene>) comes with a second, tiny picture (d_<scene>) that
// says how near every spot is. A shader slides the near parts against the far ones while the view drifts, and when
// the phone is tilted, so a flat picture looks like a window into a place. There is one canvas; it moves to whichever
// channel is on. Without WebGL the plain picture simply stays.
window.AM = window.AM || {};

AM.Depth = function () {
  'use strict';
  const VERT = 'attribute vec2 p; varying vec2 v; void main() { v = p * 0.5 + 0.5; gl_Position = vec4(p, 0.0, 1.0); }';
  // pic, dep: the picture and its depths (1 near, 0 far). span, at: the part of the picture that fits the screen and
  // where it starts. eye: how far the eye has moved. A spot of depth d shows up at its own place + eye * (d - FOCUS).
  const FRAG = `precision highp float;
varying vec2 v;
uniform sampler2D pic, dep;
uniform vec2 span, at, eye;
const float FOCUS = 0.32, LAYERS = 14.0;
void main() {
  vec2 u = at + vec2(v.x, 1.0 - v.y) * span;
  // From the nearest layer to the farthest until the picture is reached: near things rightly cover far ones.
  float d = 1.0, h = 0.0, d0 = 1.0, h0 = 0.0;
  for (int i = 0; i < 15; i++) {
    h = texture2D(dep, u - eye * (d - FOCUS)).r;
    if (h >= d) break;
    d0 = d; h0 = h;
    d = max(0.0, d - 1.0 / LAYERS);
  }
  float a = max(0.0, h - d), b = max(0.0, d0 - h0);
  d = mix(d, d0, a / max(a + b, 0.0001));
  gl_FragColor = vec4(texture2D(pic, u - eye * (d - FOCUS)).rgb, 1.0);
}`;
  const REACH = 0.034, ZOOM = 1.07, clamp = (x, a, b) => Math.min(b, Math.max(a, x));
  let cv = null, g = null, loc = null, texPic = null, texDep = null, broken = false;
  let raf = 0, box = null, size = [1, 1], pan = 1, t0 = 0, last = 0, slow = 0, sharp = 1, job = 0;
  const lean = { x: 0, y: 0, tx: 0, ty: 0, bx: null, by: null };

  // Tilting the phone looks around. However it is held, that is the middle: the middle follows slowly. Android sends
  // the tilt without asking. An iPhone would have to ask first, so nothing arrives there and the view just sways.
  function tilt(e) {
    if (e.gamma == null || e.beta == null) return;
    if (lean.bx == null) { lean.bx = e.gamma; lean.by = e.beta; }
    lean.bx += (e.gamma - lean.bx) * 0.012; lean.by += (e.beta - lean.by) * 0.012;
    lean.tx = clamp((e.gamma - lean.bx) / 16, -1, 1); lean.ty = clamp((e.beta - lean.by) / 16, -1, 1);
  }
  function mouse(e) {
    if (e.pointerType !== 'mouse' || !box) return;
    const r = box.getBoundingClientRect();
    lean.tx = clamp(((e.clientX - r.left) / r.width - 0.5) * 1.6, -1, 1); lean.ty = clamp(((e.clientY - r.top) / r.height - 0.5) * 1.6, -1, 1);
  }

  function init() {
    if (cv || broken) return !broken;
    try {
      cv = document.createElement('canvas');
      cv.className = 'ch-depth'; cv.setAttribute('aria-hidden', 'true');
      g = cv.getContext('webgl', { alpha: false, antialias: false, depth: false, stencil: false });
      if (!g) throw new Error('no webgl');
      const sh = (type, src) => { const s = g.createShader(type); g.shaderSource(s, src); g.compileShader(s); if (!g.getShaderParameter(s, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(s)); return s; };
      const pr = g.createProgram();
      g.attachShader(pr, sh(g.VERTEX_SHADER, VERT)); g.attachShader(pr, sh(g.FRAGMENT_SHADER, FRAG)); g.linkProgram(pr);
      if (!g.getProgramParameter(pr, g.LINK_STATUS)) throw new Error('link');
      g.useProgram(pr);
      g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer());
      g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW);
      const p = g.getAttribLocation(pr, 'p');
      g.enableVertexAttribArray(p); g.vertexAttribPointer(p, 2, g.FLOAT, false, 0, 0);
      loc = {}; ['pic', 'dep', 'span', 'at', 'eye'].forEach(n => { loc[n] = g.getUniformLocation(pr, n); });
      g.uniform1i(loc.pic, 0); g.uniform1i(loc.dep, 1);
      texPic = g.createTexture(); texDep = g.createTexture();
      // The phone took the graphics away (it does when it needs them elsewhere): show the plain picture, start over later.
      cv.addEventListener('webglcontextlost', e => { e.preventDefault(); stop(); cv.remove(); cv = null; g = null; });
    } catch (e) { broken = true; cv = null; g = null; }
    return !broken;
  }
  function load(unit, tex, img) {
    g.activeTexture(g.TEXTURE0 + unit); g.bindTexture(g.TEXTURE_2D, tex);
    g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, img);
    [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]].forEach(([k, v]) => g.texParameteri(g.TEXTURE_2D, k, v));
  }
  function fit() {
    const w = box.clientWidth, h = box.clientHeight, k = Math.min(window.devicePixelRatio || 1, 1080 / Math.max(1, w)) * sharp;
    const W = Math.max(1, Math.round(w * k)), H = Math.max(1, Math.round(h * k));
    if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; g.viewport(0, 0, W, H); }
  }
  function draw(ms) {
    raf = 0;
    if (!box || !g) return;
    if (!box.isConnected) { stop(); return; }
    // Around 60 pictures a second are plenty for a slow sway. Phones with faster screens skip some and save the battery.
    if (last && ms - last < 10) { raf = requestAnimationFrame(draw); return; }
    if (!t0) t0 = ms;
    // Too slow for this phone? Then fewer dots rather than a stutter.
    const dt = last ? ms - last : 16;
    last = ms;
    if (dt > 26 && dt < 200) { if (++slow > 40 && sharp > 0.5) { sharp *= 0.7; slow = 0; } } else if (slow > 0) slow -= 0.5;
    lean.x += (lean.tx - lean.x) * 0.07; lean.y += (lean.ty - lean.y) * 0.07;
    const t = (ms - t0) / 1000, wx = Math.sin(t * 0.44) * 0.72, wy = Math.sin(t * 0.31 + 0.6) * 0.5;
    const mx = clamp(wx + lean.x * 0.8, -1, 1), my = clamp(wy + lean.y * 0.6, -1, 1);
    fit();
    const screen = cv.width / cv.height, pic = size[0] / size[1];
    const sx = (screen < pic ? screen / pic : 1) / ZOOM, sy = (screen < pic ? 1 : pic / screen) / ZOOM;
    g.uniform2f(loc.span, sx, sy);
    // By itself the view only sways a little, so that signs stay readable; tilting looks around to the very edge.
    g.uniform2f(loc.at, (1 - sx) * clamp(0.5 + 0.34 * wx * pan + 0.4 * lean.x, 0.02, 0.98), (1 - sy) * clamp(0.5 + 0.5 * wy + 0.4 * lean.y, 0.02, 0.98));
    g.uniform2f(loc.eye, -REACH * mx, -REACH * my * pic * 0.8);
    g.drawArrays(g.TRIANGLES, 0, 3);
    if (!cv.classList.contains('on')) { cv.classList.add('on'); box.classList.add('deep'); }
    raf = requestAnimationFrame(draw);
  }
  // Puts the canvas over the picture in `el` once both pictures are there. sway: 1 as usual, less for pictures with
  // lettering almost as wide as the screen, which would lose its first or last letter.
  function show(el, depthUrl, sway) {
    const my = ++job, img = el.querySelector('img');
    stop(true);
    if (!img || !depthUrl || !init()) return;
    const d = new Image();
    d.src = depthUrl;
    Promise.all([img.decode(), d.decode()]).then(() => {
      if (my !== job || !el.isConnected || !g) return;
      load(0, texPic, img); load(1, texDep, d);
      size = [img.naturalWidth, img.naturalHeight];
      box = el; t0 = 0; last = 0; pan = sway == null ? 1 : sway;
      cv.classList.remove('on');
      el.appendChild(cv);
      window.addEventListener('deviceorientation', tilt);
      window.addEventListener('pointermove', mouse, { passive: true });
      raf = requestAnimationFrame(draw);
    }).catch(() => { /* the plain picture stays */ });
  }
  function stop(keepJob) {
    if (!keepJob) job++;
    if (raf) cancelAnimationFrame(raf);
    raf = 0;
    if (box) { box.classList.remove('deep'); if (cv) cv.remove(); box = null; }
    window.removeEventListener('deviceorientation', tilt); window.removeEventListener('pointermove', mouse);
    lean.tx = lean.ty = 0; lean.bx = null;
  }
  return { show, stop: () => stop(), on: () => !!box, info: () => ({ broken, sharp, size: cv ? [cv.width, cv.height] : null }) };
};
