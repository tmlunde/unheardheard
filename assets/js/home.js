/* Phoniq home page behaviour. Vanilla port of the component logic that used to
   run inside the bundled page (see tools/home-logic.js for the original). */
(function () {
  'use strict';
  var doc = document, W = window;
  var $ = function (s, r) { return (r || doc).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || doc).querySelectorAll(s)); };
  var copyEl = $('#pq-copy');
  if (!copyEl) return;
  var COPY = JSON.parse(copyEl.textContent);
  var TAU = Math.PI * 2;
  var GLYPHS = 'abcdefghijklmnopqrstuvwxyzæøå';
  var reduce = W.matchMedia && W.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- announcement bar -------------------------------------------------- */
  var close = $('[data-pq="close-bar"]');
  if (close) close.addEventListener('click', function () {
    var bar = $('[data-pq="bar"]');
    if (bar) bar.remove();
  });

  /* ---- headline word ------------------------------------------------------ */
  var wordEl = $('[data-pq="word"]');
  var video = $('[data-pq="hero-video"]');
  var words = COPY.words, wi = 0, word = words[0], phase = null, tt = 0, raf = 0, focusT = 0;

  function noise(i, ti) {
    var n = Math.sin((i + 1) * 127.1 + Math.floor(ti / 60) * 311.7) * 43758.5453;
    return GLYPHS[Math.floor((n - Math.floor(n)) * GLYPHS.length)];
  }
  function letter(i, ch) {
    if (phase === 'out') {
      var ti = tt - i * 22, p = Math.min(1, Math.max(0, ti / 340));
      var g = ch !== ' ' && p > 0.25 ? noise(i, ti) : ch;
      return { g: g, y: 0.035 * Math.sin(TAU * 7 * ti / 1000) * p, o: 1 - p * p, b: p * 3 };
    }
    if (phase === 'in') {
      var tj = tt - i * 42;
      if (tj < 0) return { g: ch, y: 0, o: 0, b: 3 };
      var env = Math.exp(-tj / 300) * (1 - i * 0.025);
      var resolve = 260 + ((i * 97) % 5) * 40;
      var noisy = ch !== ' ' && tj < resolve;
      var amp = noisy ? 0.16 : 0.11;
      return { g: noisy ? noise(i, tj) : ch, y: -amp * env * Math.sin(TAU * 2.4 * tj / 1000),
        o: noisy ? Math.min(0.55, tj / 200) : Math.min(1, tj / 260),
        b: noisy ? 2.5 : Math.max(0, 3 * (1 - tj / 200)) };
    }
    return { g: ch, y: 0, o: 1, b: 0 };
  }
  function paintWord() {
    if (!wordEl) return;
    var chars = Array.from(word);
    while (wordEl.children.length > chars.length) wordEl.lastChild.remove();
    while (wordEl.children.length < chars.length) {
      var s = doc.createElement('span');
      s.style.display = 'inline-block';
      s.style.whiteSpace = 'pre';
      wordEl.appendChild(s);
    }
    chars.forEach(function (ch, i) {
      var l = letter(i, ch), s = wordEl.children[i];
      if (s.textContent !== l.g) s.textContent = l.g;
      s.style.transform = 'translate3d(0, ' + l.y.toFixed(4) + 'em, 0)';
      s.style.opacity = l.o;
      s.style.filter = l.b > 0.05 ? 'blur(' + l.b.toFixed(2) + 'px)' : 'none';
    });
  }
  function run(ph, dur, done) {
    cancelAnimationFrame(raf);
    var t0 = performance.now();
    var tick = function (now) {
      phase = ph; tt = now - t0; paintWord();
      if (tt < dur) raf = requestAnimationFrame(tick); else done();
    };
    raf = requestAnimationFrame(tick);
  }
  function setSharp(on) {
    if (!video) return;
    video.style.filter = on ? 'blur(0px) saturate(1)' : 'blur(6px) saturate(0.85)';
    video.style.transition = on ? 'filter 700ms cubic-bezier(.2,.7,.3,1)' : 'filter 1800ms cubic-bezier(.4,0,.2,1)';
  }
  function next() {
    var from = word, to = words[(wi + 1) % words.length];
    run('out', 340 + from.length * 22 + 80, function () {
      wi = (wi + 1) % words.length; word = to;
      setSharp(true);
      clearTimeout(focusT);
      focusT = setTimeout(function () { setSharp(false); }, 1300);
      run('in', 1500 + to.length * 42, function () { phase = null; tt = 0; paintWord(); });
    });
  }
  if (wordEl && !W.__pqFreeze) setInterval(next, 4800);

  /* ---- "How it works" reveal --------------------------------------------- */
  var reveal = $$('[data-pq="feedHead"],[data-pq="feedGrid"]');
  if (reduce || !('IntersectionObserver' in W)) {
    reveal.forEach(function (el) { el.classList.add('pq-in'); });
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add('pq-in');
        io.unobserve(e.target);
      });
    }, { threshold: 0.35 });
    reveal.forEach(function (el) { io.observe(el); });
  }

  /* ---- "Always on" scroll-spy, image and sound panel ----------------------- */
  var sec = $('#conditions');
  if (!sec) return;
  var blocks = $$('[data-pq="cblock"]', sec), imgs = $$('[data-pq="cimg"]', sec);
  var curN = $('[data-pq="curN"]', sec), curBig = $('[data-pq="curBig"]', sec), status = $('[data-pq="status"]', sec);
  var dot = $('[data-pq="dot"]', sec), wave = $('[data-pq="wave"]', sec);
  var ci = 0, vis = false, cv = 0, cols = null;

  function twoCol() { return W.innerWidth >= 900; }
  function setCi(n) {
    if (n === ci) return;
    ci = n;
    blocks.forEach(function (b, i) {
      var on = i === ci, kids = b.children;
      b.style.borderLeftColor = on ? 'var(--accent)' : 'var(--line)';
      kids[0].style.color = on ? 'var(--accent)' : 'var(--faint)';
      kids[1].style.color = on ? 'var(--text)' : 'var(--faint)';
      kids[2].style.color = on ? 'var(--muted)' : 'var(--faint)';
    });
    imgs.forEach(function (im, i) {
      var on = i === ci;
      im.style.opacity = on ? 1 : 0;
      im.style.filter = 'blur(' + (on ? 0 : 10) + 'px)';
      im.style.transform = 'scale(' + (on ? 1.06 : 1.12) + ')';
    });
    var label = String(ci + 1).padStart(2, '0') + ' / 06';
    if (curN) curN.textContent = label;
    if (curBig) curBig.textContent = COPY.conds[ci].toUpperCase();
    if (status) status.textContent = ci === 5 ? COPY.vessel : COPY.listening;
    var ping = $('[data-pq="ping"]', sec);
    if (ping) ping.replaceWith(ping.cloneNode(true)); /* restart the ping animation */
  }
  function onScroll() {
    var r = sec.getBoundingClientRect();
    vis = r.bottom > 0 && r.top < W.innerHeight;
    var mid = W.innerHeight * (twoCol() ? 0.5 : 0.72), best = 1e9, n = 0;
    blocks.forEach(function (el, i) {
      var q = el.getBoundingClientRect(), d = Math.abs(q.top + q.height / 2 - mid);
      if (d < best) { best = d; n = i; }
    });
    setCi(n);
  }
  blocks.forEach(function (el) {
    el.addEventListener('click', function () {
      var q = el.getBoundingClientRect();
      W.scrollTo({ top: W.scrollY + q.top + q.height / 2 - W.innerHeight * (twoCol() ? 0.5 : 0.72), behavior: 'smooth' });
    });
  });

  function draw(now) {
    if (!vis) return;
    cv += ((ci === 5 ? 1 : 0) - cv) * 0.06;
    if (dot) dot.style.opacity = (0.55 + 0.45 * Math.sin(now / 260)).toFixed(3);
    if (!wave) return;
    var dpr = W.devicePixelRatio || 1, w = wave.clientWidth, h = wave.clientHeight;
    if (wave.width !== Math.round(w * dpr)) { wave.width = Math.round(w * dpr); wave.height = Math.round(h * dpr); }
    var ctx = wave.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);
    if (!cols) {
      var cs = getComputedStyle(wave);
      cols = { a: cs.getPropertyValue('--accent').trim() || '#5fd3a0', m: cs.getPropertyValue('--muted').trim() || '#8aa89a', l: cs.getPropertyValue('--line').trim() || '#173a2e' };
    }
    var mid = h * 0.58, A = h * 0.26, ts = now / 1000, x, u, y;
    ctx.strokeStyle = cols.l; ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(0, mid); ctx.lineTo(w, mid); ctx.stroke();
    if (cv > 0.01) {
      ctx.strokeStyle = cols.m; ctx.lineWidth = 1.5; ctx.globalAlpha = cv;
      ctx.beginPath();
      for (x = 0; x <= w; x += 2) {
        u = x / w; y = mid + A * 0.9 * cv * Math.sin(u * 9 - ts * 1.6) * (0.6 + 0.4 * Math.sin(u * 2.2 + ts * 0.4));
        if (x) ctx.lineTo(x, y); else ctx.moveTo(x, y);
      }
      ctx.stroke(); ctx.globalAlpha = 1;
    }
    ctx.strokeStyle = cols.a; ctx.lineWidth = 1.5;
    ctx.beginPath();
    for (x = 0; x <= w; x += 2) {
      u = x / w;
      var burst = 0.55 + 0.45 * Math.sin(u * 5.3 - ts * 2.1) * Math.sin(u * 1.7 + ts * 0.9);
      var nn = Math.sin(x * 12.9898 + ts * 50) * 43758.5453, jit = (nn - Math.floor(nn)) - 0.5;
      y = mid + A * burst * (0.55 * Math.sin(u * 60 - ts * 14) + 0.3 * Math.sin(u * 137 + ts * 9) + 0.35 * jit);
      if (x) ctx.lineTo(x, y); else ctx.moveTo(x, y);
    }
    ctx.stroke();
  }

  W.addEventListener('scroll', onScroll, { passive: true });
  W.addEventListener('resize', onScroll);
  onScroll();
  var loop = function (now) { onScroll(); if (!W.__pqFreeze) draw(now); requestAnimationFrame(loop); };
  requestAnimationFrame(loop);
})();

/* Film: when it ends, go back to the start (poster + play button) instead of
   Vimeo's end screen of other videos. Uses Vimeo's postMessage API. */
(function () {
  var frames = document.querySelectorAll('.pq-film iframe');
  if (!frames.length) return;
  function send(f, method, value) {
    var m = { method: method }; if (value !== undefined) m.value = value;
    f.contentWindow && f.contentWindow.postMessage(JSON.stringify(m), 'https://player.vimeo.com');
  }
  window.addEventListener('message', function (e) {
    if (!/^https:\/\/player\.vimeo\.com$/.test(e.origin)) return;
    var d; try { d = typeof e.data === 'string' ? JSON.parse(e.data) : e.data; } catch (x) { return; }
    if (!d || !d.event) return;
    for (var i = 0; i < frames.length; i++) {
      var f = frames[i];
      if (f.contentWindow !== e.source) continue;
      if (d.event === 'ready') send(f, 'addEventListener', 'finish');
      else if (d.event === 'finish' || d.event === 'ended') send(f, 'unload');
    }
  });
})();
