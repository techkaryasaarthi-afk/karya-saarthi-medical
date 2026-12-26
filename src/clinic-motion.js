import { animate, inView, stagger } from 'framer-motion';
import Lenis from 'lenis';

const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
let lenis;
let cleanups = [];

function clearMotion() {
  cleanups.forEach((cleanup) => cleanup());
  cleanups = [];
}

function revealGroup(container, selector) {
  const items = Array.from(container.querySelectorAll(selector));
  if (!items.length) return;

  let played = false;
  let controls;
  const reset = () => {
    items.forEach((item) => {
      item.style.removeProperty('opacity');
      item.style.removeProperty('transform');
    });
  };
  const reveal = () => {
    if (played) return;
    played = true;
    controls = animate(
      items,
      { opacity: [0, 1], y: [16, 0] },
      { duration: 0.6, ease: [0.22, 1, 0.36, 1], delay: stagger(0.065) }
    );
  };

  items.forEach((item) => {
    item.style.opacity = '0';
    item.style.transform = 'translateY(16px)';
  });
  const stopObserving = inView(container, reveal, { amount: 0.12 });
  const onFocus = () => {
    if (!played) {
      played = true;
      reset();
    }
  };
  container.addEventListener('focusin', onFocus);
  cleanups.push(() => {
    stopObserving();
    controls?.stop();
    container.removeEventListener('focusin', onFocus);
    reset();
    window.requestAnimationFrame(reset);
  });
}

function configureMotion() {
  clearMotion();
  if (lenis) {
    lenis.destroy();
    lenis = undefined;
    window.hospitalLenis = undefined;
  }
  if (reducedMotion.matches) return;

  lenis = new Lenis({
    autoRaf: true,
    anchors: { offset: -20 },
    lerp: 0.085,
    smoothWheel: true,
  });
  window.hospitalLenis = lenis;
  lenis.on('scroll', () => window.ScrollTrigger?.update());

  document.querySelectorAll('.h-grid').forEach((grid) => {
    revealGroup(grid, ':scope > .h-card');
  });
  document.querySelectorAll('.h-faq').forEach((faq) => {
    revealGroup(faq, ':scope > details');
  });
  document.querySelectorAll('.h-section-heading').forEach((heading) => {
    if (heading.parentElement) revealGroup(heading.parentElement, ':scope > .h-section-heading');
  });
  const hero = document.querySelector('.h-hero-content');
  if (hero) {
    const items = Array.from(hero.children);
    const animation = animate(items, { opacity: [0, 1], y: [12, 0] }, {
      duration: 0.55, ease: [0.22, 1, 0.36, 1], delay: stagger(0.06)
    });
    cleanups.push(() => {
      animation.stop();
      window.requestAnimationFrame(() => items.forEach((item) => {
        item.style.removeProperty('opacity');
        item.style.removeProperty('transform');
      }));
    });
  }
}

configureMotion();
if (reducedMotion.addEventListener) reducedMotion.addEventListener('change', configureMotion);
else reducedMotion.addListener(configureMotion);
