(function () {
  var EN = document.documentElement.lang === 'en';
  var M = EN ? {
    req: 'Please fill in the fields marked * correctly.',
    preview: 'Preview mode: the form works, but nothing is sent until the site is live.',
    noEndpoint: 'The form submission address has not been set yet.',
    sending: 'Sending…', fail: 'Could not send. Please try again or call us.'
  } : {
    req: 'Lütfen * ile işaretli alanları doğru şekilde doldurun.',
    preview: 'Önizleme modu: form çalışıyor, ancak yayına alınana kadar gönderim yapılmaz.',
    noEndpoint: 'Form gönderim adresi henüz ayarlanmadı.',
    sending: 'Gönderiliyor…', fail: 'Gönderilemedi. Lütfen tekrar deneyin veya bizi telefonla arayın.'
  };

  // Mobil menü
  var btn = document.querySelector('.menu-btn'), nav = document.getElementById('ana-menu');
  if (btn && nav) btn.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });

  // ---- Çerez onayı (KVKK) ----
  // Tercih: {v:1, t:zaman, harita:bool, analitik:bool}; 12 ay sonra yeniden sorulur.
  var KEY = 'archvey-cerez', YIL = 365 * 24 * 3600 * 1000;
  // Google Analytics 4 (archvey.com mülkü). Consent Mode v2: onaysız ziyaretçide çerezsiz çalışır.
  window.ARCHVEY_GA4 = window.ARCHVEY_GA4 || 'G-X4BEEDLY0Y';
  (function () {
    var L = (document.documentElement.lang || 'tr').slice(0, 2);
    var T = { tr: 'Ziyaretçi istatistiklerini ölçmek için Google Analytics (yalnızca onayınızla).',
      en: 'Google Analytics, to measure visitor statistics (only with your consent).',
      fr: "Google Analytics, pour mesurer la fréquentation (uniquement avec votre accord).",
      ar: 'Google Analytics لقياس إحصاءات الزوار (بموافقتك فقط).' };
    // Bant metni: analitiği de açıkça belirt (20.12.2026)
    var B = { tr: ['Onay vermeniz halinde harita gibi üçüncü taraf içerikleri göstermek için ek çerezler kullanılır.', 'Onay vermeniz halinde, harita gibi üçüncü taraf içerikleri göstermek ve siteyi geliştirmek için ziyaret istatistiklerini (Google Analytics) ölçmek amacıyla ek çerezler kullanılır.'],
      en: ['With your consent, we use additional cookies to show third-party content such as maps.', 'With your consent, we use additional cookies to show third-party content such as maps and to measure visit statistics (Google Analytics) so we can improve the site.'],
      fr: ['Avec votre accord, des cookies supplémentaires servent à afficher des contenus tiers comme les cartes.', "Avec votre accord, des cookies supplémentaires servent à afficher des contenus tiers comme les cartes et à mesurer la fréquentation (Google Analytics) afin d'améliorer le site."],
      ar: ['وبموافقتك نستخدم ملفات تعريف ارتباط إضافية لعرض محتوى الأطراف الثالثة مثل الخرائط.', 'وبموافقتك نستخدم ملفات تعريف ارتباط إضافية لعرض محتوى الأطراف الثالثة مثل الخرائط ولقياس إحصاءات الزيارات (Google Analytics) بهدف تحسين الموقع.'] };
    var bp = document.querySelector('#cerez > p'), bt = B[L];
    if (bp && bt) bp.childNodes.forEach(function (n) { if (n.nodeType === 3 && n.nodeValue.indexOf(bt[0]) > -1) n.nodeValue = n.nodeValue.replace(bt[0], bt[1]); });
    document.querySelectorAll('input[data-cat="analitik"]').forEach(function (c) {
      c.disabled = false;
      var sm = c.parentNode && c.parentNode.querySelector('small'); if (sm) sm.textContent = T[L] || T.en;
    });
  })();
  function getPref() {
    try { var p = JSON.parse(localStorage.getItem(KEY) || 'null'); if (p && p.v === 1 && Date.now() - p.t < YIL) return p; } catch (e) {}
    return null;
  }
  function setPref(h, a) {
    var p = { v: 1, t: Date.now(), harita: !!h, analitik: !!a };
    try { localStorage.setItem(KEY, JSON.stringify(p)); } catch (e) {}
    return p;
  }
  // Google Consent Mode v2 (gelişmiş, 20.12.2026): GA etiketi her ziyarette yüklenir.
  // Onay yoksa analytics_storage "denied" kalır: çerez yazılmaz, yalnız anonim sinyal gider
  // (Google genel istatistikleri tahmin eder). Onay verilince "granted" olur. Reklam izinleri hep "denied".
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { dataLayer.push(arguments); };
  function initGA(granted) {
    var id = window.ARCHVEY_GA4; if (!id || window.__gaLoaded) return; window.__gaLoaded = true;
    gtag('consent', 'default', { ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied',
      analytics_storage: granted ? 'granted' : 'denied', wait_for_update: 500 });
    gtag('set', 'ads_data_redaction', true);
    var s = document.createElement('script'); s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(id);
    document.head.appendChild(s);
    gtag('js', new Date()); gtag('config', id, { anonymize_ip: true, cookie_expires: 36720000 }); // ~14 ay
  }
  function loadGA() {
    if (!window.__gaLoaded) { initGA(true); return; }
    gtag('consent', 'update', { analytics_storage: 'granted' });
  }
  // Çerezsiz toplam ziyaret sayacı (Cloudflare Web Analytics). Jeton girilince etkinleşir.
  window.ARCHVEY_CF_TOKEN = window.ARCHVEY_CF_TOKEN || '';
  (function () {
    var tk = window.ARCHVEY_CF_TOKEN; if (!tk) return;
    var c = document.createElement('script'); c.defer = true;
    c.src = 'https://static.cloudflareinsights.com/beacon.min.js';
    c.setAttribute('data-cf-beacon', JSON.stringify({ token: tk }));
    document.head.appendChild(c);
  })();
  function loadMaps() {
    document.querySelectorAll('.map-gate').forEach(function (g) {
      if (g.querySelector('iframe')) return;
      var f = document.createElement('iframe');
      f.src = g.getAttribute('data-src'); f.title = g.getAttribute('data-title') || ''; f.loading = 'lazy';
      f.referrerPolicy = 'no-referrer-when-downgrade'; f.allowFullscreen = true;
      g.innerHTML = ''; g.appendChild(f); g.classList.add('loaded');
    });
  }
  function apply(p) { if (!p) return; if (p.harita) loadMaps(); if (p.analitik) loadGA(); }
  var bar = document.getElementById('cerez');
  var prefsBox = bar && bar.querySelector('.cookie-prefs');
  var btnSave = bar && bar.querySelector('[data-cerez="kaydet"]');
  var btnPrefs = bar && bar.querySelector('[data-cerez="tercih"]');
  function openBar(showPrefs) {
    if (!bar) return;
    var p = getPref();
    bar.querySelectorAll('[data-cat]').forEach(function (c) { if (!c.disabled) c.checked = !!(p && p[c.getAttribute('data-cat')]); });
    prefsBox.hidden = !showPrefs; btnSave.hidden = !showPrefs; btnPrefs.hidden = !!showPrefs;
    bar.hidden = false; document.body.classList.add('cookie-open');
  }
  function closeBar() { if (bar) bar.hidden = true; document.body.classList.remove('cookie-open'); }
  var cur = getPref();
  initGA(!!(cur && cur.analitik));
  if (cur) apply(cur); else openBar(false);
  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-cerez]'); if (!t) return;
    var v = t.getAttribute('data-cerez');
    if (v === 'ac') { openBar(true); return; }
    if (v === 'tercih') { openBar(true); return; }
    if (v === 'harita') { var p0 = getPref() || {}; apply(setPref(true, p0.analitik)); closeBar(); return; }
    var p;
    if (v === 'kabul') p = setPref(true, !!window.ARCHVEY_GA4);
    else if (v === 'red') p = setPref(false, false);
    else if (v === 'kaydet') {
      var h = bar.querySelector('[data-cat="harita"]').checked, an = bar.querySelector('[data-cat="analitik"]').checked;
      var was = getPref(); p = setPref(h, an);
      // izin geri alındıysa yüklenmiş üçüncü taraf içerikleri kaldırmak için sayfayı yenile
      if (was && ((was.harita && !h) || (was.analitik && !an))) { location.reload(); return; }
    }
    if (p) { closeBar(); apply(p); }
  });

  // ---- Ana sayfa etkileşimleri ----
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Duyuru şeridi (mobilde mesajları sırayla göster)
  var msgs = document.querySelectorAll('.topbar-msg'), mi = 0;
  if (msgs.length) {
    msgs[0].classList.add('on');
    setInterval(function () { msgs[mi].classList.remove('on'); mi = (mi + 1) % msgs.length; msgs[mi].classList.add('on'); }, 3500);
  }

  // Kaydırmalı şerit okları
  document.querySelectorAll('.sl-btn').forEach(function (b) {
    b.addEventListener('click', function () {
      var tr = document.getElementById('sl-' + b.getAttribute('data-sl')); if (!tr) return;
      tr.scrollBy({ left: tr.clientWidth * 0.8 * parseInt(b.getAttribute('data-dir'), 10), behavior: reduce ? 'auto' : 'smooth' });
    });
  });

  // Dönen banner
  var bn = document.querySelector('[data-bn]');
  if (bn) {
    var slides = bn.querySelectorAll('.bn-slide'), dots = bn.querySelectorAll('.bn-dot'), bi = 0, timer = null;
    var show = function (i) {
      slides[bi].classList.remove('is-active'); dots[bi].classList.remove('is-active');
      bi = (i + slides.length) % slides.length;
      slides[bi].classList.add('is-active'); dots[bi].classList.add('is-active');
    };
    var start = function () { if (!reduce) timer = setInterval(function () { show(bi + 1); }, 5000); };
    var stop = function () { clearInterval(timer); };
    dots.forEach(function (d) { d.addEventListener('click', function () { stop(); show(parseInt(d.getAttribute('data-i'), 10)); start(); }); });
    bn.addEventListener('mouseenter', stop); bn.addEventListener('mouseleave', start);
    start();
  }

  // Hero: kaydırınca logo küçülür ve kaybolur
  var hero = document.querySelector('.xhero');
  if (hero && !reduce) {
    var tick = false;
    window.addEventListener('scroll', function () {
      if (tick) return; tick = true;
      requestAnimationFrame(function () {
        var p = Math.min(1, Math.max(0, window.scrollY / (hero.offsetHeight * 0.6)));
        hero.style.setProperty('--p', p.toFixed(3)); tick = false;
      });
    }, { passive: true });
  }
  // Hero videoları: durdur/oynat; hareket azaltma tercihinde başta durur
  var hv = document.querySelectorAll('.xhero video, .hero video'), pb = document.querySelector('[data-pause]');
  function setPlay(on) {
    hv.forEach(function (v) { if (on) { var pr = v.play(); if (pr && pr.catch) pr.catch(function () {}); } else v.pause(); });
    if (pb) { pb.textContent = on ? '❚❚' : '▶'; pb.setAttribute('aria-label', pb.getAttribute(on ? 'data-l-pause' : 'data-l-play')); }
  }
  if (hv.length) {
    if (reduce) setPlay(false);
    if (pb) pb.addEventListener('click', function () { setPlay(hv[0].paused); });
  }

  // Süreç videosu: görünür olunca oynat
  var pv = document.querySelectorAll('video[data-autoplay]');
  if (reduce) pv.forEach(function (v) { v.autoplay = false; v.pause(); });
  if (pv.length && 'IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { var pr = e.target.play(); if (pr && pr.catch) pr.catch(function () {}); } else e.target.pause();
      });
    }, { threshold: 0.4 });
    pv.forEach(function (v) { io.observe(v); });
  }


  // Hikâye tarzı süreç videosu: 4 klip sırayla, her biri en fazla 6 sn
  var st = document.querySelector('[data-story]');
  if (st) {
    var clips = []; try { clips = JSON.parse(st.getAttribute('data-story')); } catch (e) {}
    var sv = st.querySelector('video'), bars = st.querySelectorAll('.st-bar i');
    var capN = st.querySelector('.st-n'), capT = st.querySelector('.st-t'), capS = st.querySelector('.st-s'), cap = st.querySelector('.st-cap');
    var ci = 0, cand = 0, failed = {}, LIMIT = 6, visible = false, fallbackOn = false;
    function useFallback() {
      fallbackOn = true; st.classList.add('st-fallback');
      sv.src = st.getAttribute('data-fallback'); sv.loop = true; if (visible && !reduce) sv.play().catch(function () {});
    }
    function setCap() {
      cap.classList.remove('in'); void cap.offsetWidth;
      capN.textContent = clips[ci].n; capT.textContent = clips[ci].t; capS.textContent = clips[ci].s; cap.classList.add('in');
      bars.forEach(function (b, k) { b.style.width = k < ci ? '100%' : '0%'; });
    }
    function load(i) {
      if (fallbackOn) return;
      ci = (i + clips.length) % clips.length; cand = 0; setCap();
      sv.src = clips[ci].src[0]; sv.load();
      if (visible && !reduce) sv.play().catch(function () {});
    }
    function next() { load(ci + 1); }
    sv.addEventListener('error', function () {
      if (fallbackOn) return;
      cand++;
      if (cand < clips[ci].src.length) { sv.src = clips[ci].src[cand]; sv.load(); if (visible && !reduce) sv.play().catch(function () {}); return; }
      failed[ci] = true;
      if (Object.keys(failed).length >= clips.length) { useFallback(); return; }
      next();
    });
    sv.addEventListener('timeupdate', function () {
      if (fallbackOn) return;
      var L = clips[ci].lim || LIMIT, lim = Math.min(L, sv.duration || L), r = Math.min(1, sv.currentTime / lim);
      if (bars[ci]) bars[ci].style.width = (r * 100) + '%';
      if (sv.currentTime >= lim - 0.05) next();
    });
    sv.addEventListener('ended', function () { if (!fallbackOn) next(); });
    st.querySelector('.st-next').addEventListener('click', next);
    st.querySelector('.st-prev').addEventListener('click', function () { load(ci - 1); });
    if (clips.length) load(0); else useFallback();
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) {
        es.forEach(function (e) { visible = e.isIntersecting; if (visible && !reduce) sv.play().catch(function () {}); else sv.pause(); });
      }, { threshold: 0.35 }).observe(st);
    }
  }


  // Proje galerisi (ışık kutusu) — kendi kapsamında
  (function () {
  var lb = document.getElementById('lb');
  if (lb) {
    var lbImg = lb.querySelector('img'), lbCap = lb.querySelector('figcaption'), gal = [], caps = [], gi = 0, cap = '', opener = null;
    function show(i) { gi = (i + gal.length) % gal.length; var c = caps[gi] || cap; lbImg.src = gal[gi]; lbImg.alt = c; lbCap.textContent = c + (gal.length > 1 ? '  (' + (gi + 1) + '/' + gal.length + ')' : ''); }
    function openLb(btn) {
      try { gal = JSON.parse(btn.getAttribute('data-gallery')); } catch (e) { return; }
      cap = btn.getAttribute('data-cap') || ''; try { caps = JSON.parse(btn.getAttribute('data-caps') || '[]'); } catch (e) { caps = []; } opener = btn; show(+(btn.getAttribute('data-start') || 0));
      lb.querySelectorAll('.lb-nav').forEach(function (n) { n.hidden = gal.length < 2; });
      lb.hidden = false; document.body.style.overflow = 'hidden'; lb.querySelector('.lb-close').focus();
    }
    function closeLb() { lb.hidden = true; document.body.style.overflow = ''; if (opener) opener.focus(); }
    document.addEventListener('click', function (e) { var b = e.target.closest('[data-gallery]'); if (b) openLb(b); });
    lb.querySelector('.lb-close').addEventListener('click', closeLb);
    lb.querySelector('.lb-prev').addEventListener('click', function () { show(gi - 1); });
    lb.querySelector('.lb-next').addEventListener('click', function () { show(gi + 1); });
    lb.addEventListener('click', function (e) { if (e.target === lb) closeLb(); });
    document.addEventListener('keydown', function (e) {
      if (lb.hidden) return;
      if (e.key === 'Escape') closeLb(); else if (e.key === 'ArrowLeft') show(gi - 1); else if (e.key === 'ArrowRight') show(gi + 1);
    });
  }
  })();

  // Marka banner'ı: ARCHVEY ana marka + alt markalar, kendiliğinden ilerler
  (function () {
    var mb = document.querySelector('[data-mb]');
    if (!mb) return;
    var sl = mb.querySelectorAll('.mb-slide'), tb = mb.querySelectorAll('.mb-tab'), pb = mb.querySelector('[data-mb-pause]');
    var i = 0, timer = null, DUR = 9000, seen = true, paused = false;
    function go(n) {
      i = (n + sl.length) % sl.length;
      sl.forEach(function (s, k) { s.classList.toggle('is-on', k === i); });
      tb.forEach(function (b, k) { b.classList.toggle('is-on', k === i); b.classList.remove('run'); });
      if (tb[i]) { void tb[i].offsetWidth; if (!paused) tb[i].classList.add('run'); }
      var tw = tb[i] && tb[i].parentNode; if (tw && tw.scrollWidth > tw.clientWidth) tw.scrollTo({ left: tb[i].offsetLeft - 16, behavior: 'smooth' });
      plan();
    }
    function plan() { clearTimeout(timer); if (seen && !paused) timer = setTimeout(function () { go(i + 1); }, DUR); }
    tb.forEach(function (b) { b.addEventListener('click', function () { go(+b.getAttribute('data-i')); }); });
    if (pb) pb.addEventListener('click', function () {
      paused = !paused; mb.classList.toggle('is-paused', paused);
      pb.textContent = paused ? '▶' : '❚❚'; pb.setAttribute('aria-label', pb.getAttribute(paused ? 'data-l-play' : 'data-l-pause'));
      go(i);
    });
    var x0 = null;
    mb.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    mb.addEventListener('touchend', function (e) { if (x0 === null) return; var d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 40) go(i + (d < 0 ? 1 : -1)); x0 = null; });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { var v = es[0].isIntersecting; if (v && !seen) { seen = true; go(i); } else if (!v) { seen = false; clearTimeout(timer); } }, { threshold: 0.3 }).observe(mb);
    }
    go(0);
  })();

  // Marka bannerları: görünür olunca içerik belirir, arka plandaki proje fotoğrafları sırayla geçer
  (function () {
    var bbs = document.querySelectorAll('.bb');
    if (!bbs.length || !('IntersectionObserver' in window)) return;
    if (!reduce) bbs.forEach(function (b) { b.classList.add('bb-anim'); });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); if (!reduce) e.target.classList.add('run'); }
        else e.target.classList.remove('run');
      });
    }, { threshold: 0.2 });
    bbs.forEach(function (b) { io.observe(b); });
  })();

  // Konsept vitrini: kendiliğinden ilerleyen, ekranda değilken duran slayt gösterisi
  (function () {
    var vt = document.querySelector('[data-vt]');
    if (!vt) return;
    var sl = vt.querySelectorAll('.vt-slide'), th = vt.querySelectorAll('.vt-th'), pb = vt.querySelector('[data-vt-pause]');
    var i = 0, timer = null, DUR = 5500, seen = false, paused = false, hover = false;
    function go(n) {
      i = (n + sl.length) % sl.length;
      sl.forEach(function (s, k) { s.classList.toggle('is-on', k === i); });
      th.forEach(function (b, k) { b.classList.toggle('is-on', k === i); b.classList.remove('run'); });
      var a = th[i]; if (a) { void a.offsetWidth; if (!paused) a.classList.add('run'); a.scrollIntoView({ block: 'nearest', inline: 'nearest', behavior: 'smooth' }); }
      var nx = sl[(i + 1) % sl.length].querySelector('img'); if (nx) nx.loading = 'eager';
      plan();
    }
    function plan() { clearTimeout(timer); if (seen && !paused && !hover) timer = setTimeout(function () { go(i + 1); }, DUR); }
    function setP(v) {
      paused = v; vt.classList.toggle('is-paused', v);
      if (pb) { pb.textContent = v ? '▶' : '❚❚'; pb.setAttribute('aria-label', pb.getAttribute(v ? 'data-l-play' : 'data-l-pause')); }
      th.forEach(function (b) { b.classList.remove('run'); }); if (!v && th[i]) { void th[i].offsetWidth; th[i].classList.add('run'); }
      plan();
    }
    th.forEach(function (b) { b.addEventListener('click', function () { go(+b.getAttribute('data-i')); }); });
    if (pb) pb.addEventListener('click', function () { setP(!paused); });
    var x0 = null;
    vt.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    vt.addEventListener('touchend', function (e) { if (x0 === null) return; var d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 40) go(i + (d < 0 ? 1 : -1)); x0 = null; });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (es) { seen = es[0].isIntersecting; vt.classList.toggle('is-seen', seen); if (seen) go(i); else clearTimeout(timer); }, { threshold: 0.35 }).observe(vt);
    } else { seen = true; go(0); }
  })();

  // Yapım adımları: kaydırdıkça görsel ve ilerleme çubuğu değişir
  document.querySelectorAll('[data-kp]').forEach(function (kp) {
    var st = kp.querySelectorAll('.kp-step'), im = kp.querySelectorAll('.kp-img'), bar = kp.querySelector('.kp-prog i');
    function on(n) {
      st.forEach(function (s, k) { s.classList.toggle('is-on', k === n); s.classList.toggle('is-done', k < n); });
      im.forEach(function (m, k) { m.classList.toggle('is-on', k === n); });
      if (bar) bar.style.transform = 'scaleX(' + ((n + 1) / st.length) + ')';
    }
    on(0);
    if (!('IntersectionObserver' in window)) return;
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) on(+e.target.getAttribute('data-i')); });
    }, { rootMargin: '-45% 0px -45% 0px' });
    st.forEach(function (s) { io.observe(s); });
  });

  // Kaydırınca beliren içerik
  if ('IntersectionObserver' in window && !reduce) {
    var rv = document.querySelectorAll('.pcard, .svc-tile, .brand-card, .area, .eng, .adv, .vm, .val, .steps li, .usp, .hcard, .card, .sl-head, .intro-grid > div, .kp-step, .media-frame');
    var rio = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { var el = e.target; el.classList.add('in'); rio.unobserve(el); setTimeout(function () { el.classList.remove('rv', 'rv-track', 'in'); el.style.transitionDelay = ''; }, 1400); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    rv.forEach(function (el) {
      if (el.closest('.sl-track, .xhero, .phero, .lb, .cookie')) return;
      var r = el.getBoundingClientRect(); if (r.top < innerHeight * 0.9) return; // ilk ekrandakiler bekletilmez
      var sib = el.parentNode ? Array.prototype.indexOf.call(el.parentNode.children, el) : 0;
      el.classList.add('rv'); el.style.transitionDelay = Math.min(sib % 4, 3) * 90 + 'ms';
      rio.observe(el);
    });
    document.querySelectorAll('.sl-track').forEach(function (tr) {
      if (tr.getBoundingClientRect().top < innerHeight * 0.9) return;
      tr.classList.add('rv-track'); rio.observe(tr);
    });
  }

  // Teklif formu
  var form = document.getElementById('teklif');
  if (!form) return;
  var q = new URLSearchParams(location.search).get('hizmet');
  if (q && form.hizmet) form.hizmet.value = q;

  // Hizmete göre ek sorular: eşleşen blok açılır, diğerleri kapanır ve gönderilmez
  var ekler = form.querySelectorAll('fieldset.ek');
  function ekGuncelle() {
    var s = form.hizmet ? form.hizmet.value : '', gizle = {};
    ekler.forEach(function (fs) {
      var on = !!s && (' ' + (fs.getAttribute('data-hizmet') || '') + ' ').indexOf(' ' + s + ' ') > -1;
      fs.hidden = !on; fs.disabled = !on;
      if (on) (fs.getAttribute('data-gizle') || '').split(' ').forEach(function (n) { if (n) gizle[n] = 1; });
    });
    form.querySelectorAll('[data-genel]').forEach(function (lb) {
      var n = lb.getAttribute('data-genel'), off = !!gizle[n], inp = form.elements[n];
      lb.hidden = off; if (inp) inp.disabled = off;
    });
    form.querySelectorAll('.invalid:disabled').forEach(function (el) { el.classList.remove('invalid'); });
  }
  if (form.hizmet) form.hizmet.addEventListener('change', ekGuncelle);
  ekGuncelle();
  // Düzeltilen alanın kırmızı çerçevesini hemen kaldır
  ['input', 'change'].forEach(function (ev) {
    form.addEventListener(ev, function (e) { if (e.target.classList) e.target.classList.remove('invalid'); });
  });
  var konu = new URLSearchParams(location.search).get('konu');
  if (konu && form.mesaj && !form.mesaj.value) form.mesaj.value = konu;
  var msg = form.querySelector('.form-msg');
  ['req', 'preview', 'noend', 'sending', 'fail'].forEach(function (k) { var v = form.getAttribute('data-m-' + k); if (v) M[k === 'noend' ? 'noEndpoint' : k] = v; });

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var ok = true;
    form.querySelectorAll('[required]:not(:disabled)').forEach(function (el) {
      var bad = el.type === 'checkbox' ? !el.checked : !el.value.trim() || (el.type === 'email' && !/^\S+@\S+\.\S+$/.test(el.value));
      el.classList.toggle('invalid', bad); if (bad) ok = false;
    });
    if (!ok) { msg.className = 'form-msg err'; msg.textContent = M.req; return; }
    if (form['web-sitesi'] && form['web-sitesi'].value) return; // bot

    var action = form.getAttribute('action') || '';
    var isNetlify = form.hasAttribute('data-netlify');
    var live = location.protocol === 'https:' && !/claude|localhost|127\.0\.0\.1|usercontent/.test(location.hostname);
    if (isNetlify && !live) { msg.className = 'form-msg ok'; msg.textContent = M.preview; return; }
    if (!isNetlify && (!action || action === '#')) { msg.className = 'form-msg err'; msg.textContent = M.noEndpoint; return; }

    var b = form.querySelector('button[type=submit]'); b.disabled = true; msg.className = 'form-msg'; msg.textContent = M.sending;
    var data = new FormData(form);
    var opts = isNetlify
      ? { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(data).toString() }
      : { method: 'POST', headers: { 'Accept': 'application/json' }, body: data };
    fetch(isNetlify ? '/' : action, opts).then(function (r) {
      if (!r.ok) throw new Error(r.status);
      location.href = form.getAttribute('data-next') || 'tesekkurler.html';
    }).catch(function () {
      b.disabled = false; msg.className = 'form-msg err'; msg.textContent = M.fail;
    });
  });
})();
