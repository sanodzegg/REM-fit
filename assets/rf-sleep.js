/* Sleep, researched (sections/rf-sleep.liquid).
   rf-sleep: the orange number in the heading counts up and the research bars grow, each once per page load, when the
   visitor first sees them. Until then they wait at zero. With reduced motion nothing moves. The looks are in
   rf-sleep.css. */
(() => {
  if (customElements.get('rf-sleep')) return;

  const COUNT_MS = 3200;

  customElements.define('rf-sleep', class extends HTMLElement {
    connectedCallback() {
      if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      const number = this.querySelector('.rf-sleep__h .rf-hl');
      const bars = this.querySelector('.rf-sleep__bars');

      this.observer = new IntersectionObserver((entries) => {
        entries.forEach(({ target, isIntersecting }) => {
          if (isIntersecting) this.observer.unobserve(target);
          if (target === bars) bars.dataset.bars = isIntersecting ? 'grow' : 'wait';
          else if (isIntersecting) this.countUp(number);
          else number.dataset.count = '0';
        });
      }, { rootMargin: '0px 0px -20% 0px' });

      if (bars) this.observer.observe(bars);
      if (number && /^[\d,]+$/.test(number.textContent)) this.observer.observe(number);
    }

    disconnectedCallback() {
      this.observer?.disconnect();
    }

    countUp(el) {
      const total = Number(el.textContent.replaceAll(',', ''));
      let start;
      const tick = (now) => {
        start ??= now;
        const t = Math.min((now - start) / COUNT_MS, 1);
        if (t === 1) {
          delete el.dataset.count;
          return;
        }
        el.dataset.count = Math.round(total * (1 - (1 - t) ** 4)).toLocaleString('en-GB');
        requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    }
  });
})();
