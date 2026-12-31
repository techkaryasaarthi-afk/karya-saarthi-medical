(function () {
  const translations = window.HOSPITAL_I18N;
  const switcher = document.getElementById('language-switcher');
  const search = document.getElementById('rate-search');
  const category = document.getElementById('rate-category');
  const rows = Array.from(document.querySelectorAll('[data-rate-category]'));
  const count = document.getElementById('rate-count');
  const empty = document.getElementById('rate-empty');
  const dialog = document.getElementById('sample-contact-dialog');
  let language = 'en';

  function translate(key) {
    return translations[key] && translations[key][language] || key;
  }
  function normalise(value) {
    return value.normalize('NFKC').toLocaleLowerCase().trim();
  }
  function filterRates() {
    if (!search || !category) return;
    const query = normalise(search.value);
    let shown = 0;
    rows.forEach(function (row) {
      const words = Array.from(row.querySelectorAll('[data-i18n]')).flatMap(function (element) {
        return Object.values(translations[element.dataset.i18n] || {});
      });
      const match = (!query || normalise(words.join(' ') + ' ' + row.textContent).includes(query)) &&
        (category.value === 'all' || row.dataset.rateCategory === category.value);
      row.hidden = !match;
      if (match) shown++;
    });
    count.textContent = translate('results') + ' ' + shown + ' / ' + rows.length;
    empty.hidden = shown !== 0;
    document.querySelectorAll('[data-rate-chip]').forEach(function (chip) {
      chip.setAttribute('aria-pressed', String(chip.dataset.rateChip === category.value));
    });
    document.dispatchEvent(new CustomEvent('rates:filtered'));
  }
  function setLanguage(next) {
    language = ['en', 'hi', 'mr'].includes(next) ? next : 'en';
    document.documentElement.lang = language;
    switcher.value = language;
    document.querySelectorAll('[data-i18n]').forEach(function (element) {
      element.textContent = translate(element.dataset.i18n);
    });
    ['placeholder', 'aria-label', 'title', 'alt'].forEach(function (attribute) {
      document.querySelectorAll('[data-i18n-' + attribute + ']').forEach(function (element) {
        element.setAttribute(attribute, translate(element.getAttribute('data-i18n-' + attribute)));
      });
    });
    document.querySelectorAll('[data-status-key]').forEach(function (element) {
      element.textContent = translate(element.dataset.statusKey);
    });
    document.title = translate('brand') + ' | ' + translate(document.body.dataset.page || 'page_title');
    const pdf = document.getElementById('pdf-download');
    if (pdf) pdf.href = 'downloads/rates-' + language + '.html';
    filterRates();
    try { localStorage.setItem('demo-hospital-language', language); } catch (_) {}
  }

  switcher.addEventListener('change', function () { setLanguage(switcher.value); });
  search?.addEventListener('input', filterRates);
  category?.addEventListener('change', filterRates);
  document.querySelectorAll('[data-rate-chip]').forEach(function (chip) {
    chip.addEventListener('click', function () {
      category.value = chip.dataset.rateChip;
      filterRates();
    });
  });
  document.querySelectorAll('[data-demo-form]').forEach(function (form) {
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      const status = form.querySelector('.h-form-status');
      status.dataset.statusKey = 'form_done';
      status.textContent = translate('form_done');
    });
  });
  document.querySelectorAll('[data-sample-contact]').forEach(function (button) {
    button.addEventListener('click', function () { dialog?.showModal(); });
  });
  document.getElementById('close-contact')?.addEventListener('click', function () { dialog?.close(); });
  dialog?.addEventListener('click', function (event) {
    if (event.target === dialog) dialog.close();
  });
  document.querySelectorAll('.h-mobile-menu a').forEach(function (link) {
    link.addEventListener('click', function () { link.closest('details').open = false; });
  });
  function markCurrent() {
    document.querySelectorAll('.h-desktop-nav a, .h-mobile-menu nav a').forEach(function (link) {
      const url = new URL(link.href);
      const samePage = url.pathname === location.pathname ||
        (location.pathname.endsWith('/') && url.pathname.endsWith('/index.html'));
      const current = samePage && (url.hash ? url.hash === location.hash : !location.hash);
      if (current) link.setAttribute('aria-current', url.hash ? 'location' : 'page');
      else link.removeAttribute('aria-current');
    });
  }
  window.addEventListener('hashchange', markCurrent);
  markCurrent();
  let saved = 'en';
  try { saved = localStorage.getItem('demo-hospital-language') || 'en'; } catch (_) {}
  setLanguage(saved);
})();

(function () {
  const stages = Array.from(document.querySelectorAll('.h-doctor-stage'));
  if (!stages.length) return;
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  let frame = 0;

  function position(stage) {
    const sticky = stage.querySelector('.h-doctor-sticky');
    const track = stage.querySelector('.h-doctor-track');
    const previous = stage.querySelector('[data-doctor-prev]');
    const next = stage.querySelector('[data-doctor-next]');
    const travel = Math.max(0, track.scrollWidth - track.clientWidth);
    const enabled = !motion.matches && innerWidth >= 1024 &&
      sticky.offsetHeight < innerHeight - 64 && travel > 5;
    if (enabled !== stage.classList.contains('is-scroll-driven')) {
      stage.classList.toggle('is-scroll-driven', enabled);
      if (!enabled) {
        stage.style.removeProperty('height');
        track.scrollLeft = 0;
      }
    }
    if (enabled) {
      const top = Math.max(16, innerHeight * 0.04);
      const range = travel * 1.4;
      stage.style.height = (sticky.offsetHeight + range) + 'px';
      const start = stage.getBoundingClientRect().top + scrollY - top;
      const progress = Math.max(0, Math.min(1, (scrollY - start) / range));
      track.scrollLeft = travel * progress;
    }
    previous.disabled = track.scrollLeft <= 5;
    next.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 5;
  }
  function update() {
    frame = 0;
    stages.forEach(position);
  }
  function schedule() {
    if (!frame) frame = requestAnimationFrame(update);
  }
  stages.forEach(function (stage) {
    const sticky = stage.querySelector('.h-doctor-sticky');
    const track = stage.querySelector('.h-doctor-track');
    const previous = stage.querySelector('[data-doctor-prev]');
    const next = stage.querySelector('[data-doctor-next]');
    function move(direction) {
      const card = track.querySelector('.h-team-item');
      const gap = parseFloat(getComputedStyle(track).columnGap) || 0;
      const distance = card.getBoundingClientRect().width + gap;
      const travel = track.scrollWidth - track.clientWidth;
      const target = Math.max(0, Math.min(travel, track.scrollLeft + direction * distance));
      if (stage.classList.contains('is-scroll-driven') && travel > 0) {
        const top = Math.max(16, innerHeight * 0.04);
        const start = stage.getBoundingClientRect().top + scrollY - top;
        const y = start + (target / travel) * travel * 1.4;
        if (window.hospitalLenis) window.hospitalLenis.scrollTo(y, { duration: 0.85 });
        else window.scrollTo({ top: y, behavior: motion.matches ? 'instant' : 'smooth' });
      } else {
        track.scrollTo({ left: target, behavior: motion.matches ? 'instant' : 'smooth' });
      }
    }
    previous.addEventListener('click', function () { move(-1); });
    next.addEventListener('click', function () { move(1); });
    track.addEventListener('scroll', schedule, { passive: true });
    track.addEventListener('keydown', function (event) {
      if (event.key === 'ArrowLeft' || event.key === 'ArrowRight') {
        event.preventDefault();
        move(event.key === 'ArrowLeft' ? -1 : 1);
      }
    });
    if ('ResizeObserver' in window) new ResizeObserver(schedule).observe(sticky);
  });
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule);
  window.addEventListener('load', schedule);
  if (motion.addEventListener) motion.addEventListener('change', schedule);
  else motion.addListener(schedule);
  schedule();
})();

(function () {
  const table = document.querySelector('.h-table-wrap');
  if (!table) return;
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let seen = false;
  function animateRows() {
    if (reduced.matches) return;
    Array.from(table.querySelectorAll('tbody tr:not([hidden])')).forEach(function (row, index) {
      row.getAnimations().forEach(function (animation) { animation.cancel(); });
      row.animate(
        [{ opacity: 0, transform: 'translateY(8px)' }, { opacity: 1, transform: 'translateY(0)' }],
        { duration: 320, delay: Math.min(index, 9) * 24, easing: 'cubic-bezier(.22,1,.36,1)', fill: 'backwards' }
      );
    });
  }
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver(function (entries) {
      if (entries.some(function (entry) { return entry.isIntersecting; })) {
        seen = true;
        animateRows();
        observer.disconnect();
      }
    }, { threshold: 0.08 });
    observer.observe(table);
  }
  document.addEventListener('rates:filtered', function () { if (seen) animateRows(); });
})();
