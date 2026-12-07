
const COND_IMG = [
  { src: (window.__resources && window.__resources.cond0) || 'assets/cond-feeding-1800.jpg', pos: '50% 40%' },
  { src: (window.__resources && window.__resources.cond1) || 'assets/cond-2-morke.jpg', pos: '50% 50%' },
  { src: (window.__resources && window.__resources.cond2) || 'assets/cond-3-motlys.jpg', pos: '50% 60%' },
  { src: (window.__resources && window.__resources.cond3) || 'assets/cond-4-grumset.jpg', pos: '50% 55%' },
  { src: (window.__resources && window.__resources.cond4) || 'assets/cond-surface-1800.jpg', pos: '65% 50%' },
  { src: (window.__resources && window.__resources.cond5) || 'assets/cond-vessel-1800.jpg', pos: '45% 35%' },
];
const COPY = {
  nb: {
    category: 'Lyttende havbruk',
    pre1: 'Intelligens', pre2: 'som', post: 'fisken.',
    words: ['mater', 'lytter til', 'beskytter', 'forstår'],
    lead: 'AI-drevne lytteposter i merden hører det kameraet ikke ser. Phoniq gjør lyden om til beslutninger — først for fôring.',
    placeholder: 'Søk etter selskap, båt, lokalitet eller eier…',
    cta: 'Kontakt oss', search: 'Søk', surprise: 'Overrask meg',
    orgNr: 'Org.nr.',
    navFeeding: 'Slik virker det', navMap: 'Kart', signIn: 'Logg inn',
    navLice: 'Lusetelling', footLice: 'Ylda · lusetelling', footPrivacy: 'Personvern',
    barNew: 'Nytt:', barText: 'Ylda tar lusetellingen fra papir til ferdig ført.', barLink: 'Les mer og bestill', barClose: 'Lukk',
    feedLabel: 'Slik virker det',
    feedTitle: 'Lytt. Forstå. Spar fôr.',
    feedLead: 'Fisk som spiser lager lyd. Når appetitten avtar, endres lydbildet. Phoniq registrerer endringene og justerer fôringen automatisk etter fiskens behov.',
    steps: [
      { n: '01', verb: 'Lytt', title: 'Ører i hver merd', body: 'AI-drevne lytteposter i hver merd, døgnet rundt. Phoniq hører alt, men løfter bare fram øyeblikkene som betyr noe.' },
      { n: '02', verb: 'Forstå', title: 'Lyd blir til mening', body: 'Phoniq trener AI på lydbildet på deres lokasjon, og skiller spising fra vind, sjø og fartøy for å forstå når fisken er mett.' },
      { n: '03', verb: 'Spar fôr', title: 'Kontinuerlig appetittscore', body: 'Appetitten måles hele måltidet. Når fisken nærmer seg mettpunktet, strupes fôringen, før pelleten når bunnen.' }
    ],
    prodLabel: 'Lyttestasjonen',
    prodTitle: 'Lyd leder. Bildet bekrefter.',
    prodLead: 'Én enhet i hver merd. Lyden avgjør når fisken er mett, kameraet bekrefter når sikten tillater det. AI-en regner på merdkanten.',
    prodAlt: 'Phoniq lyttestasjon, sprengskisse',
    parts: [
      { part: 'HYDROFON', title: 'Hører spisingen under vann', body: 'Fisken spiser under overflaten. Hydrofonen fanger mettpunktet der kameraet ikke ser.' },
      { part: 'MIKROFON', title: 'Skiller fisk fra vær og fartøy', body: 'Hører vind, regn og båter over vannet, så AI-en kan trekke dem fra.' },
      { part: 'KAMERA', title: 'Bekrefter når sikten tillater det', body: 'Bilde som støtte, ikke som eneste kilde. Lyd og bilde vurderes sammen.' },
      { part: 'EDGE AI', title: 'Avgjør på merdkanten', body: 'Analysen kjører i enheten. Appetittscoren kommer i sanntid, uten å vente på skyen.' },
      { part: 'INTERNETTBRO', title: 'Når fram til fôringsrommet', body: 'Sender appetittscore og varsler dit beslutningen tas.' }
    ],
    condLabel: 'Alltid på vakt',
    condTitle: 'Ører som aldri går av vakt.',
    condLead: 'Kameraet trenger lys og klart vann. Lyd trenger bare vann.',
    camLabel: 'KAMERA', soundLabel: 'LYD · PHONIQ',
    camStatus: ['', 'INGEN SIKT', 'OVEREKSPONERT', 'USKARPT', 'BEGRENSET UTSNITT', 'UTENFOR BILDET'], camDay: 'SER', camNight: 'INGEN SIKT',
    listening: 'LYTTER', vessel: 'FARTØY OPPDAGET',
    conds: [
      { big: '24/7', body: 'Lytter hele døgnet, hele året.' },
      { big: 'Mørke', body: 'Lyd trenger ikke lys. Natt og vinter er like klare som dag.' },
      { big: 'Motlys', body: 'Ingen gjenskinn, ingen overeksponering.' },
      { big: 'Grumset vann', body: 'Alger, partikler og fôrstøv stopper ikke lyden.' },
      { big: 'Hele merden', body: 'Ikke bare det som svømmer forbi linsen.' },
      { big: 'Fartøy', body: 'Fanger opp småbåter, skip og belastning fra operasjoner, også når dere ikke er på anlegget.' }
    ]
  },
  en: {
    category: 'Listening aquaculture',
    pre1: 'Intelligence', pre2: 'that', post: 'the fish.',
    words: ['feeds', 'listens to', 'protects', 'understands'],
    lead: 'AI-driven listening posts in the pen hear what the camera cannot see. Phoniq turns the sound into decisions — starting with feeding.',
    placeholder: 'Search a company, vessel, location or owner…',
    cta: 'Contact us', search: 'Search', surprise: 'Surprise me',
    orgNr: 'Org. no.',
    navFeeding: 'How it works', navMap: 'Map', signIn: 'Sign in',
    navLice: 'Lice counting', footLice: 'Ylda · lice counting', footPrivacy: 'Privacy',
    barNew: 'New:', barText: 'Ylda takes lice counts from paper to fully recorded.', barLink: 'Read more and order (Norwegian)', barClose: 'Close',
    feedLabel: 'How it works',
    feedTitle: 'Listen. Understand. Save feed.',
    feedLead: 'Feeding fish make sound. As appetite fades, the soundscape changes. Phoniq registers the changes and adjusts feeding automatically to what the fish need.',
    steps: [
      { n: '01', verb: 'Listen', title: 'Ears in every pen', body: 'AI-driven listening posts in every pen, around the clock. Phoniq hears everything, but surfaces only the moments that matter.' },
      { n: '02', verb: 'Understand', title: 'Sound becomes meaning', body: 'Phoniq trains AI on the soundscape at your site, telling feeding apart from wind, sea and vessels to know when the fish are full.' },
      { n: '03', verb: 'Save feed', title: 'Continuous appetite score', body: 'Appetite is measured through the whole meal. As the fish approach the satiety point, feeding is throttled, before the pellet reaches the bottom.' }
    ],
    prodLabel: 'The listening station',
    prodTitle: 'Sound leads. Vision confirms.',
    prodLead: 'One unit in every pen. Sound decides when the fish are full, the camera confirms when visibility allows. The AI runs at the pen.',
    prodAlt: 'Phoniq listening station, exploded view',
    parts: [
      { part: 'HYDROPHONE', title: 'Hears feeding under water', body: 'Fish feed below the surface. The hydrophone catches the satiety point where the camera cannot see.' },
      { part: 'MICROPHONE', title: 'Tells fish from weather and vessels', body: 'Hears wind, rain and boats above the water, so the AI can subtract them.' },
      { part: 'CAMERA', title: 'Confirms when visibility allows', body: 'Vision as support, not the only source. Sound and image are weighed together.' },
      { part: 'EDGE AI', title: 'Decides at the pen', body: 'Analysis runs on the unit. The appetite score arrives in real time, without waiting on the cloud.' },
      { part: 'INTERNET BRIDGE', title: 'Reaches the feed room', body: 'Sends appetite score and alerts to where the decision is made.' }
    ],
    condLabel: 'Always on',
    condTitle: 'Ears that never clock out.',
    condLead: 'A camera needs light and clear water. Sound only needs water.',
    camLabel: 'CAMERA', soundLabel: 'SOUND · PHONIQ',
    camStatus: ['', 'NO VISIBILITY', 'OVEREXPOSED', 'BLURRED', 'LIMITED VIEW', 'OUT OF FRAME'], camDay: 'VISIBLE', camNight: 'NO VISIBILITY',
    listening: 'LISTENING', vessel: 'VESSEL DETECTED',
    conds: [
      { big: '24/7', body: 'Listening all day, all year.' },
      { big: 'Darkness', body: 'Sound needs no light. Night and winter are as clear as day.' },
      { big: 'Glare', body: 'No reflections, no overexposure.' },
      { big: 'Murky water', body: 'Algae, particles and feed dust do not stop sound.' },
      { big: 'The whole pen', body: 'Not just what swims past the lens.' },
      { big: 'Vessels', body: 'Picks up small boats, ships and strain from operations, even when you are not on site.' }
    ]
  }
};
const GLYPHS = 'abcdefghijklmnopqrstuvwxyzæøå';

class Component extends DCLogic {
  state = { lang: this.props.lang ?? 'nb', wi: 0, word: null, query: '', phase: null, k: 0, ci: 0, wide: true, twoCol: true };
  sec = null; cam = null; glare = null; murk = null; clock = null; camStatus = null; wave = null; dot = null;
  cur = { b: 1, c: 1, bl: 0, g: 0, m: 0, l: 1, v: 0 };

  componentDidMount() {
    this.start();
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce || !('IntersectionObserver' in window)) this.setState({ feedHead: true, feedGrid: true });
    else {
      this.io = new IntersectionObserver(es => es.forEach(e => {
        if (!e.isIntersecting) return;
        const k = e.target.getAttribute('data-pq');
        this.setState({ [k]: true });
        this.io.unobserve(e.target);
      }), { threshold: 0.35 });
      document.querySelectorAll('[data-pq="feedHead"],[data-pq="feedGrid"]').forEach(el => this.io.observe(el));
    }
    this.onScroll = () => {
      const W = window;
      if (!this.sec || !this.sec.isConnected) {
        this.sec = document.getElementById('conditions');
        if (!this.sec) return;
        const q = s => this.sec.querySelector('[data-pq="' + s + '"]');
        this.cam = q('cam'); this.glare = q('glare'); this.murk = q('murk'); this.clock = q('clock'); this.camStatus = q('status'); this.wave = q('wave'); this.dot = q('dot'); this.cols = null;
      }
      const twoCol = W.innerWidth >= 900;
      if (twoCol !== this.state.twoCol) this.setState({ twoCol });
      const r = this.sec.getBoundingClientRect();
      this.vis = r.bottom > 0 && r.top < W.innerHeight;
      const mid = W.innerHeight * (twoCol ? 0.5 : 0.72);
      let ci = 0, best = 1e9;
      this.sec.querySelectorAll('[data-pq="cblock"]').forEach((el, i) => { const q = el.getBoundingClientRect(), d = Math.abs(q.top + q.height / 2 - mid); if (d < best) { best = d; ci = i; } });
      if (ci !== this.state.ci) this.setState({ ci });
    };
    window.addEventListener('scroll', this.onScroll, { passive: true });
    window.addEventListener('resize', this.onScroll);
    this.onScroll();
    const loop = now => { this.onScroll(); this.drawCond(now); this.loopRaf = requestAnimationFrame(loop); };
    this.loopRaf = requestAnimationFrame(loop);
  }
  componentWillUnmount() { this.io && this.io.disconnect(); clearInterval(this.timer); clearInterval(this.anim); cancelAnimationFrame(this.raf); cancelAnimationFrame(this.loopRaf); clearTimeout(this.focusT); window.removeEventListener('scroll', this.onScroll); window.removeEventListener('resize', this.onScroll); }

  drawCond(now) {
    if (!this.vis) return;
    const ci = this.state.ci, t = COPY[this.state.lang], TAU = Math.PI * 2;
    const tg = { b: 1, c: 1, bl: 0, g: 0, m: 0, l: 1, v: 0 };
    let day = 1;
    if (ci === 0) {
      const hr = (now / 7000 * 24 + 10) % 24;
      day = 0.5 + 0.5 * Math.cos((hr - 12) / 24 * TAU);
      day = Math.min(1, Math.max(0, (day - 0.25) / 0.5));
      tg.b = 0.05 + 0.95 * day;
      if (this.clock) { const hh = Math.floor(hr), mm = Math.floor((hr - hh) * 60); this.clock.textContent = String(hh).padStart(2, '0') + ':' + String(mm).padStart(2, '0'); }
    } else if (this.clock && this.clock.textContent) this.clock.textContent = '';
    if (ci === 1) tg.b = 0.04;
    if (ci === 2) { tg.b = 1.7; tg.c = 0.55; tg.g = 1; }
    if (ci === 3) { tg.b = 0.75; tg.bl = 9; tg.m = 0.82; }
    if (ci === 4) tg.l = 0.2;
    if (ci === 5) tg.v = 1;
    const c = this.cur, k = ci === 0 ? 0.25 : 0.06;
    for (const key in tg) c[key] += (tg[key] - c[key]) * (key === 'b' ? k : 0.06);
    if (this.cam) {
      this.cam.style.filter = `brightness(${c.b.toFixed(3)}) contrast(${c.c.toFixed(3)}) blur(${c.bl.toFixed(2)}px) saturate(${(0.6 + 0.4 * Math.min(1, c.b)).toFixed(3)})`;
      this.cam.style.clipPath = `circle(${(c.l * 75).toFixed(2)}% at 50% 55%)`;
    }
    if (this.glare) this.glare.style.opacity = c.g.toFixed(3);
    if (this.murk) this.murk.style.opacity = c.m.toFixed(3);
    if (this.camStatus) {
      const s = ci === 0 ? (day > 0.3 ? t.camDay : t.camNight) : t.camStatus[ci];
      if (this.camStatus.textContent !== s) this.camStatus.textContent = s;
    }
    if (this.dot) this.dot.style.opacity = (0.55 + 0.45 * Math.sin(now / 260)).toFixed(3);
    const cv = this.wave;
    if (!cv) return;
    const dpr = window.devicePixelRatio || 1, W = cv.clientWidth, H = cv.clientHeight;
    if (cv.width !== Math.round(W * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
    const ctx = cv.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, W, H);
    if (!this.cols) { const cs = getComputedStyle(cv); this.cols = { a: cs.getPropertyValue('--accent').trim() || '#5fd3a0', m: cs.getPropertyValue('--muted').trim() || '#8aa89a', l: cs.getPropertyValue('--line').trim() || '#173a2e' }; }
    const mid = H * 0.58, A = H * 0.26, ts = now / 1000;
    ctx.strokeStyle = this.cols.l; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(0, mid); ctx.lineTo(W, mid); ctx.stroke();
    if (c.v > 0.01) {
      ctx.strokeStyle = this.cols.m; ctx.lineWidth = 1.5; ctx.globalAlpha = c.v;
      ctx.beginPath();
      for (let x = 0; x <= W; x += 2) {
        const u = x / W, y = mid + A * 0.9 * c.v * Math.sin(u * 9 - ts * 1.6) * (0.6 + 0.4 * Math.sin(u * 2.2 + ts * 0.4));
        x ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
      }
      ctx.stroke(); ctx.globalAlpha = 1;
    }
    ctx.strokeStyle = this.cols.a; ctx.lineWidth = 1.5;
    ctx.beginPath();
    for (let x = 0; x <= W; x += 2) {
      const u = x / W, burst = 0.55 + 0.45 * Math.sin(u * 5.3 - ts * 2.1) * Math.sin(u * 1.7 + ts * 0.9);
      const n = Math.sin(x * 12.9898 + ts * 50) * 43758.5453, jit = (n - Math.floor(n)) - 0.5;
      const y = mid + A * burst * (0.55 * Math.sin(u * 60 - ts * 14) + 0.3 * Math.sin(u * 137 + ts * 9) + 0.35 * jit);
      x ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    }
    ctx.stroke();
  }

  run(phase, dur, done) {
    cancelAnimationFrame(this.raf);
    const t0 = performance.now();
    const tick = now => {
      const tt = now - t0;
      this.setState({ phase, tt });
      if (tt < dur) this.raf = requestAnimationFrame(tick); else done();
    };
    this.raf = requestAnimationFrame(tick);
  }
  componentDidUpdate(p) { if (p.cycleMs !== this.props.cycleMs || p.motion !== this.props.motion) this.start(); }

  start() {
    clearInterval(this.timer);
    this.timer = setInterval(() => this.next(), this.props.cycleMs ?? 4800);
  }

  next() {
    const words = COPY[this.state.lang].words;
    const from = this.state.word ?? words[this.state.wi];
    const wi = (this.state.wi + 1) % words.length;
    const to = words[wi];
    const motion = this.props.motion ?? 'emerge';
    if (motion === 'none') return this.setState({ wi, word: to, phase: null });
    if (motion === 'resonance' || motion === 'emerge') {
      const outDur = 340 + from.length * 22 + 80;
      this.run('out', outDur, () => {
        this.setState({ wi, word: to, sharp: true });
        clearTimeout(this.focusT);
        this.focusT = setTimeout(() => this.setState({ sharp: false }), 1300);
        this.run('in', 1500 + to.length * 42, () => this.setState({ phase: null, tt: 0 }));
      });
      return;
    }
    clearInterval(this.anim);
    const frames = 16; let f = 0;
    this.anim = setInterval(() => {
      f++;
      const p = f / frames, len = Math.round(from.length + (to.length - from.length) * p);
      let out = '';
      for (let i = 0; i < len; i++) {
        if (to[i] === ' ') { out += ' '; continue; }
        out += i < to.length * p ? to[i] : GLYPHS[(Math.random() * GLYPHS.length) | 0];
      }
      if (f >= frames) { clearInterval(this.anim); out = to; }
      this.setState({ wi, word: out });
    }, 38);
  }

  setLang(lang) {
    clearInterval(this.anim); cancelAnimationFrame(this.raf);
    this.setState({ lang, wi: 0, word: COPY[lang].words[0], phase: null });
    this.start();
  }

  renderVals() {
    const { lang, wi, word, query } = this.state;
    const t = COPY[lang];
    const on = ['var(--accent)', 'var(--accent-ink)'], off = ['transparent', 'var(--muted)'];
    const nb = lang === 'nb' ? on : off, en = lang === 'en' ? on : off;
    const videoUrl = this.props.videoUrl ?? 'https://vimeo.com/1237757811';
    const vm = videoUrl.match(/vimeo\.com\/(?:video\/)?(\d+)/);
    const w = word ?? t.words[wi], { phase, tt = 0 } = this.state;
    const h = React.createElement, TAU = Math.PI * 2;
    const emerge = (this.props.motion ?? 'emerge') === 'emerge';
    const noise = (i, ti) => {
      const n = Math.sin((i + 1) * 127.1 + Math.floor(ti / 60) * 311.7) * 43758.5453;
      return GLYPHS[Math.floor((n - Math.floor(n)) * GLYPHS.length)];
    };
    const letter = (i, ch) => {
      if (phase === 'out') {
        const ti = tt - i * 22, p = Math.min(1, Math.max(0, ti / 340));
        const g = emerge && ch !== ' ' && p > 0.25 ? noise(i, ti) : ch;
        return { g, y: 0.035 * Math.sin(TAU * 7 * ti / 1000) * p, o: 1 - p * p, b: p * 3 };
      }
      if (phase === 'in') {
        const ti = tt - i * 42;
        if (ti < 0) return { g: ch, y: 0, o: 0, b: 3 };
        const env = Math.exp(-ti / 300) * (1 - i * 0.025);
        const resolve = 260 + ((i * 97) % 5) * 40;
        const noisy = emerge && ch !== ' ' && ti < resolve;
        const amp = noisy ? 0.16 : 0.11;
        return { g: noisy ? noise(i, ti) : ch, y: -amp * env * Math.sin(TAU * 2.4 * ti / 1000), o: noisy ? Math.min(0.55, ti / 200) : Math.min(1, ti / 260), b: noisy ? 2.5 : Math.max(0, 3 * (1 - ti / 200)) };
      }
      return { g: ch, y: 0, o: 1, b: 0 };
    };
    const wordEl = h('span', { style: { fontStyle: 'italic', display: 'inline-block' } },
      [...w].map((ch, i) => {
        const { g, y, o, b } = letter(i, ch);
        return h('span', { key: i, style: { display: 'inline-block', whiteSpace: 'pre', transform: `translate3d(0, ${y.toFixed(4)}em, 0)`, opacity: o, filter: b > 0.05 ? `blur(${b.toFixed(2)}px)` : 'none' } }, g);
      }));
    return {
      t, word: w, wordEl, query,
      fh: this.state.feedHead ? { o: 1, f: 'blur(0px)', y: '0px' } : { o: 0, f: 'blur(10px)', y: '18px' },
      fg: { s: this.state.feedGrid ? 1 : 0 },
      steps: t.steps.map((s, i) => ({ ...s, d: 250 + i * 550, ...(this.state.feedGrid ? { o: 1, f: 'blur(0px)', y: '0px' } : { o: 0, f: 'blur(8px)', y: '24px' }) })),
      ...(f => ({ fCircle: f === 'circle', fHatch: f === 'hatch', fWave: f === 'wave', fPanel: f === 'panel' }))(this.props.textFilter ?? 'circle'),
      conds: t.conds.map((c, i) => { const on = i === this.state.ci; return { ...c, bg: 'url("' + COND_IMG[i].src + '")', pos: COND_IMG[i].pos, sc: on ? 1.06 : 1.12, bl: on ? 0 : 10, o: on ? 1 : 0, n: String(i + 1).padStart(2, '0') + ' / 06',
        rail: on ? 'var(--accent)' : 'var(--line)', tc: on ? 'var(--text)' : 'var(--faint)', bc: on ? 'var(--muted)' : 'var(--faint)', nc: on ? 'var(--accent)' : 'var(--faint)',
        go: () => { const el = this.sec && this.sec.querySelectorAll('[data-pq="cblock"]')[i]; if (!el) return; const q = el.getBoundingClientRect(); window.scrollTo({ top: window.scrollY + q.top + q.height / 2 - window.innerHeight * (this.state.twoCol ? 0.5 : 0.72), behavior: 'smooth' }); } }; }),
      curN: String(this.state.ci + 1).padStart(2, '0') + ' / 06', curBig: t.conds[this.state.ci].big.toUpperCase(),
      pingEl: h('div', { key: 'ping' + this.state.ci, style: { position: 'absolute', inset: 0, pointerEvents: 'none' } }, [0, 1, 2].map(k => h('span', { key: k, style: { position: 'absolute', left: '50%', top: '50%', width: '140%', aspectRatio: '1', borderRadius: '50%', border: '1px solid var(--accent)', opacity: 0, transform: 'translate(-50%, -50%) scale(0.05)', animation: 'pqPing 2400ms cubic-bezier(.15,.6,.3,1) ' + (k * 320) + 'ms forwards' } }))),
      condCols: this.state.twoCol ? 'minmax(0, 5fr) minmax(0, 6fr)' : 'minmax(0, 1fr)',
      blockH: this.state.twoCol ? '62vh' : '46vh', mOrder: this.state.twoCol ? 0 : -1, mTop: this.state.twoCol ? '12vh' : '0px', mPad: this.state.twoCol ? '0' : '12px 0 16px',
      imgH: this.state.twoCol ? 'min(56vh, 40vw)' : '32vh', soundH: this.state.twoCol ? 'clamp(88px, 14vh, 140px)' : '64px',
      soundStatus: this.state.ci === 5 ? t.vessel : t.listening,
      wide: this.state.wide,
      videoFilter: this.state.sharp && this.props.focusPulse !== false ? 'blur(0px) saturate(1)' : `blur(${this.props.videoBlur ?? 6}px) saturate(0.85)`,
      videoTransition: this.state.sharp ? 'filter 700ms cubic-bezier(.2,.7,.3,1)' : 'filter 1800ms cubic-bezier(.4,0,.2,1)',
      videoUrl, hasVideo: !!videoUrl && !vm, hasVimeo: !!vm,
      videoRef: el => { if (el && el.getAttribute('src') !== videoUrl) { el.src = videoUrl; el.play && el.play().catch(() => {}); } },
      vimeoSrc: vm ? `https://player.vimeo.com/video/${vm[1]}?background=1&autoplay=1&loop=1&muted=1&dnt=1` : '',
      showBar: !this.state.barClosed, hideBar: () => this.setState({ barClosed: true }),
      nbBg: nb[0], nbFg: nb[1], enBg: en[0], enFg: en[1],
      setNb: () => this.setLang('nb'), setEn: () => this.setLang('en'),
      onQuery: e => this.setState({ query: e.target.value }),
      onSearch: e => {
        e.preventDefault();
        const q = query.trim();
        window.open('https://iq.phoniq.no/' + (q ? '?q=' + encodeURIComponent(q) : ''), '_blank');
      }
    };
  }
}
