(function () {
  const translations = window.HOSPITAL_I18N;
  const switcher = document.getElementById('language-switcher');
  const dialog = document.getElementById('sample-contact-dialog');
  let language = 'en';

  function translate(key) {
    return translations[key] && translations[key][language] || key;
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
    if (pdf) pdf.href = 'downloads/rates-' + language + '.pdf';
    try { localStorage.setItem('aadhar-language', language); } catch (_) {}
  }

  switcher.addEventListener('change', function () { setLanguage(switcher.value); });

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
  try { saved = localStorage.getItem('aadhar-language') || localStorage.getItem('dooms-language') || 'en'; } catch (_) {}
  setLanguage(saved);

  const qrButtons = Array.from(document.querySelectorAll('[data-qr-mode]'));
  const qrScanBtn = document.getElementById('qr-simulate-scan');
  const qrTitle = document.getElementById('qr-demo-title');
  const qrToken = document.getElementById('qr-demo-token');
  const qrDept = document.getElementById('qr-demo-dept');
  const qrStatus = document.getElementById('qr-demo-status');
  const qrNote = document.getElementById('qr-demo-note');
  const qrModes = ['opd', 'icu', 'report'];
  let activeQrIndex = 0;

  function setQrMode(mode) {
    const idx = qrModes.indexOf(mode);
    activeQrIndex = idx >= 0 ? idx : 0;
    const current = qrModes[activeQrIndex];
    qrButtons.forEach(function (btn) {
      btn.setAttribute('aria-pressed', String(btn.dataset.qrMode === current));
    });
    const map = {
      opd: { title: 'qr_opd_title', token: 'qr_opd_token', dept: 'qr_opd_dept', status: 'qr_opd_status', note: 'qr_opd_note' },
      icu: { title: 'qr_icu_title', token: 'qr_icu_token', dept: 'qr_icu_dept', status: 'qr_icu_status', note: 'qr_icu_note' },
      report: { title: 'qr_rep_title', token: 'qr_rep_token', dept: 'qr_rep_dept', status: 'qr_rep_status', note: 'qr_rep_note' }
    }[current];
    if (qrTitle && qrToken && qrDept && qrStatus && qrNote && map) {
      qrTitle.dataset.i18n = map.title;
      qrTitle.textContent = translate(map.title);
      qrToken.dataset.i18n = map.token;
      qrToken.textContent = translate(map.token);
      qrDept.dataset.i18n = map.dept;
      qrDept.textContent = translate(map.dept);
      qrStatus.dataset.i18n = map.status;
      qrStatus.textContent = translate(map.status);
      qrNote.dataset.i18n = map.note;
      qrNote.textContent = translate(map.note);
    }
  }
  if (qrButtons.length) {
    qrButtons.forEach(function (btn) {
      btn.addEventListener('click', function () { setQrMode(btn.dataset.qrMode); });
    });
    qrScanBtn?.addEventListener('click', function () {
      setQrMode(qrModes[(activeQrIndex + 1) % qrModes.length]);
    });
    setQrMode('opd');
  }
})();
