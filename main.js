// Año del pie de página
document.querySelectorAll('#year').forEach(el => { el.textContent = new Date().getFullYear(); });

// Menú móvil accesible
(function () {
  const nav = document.querySelector('.nav');
  const btn = document.querySelector('.nav-burger');
  if (!nav || !btn) return;
  const set = open => {
    nav.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', String(open));
    btn.setAttribute('aria-label', open ? 'Cerrar menú' : 'Abrir menú');
  };
  btn.addEventListener('click', () => set(!nav.classList.contains('open')));
  nav.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => set(false)));
  document.addEventListener('keydown', ev => { if (ev.key === 'Escape') set(false); });
})();

// Encabezado sólido al desplazarse
(function () {
  const h = document.querySelector('.x-header');
  if (!h) return;
  const upd = () => h.classList.toggle('scrolled', window.scrollY > 40);
  upd();
  window.addEventListener('scroll', upd, { passive: true });
})();

// Aparición suave de secciones
(function () {
  const els = document.querySelectorAll('.reveal');
  if (!els.length) return;
  if (!('IntersectionObserver' in window)) { els.forEach(e => e.classList.add('in')); return; }
  const io = new IntersectionObserver(entries => {
    entries.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } });
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
  els.forEach(e => io.observe(e));
})();

// Contadores
(function () {
  const nums = document.querySelectorAll('[data-count]');
  if (!nums.length) return;
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const run = el => {
    const end = parseInt(el.dataset.count, 10);
    if (reduce || !end) { el.textContent = end; return; }
    const t0 = performance.now(), dur = 1400;
    const step = t => {
      const p = Math.min((t - t0) / dur, 1);
      el.textContent = Math.round(end * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  if (!('IntersectionObserver' in window)) { nums.forEach(run); return; }
  const io = new IntersectionObserver(entries => {
    entries.forEach(en => { if (en.isIntersecting) { run(en.target); io.unobserve(en.target); } });
  }, { threshold: 0.5 });
  nums.forEach(n => io.observe(n));
})();

// Filtro "¿Qué necesita?"
(function () {
  const tabs = document.querySelectorAll('.x-tabs [data-filter]');
  const cards = document.querySelectorAll('.x-sit');
  if (!tabs.length) return;
  tabs.forEach(tab => tab.addEventListener('click', () => {
    const f = tab.dataset.filter;
    tabs.forEach(t => t.setAttribute('aria-selected', String(t === tab)));
    cards.forEach(c => {
      const show = f === 'todos' || (c.dataset.tags || '').split(' ').includes(f);
      c.classList.toggle('is-hidden', !show);
    });
  }));
})();
