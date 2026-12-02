/* Redesign topbar (sections/rf-announcement-bar.liquid).
   Rotates messages every data-delay ms. Pauses on hover, on keyboard focus, off screen and in a
   background tab. Stops for good once the shopper uses the arrows. Never auto-rotates with
   prefers-reduced-motion. The live region stays "off" while rotating on its own and switches to
   "polite" once the shopper takes control, so screen readers aren't interrupted every few seconds. */
if (!customElements.get('rf-announcement-bar')) {
  class RfAnnouncementBar extends HTMLElement {
    connectedCallback() {
      this.slides = Array.from(this.querySelectorAll('.rf-ab__slide'));
      if (this.slides.length < 2) return;

      this.live = this.querySelector('.rf-ab__slides');
      this.index = Math.max(0, this.slides.findIndex((s) => s.classList.contains('is-active')));
      this.delay = Math.max(3000, Number(this.dataset.delay) || 5000);
      this.stopped =
        this.dataset.autoplay !== 'true' ||
        window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      this.paused = { hover: false, focus: false, offscreen: false, editor: false };

      this.onPrev = () => this.takeControl(this.index - 1);
      this.onNext = () => this.takeControl(this.index + 1);
      this.querySelector('[data-rf-ab-prev]')?.addEventListener('click', this.onPrev);
      this.querySelector('[data-rf-ab-next]')?.addEventListener('click', this.onNext);

      this.addEventListener('mouseenter', () => this.setPaused('hover', true));
      this.addEventListener('mouseleave', () => this.setPaused('hover', false));
      this.addEventListener('focusin', () => this.setPaused('focus', true));
      this.addEventListener('focusout', (e) => {
        if (!this.contains(e.relatedTarget)) this.setPaused('focus', false);
      });

      this.onVisibility = () => this.schedule();
      document.addEventListener('visibilitychange', this.onVisibility);

      if ('IntersectionObserver' in window) {
        this.observer = new IntersectionObserver(([entry]) => {
          this.setPaused('offscreen', !entry.isIntersecting);
        });
        this.observer.observe(this);
      }

      // Theme editor: selecting a message block shows it and holds it while it's being edited.
      if (window.Shopify && window.Shopify.designMode) {
        this.onBlockSelect = (e) => {
          const i = this.slides.findIndex((s) => s === e.target || s.contains(e.target));
          if (i === -1) return;
          this.show(i);
          this.setPaused('editor', true);
        };
        this.onBlockDeselect = (e) => {
          if (this.contains(e.target)) this.setPaused('editor', false);
        };
        document.addEventListener('shopify:block:select', this.onBlockSelect);
        document.addEventListener('shopify:block:deselect', this.onBlockDeselect);
      }

      this.schedule();
    }

    disconnectedCallback() {
      clearTimeout(this.timer);
      this.observer?.disconnect();
      if (this.onVisibility) document.removeEventListener('visibilitychange', this.onVisibility);
      if (this.onBlockSelect) {
        document.removeEventListener('shopify:block:select', this.onBlockSelect);
        document.removeEventListener('shopify:block:deselect', this.onBlockDeselect);
      }
    }

    show(i) {
      const n = this.slides.length;
      this.index = ((i % n) + n) % n;
      this.slides.forEach((s, k) => s.classList.toggle('is-active', k === this.index));
    }

    takeControl(i) {
      this.stopped = true;
      this.live.setAttribute('aria-live', 'polite');
      this.show(i);
      this.schedule();
    }

    setPaused(reason, value) {
      this.paused[reason] = value;
      this.schedule();
    }

    schedule() {
      clearTimeout(this.timer);
      if (this.stopped || document.hidden) return;
      if (Object.values(this.paused).some(Boolean)) return;
      this.timer = setTimeout(() => {
        this.show(this.index + 1);
        this.schedule();
      }, this.delay);
    }
  }

  customElements.define('rf-announcement-bar', RfAnnouncementBar);
}
