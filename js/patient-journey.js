(function () {
  const journey = document.querySelector('.h-journey-showcase');
  if (!journey || !('IntersectionObserver' in window)) return;
  const motion = matchMedia('(prefers-reduced-motion: reduce)');
  const rows = Array.from(journey.querySelectorAll('.h-journey-row'));
  const lines = Array.from(journey.querySelectorAll('.h-journey-curve'));
  let observer;
  let frame = 0;

  function draw() {
    frame = 0;
    if (motion.matches) return;
    const trigger = innerHeight * 0.8;
    lines.forEach(function (line) {
      const rect = line.getBoundingClientRect();
      const progress = Math.max(0, Math.min(1, (trigger - rect.top) / Math.max(1, rect.height)));
      line.style.clipPath = 'inset(0 0 ' + (100 * (1 - progress)) + '% 0)';
    });
  }
  function schedule() {
    if (!frame) frame = requestAnimationFrame(draw);
  }
  function setup() {
    observer?.disconnect();
    journey.classList.toggle('is-animated', !motion.matches);
    rows.forEach(function (row) { row.classList.remove('is-visible'); });
    lines.forEach(function (line) { line.style.removeProperty('clip-path'); });
    if (motion.matches) return;
    observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });
    rows.forEach(function (row) { observer.observe(row); });
    schedule();
  }
  window.addEventListener('scroll', schedule, { passive: true });
  window.addEventListener('resize', schedule);
  if (motion.addEventListener) motion.addEventListener('change', setup);
  else motion.addListener(setup);
  setup();
})();
