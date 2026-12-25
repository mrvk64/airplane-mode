// Airplane Mode: the space world's own screens. The start screen with its two halves, the channels you can surf,
// the Remote's clicks (which change the whole app for a minute), and the pictures and films in the feed.
// app.js hands over the few helpers it needs; the words live in space-channels.js, the pictures in space-art.js.
window.AM = window.AM || {};

AM.SpaceUI = function (X) {
  'use strict';
  const P = AM.Pack, D = AM.SPACE;
  if (!P || !D) return null; // the claude.ai page has no space art, so it has no space either
  const { ui, I, $, $$, esc, clamp, rand, pick, shuffle, fmtNum, fmtDur, now, progress } = X;
  const words = AM.SpaceTranslate(X);   // Wherish: signs, translations, the phrasebook
  const root = document.documentElement, calm = matchMedia('(prefers-reduced-motion: reduce)');
  const inSpace = () => X.world() && X.world().space;
  const SHOWS = {};
  D.CHANNELS.forEach(c => { SHOWS[c.id] = c; });
  const noOf = c => String(c.no).padStart(3, '0');

  // A picture that isn't on the phone yet leaves its emoji (faces) or a nebula glow (everything else) behind.
  document.addEventListener('error', e => {
    const t = e.target;
    if (!t || t.tagName !== 'IMG' || !/\/space\/|^space\//.test(t.src)) return;
    if (t.dataset.e) t.replaceWith(document.createTextNode(t.dataset.e)); else t.classList.add('gone');
  }, true);

  // ---------- pictures and films in the feed ----------
  function face(id, big) {
    const who = id === 'me' ? X.state().player.alien : id;
    return who && P.known('a_' + who) ? P.url((big ? 'p_' : 'a_') + who) : '';
  }
  const depth = AM.Depth(); // still channels as little windows, see space-depth.js
  const SWAY = { poster: 0, station: 0.4 }; // wide lettering: keep it on the screen
  const poster = id => { const c = SHOWS[id]; return !c ? '' : c.film ? P.url('c_' + c.film) : P.url('s_' + c.scene); };
  const sceneHTML = name => `<div class="post-media pic" data-act="look" data-v="s_${name}"><img src="${P.url('s_' + name)}" alt="" decoding="async"></div>`;
  function clipHTML(id) {
    const c = SHOWS[id];
    return c ? `<div class="post-media clip" data-act="channel" data-ch="${id}" data-clip="${c.film || ''}"><img src="${poster(id)}" alt="" decoding="async">
      <span class="clip-tag"><b>${c.label || noOf(c)}</b>${esc(c.name)}</span><span class="clip-go">${I.tv}Watch</span></div>` : '';
  }
  function banner(id) {
    const c = X.cast()[id], scene = (c && c.banner) || pick(['nebula', 'galaxy', 'rings'], AM.rng(AM.hash('b' + id)));
    return P.url('s_' + scene);
  }
  // Films in posts start by themselves when they are on screen, one at a time, and stop when they leave it.
  let eyes = null;
  const filmEl = u => {
    const v = document.createElement('video');
    v.muted = true; v.loop = true; v.playsInline = true; v.setAttribute('muted', ''); v.setAttribute('playsinline', ''); v.disablePictureInPicture = true; v.src = u;
    v.addEventListener('playing', () => v.classList.add('on'), { once: true });
    return v;
  };
  function dropFilm(el) { const v = el.querySelector('video'); if (v) { v.pause(); v.removeAttribute('src'); v.load(); v.remove(); } }
  function watch(box) {
    if (!('IntersectionObserver' in window) || calm.matches || !box) return;
    if (!eyes) {
      eyes = new IntersectionObserver(list => list.forEach(e => {
        const el = e.target;
        if (!el.isConnected) { eyes.unobserve(el); return; }
        const on = e.intersectionRatio > 0.55 && !document.hidden;
        if (!on) { el.dataset.on = ''; dropFilm(el); return; }
        if (el.dataset.on) return;
        el.dataset.on = '1';
        P.film('c_' + el.dataset.clip + '.mp4').then(u => {
          if (!u || !el.dataset.on || el.querySelector('video')) return;
          const v = filmEl(u);
          el.insertBefore(v, el.querySelector('.clip-tag'));
          v.play().catch(() => {});
        }).catch(() => {});
      }), { threshold: [0, 0.6] });
    }
    $$('.clip', box).forEach(el => { if (el.dataset.clip && !el.dataset.seen) { el.dataset.seen = '1'; eyes.observe(el); } });
  }

  // The full picture, as big as the phone.
  function look(name) {
    const u = P.url(name);
    if (!u) return;
    const el = document.createElement('div');
    el.className = 'look'; el.dataset.act = 'look-close'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Picture');
    // A scene with a tall version opens as a window you can look around in; everything else opens as it is.
    const tall = 'v' + name.slice(1), deep = /^s_/.test(name) && P.known(tall);
    el.innerHTML = (deep ? `<div class="ch-screen still"><img src="${P.url(tall)}" alt=""></div>` : `<img class="look-back" src="${u}" alt=""><img class="look-pic" src="${u}" alt="">`) +
      `<button class="icon-btn look-x" data-act="look-close" aria-label="Close">${I.close}</button>`;
    $('#overlay').appendChild(el);
    if (deep && !calm.matches) depth.show($('.ch-screen', el), P.url('d' + name.slice(1)), SWAY[name.slice(2)]);
  }

  // ---------- packing ----------
  function packText() {
    const mb = P.megabytes() + ' MB';
    if (P.state === 'ready') return 'Space is packed for offline (' + mb + ').';
    if (P.state === 'packing') return 'Packing space for offline: ' + P.percent() + ' % of ' + mb + '. Stay online a moment.';
    if (P.state === 'waiting') return 'Space is ' + mb + ' of pictures and films. Pick it to download them now, or wait for wifi.';
    if (P.state === 'paused') return P.percent() ? 'Space is ' + P.percent() + ' % packed. The rest comes when you\'re online.' : 'Space needs its pictures once (' + mb + '). They download when you\'re online.';
    return 'Checking what\'s packed.';
  }
  P.on(() => {
    const t = packText();
    $$('.pack-note').forEach(el => { if (el.textContent !== t) el.textContent = t; });
    const c = $('#start-pack');
    if (c) { c.dataset.state = P.state; c.innerHTML = packChip(); }
    if (P.state === 'ready' && channelsOpen()) $$('.ch.nosignal').forEach(el => el.classList.remove('nosignal'));
  });
  const packChip = () => (P.state === 'ready' ? '<i></i>Packed for offline' : P.state === 'packing' ? `<i style="--p:${P.percent()}%"></i>Packing ${P.percent()} %`
    : P.state === 'waiting' ? `<i></i>${P.megabytes()} MB, once` : P.state === 'paused' ? `<i></i>${P.percent() > 0 ? P.percent() + ' % packed' : 'Needs wifi once'}` : '<i></i>Checking');

  // ---------- the start screen ----------
  // One screen, two worlds, split by a crack in reality. Both halves are cut from full-screen pictures with the
  // same number of points, so the one you pick can simply grow until it fills the phone.
  const CRACK = [[0, 53.5], [11, 50.8], [21, 52.4], [33, 47.8], [45, 49.6], [57, 46], [69, 48.6], [83, 44], [100, 46.4]];
  const line = CRACK.map(p => p.join('% ') + '%');
  const CUT = {
    reg: `polygon(0% 0%, 100% 0%, ${line.slice().reverse().join(', ')})`, regAll: `polygon(0% 0%, 100% 0%, ${CRACK.slice().reverse().map(p => p[0] + '% 100%').join(', ')})`, regNone: `polygon(0% 0%, 100% 0%, ${CRACK.slice().reverse().map(p => p[0] + '% 0%').join(', ')})`,
    spc: `polygon(${line.join(', ')}, 100% 100%, 0% 100%)`, spcAll: `polygon(${CRACK.map(p => p[0] + '% 0%').join(', ')}, 100% 100%, 0% 100%)`, spcNone: `polygon(${CRACK.map(p => p[0] + '% 100%').join(', ')}, 100% 100%, 0% 100%)`
  };
  let startEl = null, startPrev = null, riftOn = false;
  function start(prev) {
    startPrev = prev || null;
    root.classList.remove('space');
    $$('#overlay .pa, #overlay .toast').forEach(x => x.remove());
    if (startEl) startEl.remove();
    const el = startEl = document.createElement('div');
    el.className = 'start'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Choose your social media');
    el.innerHTML = `
      <button class="half reg" data-act="pick-world" data-kind="city" style="clip-path:${CUT.reg}">
        <span class="h-shift"><span class="h-tilt"><img src="${P.url('t_harbor')}" alt="" decoding="async"></span></span><span class="h-shade"></span>
        <span class="h-copy"><b>Regular <br>social media</b><small>${esc(D.STORY.world.startRegular)}</small></span></button>
      <button class="half spc" data-act="pick-world" data-kind="space" style="clip-path:${CUT.spc}">
        <span class="h-shift"><span class="h-tilt"><img src="${P.url('t_elsewhere')}" alt="" decoding="async"></span></span><span class="h-shade"></span>
        <span class="h-copy"><b>Space <br>social media</b><small>${esc(D.STORY.world.startSpace)}</small><span class="pack-chip" id="start-pack" data-state="${P.state}">${packChip()}</span></span></button>
      <canvas class="rift" aria-hidden="true"></canvas>
      <div class="start-top"><div class="wordmark"><span class="glyph">${I.planeUp}</span>Airplane Mode</div>
        ${AM.KIDS ? '<button class="start-kids" data-act="pick-world" data-kind="kids">Kids</button>' : ''}</div>`;
    $('#overlay').appendChild(el);
    $$('.h-shift img', el).forEach(im => { if (im.complete && im.naturalWidth) im.classList.add('in'); else im.addEventListener('load', () => im.classList.add('in'), { once: true }); });
    rift(el);
  }
  // The crack: a jittering line of light with sparks, drawn on a canvas over the two pictures.
  function rift(el) {
    const cv = $('.rift', el), g = cv.getContext('2d'), k = Math.min(1.5, window.devicePixelRatio || 1), sparks = [];
    let w = 0, h = 0, go = 0, t0 = performance.now(), last = t0;
    const fit = () => { const r = el.getBoundingClientRect(); w = r.width; h = r.height; cv.width = Math.round(w * k); cv.height = Math.round(h * k); g.setTransform(k, 0, 0, k, 0, 0); };
    fit();
    const obs = 'ResizeObserver' in window ? new ResizeObserver(fit) : null;
    if (obs) obs.observe(el);
    const tilt = { x: 0, y: 0, tx: 0, ty: 0 }, layers = $$('.h-tilt', el);
    const lean = e => { if (e.gamma == null) return; tilt.tx = clamp(e.gamma / 28, -1, 1); tilt.ty = clamp((e.beta - 45) / 28, -1, 1); };
    if (!calm.matches) window.addEventListener('deviceorientation', lean);
    const pts = (t, amp, seed) => {
      const out = [];
      for (let i = 0; i < CRACK.length - 1; i++) {
        const a = CRACK[i], b = CRACK[i + 1];
        for (let j = 0; j < 5; j++) {
          const f = j / 5, x = (a[0] + (b[0] - a[0]) * f) * w / 100, y = (a[1] + (b[1] - a[1]) * f) * h / 100;
          out.push([x, y + Math.sin(x * 0.09 + t * 2.1 + seed) * amp * 0.5 + Math.sin(x * 0.23 - t * 3.7 + seed * 2.3) * amp * 0.5]);
        }
      }
      out.push([w, CRACK[CRACK.length - 1][1] * h / 100]);
      return out;
    };
    const stroke = (p, width, col) => { g.lineWidth = width; g.strokeStyle = col; g.beginPath(); p.forEach((q, i) => (i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1]))); g.stroke(); };
    riftOn = true;
    const draw = ms => {
      if (!riftOn || !el.isConnected) { if (obs) obs.disconnect(); window.removeEventListener('deviceorientation', lean); return; }
      const t = (ms - t0) / 1000, dt = Math.min(0.05, (ms - last) / 1000); last = ms;
      g.clearRect(0, 0, w, h);
      g.globalCompositeOperation = 'lighter'; g.lineJoin = 'round'; g.lineCap = 'round';
      const picked = el.dataset.picked ? go = Math.min(1, go + dt * 2.2) : 0, a = 1 - picked, throb = 0.82 + 0.18 * Math.sin(t * 2.4);
      if (a > 0) {
        const p = pts(t, 2.2, 0), q = pts(t * 1.3, 5, 4);
        g.globalAlpha = a * throb;
        stroke(p, 46, 'rgba(92,60,255,0.05)'); stroke(p, 28, 'rgba(255,61,129,0.09)'); stroke(p, 15, 'rgba(92,225,255,0.17)');
        stroke(q, 3, 'rgba(255,122,69,0.5)'); stroke(p, 6, 'rgba(160,240,255,0.55)'); stroke(p, 2, 'rgba(255,255,255,0.96)');
      }
      if (sparks.length < 46 && Math.random() < 0.7 && !picked) {
        const i = Math.floor(Math.random() * (CRACK.length - 1)), f = Math.random(), c = CRACK[i], d = CRACK[i + 1], up = Math.random() < 0.5 ? -1 : 1;
        sparks.push({ x: (c[0] + (d[0] - c[0]) * f) * w / 100, y: (c[1] + (d[1] - c[1]) * f) * h / 100, vx: rand(-14, 14), vy: up * rand(10, 46), r: rand(0.7, 2.1), life: 1, col: pick(['255,255,255', '92,225,255', '255,122,69', '255,61,129']) });
      }
      for (let i = sparks.length - 1; i >= 0; i--) {
        const s = sparks[i];
        s.life -= dt * 0.62; s.x += s.vx * dt; s.y += s.vy * dt; s.vy *= 0.985;
        if (s.life <= 0) { sparks.splice(i, 1); continue; }
        g.globalAlpha = s.life * a; g.fillStyle = `rgba(${s.col},0.25)`; g.beginPath(); g.arc(s.x, s.y, s.r * 3.4, 0, 6.3); g.fill();
        g.fillStyle = `rgba(${s.col},1)`; g.beginPath(); g.arc(s.x, s.y, s.r, 0, 6.3); g.fill();
      }
      // Off to space: streaks of stars from the middle of the portal.
      if (picked && el.dataset.picked === 'space') {
        g.globalAlpha = Math.sin(picked * Math.PI);
        for (let i = 0; i < 90; i++) {
          const an = i * 2.399, r0 = ((i * 0.137 + t * 1.9) % 1), r1 = r0 * r0 * Math.max(w, h), L = 10 + r1 * 0.2;
          g.strokeStyle = i % 3 ? 'rgba(200,235,255,0.55)' : 'rgba(255,170,200,0.55)'; g.lineWidth = 0.6 + r0 * 2;
          g.beginPath(); g.moveTo(w * 0.5 + Math.cos(an) * r1, h * 0.5 + Math.sin(an) * r1); g.lineTo(w * 0.5 + Math.cos(an) * (r1 + L), h * 0.5 + Math.sin(an) * (r1 + L)); g.stroke();
        }
      }
      tilt.x += (tilt.tx - tilt.x) * 0.06; tilt.y += (tilt.ty - tilt.y) * 0.06;
      // The two pictures lean opposite ways, like the two sides of a doorway.
      if (tilt.x || tilt.y) layers.forEach((l, i) => { l.style.transform = `translate3d(${(tilt.x * (i ? -10 : 10)).toFixed(2)}px,${(tilt.y * -7).toFixed(2)}px,0)`; });
      if (!calm.matches || picked) requestAnimationFrame(draw);
    };
    requestAnimationFrame(draw);
  }
  function pickWorld(kind) {
    const el = startEl;
    if (!el || el.dataset.picked) return;
    el.dataset.picked = kind;
    if (kind === 'space') P.start();
    const reg = $('.reg', el), spc = $('.spc', el), space = kind === 'space';
    reg.style.clipPath = space ? CUT.regNone : CUT.regAll;
    spc.style.clipPath = space ? CUT.spcAll : CUT.spcNone;
    if (calm.matches) rift(el);
    setTimeout(() => {
      X.showBoarding(startPrev, kind);
      riftOn = false;
      el.classList.add('gone-by');
      setTimeout(() => { el.remove(); if (startEl === el) startEl = null; }, 420);
    }, calm.matches ? 80 : 820);
  }
  // The pass lies on top of the picture you just picked. Coming from the start screen, it already waits beneath it.
  function dress(el, kind) { el.classList.add('pic'); if (startEl) el.classList.add('under'); el.style.setProperty('--pic', `url("${P.url(kind === 'space' ? 't_elsewhere' : 't_harbor')}")`); }

  // ---------- channels ----------
  let deck = null, cards = [], cur = -1, stat = null, talkId = 0, playing = false, builtFor = 0, timers = [], bag = null, tickT = 0, burst = 0, noiseRaf = 0, slide = 0, order = {};
  const channelsOpen = () => inSpace() && ui.tab === 'channels';
  const later = (fn, ms) => { const h = setTimeout(() => { timers = timers.filter(x => x !== h); fn(); }, ms); timers.push(h); return h; };
  const hush = () => { talkId++; timers.forEach(clearTimeout); timers = []; if (window.speechSynthesis) speechSynthesis.cancel(); };

  function buildChannels() {
    const v = $('#v-channels');
    v.innerHTML = `<div class="ch-deck" id="ch-deck"></div><canvas class="ch-static" width="90" height="180" aria-hidden="true"></canvas>${X.state().swiped ? '' : `<button class="ch-hint" data-act="ch-next"><i aria-hidden="true"></i>${matchMedia('(pointer: fine)').matches ? 'Scroll' : 'Swipe up'} for the next channel</button>`}`;
    deck = $('#ch-deck'); stat = $('.ch-static', v); cards = []; cur = -1; bag = null; builtFor = X.state().flight.seed;
    let raf = 0;
    deck.addEventListener('scroll', () => { ui.lastTouch = Date.now(); if (!raf) raf = requestAnimationFrame(() => { raf = 0; onSlide(); }); }, { passive: true });
    addCards(6);
  }
  // What comes on next: mostly shows, a few adverts and true facts, never the same one twice in a row.
  function nextShow() {
    const kinds = k => shuffle(D.CHANNELS.filter(c => (c.kind || 'show') === k && !c.hidden));
    if (!bag) { const s = kinds('show'); const open = s.findIndex(c => c.opener); s.unshift(s.splice(open < 0 ? 0 : open, 1)[0]); bag = { show: s, ad: kinds('ad'), n: 0 }; }
    const slot = ['show', 'show', 'ad', 'show', 'true', 'show', 'ad', 'show', 'dial'][bag.n++ % 9];
    const S = X.state();
    if (bag.n > 7 && !S.sawRemote && !S.revealT && progress(now()) > 0.45) { S.sawRemote = 1; return SHOWS.remote; }
    if (slot === 'dial') return dial(100 + Math.floor(Math.random() * 899));
    if (slot === 'true') return SHOWS.true;
    if (!bag[slot].length) bag[slot] = kinds(slot);
    return bag[slot].shift();
  }
  function addCards(n) { for (let i = 0; i < n; i++) addCard(nextShow()); }
  function addCard(show, at) {
    const S = X.state(), el = document.createElement('article'), r = AM.rng(AM.hash(show.id + S.flight.seed));
    el.className = 'ch' + (show.kind ? ' ' + show.kind : '');
    el.style.setProperty('--bg', show.bg || '#070B18'); el.style.setProperty('--c', show.color || '#5CE1FF');
    const card = { show, el, likes: Math.round(900 + r() * 240000), sec: 0 };
    // Still channels have a tall picture of their own (v_) with its depths (d_); the wide one (s_) belongs to the feed.
    const scene = show.film ? '' : show.scenes ? pick(show.scenes) : show.scene || 'nebula', tall = scene && P.known('v_' + scene);
    const src = P.url(show.film ? 'c_' + show.film : (tall ? 'v_' : 's_') + scene);
    card.deep = tall && P.known('d_' + scene) ? P.url('d_' + scene) : ''; card.sway = SWAY[scene];
    el.innerHTML = `<div class="ch-screen${show.film ? '' : ' still'}"><img src="${src}" alt="" decoding="async"></div><div class="ch-shade"></div>
      <button class="ch-osd${show.told ? ' told' : ''}" data-act="ch-pad" aria-label="Type a channel number"><b>${esc(show.label || noOf(show))}</b><span>${esc(show.name)}<small>${esc(show.sub || '')}</small></span></button>
      <div class="ch-gag"></div>
      <div class="ch-low"><div class="ch-cap" aria-live="off"></div>${show.ticker ? `<div class="ch-tick"><span>${show.ticker.map(esc).join(' <i>◆</i> ')} <i>◆</i> ${show.ticker.map(esc).join(' <i>◆</i> ')} <i>◆</i> </span></div>` : ''}</div>
      <div class="ch-side"><button class="ch-btn${S.liked['ch_' + show.id] ? ' on' : ''}" data-act="ch-like" data-ch="${show.id}" aria-label="Like">${I.heart}<span>${fmtNum(card.likes + (S.liked['ch_' + show.id] ? 1 : 0))}</span></button>
        <button class="ch-btn" data-act="ch-post" data-ch="${show.id}" aria-label="Post this channel">${I.reply}<span>Post it</span></button>
        ${canSpeak() ? `<button class="ch-btn ch-voice${speaks() ? ' on' : ''}" data-act="ch-voice" aria-label="Voices">${I.speaker}<span>${speaks() ? 'Voices' : 'Silent'}</span></button>` : ''}</div>`;
    if (at == null || at >= cards.length) { cards.push(card); deck.appendChild(el); } else { deck.insertBefore(el, cards[at].el); cards.splice(at, 0, card); }
    return card;
  }
  // Between two channels there is only static: it hides the slide, so a swipe feels like turning a dial.
  function onSlide() {
    if (!deck || !deck.clientHeight) return;
    const y = deck.scrollTop / deck.clientHeight, i = Math.round(y);
    slide = clamp((Math.abs(y - i) - 0.02) * 2.6, 0, 1);
    if (i !== cur && cards[i]) tune(i);
    if (slide > 0) noise();
  }
  function noise() {
    if (noiseRaf || calm.matches || !stat) return;
    const g = stat.getContext('2d'), im = g.createImageData(stat.width, stat.height), px = new Uint32Array(im.data.buffer);
    const step = ms => {
      noiseRaf = 0;
      const b = clamp((burst - ms) / 320, 0, 1), lvl = Math.max(slide, b);
      stat.style.opacity = lvl.toFixed(3);
      if (lvl <= 0) return;
      const band = (ms * 0.09) % (stat.height * 1.4);
      for (let y = 0, i = 0; y < stat.height; y++) {
        const glow = Math.abs(y - band) < 13 ? 70 : 0;
        for (let x = 0; x < stat.width; x++, i++) { const v = (Math.random() * 185 + glow) | 0; px[i] = (255 << 24) | (Math.min(255, v + 24) << 16) | (Math.min(255, v + 8) << 8) | v; }
      }
      g.putImageData(im, 0, 0);
      noiseRaf = requestAnimationFrame(step);
    };
    noiseRaf = requestAnimationFrame(step);
  }
  function hiss() {
    const S = X.state(), ac = ui.audio;
    if (!S.sound || !ac) return;
    try {
      const n = Math.floor(ac.sampleRate * 0.2), b = ac.createBuffer(1, n, ac.sampleRate), d = b.getChannelData(0);
      for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * (1 - i / n);
      const s = ac.createBufferSource(), f = ac.createBiquadFilter(), g = ac.createGain();
      s.buffer = b; f.type = 'bandpass'; f.frequency.value = 2600; f.Q.value = 0.5; g.gain.value = 0.05;
      s.connect(f); f.connect(g); g.connect(ac.destination); s.start();
      X.tone(196, ac.currentTime + 0.01, 0.09, 0.06);
    } catch (e) { /* no sound */ }
  }
  function tune(i) {
    const S = X.state(), was = cards[cur];
    if (was) { was.el.classList.remove('live'); const v = was.el.querySelector('video'); if (v) v.pause(); }
    depth.stop();
    hush();
    cur = i;
    burst = performance.now() + 320; noise();
    if (was) hiss();
    const card = cards[i];
    card.sec = 0; card.el.classList.add('live');
    S.surfed = (S.surfed || 0) + 1;
    if (was && !S.swiped) { S.swiped = 1; const h = $('.ch-hint'); if (h) { h.classList.add('gone'); setTimeout(() => h.remove(), 400); } }
    if (i > cards.length - 4) addCards(5);
    cards.forEach((c, k) => { if (Math.abs(k - i) > 1) dropFilm(c.el); });
    ready(card, true);
    if (cards[i + 1]) ready(cards[i + 1], false);
    gag(card);
    talk(card);
    saveLater();
  }
  let saveT = 0;
  const saveLater = () => { clearTimeout(saveT); saveT = setTimeout(X.saveSoon, 1500); };
  function ready(card, play) {
    const box = card.el.querySelector('.ch-screen'), have = box.querySelector('video');
    if (have) { if (play && playing) have.play().catch(() => {}); return; }
    if (calm.matches) return;
    if (!card.show.film) {
      if (card.deep && play && playing) depth.show(box, card.deep, card.sway); else if (card.deep) new Image().src = card.deep;
      return;
    }
    P.film('c_' + card.show.film + '.mp4').then(u => {
      const k = cards.indexOf(card);
      if (!u || k < 0 || Math.abs(k - cur) > 1 || box.querySelector('video')) return;
      const v = filmEl(u);
      v.preload = 'auto';
      box.appendChild(v);
      if (k === cur && playing) v.play().catch(() => {});
    }).catch(() => { card.el.classList.add('nosignal'); });
  }

  // ---------- captions and voices ----------
  // Every show has several scripts and goes on to the next one each time around.
  function linesFor(show) {
    if (show.id === 'true') return factLines();
    if (show.id === 'remote') return D.remoteLines(X.ctx(), X.state().flight.culprit);
    const S = X.state(), n = order[show.id] == null ? AM.hash(show.id + S.flight.seed) : order[show.id] + 1;
    order[show.id] = n;
    return show.scripts[n % show.scripts.length];
  }
  const facts = () => (AM.LEARN || []).filter(c => c.type === 'fact' && c.cat === 'space').concat((D.FACTS || []).map((f, i) => ({ id: 'xf' + i, fact: f })));
  function factLines() {
    const S = X.state(), all = facts(), seen = c => S.learned[c.id], fresh = all.filter(c => !seen(c)), c = pick(fresh.length ? fresh : all);
    S.learned[c.id] = S.learned[c.id] || 'seen';
    return [['', c.fact], ['', D.TRUE_TAGS[AM.hash(c.id) % D.TRUE_TAGS.length]]];
  }
  const voiceKey = 'airplane-mode/voices';
  let voiceMem = null;
  const canSpeak = () => 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined';
  const speaks = () => { if (voiceMem == null) { try { voiceMem = localStorage.getItem(voiceKey) === '1'; } catch (e) { voiceMem = false; } } return voiceMem && canSpeak(); };
  function localVoice(seed) {
    const all = speechSynthesis.getVoices().filter(v => /^en/i.test(v.lang)), here = all.filter(v => v.localService);
    const list = here.length ? here : all;
    return list.length ? list[seed % list.length] : null;
  }
  function talk(card) {
    const box = card.el.querySelector('.ch-cap'), my = ++talkId;
    let lines = linesFor(card.show), k = 0;
    box.innerHTML = '';
    const next = () => {
      if (my !== talkId) return;
      if (k >= lines.length) { box.classList.add('end'); later(() => { if (my !== talkId) return; lines = linesFor(card.show); k = 0; next(); }, card.show.id === 'true' ? 5200 : 2400); return; }
      const l = lines[k++], who = Array.isArray(l) ? l[0] : '', line = X.fill(Array.isArray(l) ? l[1] : l), text = line.replace(/~/g, '');
      box.classList.remove('end');
      box.innerHTML = (who ? `<small>${esc(who)}</small>` : '') + `<p>${words.parts(line.includes('~') ? line : line + '~').map(([x, alien]) => x.trim().split(' ').map(w => (alien ? `<span class="wh-cap"><b class="wh" translate="no">${esc(w)}</b><small>${esc(w)}</small></span>` : `<span>${esc(w)}</span>`)).join(' ')).join(' ')}</p>`;
      const words_ = $$('p > span', box), all = n => words_.forEach((w, i) => w.classList.toggle('on', i < n));
      if (calm.matches) { all(words_.length); later(next, 1600 + text.length * 55); return; }
      if (speaks() && text.replace(/\[[^\]]*\]/g, '').trim()) {
        const u = new SpeechSynthesisUtterance(text.replace(/\[[^\]]*\]/g, '').replace(/[^\p{L}\p{N}\s.,!?'"$%:;-]/gu, ' ')), v = card.show.voice || {}, seed = AM.hash(who || card.show.id);
        const vo = localVoice(seed);
        if (vo) u.voice = vo;
        u.pitch = clamp((v.pitch || 1) + ((seed % 7) - 3) * 0.06, 0.1, 2); u.rate = clamp(v.rate || 1, 0.5, 1.8);
        let done = false, n = 0;
        const pace = setInterval(() => { if (my !== talkId) { clearInterval(pace); return; } all(++n); }, 330 / u.rate);
        const fin = () => { if (done) return; done = true; clearInterval(pace); if (my !== talkId) return; all(words_.length); later(next, 650); };
        u.onend = fin; u.onerror = fin;
        later(fin, 2500 + text.length * 120);
        speechSynthesis.speak(u);
        return;
      }
      let n = 0;
      const step = () => { if (my !== talkId) return; all(++n); if (n < words_.length) later(step, 95 + words_[n - 1].textContent.length * 17 + (/[.!?,:]$/.test(words_[n - 1].textContent) ? 190 : 0)); else later(next, 1050 + text.length * 26); };
      step();
    };
    later(next, 520);
  }

  // ---------- what else is on the screen ----------
  const DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  function gag(card) {
    const box = card.el.querySelector('.ch-gag'), g = card.show.gag, S = X.state();
    if (!g) { box.innerHTML = ''; return; }
    if (g.type === 'tuesday') {
      const d = new Date().getDay(), yes = d === 2;
      box.innerHTML = `<div class="g-day${yes ? ' yes' : ''}"><b>${yes ? 'YES' : 'NO'}</b><span>${yes ? 'It is Tuesday. Nobody panic.' : `It is ${DAYS[d]}. We checked twice.`}</span></div>`;
    } else if (g.type === 'stare') {
      card.stare = Date.now(); card.lost = false;
      box.innerHTML = `<div class="g-stare"><div><small>You</small><b data-g="me">0.0 s</b></div><div><small>${esc(g.rival)}</small><b>${esc(g.time)}</b></div></div><p class="g-note" data-g="note">${esc(g.hint)}</p>`;
    } else if (g.type === 'vote') {
      const mine = (S.votes || {})[card.show.id];
      box.innerHTML = mine == null ? `<div class="g-vote"><small><span>${esc(g.q)}</span></small>${g.opts.map((o, i) => `<button data-act="ch-vote" data-ch="${card.show.id}" data-i="${i}">${esc(o)}</button>`).join('')}</div>`
        : `<div class="g-vote done"><small>${esc(g.after[mine % g.after.length])}</small></div>`;
    } else if (g.type === 'meter') {
      box.innerHTML = `<div class="g-meter"><small>${esc(g.label)}</small><b data-g="m"></b></div>`;
    }
    beat();
  }
  // Runs a few times a second while a channel is on: the clocks and counters.
  function beat() {
    const card = cards[cur];
    if (!playing || !card || !card.show.gag) return;
    const g = card.show.gag, box = card.el.querySelector('.ch-gag');
    if (g.type === 'stare' && !card.lost) { const el = box.querySelector('[data-g="me"]'); if (el) el.textContent = ((Date.now() - card.stare) / 1000).toFixed(1) + ' s'; }
    if (g.type === 'meter') {
      const s = card.sec, el = box.querySelector('[data-g="m"]');
      const v = g.wrap ? g.from + ((s * g.per) % g.wrap) : g.per < 0 ? Math.max(g.to, g.from + s * g.per) : g.from + s * g.per;
      if (el) el.textContent = (g.pre || '') + (g.time ? fmtClock(v) : v.toLocaleString(undefined, { maximumFractionDigits: g.dp || 0, minimumFractionDigits: g.dp || 0 })) + (g.unit || '');
    }
  }
  const fmtClock = s => [s / 3600, (s / 60) % 60, s % 60].map(x => String(Math.floor(x)).padStart(2, '0')).join(':');
  function blinked(card) {
    if (card.lost) return;
    card.lost = true;
    const S = X.state(), s = (Date.now() - card.stare) / 1000, best = S.stare = Math.max(S.stare || 0, s), g = card.show.gag;
    const n = card.el.querySelector('[data-g="note"]');
    if (n) n.textContent = `${pick(g.lose)} You lasted ${s.toFixed(1)} s. Best: ${best.toFixed(1)} s.`;
    card.el.classList.add('blinked');
    later(() => { card.lost = false; card.stare = Date.now(); card.el.classList.remove('blinked'); if (n) n.textContent = g.hint; }, 3200);
  }

  // ---------- typing a channel number ----------
  let typed = '';
  function openPad() {
    typed = '';
    const old = $('#ch-padbox');
    if (old) { old.remove(); return; }
    const el = document.createElement('div');
    el.id = 'ch-padbox'; el.className = 'ch-pad';
    el.innerHTML = `<div class="pad-num" id="pad-num">- - -</div><div class="pad-keys">${['1', '2', '3', '4', '5', '6', '7', '8', '9', '?', '0', 'x'].map(k => `<button data-act="ch-key" data-k="${k}" aria-label="${k === '?' ? 'Surprise me' : k === 'x' ? 'Close' : k}">${k === 'x' ? I.close : k}</button>`).join('')}</div>`;
    $('#v-channels').appendChild(el);
  }
  function padKey(k) {
    const box = $('#ch-padbox');
    if (!box || typed.length > 2) return; // three digits are a channel, it is already tuning
    if (k === 'x') { box.remove(); return; }
    typed = k === '?' ? String(100 + Math.floor(Math.random() * 899)) : typed + k;
    const s = X.state();
    if (s.sound && ui.audio) { try { X.tone(420 + (+k || 0) * 55, ui.audio.currentTime + 0.01, 0.07, 0.05); } catch (e) { /* no sound */ } }
    $('#pad-num').textContent = typed.padEnd(3, '-').split('').join(' ');
    if (typed.length < 3) return;
    const n = +typed;
    later(() => { box.remove(); jump(D.CHANNELS.find(c => c.no === n && !c.hidden) || dial(n)); }, 260);
  }
  // Every number has something on. The ones without a show of their own get one made up from parts, always the same.
  function dial(n) {
    const id = 'dial' + n;
    if (SHOWS[id]) return SHOWS[id];
    const r = AM.rng(AM.hash('dial' + n)), Q = D.DIAL, p = a => a[Math.floor(r() * a.length)], who = p(Q.who), thing = p(Q.thing), t = s => s.replace(/\{who\}/g, who).replace(/\{thing\}/g, thing).replace(/\{no\}/g, n);
    const cap = s => s.charAt(0).toUpperCase() + s.slice(1);
    return SHOWS[id] = { id, no: n, kind: 'dial', name: cap(t(p(Q.name))), sub: cap(t(p(Q.sub))), scene: p(Q.scenes), bg: '#070B18', color: p(['#5CE1FF', '#FF7A45', '#FF5FA2', '#B6F04A', '#FFD166']),
      voice: { pitch: 0.5 + r() * 1.3, rate: 0.85 + r() * 0.5 }, scripts: [0, 1].map(() => [Q.open, Q.mid, Q.end].map(a => cap(t(p(a))))) };
  }
  function jump(show) {
    if (!show) return;
    if (ui.tab !== 'channels' || ui.stack.length) { X.closeAllPages(); X.setTab('channels'); }
    if (!deck) return;
    if (cards[cur] && cards[cur].show === show) return;
    const at = cards.length ? cur + 1 : 0;
    addCard(show, at);
    // Straight there, with a burst of static instead of a scroll.
    deck.style.scrollBehavior = 'auto';
    deck.scrollTop = at * deck.clientHeight;
    burst = performance.now() + 420; noise();
    tune(at);
  }

  // Plays the channel that is on when the tab is in front, and stops everything when it isn't.
  function sync() {
    const on = channelsOpen() && !ui.stack.length && !document.hidden && !startEl && !ui.board && !$('#overlay .wrapped');
    root.classList.toggle('surfing', channelsOpen());
    if (channelsOpen() && X.state() && (!deck || !deck.isConnected || builtFor !== X.state().flight.seed)) buildChannels();
    if (on === playing) { if (on && cur < 0) onSlide(); return; }
    playing = on;
    clearInterval(tickT);
    const card = cards[cur], v = card && card.el.querySelector('video');
    if (on) {
      tickT = setInterval(() => { const c = cards[cur]; if (c) { c.sec += 0.2; beat(); } }, 200);
      if (cur < 0) onSlide();
      else if (card) { ready(card, true); gag(card); talk(card); }
    } else { hush(); depth.stop(); if (v) v.pause(); }
  }
  // While something moves on the screen, the AI writes more slowly and leaves the graphics chip to it (see ai.js).
  if (AM.AI) AM.AI.moving = () => inSpace() && (playing || depth.on() || (!ui.stack.length && !!$('.clip video')));
  document.addEventListener('visibilitychange', () => { if (inSpace()) sync(); });
  document.addEventListener('pointerdown', e => {
    if (!playing || !cards[cur] || !e.target.closest) return;
    if (cards[cur].show.gag && cards[cur].show.gag.type === 'stare' && e.target.closest('.ch') && !e.target.closest('button')) blinked(cards[cur]);
  }, { passive: true });

  function rail() {
    const r = AM.rng(X.state().flight.seed ^ 0x77), list = shuffle(D.CHANNELS.filter(c => c.film && !c.hidden), r).slice(0, 9);
    return `<div class="section-label">On right now, in some dimension</div><div class="rail">${list.map(c => `<button class="rail-ch" data-act="channel" data-ch="${c.id}"><img src="${poster(c.id)}" alt="" decoding="async"><b>${c.label || noOf(c)}</b><span>${esc(c.name)}</span></button>`).join('')}</div>`;
  }

  // ---------- the Remote's clicks ----------
  // For about a minute the whole app is on another channel. A tap on the display puts it back.
  const FX = {
    gravity: ['GRAVITY', 'OFF'], mono: ['YEAR', '1954'], kevin: ['EVERYONE', 'KEVIN'], upside: ['THIS WAY UP', 'NO'], sea: ['AIR', 'WATER'], vhs: ['TRACKING', 'BAD'], disco: ['MOOD', 'DISCO'], tongue: ['LANGUAGE', 'WHERISH']
  };
  let fxNow = null;
  function fx(name) {
    const S = X.state();
    if (!FX[name] || S.fxOff) return;
    S.fx = { name, until: now() + clamp(S.flight.duration * 0.02, 32000, 75000) };
    showFx();
    zap();
  }
  function zap() {
    if (calm.matches) return;
    const c = document.createElement('canvas');
    c.className = 'zap'; c.width = 90; c.height = 180;
    $('#overlay').appendChild(c);
    const g = c.getContext('2d'), im = g.createImageData(90, 180), px = new Uint32Array(im.data.buffer), end = performance.now() + 420;
    const step = ms => {
      if (ms > end) { c.remove(); return; }
      for (let i = 0; i < px.length; i++) { const v = (Math.random() * 220) | 0; px[i] = (255 << 24) | (v << 16) | (v << 8) | v; }
      g.putImageData(im, 0, 0); c.style.opacity = Math.min(1, (end - ms) / 200).toFixed(2);
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
    hiss();
  }
  function showFx() {
    const S = X.state(), f = S && S.fx;
    endFx(true);
    if (!f || !FX[f.name]) return;
    fxNow = f.name;
    root.classList.add('fx', 'fx-' + f.name);
    const el = document.createElement('div');
    el.id = 'fx'; el.className = 'fx-layer';
    const many = (n, fn) => Array.from({ length: n }, (_, i) => fn(i)).join('');
    el.innerHTML = (f.name === 'sea' ? `<div class="sea-light"></div>${many(16, i => `<i class="bub" style="left:${(i * 37) % 100}%;--s:${5 + (i * 7) % 15}px;animation-delay:${-(i * 1.7) % 9}s;animation-duration:${6 + (i % 5) * 1.4}s"></i>`)}`
      : f.name === 'mono' ? '<div class="film"></div>' : f.name === 'vhs' ? '<div class="track"></div><div class="lines"></div>' : f.name === 'disco' ? `<div class="ball"></div>${many(18, i => `<i class="glint" style="left:${(i * 53) % 100}%;top:${(i * 31) % 100}%;animation-delay:${-(i * 0.37)}s"></i>`)}` : '');
    $('#overlay').appendChild(el);
    const osd = document.createElement('button');
    osd.className = 'fx-osd'; osd.id = 'fx-osd'; osd.dataset.act = 'fx-end';
    osd.innerHTML = `<b>${FX[f.name][0]}</b><span>${FX[f.name][1]}</span><small>tap to change back</small>`;
    $('#overlay').appendChild(osd);
    if (f.name === 'kevin') X.redraw();
  }
  function endFx(quiet) {
    const had = fxNow;
    fxNow = null;
    if (had) root.classList.remove('fx', 'fx-' + had);
    ['#fx', '#fx-osd'].forEach(s => { const el = $(s); if (el) el.remove(); });
    if (had === 'kevin' && inSpace()) X.redraw();
    if (had && !quiet) zap();
  }
  const nameOf = c => (fxNow === 'kevin' && c.id !== 'overheard' ? 'Kevin' : c.name);
  function tick(t) {
    const S = X.state();
    if (S.fx && t > S.fx.until) { S.fx = null; endFx(); }
    else if (S.fx && fxNow !== S.fx.name) showFx();
  }

  // ---------- the world as a whole ----------
  function world(on) {
    root.style.setProperty('--wall', on ? `url("${P.url('wall')}")` : 'none');
    const m = document.querySelector('meta[name="theme-color"]');
    if (m) { m.dataset.was = m.dataset.was || m.content; m.content = on ? '#04070F' : m.dataset.was; }
    if (!on) { endFx(true); hush(); depth.stop(); playing = false; clearInterval(tickT); deck = null; cards = []; cur = -1; root.classList.remove('surfing'); const v = $('#v-channels'); if (v) v.innerHTML = ''; }
    else showFx();
  }
  function settingsHTML() {
    const S = X.state();
    return `<div class="setting-row"><span><b>The Remote's tricks</b><small>Now and then it changes this whole app for a minute</small></span><button class="btn" data-act="fx-toggle">${S.fxOff ? 'Off' : 'On'}</button></div>`;
  }

  // Everything the space screens react to. Returns true when it took the click.
  function click(a, d, el) {
    if (words.click(a, d, el)) return true;
    const S = X.state();
    switch (a) {
      case 'pick-world': pickWorld(d.kind); return true;
      case 'look': look(d.v); return true;
      case 'look-close': { const l = $('#overlay .look'); if (l) { l.remove(); depth.stop(); } return true; }
      case 'channel': jump(SHOWS[d.ch]); return true;
      case 'ch-pad': openPad(); return true;
      case 'ch-next': if (deck) deck.scrollBy({ top: deck.clientHeight, behavior: calm.matches ? 'auto' : 'smooth' }); return true;
      case 'ch-key': padKey(d.k); return true;
      case 'ch-like': {
        const k = 'ch_' + d.ch, c = cards.find(x => x.el.contains(el));
        S.liked[k] = !S.liked[k];
        el.classList.toggle('on', S.liked[k]); el.classList.remove('pop'); void el.offsetWidth; if (S.liked[k]) el.classList.add('pop');
        if (c) el.querySelector('span').textContent = fmtNum(c.likes + (S.liked[k] ? 1 : 0));
        saveLater(); return true;
      }
      case 'ch-post': {
        const show = SHOWS[d.ch];
        X.openCompose('', show.kind === 'dial' ? null : show.id);
        if (show.kind === 'dial') { const ta = $('#compose-text'); if (ta) ta.value = `Channel ${noOf(show)} has "${show.name}" on and I have questions. `; }
        return true;
      }
      case 'ch-vote': {
        const c = cards.find(x => x.el.contains(el));
        S.votes = S.votes || {}; S.votes[d.ch] = +d.i;
        if (c) gag(c);
        saveLater(); return true;
      }
      case 'ch-voice':
        voiceMem = !speaks();
        try { localStorage.setItem(voiceKey, voiceMem ? '1' : '0'); } catch (e) { /* for this visit only */ }
        $$('.ch-voice').forEach(b => { b.classList.toggle('on', voiceMem); b.querySelector('span').textContent = voiceMem ? 'Voices' : 'Silent'; });
        hush(); if (cards[cur]) talk(cards[cur]);
        return true;
      case 'fx-end': S.fx = null; endFx(); X.toast({ who: 'overheard', title: 'Changed back', text: pick(D.STORY.world.fxBack), go: { profile: 'overheard' } }); return true;
      case 'fx-toggle': S.fxOff = !S.fxOff; if (S.fxOff) { S.fx = null; endFx(true); } el.textContent = S.fxOff ? 'Off' : 'On'; X.saveSoon(); return true;
    }
    return false;
  }

  return { ALGOS: [['balanced', 'For you'], ['drama', 'More drama'], ['wholesome', 'Wholesome'], ['memes', 'Weirder']],
    PHASES: { climb: 'Leaving reality', cruise: 'Between dimensions', descent: 'Re-entering', landed: 'Landed' },
    start, dress, face, poster, sceneHTML, clipHTML, banner, watch, rail, packText, settingsHTML, sync, world, click, tick, fx, nameOf, jump, words, show: id => SHOWS[id] };
};
