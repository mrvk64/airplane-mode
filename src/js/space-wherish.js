// Airplane Mode: Wherish, the language people speak in the Elsewhere when they forget that you're a visitor.
// Its words and few rules, a translator for what the player types, a phrasebook, and a voice. It is written with a
// small font of its own (src/wherish.woff2, see README): one sign per letter, and one more for "oo", so a patient
// passenger can work it all out.
//
// In the content files say('plim. ko ga mumba.', 'Hello. This is mom.') stands wherever a text is expected. It hands
// back the translation with an invisible mark on it and keeps the original. So the search, the AI and everything else
// simply see English, and the screens ask of() whether there is an original to show first.
window.AM = window.AM || {};
AM.SPACE = AM.SPACE || {};

AM.SPACE.WHERISH = (function () {
  'use strict';
  const MARK = '\u2063';

  // ---------- the words ----------
  // Each with what it means, word for word, and the other English words the translator turns into it.
  // -bo makes a person of something, -la a place, -mu says whose it is. Twice means more than one, or very much.
  const WORDS = {
    // people
    ma: 'I|me', zo: 'you|u|ya', mazo: 'we|us', fa: 'they|he|she|it|him|her|them',
    mamu: 'my|mine', zomu: 'your|yours|ur', mazomu: 'our|ours', famu: 'their|his|hers|its|theirs',
    bo: 'person|somebody|someone|anybody|anyone|man|woman|guy|stranger|seatmate', bobo: 'everybody|everyone|people|folks|crowd', nubo: 'nobody|none',
    mumba: 'mother|mom|mum|mommy|grandma', gorb: 'father|dad|daddy|grandpa', bloopa: 'child|kid|baby|son|daughter|children', mibbo: 'friend|buddy|bestie|pal|bro',
    loofbo: 'sweetheart|husband|wife|boyfriend|girlfriend|fan|crush', fwipbo: 'passenger|pilot|crew|attendant', snorfbo: 'sleeper', zneepbo: 'human',
    // small words
    yib: 'yes|yeah|yep|yup|sure', nu: 'no|not|nope|without', eb: 'and|plus', umbo: 'but|though|however', ib: 'or', ibba: 'if|unless|maybe|perhaps|may|might', woob: 'because|since|therefore',
    mib: 'with|together|beside', oon: 'in|inside|into|during', obbo: 'about|around|near|between|across|along|through', uppa: 'up|on|above|over|top|high|higher', dunna: 'down|under|below|low|beneath|floor|behind', vum: 'from|off|out|of|away|outside',
    zu: 'to|for|at|toward|towards|by|until', la: 'place|here|there|somewhere|city|town|country', ko: 'this|that|these|those|such', wuh: 'what|how|which|whatever',
    wuhbo: 'who|whose', wuhla: 'where|wherever', wuhtum: 'when|whenever', ga: 'is|are|am|be|was|were|been|being|seems|become', glim: 'thing|something|stuff|anything|item',
    tum: 'Tuesday|now|then|soon|later|today|tomorrow|yesterday|time|already|yet|week|month|tonight|finally|again|always|ever|still|just|before|after|while|often',
    wim: 'one|only|single|alone|once|first|1', ubba: 'other|another|else|different|next', oba: 'also|too|even|really|quite', plip: 'same|as|equal|than',
    // doing
    hudda: 'have|has|had|got|get|gets|keep|own|kept|getting', frib: 'do|make|did|does|made|build|built|try|use|cook|create', zoop: 'go|went|goes|gone|travel|walk|move|leaving|trip|vacation|holiday',
    zeep: 'come|came|arrive|land|landed|landing|return|back|reach', yumba: 'want|wish|hope|need|must|should|gotta|would|could|can|will', loof: 'like|enjoy|liked',
    nomba: 'eat|ate|eating|hungry|chew|bite', glugga: 'drink|drank|thirsty|drunk', oob: 'eye|see|look|watch|saw|seen|read|stare', eep: 'ear|hear|listen|heard',
    blubba: 'speak|say|said|talk|tell|told|says|ask|asked|answer|call|called|scream', blub: 'word|language|story|joke|opinion|question|news|message|hot take', mazoblub: 'our-word|wherish',
    krinn: 'know|think|thought|knew|believe|understand|idea|guess|learn|smart|wonder', snorf: 'sleep|nap|asleep|dream|slept|rest|sleepy', dwimble: 'wait|waited|delay|delayed|patience|queue|line',
    flomp: 'fall|fell|drop|bump|turbulence|crash|dropped', jimba: 'dance|party|celebrate|jump', zivva: 'run|ran|hurry|race|rush|chase', domp: 'stop|end|quit|finish|finished|enough|done', plok: 'open|start|begin|started|began|unlock',
    mloop: 'leave|left|close|closed|exit|vanish|escape', tinka: 'fix|repair|fixed|solve', loola: 'sing|song|sang|album|tune', gleeb: 'buy|sell|bought|sold|sale|pay|paid|cheap|price|money|expensive|cost|free|shop',
    dabba: 'give|gave|send|sent|bring|brought|share|put|throw', snib: 'take|took|steal|stole|grab|pick|catch', hoomf: 'hug|hold|cuddle|squeeze', drobble: 'cry|cried|weep|tear', wibba: 'help|save|rescue|support',
    memma: 'remember|miss|missed|memory', skrib: 'write|post|wrote|type|posted|draw|drew|email|letter|book|text', grunka: 'work|job|boss|meeting|deadline|career|business', jibba: 'play|game|sport|match|toy|fun|playing',
    hibba: 'laugh|happy|smile|glad|joy|lol|haha|laughing|excited|yay|proud', frimble: 'worry|worried|nervous|anxious|stress|stressed', flepp: 'hand|arm|finger|wave|touch',
    // things
    moom: 'moon', leem: 'star', leemo: 'sun|sunset|sunrise|light|bright|sunshine', glonk: 'planet|world|earth|globe', voo: 'nothing|space|empty|void|zero|air|sky|nowhere', plonk: 'hole|drain|pipe|wormhole|tunnel|portal|pit',
    klonk: 'door|gate|wall', pabba: 'food|pie|bread|meal|dinner|lunch|breakfast|pizza|cake|chicken|pasta|cheese|sandwich|tasty|delicious|dessert|pancake|burger', blimf: 'snack|pretzel|cookie|chip|peanut|nut|candy|chocolate|cracker',
    sloob: 'soup|stew|sauce', lumbo: 'spoon|fork|knife', kofoo: 'coffee|tea|espresso', blish: 'water|sea|ocean|rain|wet|juice|wine|beer|soda|milk|lake|river|cloud',
    mirra: 'cat|kitten|kitty', wuffa: 'dog|puppy|pup|doggo', glibb: 'fish|goldfish', zneep: 'knee|leg|foot|legroom|feet|toe', bolbo: 'head|brain|hair|mind', nom: 'mouth|tooth|teeth|lip|tongue', snoof: 'nose|smell|smells|sniff|stink',
    thumma: 'heart|feel|feeling|felt|soul', fwizz: 'face|picture|photo|selfie|art|image', dib: 'day|morning|afternoon|monday|friday|saturday|sunday|weekend|wednesday|thursday', noomf: 'night|evening|dark|midnight|black', yonk: 'year|age|forever|century|birthday|decade',
    tikka: 'minute|hour|moment|second|clock', zap: 'channel|tv|show|movie|film|screen', klik: 'button|switch|press', klikka: 'remote', wub: 'music|sound|beat|band|dj|concert', flib: 'sock|shoe|boot|sneaker', dimf: 'hat|coat|jacket|shirt|dress|outfit|clothes|scarf',
    nimmo: 'name|title', blorp: 'puddle', hubba: 'house|home|hotel|apartment|room', fwip: 'plane|fly|flight|flying|flew|airplane|ship|rocket|jet|wing|spaceship', fwipla: 'airport|runway', skeeb: 'seat|chair|sit|row|sitting|sat|armrest|sofa|couch',
    oobla: 'window|view', snorfla: 'bed|pillow|blanket', nombala: 'restaurant|diner|kitchen|cafe|bar', grunkala: 'office|school|desk', eepblub: 'phone|wifi|internet|app|laptop|computer|online|battery', zumple: 'mess|chaos|disaster|accident', flumbit: 'flumbit|key|keys|charger|wallet',
    // being
    oo: 'behold|wow|whoa|ooh|woah', yimma: 'good|nice|great|fine|ok|okay|well|best|better|cool|right|perfect|amazing|awesome|excellent|wonderful|true|yum|safe', grumf: 'bad|terrible|awful|worst|worse|wrong|rude|hate|horrible|ugly|gross|annoying|sick|hurt|problem',
    fweem: 'beautiful|lovely|gorgeous|stunning|elegant', smoo: 'cute|soft|sweet|adorable|fluffy|cozy', vorf: 'loud|shout|noisy|yell|snore|snoring', shuu: 'quiet|silence|whisper|secret|silent|calm|peace|hush',
    fuvva: 'hot|warm|fire|burn|summer', brrib: 'cold|ice|snow|freezing|frozen|winter', zivv: 'fast|quick|quickly|early|sudden', dwim: 'slow|slowly|long|boring|bored|late', wibbet: 'small|little|tiny|bit|short|less|mini|few',
    womp: 'big|large|huge|giant|enormous|massive|more|most|full|heavy|tall|whole', noopy: 'new|young|fresh|modern', krenk: 'broken|old|tired|exhausted|worn|sore|weak', glump: 'sad|lonely|gloomy|homesick', grakk: 'angry|mad|furious|fight|war|hates',
    skwee: 'weird|strange|odd|funny|alien|crazy|bizarre|confusing', oom: 'round|circle|ball|curve', nula: 'lost|missing', yibla: 'found|find|discover|finding', zib: 'meh|average|mediocre|mid', fib: 'noise', doug: 'flat|thin', thad: 'copy|clone|twin',
    // manners
    plim: 'hello|hi|hey|greetings|welcome|howdy|bonjour|hola', pobo: 'please', fweeb: 'thanks|thank|grateful|congrats|congratulations', oopla: 'oops|sorry|apologies|excuse|pardon', grubnit: 'grubnit|damn|darn|ugh|heck|hell|crap|omg|wtf|argh'
  };
  const PAIRS = { hello: 'plim', goodbye: 'plim plim', bye: 'plim plim', love: 'loof loof', loves: 'loof loof', loved: 'loof loof', everything: 'glim glim', all: 'glim glim', every: 'glim glim', many: 'wim wim', two: 'wim wim', some: 'wim wim', much: 'wim wim', lots: 'wim wim', lot: 'wim wim',
    three: 'wim wim', four: 'wim wim', five: 'wim wim', hundred: 'wim wim', thousand: 'wim wim', million: 'wim wim', why: 'wuh wuh', never: 'nu tum', forget: 'nu memma', forgot: 'nu memma', outside: 'oobla vum', whale: 'womp glibb', bathroom: 'blish la', toilet: 'blish la', middle: 'oon oon' };
  const SHORT = { "i'm": 'ma ga', "i've": 'ma hudda', "i'll": 'ma tum', "i'd": 'ma yumba', "you're": 'zo ga', "youre": 'zo ga', "you've": 'zo hudda', "you'll": 'zo tum', "we're": 'mazo ga', "we've": 'mazo hudda', "we'll": 'mazo tum', "they're": 'fa ga', "it's": 'fa ga', "he's": 'fa ga', "she's": 'fa ga',
    "that's": 'ko ga', "there's": 'la ga', "here's": 'la ga', "what's": 'wuh ga', "who's": 'wuhbo ga', "where's": 'wuhla ga', "let's": 'mazo', im: 'ma ga', "won't": 'nu', "can't": 'nu', "don't": 'nu', "doesn't": 'nu', "didn't": 'nu', "isn't": 'ga nu', "aren't": 'ga nu', "wasn't": 'ga nu', cannot: 'nu', dont: 'nu', cant: 'nu', gonna: 'tum', wanna: 'yumba' };
  const SKIP = new Set(['a', 'an', 'the', 'do', 'does', 'did']);   // there is no word for "the". They looked
  const VERY = new Set(['so', 'very', 'really', 'super', 'extremely', 'totally', 'pretty', 'absolutely', 'incredibly']);   // no word for these either: the next one is said twice
  const gloss = {}, back = {};
  Object.keys(WORDS).forEach(w => { const m = WORDS[w].split('|'); gloss[w] = m[0]; m.forEach(e => { e = e.toLowerCase(); if (!back[e]) back[e] = w; }); });
  Object.assign(back, PAIRS);

  // ---------- originals and their translations ----------
  const said = new Map(), clash = [];   // clash: two originals with the same translation, for the build to complain about
  const key = s => s.split(MARK)[0].toLowerCase().replace(/\s+/g, ' ').trim();
  // `way` is how it was said ("whispered"), `lit` also shows it word for word.
  function say(wh, en, way, lit) { const k = key(en), had = said.get(k); if (had && had.wh !== wh) clash.push(en); said.set(k, { wh, en, way: way || '', lit: !!lit }); return en + MARK; }
  function of(s) {
    if (!s || s.indexOf(MARK) < 0) return null;
    const e = said.get(key(s));
    return e ? Object.assign({ tail: s.split(MARK)[1].trim() }, e) : null;   // the tail is a suspect's closing emoji
  }
  // The original as the screen shows it. Usually all of it is in signs; in 'the sign says ~nu zoop~' only a part is.
  const parts = wh => (wh.indexOf('~') < 0 ? [['', false], [wh, true]] : wh.split('~').map((x, i) => [x, i % 2 === 1])).filter(p => p[0]);
  const spoken = wh => parts(wh).filter(p => p[1]).map(p => p[0]).join('. ');

  // Word for word: every sentence starts with a capital, two of the same become "moon moon".
  const means = w => gloss[w] || (/mu$/.test(w) && w.length > 4 ? (gloss[w.slice(0, -2)] || w.slice(0, -2)) + "'s" : w);
  function literal(wh) {
    return parts(wh).map(p => !p[1] ? p[0] : p[0].replace(/[a-z]+/gi, w => means(w.toLowerCase()))).join('').replace(/(^|[.!?] )([a-z])/g, (m, a, b) => a + b.toUpperCase());
  }

  // ---------- English to Wherish ----------
  // Known words come from the list above. The rest get a word made for them, always the same one, that sounds as if it
  // had been there all along (and never comes out as something you can't say on a plane).
  const ON = ['b', 'bl', 'br', 'd', 'dr', 'f', 'fl', 'fr', 'g', 'gl', 'gr', 'h', 'kl', 'kr', 'l', 'm', 'n', 'p', 'pl', 'pr', 'sk', 'sm', 'sn', 'sp', 'sw', 't', 'tr', 'tw', 'v', 'w', 'y', 'z'];
  const NU = ['a', 'e', 'i', 'o', 'u', 'oo', 'a', 'o', 'i'], CO = ['b', 'f', 'l', 'm', 'n', 'x', 'z', 'mf', 'rb', 'mp', 'lb', 'zz'];
  const NOT_NICE = /tard|pis|klan|krap|skat|pimp|tramp|heb|bob|tos|pof|ped[oi]|gay|gey|moro[nx]|slav|islam|rekt|skrot|giz+|hump|bolo|nud|hore|gang|ganj|kooz|snuf|bast|tosr|boob|poo|pee|pip+i|tit|tw[ao]t|kum|cum|homo|dago|spa[sz]|paki|koon|goo?k|negr|nig|fag|dyk|kik|tran|sp[eo]rm|semen|anal|anus|penis|penif|pus|pub|rap[ei]|kaka|nazi|hitl|kunt|kok|dik|dil[bd]|fuk|fux|sex|sux|slut|smeg|smut|turd|vag|wank|wog|porn|hoor|suck|prik|bimbo|nonz|minge|gimp|damn|loli|krip|spik|yid|shmu|muf|knob|bum|fan+y|tosz|klit|labia|orgy|obama|allah|jesus|krist|isis|death|dead|die$|kil+|bom|bomb/;
  const made = {};
  function make(word) {
    if (made[word]) return made[word];
    for (let k = 0; ; k++) {
      const r = AM.rng(AM.hash('wherish:' + word + ':' + k)), p = a => a[Math.floor(r() * a.length)], n = word.length < 4 ? 1 : word.length < 9 ? 2 : 3;
      let out = '';
      for (let i = 0; i < n; i++) out += p(ON) + p(NU) + (i === n - 1 ? (r() < 0.6 ? p(CO) : n > 1 && r() < 0.5 ? '' : 'b') : r() < 0.3 ? p(['m', 'n', 'l', 'b', 'z']) : '');
      if (NOT_NICE.test(out) || gloss[out] || /(.)\1\1/.test(out)) continue;
      return made[word] = out;
    }
  }
  function word(w) {
    const low = w.toLowerCase().replace(/’/g, "'");
    if (SHORT[low]) return SHORT[low];
    if (back[low]) return back[low];
    const bare = low.replace(/'s?$/, '');
    if (bare !== low && back[bare]) return back[bare] + 'mu';
    // moons: moom moom. Loving, loved, lover: the word they come from.
    const many = [[/ies$/, 'y'], [/es$/, ''], [/s$/, '']].map(([rx, to]) => (rx.test(bare) ? bare.replace(rx, to) : '')).find(x => back[x]);
    if (many) return / /.test(back[many]) ? back[many] : back[many] + ' ' + back[many];
    for (const rx of [/ing$/, /ed$/, /er$/, /est$/, /ly$/, /y$/, /d$/]) {
      if (!rx.test(bare) || bare.length < 5) continue;
      const stem = bare.replace(rx, ''), hit = [stem, stem + 'e', stem.replace(/(.)\1$/, '$1'), stem + 'y'].find(x => back[x]);
      if (hit) return back[hit];
    }
    if (/^[a-z']+$/.test(bare)) return /[^s]s$/.test(bare) && bare.length > 4 ? make(bare.slice(0, -1)) + ' ' + make(bare.slice(0, -1)) : make(bare.replace(/'/g, ''));
    return null;
  }
  // Tags, numbers and emoji stay as they are; only what turned into Wherish is set in signs. A name keeps its letters.
  const isName = (w, begins) => /^[A-Z][a-z']+$/.test(w) && (!begins || (AM.SPACE.CAST || []).some(c => c.name.split(/[ -]/).includes(w)));
  function to(text) {
    const out = [];
    let begins = true, twice = false, last = '';
    String(text).split(/(\s+)/).forEach(chunk => {
      if (!chunk) return;
      if (/^\s+$/.test(chunk)) { out.push([' ', null]); return; }
      const m = chunk.match(/^([^A-Za-z@#]*)([A-Za-z][A-Za-z'’]*)?([\s\S]*)$/);
      if (!m[2] || /^[@#]/.test(chunk) || /https?:|@\w|\w@/.test(chunk)) { out.push([chunk, false]); begins = /[.!?]$/.test(chunk); last = ''; return; }
      const low = m[2].toLowerCase(), first = begins;
      begins = /[.!?]["')]*$/.test(m[3]);
      if (SKIP.has(low)) { out.push([m[1] + m[3], false]); return; }
      if (VERY.has(low) && !m[3]) { twice = true; return; }
      let w = gloss[low] ? low : back[low] || SHORT[low] || !isName(m[2], first) ? word(m[2]) : low;
      if (w && twice && !/ /.test(w)) w += ' ' + w;
      twice = false;
      if (w === last && !m[1]) { out.push([m[3], false]); return; }
      last = m[3] ? '' : w;
      out.push([m[1], false]); out.push([w || m[2], !!w]);
      const more = m[3].match(/^([^A-Za-z]*)([A-Za-z][\s\S]*)$/);   // "snack/nap", "well...fine"
      if (more) { out.push([more[1], false]); to(more[2]).split('~').forEach((x, i) => out.push([x, i % 2 === 1])); } else out.push([m[3], false]);
    });
    if (twice) out.push(['oba', true]);
    let s = '', on = false;
    out.filter(p => p[0]).forEach(([t, wh]) => {
      if (wh === null) { s += ' '; return; }
      const simple = /^[.,!?:"'-]+$/.test(t), want = wh || (simple && on);
      if (want !== on) { s = on ? s.replace(/(\s*)$/, '~$1') : s + '~'; on = want; }
      s += t;
    });
    if (on) s = s.replace(/(\s*)$/, '~$1');
    return s.replace(/~\s*~/g, m => m.slice(1, -1)).replace(/ {2,}/g, ' ').replace(/ ([.,!?])/g, '$1').trim();
  }

  // ---------- Wherish in an ordinary sentence ----------
  // These have made it into everybody's English, so they turn up in posts in plain letters. Tap one and it explains itself.
  const LOAN = {
    plim: ['hello', 'Hello. Twice means goodbye, because you are about to say hello to somebody else.'],
    grubnit: ['swear word', 'Mild on a Monday, unforgivable at a wedding. Your elbow and the drinks cart will teach it to you.'],
    frimble: ['verb', 'To worry about an oven you left on in another dimension.'],
    zumple: ['noun', 'A mess that somebody made while trying to help.'],
    mloop: ['verb', 'To leave without saying goodbye. It is the sound a wormhole makes as it closes behind you.'],
    flumbit: ['noun', 'The thing that was in your hand a second ago.'],
    dwimble: ['verb', 'To wait politely for something that has already happened.'],
    hoomf: ['noun', 'A hug with at least three arms in it.'],
    smoo: ['noise', 'What you say to something small and round that is none of your business.'],
    zneepbo: ['noun', 'A human. Word for word: the one with knees.'],
    blimf: ['noun', "The snack you said you didn't want, eaten out of somebody else's bag."],
    snorf: ['verb', 'To fall asleep sitting up, with great confidence.'],
    sloob: ['noun', 'Soup. Also the correct way to address a judge who is one.'],
    oobla: ['noun', 'The moment you look out of a plane and forget what you were worried about. Also: a window.'],
    'hubba hubba': ['noun', 'Two houses.'],
    'womp womp': ['adjective', 'Enormous.'],
    'moom moom': ['noun', 'Moons. Say a word twice and there is more than one of it.']
  };
  const FORMS = {};
  Object.keys(LOAN).forEach(w => { const le = /le$/.test(w); [w, w + 's', le ? w + 'd' : w + 'ed', le ? w.slice(0, -1) + 'ing' : w + 'ing'].forEach(f => { FORMS[f] = w; }); });
  const loan = w => FORMS[w.toLowerCase()] || null;
  // A few of them are also names or syllables out here, so on their own they don't count.
  const SHY = new Set(('oo ma la bo ko eb ib ga zo fa nu zu tum oon oom mib zap klik plip domp dib wim vum doug gorb fib wub zib blorp gleeb thad blub yib womp hubba glim voo eep oob oba flib nom').split(' '));
  // Takes escaped text, gives it back with every Wherish word or phrase in it ready to be tapped.
  function spot(html) {
    return html.replace(/(^|&quot;|&#39;|[^\w@#&;/-])([a-z]+(?: [a-z]+)*)/gi, (all, pre, run) => {
      const ws = run.split(' ');
      let out = [], i = 0;
      while (i < ws.length) {
        let n = 0;
        while (i + n < ws.length && gloss[ws[i + n].toLowerCase()]) n++;
        const piece = ws.slice(i, i + n), low = piece.join(' ').toLowerCase();
        if (n > 1 && (LOAN[low] || piece.some(w => !SHY.has(w.toLowerCase())))) { out.push(tap(low, piece.join(' '))); i += n; continue; }
        const one = loan(ws[i]);
        if (one) { out.push(tap(one, ws[i])); i++; continue; }
        out.push(ws[i]); i++;
      }
      return pre + out.join(' ');
    }).replace(/(&quot;)([a-z]{4,})([.,!?]?&quot;)/gi, (all, a, w, b) => (gloss[w.toLowerCase()] && !NAMES.has(w.toLowerCase()) ? a + tap(w.toLowerCase(), w) + b : all));
  }
  // Wherish words that are also somebody's name, or English.
  const NAMES = new Set('blorp doug gleeb gorb thad plonk tikka'.split(' '));
  const tap = (w, shown) => `<span class="wword" data-act="wh-word" data-w="${w}">${shown}</span>`;

  // ---------- the phrasebook ----------
  const SIGNS = ['a', 'b', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'oo', 'p', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z'];
  const PHRASES = [
    ['plim. ma ga zneepbo.', "Hello. I'm a human."],
    ['wuhbo nomba mamu blimf?', 'Who ate my snack?'],
    ['ma nu nomba zomu blimf.', 'I did not eat your snack.'],
    ['wuhla ga mamu skeeb?', 'Where is my seat?'],
    ['ko nu ga mamu flib.', 'That is not my sock.'],
    ['ma yumba wim moom.', 'One moon, please.'],
    ['wuh wuh ga ko pabba zoop?', 'Why is this food leaving?'],
    ['ma loof loof zo.', 'I love you.']
  ];
  const RULES = [
    ['moom, moom moom', "Say it twice and there's more than one. A moon, moons."],
    ['tum', "Now, later and Tuesday are the same word. That's why nobody is ever late."],
    ['snorf, snorfbo, snorfla', 'Add -bo for a person, -la for a place. Sleep, sleeper, bed.'],
    ['wim, wim wim', 'There are three numbers: one, many, and Fish.'],
    ['nu', "There is no word for \"the\". There's no C and no Q either. There was a vote."]
  ];

  // ---------- the voice ----------
  // Nobody ever recorded a language that doesn't exist, so the phone says it by itself: a buzz for the throat and a hiss
  // for the breath, through three filters that move the way a mouth does (the vowels sit where people's vowels sit).
  const VOW = { a: [760, 1240, 2550], e: [530, 1800, 2550], i: [390, 2000, 2650], o: [560, 900, 2450], u: [420, 1020, 2300], O: [320, 780, 2250], E: [290, 2300, 3000] };
  // [voice, breath, hiss, its pitch, seconds, the three filters]. Stops are silent first and let go after.
  const CON = {
    m: [0.5, 0, 0, 0, 0.075, 270, 1000, 2200], n: [0.5, 0, 0, 0, 0.068, 280, 1500, 2500], l: [0.8, 0, 0, 0, 0.09, 350, 1050, 2800], r: [0.65, 0, 0, 0, 0.066, 360, 1150, 1650],
    w: [0.6, 0, 0, 0, 0.06, 310, 700, 2200], y: [0.6, 0, 0, 0, 0.055, 290, 2150, 2900], v: [0.4, 0, 0.05, 4200, 0.062, 320, 1100, 2400], f: [0, 0, 0.07, 5200, 0.1, 320, 1100, 2400],
    s: [0, 0, 0.2, 6400, 0.095, 320, 1700, 2600], z: [0.4, 0, 0.11, 5800, 0.08, 300, 1600, 2600], h: [0, 0.35, 0, 0, 0.066, 500, 1400, 2500], S: [0, 0, 0.22, 3100, 0.1, 320, 1800, 2600]
  };
  const STOP = { b: [1, 700, 380, 900, 2300], p: [0, 900, 380, 900, 2300], d: [1, 3600, 350, 1750, 2600], t: [0, 4200, 350, 1750, 2600], g: [1, 1800, 330, 1950, 2400], k: [0, 2000, 330, 1950, 2400] };
  const PITCH = { me: 190, zib: 178, gleeb: 150, iris: 118, edna: 232, jar: 124, thad: 128, wub: 94, soup: 104, fenn: 205, gorb: 108, vanta: 168, hollis: 82, solenne: 220, fib: 310, hayley: 262, wta: 184, brock: 112, blorp: 214, sputter: 288, zaz: 212, gill: 276, trip: 152, doug: 138, weather: 146, overheard: 132 };

  // What the mouth does when: a list of short moments, and when each word starts.
  function plan(text, pitch, seed) {
    const at = [], words = [], r = AM.rng(AM.hash(text + (seed || '')));
    let t = 0.04, fin = 0.04;
    const quiet = d => { const z = at[at.length - 1]; if (z) at.push({ t, d, f: z.f, p: z.p, off: 1 }); };
    const all = text.toLowerCase().match(/[a-z]+|[.,!?:]+/g) || [], n = all.filter(x => /[a-z]/.test(x)).length;
    let k = 0;
    all.forEach((w, wi) => {
      if (!/[a-z]/.test(w)) { const d = /[.!?]/.test(w) ? 0.26 : 0.14; quiet(d); t += d; return; }
      const after = all[wi + 1] || '', ends = !after || /[.!?]/.test(after), asks = /\?/.test(after), shouts = /!/.test(after);
      words.push(t);
      const ph = w.replace(/oo/g, 'O').replace(/ee/g, 'E').replace(/sh/g, 'S').replace(/x/g, 'ks').replace(/j/g, 'dS').replace(/[cq]/g, 'k').replace(/([a-zS])\1/g, '$1').split('');
      const total = ph.filter(c => VOW[c]).length;
      let v = 0;
      ph.forEach((c, i) => {
        const next = ph.slice(i).find(x => VOW[x]), stress = v === (total > 2 ? 1 : 0), last = v >= total - 1;
        let f0 = pitch * (1.1 - 0.2 * (k / Math.max(1, n))) * (stress ? 1.09 : 0.95) * (0.97 + r() * 0.06) * (shouts ? 1.16 : 1);
        if (asks) f0 *= last ? 1.34 : 1.05; else if (ends && last && !shouts) f0 *= 0.86;
        if (VOW[c]) {
          v++;
          const d = (/[OE]/.test(c) ? 0.17 : 0.118) * (stress ? 1.16 : 0.94) * (last && ends ? 1.35 : 1);
          at.push({ t, d, f: VOW[c], v: 1, b: 0.02, p: f0 }); t += d;
        } else if (STOP[c]) {
          const [voiced, burst, f1, f2, f3] = STOP[c], shut = voiced ? 0.038 : 0.05;
          at.push({ t, d: shut, f: [f1, f2, f3], v: voiced ? 0.1 : 0, b: 0, p: f0 }); t += shut;
          at.push({ t, d: 0.018, f: [f1, f2, f3], v: voiced ? 0.35 : 0, b: 0.1, h: voiced ? 0.09 : 0.2, hf: burst, p: f0 }); t += 0.018;
          if (!voiced && next) { at.push({ t, d: 0.03, f: VOW[next], v: 0.08, b: 0.3, p: f0 }); t += 0.03; }
          if (i === ph.length - 1) quiet(0.05);
        } else if (CON[c]) {
          const [voice, breath, hiss, hf, d, f1, f2, f3] = CON[c];
          at.push({ t, d, f: c === 'h' && next ? VOW[next] : [f1, f2, f3], v: voice, b: breath, h: hiss, hf, p: f0 }); t += d;
        }
      });
      k++; fin = t; t += 0.05;
    });
    return { at, words, end: fin + 0.2 };
  }

  // Says it. Gives back { words: when each one starts, end, stop() }; times are seconds from the call.
  // A buzz and some breath go through five resonances in a row, which is what a throat is. The hiss of an f or an s joins
  // at the end. (Windows' speech recogniser gets two words out of three, so it does say what it says.)
  function speak(ac, text, who, out) {
    const pitch = PITCH[who] || 170, size = Math.pow(pitch / 150, 0.3), P = plan(text, pitch, who), t0 = ac.currentTime + 0.06, r = AM.rng(7);
    const gain = v => { const g = ac.createGain(); g.gain.value = v; return g; };
    const filter = (type, f, q) => { const b = ac.createBiquadFilter(); b.type = type; b.frequency.value = f; b.Q.value = q; return b; };
    const osc = ac.createOscillator(), low = ac.createOscillator(), lfo = ac.createOscillator(), noise = ac.createBufferSource(), all = [osc, low, noise, lfo];
    const voice = gain(0), breath = gain(0), hiss = gain(0), lowG = gain(0.3), warble = gain(0.84), lfoG = gain(0.16), hissG = gain(3), master = gain(0.16), hissF = filter('bandpass', 4000, 1.1);
    const buf = ac.createBuffer(1, Math.floor(ac.sampleRate * 0.9), ac.sampleRate), ch = buf.getChannelData(0);
    for (let i = 0; i < ch.length; i++) ch[i] = r() * 2 - 1;
    noise.buffer = buf; noise.loop = true; osc.type = 'sawtooth'; low.type = 'triangle'; lfo.frequency.value = 31;
    const throat = [[500, 75], [1500, 105], [2500, 160], [3500 * size, 260], [4600 * size, 380]].map(([f, wide]) => filter('lowpass', f, 20 * Math.log10(f / wide)));
    osc.connect(voice); low.connect(lowG).connect(voice); voice.connect(throat[0]); noise.connect(breath).connect(throat[0]); noise.connect(hissF).connect(hiss).connect(hissG).connect(master);
    throat.reduce((a, b) => a.connect(b)).connect(warble).connect(master); lfo.connect(lfoG).connect(warble.gain); master.connect(out || ac.destination);
    [voice, breath, hiss].forEach(g => g.gain.setValueAtTime(0, 0));
    // Loudness jumps in a few milliseconds, the mouth takes a little longer to get where it's going.
    P.at.forEach((s, i) => {
      const t = t0 + s.t, move = Math.min(0.045, s.d * 0.5);
      voice.gain.setTargetAtTime(s.v || 0, t, s.off ? 0.03 : 0.007); breath.gain.setTargetAtTime(s.b || 0, t, s.off ? 0.025 : 0.006); hiss.gain.setTargetAtTime(s.h || 0, t, s.off ? 0.014 : 0.005);
      if (s.hf) hissF.frequency.setValueAtTime(s.hf, t);
      s.f.forEach((f, k) => { if (!i) throat[k].frequency.setValueAtTime(f * size, 0); else throat[k].frequency.setTargetAtTime(f * size, t, move / 2.2); });
      [[osc, 1], [low, 0.5]].forEach(([o, m]) => { if (!i) o.frequency.setValueAtTime(s.p * m, 0); else o.frequency.setTargetAtTime(s.p * m, t, 0.03); });
    });
    const end = t0 + P.end;
    [voice, breath, hiss].forEach(g => g.gain.setTargetAtTime(0, end - 0.2, 0.035));
    all.forEach(o => { o.start(t0); o.stop(end + 0.1); });
    osc.onended = () => { try { master.disconnect(); } catch (e) { /* already gone */ } };
    return { words: P.words.map(w => w + 0.06), end: P.end + 0.06, stop: () => { try { master.gain.setTargetAtTime(0, ac.currentTime, 0.015); all.forEach(o => o.stop(ac.currentTime + 0.08)); } catch (e) { /* already done */ } } };
  }

  return { MARK, WORDS, LOAN, SIGNS, PHRASES, RULES, PITCH, gloss, say, of, parts, spoken, literal, means, loan, NAMES, clash, to, make, spot, plan, speak, all: () => Array.from(said.values()) };
})();
AM.SPACE.say = AM.SPACE.WHERISH.say;
