// Airplane Mode: Wherish on the screen. What somebody said in it stands there in its signs, with a button that translates
// it, word for word if you like. Single words open a card, the phrasebook teaches the rest, and the player can post in it.
// The language is in space-wherish.js, what people say in it in space-signs.js; only the space world uses any of this.
window.AM = window.AM || {};

AM.SpaceTranslate = function (X) {
  'use strict';
  const W = AM.SPACE.WHERISH, { ui, I, $, $$, esc, clamp } = X;
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const known = new Map();   // every original on the screen, by the short name it has there
  const nameOf = wh => AM.hash(wh).toString(36);
  const seen = () => { const S = X.state(); return S.tr || (S.tr = {}); };   // what the player has translated: 1, or 2 with word for word
  const is = s => !!s && String(s).indexOf(W.MARK) >= 0;
  const raw = s => String(s == null ? '' : s).split(W.MARK).join('');
  const tail = e => (e.tail ? ' ' + esc(e.tail) : '');

  // ---------- signs ----------
  // Every word is an element of its own, so it can light up while it's being said.
  const signs = t => t.split(/([a-z]+)/i).map((x, i) => (i % 2 ? `<i>${x}</i>` : esc(x))).join('');
  const original = e => W.parts(e.wh).map(([t, alien]) => (alien ? `<span class="wh" translate="no">${signs(t)}</span>` : esc(t))).join('') + tail(e);
  const ear = (attrs, label) => `<button class="wh-ear" data-act="wh-hear" ${attrs} aria-label="Hear it">${I.speaker}${label || ''}</button>`;
  const one = (w, after) => `<button class="w-one" data-act="wh-word" data-w="${w.toLowerCase()}"><b class="wh" translate="no">${w}</b><small>${w.toLowerCase()}</small><span>${esc(W.means(w.toLowerCase()) + (after || ''))}</span></button>`;
  // Sign, sound and meaning on top of each other, for every word.
  const wordForWord = wh => `<span class="wh-words">${W.parts(wh).map(([t, alien]) => (!alien ? (t.trim() ? `<span class="w-plain">${esc(t.trim())}</span>` : '')
    : t.trim().split(/\s+/).map(x => { const m = x.match(/^[^a-z]*([a-z]+)([^a-z]*)$/i); return m ? one(m[1], m[2]) : ''; }).join(''))).join('')}</span>`;

  // ---------- a text that came in Wherish ----------
  // Posts, replies and messages: the signs, or the English once it has been translated. Null for everything else.
  function text(s, by) {
    const e = W.of(s);
    if (!e) return null;
    const k = nameOf(e.wh);
    known.set(k, e);
    return `<span class="wh-box" data-wh="${k}"${by ? ` data-by="${by}"` : ''}>${inner(e, k, seen()[k] || 0, by)}</span>`;
  }
  function inner(e, k, st, by) {
    const hear = ear(`data-wk="${k}"${by ? ` data-by="${by}"` : ''}`);
    if (!st) return `<span class="wh-t" data-act="wh" data-wk="${k}">${original(e)}</span><span class="wh-bar"><button data-act="wh" data-wk="${k}">Translate</button>${hear}</span>`;
    return `<span class="wh-t">${X.rich(e.en)}${tail(e)}</span>${st > 1 ? wordForWord(e.wh) : ''}<span class="wh-bar"><small>Translated from Wherish${e.way ? ', ' + esc(e.way) : ''}</small>` +
      `${st > 1 ? '' : `<button data-act="wh" data-wk="${k}" data-to="2">Word for word</button>`}<button data-act="wh" data-wk="${k}" data-to="0">Original</button>${hear}</span>`;
  }
  // Quotes, notifications, previews, buttons: one line without anything to tap. `both` adds what it means.
  function line(s, both) {
    const e = W.of(s);
    if (!e) return esc(raw(s));
    const k = nameOf(e.wh);
    known.set(k, e);
    return `<span data-whl="${k}"${both ? ' data-both="1"' : ''}>${lineInner(e, k, both)}</span>`;
  }
  const lineInner = (e, k, both) => (both ? `${original(e)} <em>${esc(e.en)}</em>` : seen()[k] ? esc(e.en) + tail(e) : original(e));

  // The same text changes everywhere it stands; only where it was tapped does it take its time.
  function translate(k, to, el) {
    const e = known.get(k);
    if (!e) return;
    const was = seen()[k] || 0, st = to != null ? +to : e.lit ? 2 : 1, here = el && el.closest('[data-wh]');
    if (st) seen()[k] = st; else delete seen()[k];
    hush();
    $$(`[data-wh="${k}"]`).forEach(b => { b.innerHTML = inner(e, k, st, b.dataset.by); if (b === here && !was) settle(b); });
    $$(`[data-whl="${k}"]`).forEach(b => { b.innerHTML = lineInner(e, k, b.dataset.both); });
    if (st && !was) chirp();
    X.saveSoon();
  }
  function chirp() {
    if (!X.state().sound || !ui.audio) return;
    try { const t = ui.audio.currentTime + 0.01; [784, 1047, 1319].forEach((f, i) => X.tone(f, t + i * 0.07, 0.16, 0.03)); } catch (e) { /* no sound */ }
  }
  // The signs flicker and turn into English, word by word, exactly where the finished text stands.
  const some = n => { let s = ''; for (let i = 0; i < clamp(Math.round(n * 0.6), 1, 7); i++) s += 'abdefghijklmnoprstuvwxyz'.charAt(Math.floor(Math.random() * 24)); return s; };
  function settle(box) {
    const host = $('.wh-t', box);
    if (!host || calm.matches) return;
    const keep = host.innerHTML, bits = [];
    const walk = n => Array.from(n.childNodes).forEach(c => {
      if (c.nodeType !== 3) { walk(c); return; }
      const f = document.createDocumentFragment();
      c.nodeValue.split(/(\s+)/).forEach(x => {
        if (!x.trim()) { if (x) f.appendChild(document.createTextNode(x)); return; }
        const s = document.createElement('span');
        s.className = 'wh-in'; s.textContent = x; s.dataset.s = some(x.length);
        bits.push(s); f.appendChild(s);
      });
      c.replaceWith(f);
    });
    walk(host);
    const all = clamp(bits.length * 28, 420, 1150), at = bits.map((b, i) => (i + Math.random() * 1.8) / (bits.length + 1) * all), t0 = performance.now();
    let last = 0;
    const step = ms => {
      if (!host.isConnected) return;
      const t = ms - t0, flick = ms - last > 70;
      if (t > all + 260) { host.innerHTML = keep; return; }
      if (flick) last = ms;
      bits.forEach((b, i) => { if (t >= at[i]) b.classList.add('in'); else if (flick) b.dataset.s = some(b.textContent.length); });
      requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }
  // An announcement comes in Wherish, and two seconds later the loudspeaker has worked out what it means.
  function announce(el) {
    const b = $('[data-whl]', el), k = b && b.dataset.whl, e = known.get(k);
    if (!e || seen()[k]) return;
    setTimeout(() => {
      seen()[k] = 1;
      $$(`[data-whl="${k}"]`).forEach(x => { x.innerHTML = lineInner(e, k); });
      if (!b.isConnected) return;
      b.innerHTML = `<span class="wh-t">${esc(e.en)}</span>`;
      settle(b); chirp();
    }, 2600);
  }

  // ---------- hearing it ----------
  let said = null;
  function hush() {
    if (!said) return;
    const s = said;
    said = null;
    s.timers.forEach(clearTimeout); s.voice.stop();
    s.words.concat(s.btn).forEach(x => x.classList.remove('on'));
  }
  function hear(what, who, words, btn) {
    const again = said && said.btn === btn;   // the same button once more means stop
    hush();
    if (again || !what || !ui.audio) return;
    let voice = null;
    try { voice = W.speak(ui.audio, what, who); } catch (e) { return; }
    const timers = voice.words.map((t, i) => setTimeout(() => words.forEach((w, j) => w.classList.toggle('on', j === i)), t * 1000));
    timers.push(setTimeout(hush, voice.end * 1000 + 60));
    btn.classList.add('on');
    said = { btn, words, voice, timers };
  }

  // ---------- a single word ----------
  const NOTE = {
    tum: 'Now, later and Tuesday. It saves everybody a lot of time.', wim: 'One. Twice means many. After that comes Fish.', glibb: 'Fish. Also the number after many.',
    nu: 'No, not, never and nope. The most used word in the language.', zib: "Meh. It's also somebody's first name. His mother chose it.", doug: "Flat. It's also a name. He says that's a coincidence.",
    thad: 'A copy. There are several.', blorp: "A puddle. It's also a name.", fib: 'A small noise. Also the one who made it.', gorb: 'Father. Every Gorb is one, sooner or later.',
    wub: 'Music of any kind, as long as you feel it in your knees.', oo: 'Behold! It is written as a pair of eyes, because it is one.', ga: 'Is, are, am and be. They only ever needed one.',
    gleeb: "To buy. Also to sell. It depends on who's shouting.", dimf: 'A hat. A coat is a hat for the rest of you.', plonk: "A hole. Not to be confused with klonk, a door, or glonk, a planet.",
    klonk: 'A door. Not to be confused with plonk, a hole. People have tried.', glonk: 'A planet. Take care: klonk is a door and plonk is a hole.', hubba: "A house. Twice means two houses, whatever you've heard.",
    womp: 'Big. Twice means enormous.', la: 'Here, there or a place. Put it on the end of a word and it becomes one.', bo: 'A person. Put it on the end of a word and somebody starts doing it for a living.',
    ko: "This or that. You're expected to point.", yib: 'Yes. Nobody has ever asked for a second word for it.', mirra: "Cat. In Wherish she's a person, too.", flepp: 'A hand, or whatever you happen to have there.',
    snoof: 'A nose. Also what it does all day.', blish: 'Water. Also rain, soup without the soup, and most of Blorp.', leemo: 'Sun, and any other light that was left on.', zneep: 'A knee. Out here only humans have them, and people do ask.'
  };
  // Two words that have grown together, like oob (eye) and la (place): a window.
  function halves(w) {
    for (let i = w.length - 2; i > 1; i--) { const a = w.slice(0, i), b = w.slice(i); if (W.gloss[a] && W.gloss[b]) return [a, b]; }
    return null;
  }
  function meaning(w) {
    if (W.LOAN[w]) return W.LOAN[w][1];
    if (NOTE[w]) return NOTE[w];
    if (W.gloss[w]) { const m = W.gloss[w]; return m.charAt(0).toUpperCase() + m.slice(1) + '.'; }
    const m = W.means(w);
    return m !== w ? m.charAt(0).toUpperCase() + m.slice(1) + '. The -mu at the end says whose it is.' : 'A name. Nobody translates those.';
  }
  function card(w) {
    const some = / /.test(w), two = !some && halves(w), kind = W.LOAN[w] ? W.LOAN[w][0] : '';
    X.openSheet(some ? 'A bit of Wherish' : 'A word in Wherish', `<div class="w-card"><div class="wh w-big" translate="no" style="--fit:${Math.max.apply(null, w.split(' ').map(x => x.length))}">${signs(w)}</div>
      <div class="w-name"><b>${esc(w)}</b>${kind ? `<small>${kind}</small>` : ''}${ear(`data-t="${esc(w)}"`, '<span>Hear it</span>')}</div>
      ${some ? wordForWord('~' + w + '~') : `<p class="w-means">${esc(meaning(w))}</p>`}
      ${two ? `<div class="w-two">${one(two[0])}<i>+</i>${one(two[1])}</div>` : ''}
      <button class="btn w-more" data-act="wh-book">Open the phrasebook</button></div>`);
  }
  function hourly() {
    const list = Object.keys(W.LOAN), w = list[(Math.floor(Date.now() / 3600000) + X.state().flight.seed) % list.length];
    return `<div class="section-label">Wherish word of the hour</div><div class="w-hour"><button class="wh w-sign" data-act="wh-word" data-w="${w}" aria-label="${w}" translate="no">${signs(w)}</button>
      <div class="w-name"><b>${w}</b><small>${W.LOAN[w][0]}</small></div><p>${esc(W.LOAN[w][1])}</p>
      <span class="wh-bar">${ear(`data-t="${w}"`, '<span>Hear it</span>')}<button data-act="wh-book">Phrasebook</button></span></div>`;
  }

  // ---------- the phrasebook ----------
  const FIRST = "Hello. I'm a human.";
  const typed = () => { const i = $('#wb-in'); return (i && i.value.trim()) || FIRST; };
  function book() {
    const w = X.openSheet('Wherish for visitors', `<div class="wb">
      <input id="wb-in" type="text" maxlength="120" autocomplete="off" enterkeyhint="done" placeholder="Type something in English" aria-label="Something to say in Wherish">
      <div class="wb-out" id="wb-out" aria-live="off"></div>
      <div class="wb-act">${ear('data-from="book"', '<span>Hear it</span>')}<button class="btn primary" data-act="wh-post">Post it</button></div>
      <h4>Useful on board</h4>${W.PHRASES.map(([wh, en]) => `<button class="wb-row" data-act="wh-hear" data-t="${esc(wh)}"><span class="wh" translate="no">${signs(wh)}</span><b>${esc(en)}</b><small>${esc(wh)}</small></button>`).join('')}
      <h4>The signs</h4><div class="wb-abc">${W.SIGNS.map(x => `<button data-act="wh-hear" data-t="${/^[aeiou]/.test(x) ? x : x + 'a'}" aria-label="${x}"><b class="wh" translate="no">${x}</b><small>${x}</small></button>`).join('')}</div>
      <h4>All five rules</h4>${W.RULES.map(([wh, rule]) => `<div class="wb-rule"><span class="wh" translate="no">${signs(wh)}</span><p>${esc(rule)}</p></div>`).join('')}</div>`, '', true);
    const show = () => { const wh = W.to(typed()); $('#wb-out').innerHTML = original({ wh, tail: '' }) + `<small>${esc(wh.replace(/~/g, ''))}</small>`; };
    $('#wb-in', w).addEventListener('input', show);
    $('#wb-in', w).addEventListener('keydown', e => { if (e.key === 'Enter') e.target.blur(); });
    show();
  }

  // ---------- the player posts in it ----------
  // They type English, the feed gets signs, and everybody has an opinion about the accent.
  const toggle = () => '<button class="wh-mode" data-act="wh-mode" aria-pressed="false"><b class="wh" translate="no">oo</b>Wherish</button>';
  function preview() {
    const box = $('#compose-wh'), ta = $('#compose-text'), on = !!(ui.compose && ui.compose.wh), b = $('.wh-mode');
    if (!box || !ta || !b) return;
    b.setAttribute('aria-pressed', String(on));
    box.hidden = !on;
    if (on) box.innerHTML = ta.value.trim() ? original({ wh: W.to(ta.value.trim()), tail: '' }) : '<small>Type in English. It goes out in Wherish.</small>';
  }
  function mine(s) {
    if (W.of(s + W.MARK)) return s + W.MARK;   // somebody out here has said exactly that before, and theirs stays theirs
    const wh = W.to(s);
    return wh.indexOf('~') < 0 ? s : W.say(wh, s, 'with a strong Earth accent');
  }
  // After a restart the translator has to be told again what the player said.
  const restore = S => S.posts.forEach(p => { if (p.wh) mine(raw(p.text)); });

  // ---------- for the people who answer ----------
  const uses = s => (W.spot(esc(raw(s))).match(/data-w="[^"]+"/g) || []).map(x => x.slice(8, -1));
  // The AI on the phone has never heard of any of this.
  function hint(s) {
    const lone = (raw(s).toLowerCase().match(/[a-z]{4,}/g) || []).filter(x => W.gloss[x] && !W.NAMES.has(x));
    const w = Array.from(new Set(uses(s).concat(lone))).filter((x, i, all) => !all.some(y => y !== x && y.split(' ').includes(x))).slice(0, 3);
    return w.length ? ' (In the local language, ' + w.map(x => `"${x}" means ${W.literal(x).toLowerCase()}`).join(', ') + '.)' : '';
  }

  // "What does snorfla mean?" "How do you say window?" Somebody out here should know. Null for any other text.
  const low1 = s => s.charAt(0).toLowerCase() + s.slice(1), up1 = s => s.charAt(0).toUpperCase() + s.slice(1);
  function answer(s, by, rude) {
    const t = raw(s).toLowerCase().replace(/[\u201c\u201d"*~]/g, '').replace(/\u2019/g, "'").replace(/\s+/g, ' ').trim(), quip = a => (by === 'jar' ? ' ' + a[AM.hash(t) % a.length] : '');
    let m = t.match(/\bwhat(?:'s| is) (?:the )?(?:wherish|word|wherish word) for (.{1,60}?)(?: in wherish)?\s*[?.!]*$/) || t.match(/\bhow (?:do|would|can|does|to)(?: (?:you|i|we|one|someone|somebody|anyone))? say (.{1,60}?)(?: in (?:wherish|alien|space|your language|the local language))?\s*[?.!]*$/)
      || t.match(/\bhow (?:do|would|can|does|to)(?: (?:you|i|we|one|someone|somebody|anyone))? (?:spell|write) (.{1,60}?) in (?:wherish|alien|your language|the local language)\s*[?.!]*$/);
    if (m && rude) return 'There\'s one word for all of those: "grubnit". Mild on a Monday, unforgivable at a wedding.';
    if (m && !/^(?:that|this|it|so|something|anything)$/.test(m[1])) {
      const wh = W.spoken(W.to(m[1])).replace(/[.,!?\s]+$/, '');
      if (wh) return `"${up1(m[1].replace(/[.,!?\s]+$/, ''))}" is "${wh}".` + quip(["Say it with your knees.", "Perfect question. I've written it on the jar, from the inside.", "Take care with the pause. The pause is rude.", "I can hear your accent from here. It's lovely."]);
    }
    m = t.match(/\bwhat(?:'s| is| does| do| did| are)(?: the (?:word|sign) for)?(?: an?| the| that| word)* ([a-z]+(?: [a-z]+){0,4}?)( mean| means| stand for| in english)?(?: in (?:wherish|english))?\s*(?:[?.!,;]|and\b|$)/);
    if (!m) return null;
    const w = m[1], ws = w.split(' '), sure = !!m[2];
    if (!(W.LOAN[w] || ws.every(x => W.gloss[x])) || !(sure || W.LOAN[w] || (ws.length === 1 && w.length > 3 && !W.NAMES.has(w)))) return null;
    const two = ws.length === 1 && halves(w), lone = ws.length === 1;
    const say = W.LOAN[w] ? `"${up1(w)}": ${low1(W.LOAN[w][1])}` : NOTE[w] ? `"${up1(w)}": ${low1(NOTE[w])}` : lone ? `"${up1(w)}" means "${W.means(w)}".` : `"${up1(w)}" is, word for word, "${low1(W.literal(w))}".`;
    return say + (two && !W.LOAN[w] ? ` It's two words holding hands: "${two[0]}", which is ${W.means(two[0])}, and "${two[1]}", which is ${W.means(two[1])}.` : quip(["Very good question.", "I've waited three hundred years for somebody to ask.", "Write it down. Gently, it's still soft.", "It will be in the exam. There is no exam."]));
  }

  function click(a, d, el) {
    switch (a) {
      case 'wh': translate(d.wk, d.to, el); return true;
      case 'wh-word': card(d.w); return true;
      case 'wh-book': hush(); book(); return true;
      case 'wh-hear': {
        const e = d.wk && known.get(d.wk), box = d.wk ? el.closest('[data-wh]') : d.from ? $('#wb-out') : el.matches('.wb-row') ? el : el.closest('.w-card, .w-hour');
        const each = box ? $$('.w-one', box) : [], lit = d.wk && each.length ? each : box ? $$('.wh i', box) : [];
        hear(e ? W.spoken(e.wh) : d.from ? W.spoken(W.to(typed())) : d.t, d.by || 'zaz', lit, el);
        return true;
      }
      case 'wh-mode': if (ui.compose) { ui.compose.wh = !ui.compose.wh; preview(); const ta = $('#compose-text'); if (ta) ta.focus(); } return true;
      case 'wh-post': { const t = typed(); hush(); X.closeSheet(); X.openCompose(t); if (ui.compose) { ui.compose.wh = true; preview(); } return true; }
    }
    return false;
  }

  return { is, raw, text, line, spot: W.spot, announce, hush, hourly, toggle, preview, mine, restore, uses, hint, answer, click,
    has: (s, hit) => { const e = W.of(s); return !!e && hit(e.wh); }, parts: W.parts, spoken: W.spoken };
};
