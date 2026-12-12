/* One Immigration Solutions concept: menu, lazy map, enquiry form (no backend). */
(() => {
  const root = document.documentElement;
  const base = document.querySelector('meta[name="oi-root"]').content;

  // ---------- menu ----------
  const btn = document.querySelector('.menu-btn');
  const menu = document.getElementById('menu');
  if (btn && menu) {
    const set = (open) => {
      btn.setAttribute('aria-expanded', String(open));
      menu.hidden = !open;
      root.classList.toggle('menu-open', open);
    };
    btn.addEventListener('click', () => set(btn.getAttribute('aria-expanded') !== 'true'));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !menu.hidden) { set(false); btn.focus(); } });
    menu.addEventListener('click', (e) => { if (e.target.closest('a')) set(false); });
    window.addEventListener('resize', () => { if (window.innerWidth > 960 && !menu.hidden) set(false); });
  }

  // ---------- map (loaded only when near the screen) ----------
  const boxes = document.querySelectorAll('[data-map]');
  if (boxes.length && document.getElementById('map-data')) {
    let loading = null;
    const load = () => {
      if (loading) return loading;
      loading = new Promise((res, rej) => {
        const css = document.createElement('link');
        css.rel = 'stylesheet'; css.href = base + 'assets/vendor/maplibre/maplibre-gl.css';
        document.head.appendChild(css);
        const s = document.createElement('script');
        s.src = base + 'assets/vendor/maplibre/maplibre-gl.js';
        s.onload = () => {
          const m = document.createElement('script');
          m.src = base + 'assets/map.js?v=' + document.querySelector('meta[name="oi-v"]').content;
          m.onload = res; m.onerror = rej;
          document.head.appendChild(m);
        };
        s.onerror = rej;
        document.head.appendChild(s);
      });
      return loading;
    };
    const start = (box) => load().then(() => { try { window.oiMap(box); } catch (e) { /* static image stays */ } }).catch(() => {});
    if ('IntersectionObserver' in window) {
      const io = new IntersectionObserver((entries) => {
        entries.forEach((en) => { if (en.isIntersecting) { io.unobserve(en.target); start(en.target); } });
      }, { rootMargin: '400px 0px' });
      boxes.forEach((b) => io.observe(b));
    } else boxes.forEach(start);
  }

  // ---------- enquiry form: opens WhatsApp or email with the answers ----------
  const form = document.querySelector('.ask-form');
  if (form) {
    const out = form.querySelector('.form-msg');
    const compose = () => {
      const f = new FormData(form);
      const lines = [];
      form.querySelectorAll('[name]').forEach((el) => {
        const v = String(f.get(el.name) || '').trim();
        if (v) lines.push(`${el.dataset.label}: ${v}`);
      });
      return lines.join('\n');
    };
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      if (!form.reportValidity()) { out.textContent = form.dataset.invalid; return; }
      const how = e.submitter && e.submitter.value === 'email' ? 'email' : 'wa';
      const text = form.dataset.intro + '\n\n' + compose();
      const url = how === 'email'
        ? `mailto:${form.dataset.email}?subject=${encodeURIComponent(form.dataset.subject)}&body=${encodeURIComponent(text)}`
        : `https://wa.me/${form.dataset.wa}?text=${encodeURIComponent(text)}`;
      out.textContent = form.dataset.opening;
      window.open(url, how === 'email' ? '_self' : '_blank', 'noopener');
    });
  }
})();
