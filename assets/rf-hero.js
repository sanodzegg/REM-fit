/* Redesign hero (sections/rf-hero.liquid).
   rf-hero, the firmness picker: tapping a chip or dragging along the gauge picks a mattress. Its chip is marked
   pressed, its details show and the gauge moves (rf-hero.css animates it from --rf-hero-pos). With data-autoplay
   it moves to the next mattress every few seconds until the visitor interacts.
   rf-hero-slides, the photo slider: swiping scrolls the photos (CSS scroll snap). The dots and data-autoplay
   scroll to a photo.
   Auto-advance (DESIGN.md 10) pauses while hovered or off screen, stops for good on interaction and never starts
   with reduced motion. */
(() => {
  const reducedMotion = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Calls step() every `seconds` while the element isn't hovered, off screen or in a hidden tab.
  // Returns a function that stops it, or null when auto-advance is off.
  function autoAdvance(el, seconds, step) {
    if (!seconds || reducedMotion()) return null;
    let hovered = false;
    let visible = true;
    const timer = setInterval(() => { if (!hovered && visible && !document.hidden) step(); }, seconds * 1000);
    const observer = new IntersectionObserver(([entry]) => { visible = entry.isIntersecting; });
    observer.observe(el);
    const enter = (e) => { if (e.pointerType === 'mouse') hovered = true; };
    const leave = () => { hovered = false; };
    el.addEventListener('pointerenter', enter);
    el.addEventListener('pointerleave', leave);
    return () => {
      clearInterval(timer);
      observer.disconnect();
      el.removeEventListener('pointerenter', enter);
      el.removeEventListener('pointerleave', leave);
    };
  }

  if (!customElements.get('rf-hero')) {
    customElements.define('rf-hero', class extends HTMLElement {
      connectedCallback() {
        this.chips = [...this.querySelectorAll('[data-rf-hero-chip]')];
        this.reads = this.querySelector('[data-rf-hero-reads]');
        this.track = this.querySelector('[data-rf-hero-track]');
        this.current = this.chips.find((c) => c.getAttribute('aria-pressed') === 'true') || this.chips[0];
        const gauge = this.querySelector('[data-rf-hero-gauge]');

        this.addEventListener('click', (e) => {
          const chip = e.target.closest('[data-rf-hero-chip]');
          if (chip && this.contains(chip)) { this.stop(); this.select(chip); }
        });
        // Keyboard users reaching the chips or the button stop auto-advance, so nothing changes under focus.
        this.addEventListener('focusin', () => this.stop());
        // iOS only shows :active (the chip's pressed state) when a touchstart listener exists.
        this.addEventListener('touchstart', () => {}, { passive: true });

        // Drag: the knob follows the pointer and the nearest mattress is picked as it passes. On release the
        // knob settles on that mattress.
        gauge.addEventListener('pointerdown', (e) => {
          if (!e.isPrimary || e.button > 0) return;
          this.stop();
          this.dragging = true;
          gauge.setPointerCapture(e.pointerId); // keeps the moves coming when the pointer leaves the gauge
          this.classList.add('is-dragging');
          this.drag(e);
        });
        gauge.addEventListener('pointermove', (e) => { if (this.dragging) this.drag(e); });
        const end = () => {
          if (!this.dragging) return;
          this.dragging = false;
          this.classList.remove('is-dragging');
          this.select(this.current);
        };
        gauge.addEventListener('pointerup', end);
        gauge.addEventListener('pointercancel', end);
        gauge.addEventListener('lostpointercapture', end);

        this.stopAuto = autoAdvance(this, Number(this.dataset.autoplay), () => {
          this.select(this.chips[(this.chips.indexOf(this.current) + 1) % this.chips.length]);
        });
        // Screen readers aren't told about every automatic change, only about ones the visitor makes.
        if (this.stopAuto) this.reads.setAttribute('aria-live', 'off');
      }

      disconnectedCallback() { this.stop(); }

      stop() {
        if (!this.stopAuto) return;
        this.stopAuto();
        this.stopAuto = null;
        this.reads.setAttribute('aria-live', 'polite');
      }

      drag(e) {
        const box = this.track.getBoundingClientRect();
        const pos = Math.min(100, Math.max(0, ((e.clientX - box.left) / box.width) * 100));
        this.style.setProperty('--rf-hero-pos', `${pos}%`);
        const gap = (chip) => Math.abs(parseFloat(chip.dataset.pos) - pos);
        const nearest = this.chips.reduce((a, b) => (gap(b) < gap(a) ? b : a));
        // Switch only once the pointer is clearly past the halfway point (2.5% of the track), so a pointer resting
        // there doesn't flick between two mattresses.
        if (nearest !== this.current && gap(this.current) - gap(nearest) > 5) this.select(nearest, false);
      }

      select(chip, moveGauge = true) {
        this.current = chip;
        const index = chip.dataset.index;
        this.chips.forEach((c) => c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'));
        this.querySelectorAll('[data-rf-hero-read]').forEach((r) => { r.hidden = r.dataset.index !== index; });
        if (moveGauge) this.style.setProperty('--rf-hero-pos', chip.dataset.pos);
      }
    });
  }

  if (!customElements.get('rf-hero-slides')) {
    customElements.define('rf-hero-slides', class extends HTMLElement {
      connectedCallback() {
        this.reel = this.querySelector('[data-rf-hero-reel]');
        this.dots = [...this.querySelectorAll('[data-rf-hero-dot]')];
        if (this.dots.length < 2) return;
        this.index = 0;

        this.addEventListener('click', (e) => {
          const dot = e.target.closest('[data-rf-hero-dot]');
          if (dot) { this.stop(); this.go(this.dots.indexOf(dot)); }
        });
        this.addEventListener('focusin', () => this.stop());
        this.reel.addEventListener('scroll', () => {
          this.mark(Math.round(this.reel.scrollLeft / this.reel.clientWidth));
        }, { passive: true });
        // A swipe (touch or pen) or a sideways trackpad scroll means the visitor has taken over.
        this.reel.addEventListener('pointerdown', () => this.stop());
        this.reel.addEventListener('wheel', (e) => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) this.stop(); }, { passive: true });
        // Theme editor: picking a Photo block in the sidebar shows that photo.
        this.addEventListener('shopify:block:select', (e) => {
          const slide = e.target.closest('.rf-hero__slide');
          if (!slide) return;
          this.stop();
          this.go([...this.reel.children].indexOf(slide));
        });

        this.stopAuto = autoAdvance(this, Number(this.dataset.autoplay), () => {
          this.go((this.index + 1) % this.dots.length);
        });
      }

      disconnectedCallback() { this.stop(); }

      stop() {
        if (!this.stopAuto) return;
        this.stopAuto();
        this.stopAuto = null;
      }

      go(i) {
        this.reel.scrollTo({ left: i * this.reel.clientWidth, behavior: reducedMotion() ? 'auto' : 'smooth' });
      }

      mark(i) {
        if (i === this.index || !this.dots[i]) return;
        this.index = i;
        this.dots.forEach((d, n) => {
          if (n === i) d.setAttribute('aria-current', 'true');
          else d.removeAttribute('aria-current');
        });
      }
    });
  }
})();
