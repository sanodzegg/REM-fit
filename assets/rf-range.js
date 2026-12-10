/* Shop the range (sections/rf-range.liquid).
   rf-range, the sleeper tabs: a tab, the arrow keys or a card in "the rest of the range" shows that mattress. The
   card's height never changes because every panel shares one grid cell (rf-range.css). With data-autoplay it moves
   to the next tab every few seconds until the visitor interacts (DESIGN.md 10): it pauses while hovered or off
   screen, stops for good on interaction and never starts with reduced motion. */
(() => {
  if (customElements.get('rf-range')) return;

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

  customElements.define('rf-range', class extends HTMLElement {
    connectedCallback() {
      this.list = this.querySelector('[role="tablist"]');
      this.tabs = [...this.querySelectorAll('[role="tab"]')];
      this.panels = [...this.querySelectorAll('[role="tabpanel"]')];
      this.cards = [...this.querySelectorAll('[data-rf-range-card]')];
      if (this.tabs.length < 2) return;
      this.index = Math.max(0, this.tabs.findIndex((t) => t.getAttribute('aria-selected') === 'true'));

      this.list.addEventListener('click', (e) => {
        const tab = e.target.closest('[role="tab"]');
        if (tab) { this.stop(); this.select(this.tabs.indexOf(tab)); }
      });
      this.list.addEventListener('keydown', (e) => {
        const to = { ArrowRight: this.index + 1, ArrowLeft: this.index - 1, Home: 0, End: this.tabs.length - 1 }[e.key];
        if (to === undefined) return;
        e.preventDefault();
        this.stop();
        this.select((to + this.tabs.length) % this.tabs.length);
        this.tabs[this.index].focus();
      });
      // A card hides once its mattress is showing, so focus moves to that mattress's tab, and the page scrolls back
      // to the tabs when they're above the screen.
      this.addEventListener('click', (e) => {
        const card = e.target.closest('[data-rf-range-card]');
        if (!card) return;
        this.stop();
        this.select(this.cards.indexOf(card));
        this.tabs[this.index].focus({ preventScroll: true });
        if (this.list.getBoundingClientRect().top < 0) {
          this.list.scrollIntoView({ block: 'start', behavior: reducedMotion() ? 'auto' : 'smooth' });
        }
      });
      // Keyboard users reaching the tabs or a button stop auto-advance, so nothing changes under focus.
      this.addEventListener('focusin', () => this.stop());
      // Theme editor: picking a Sleeper block in the sidebar shows its tab.
      this.addEventListener('shopify:block:select', (e) => {
        const i = this.panels.indexOf(e.target.closest('[role="tabpanel"]'));
        if (i > -1) { this.stop(); this.select(i); }
      });

      this.stopAuto = autoAdvance(this, Number(this.dataset.autoplay), () => {
        this.select((this.index + 1) % this.tabs.length);
      });
    }

    disconnectedCallback() { this.stop(); }

    stop() {
      if (!this.stopAuto) return;
      this.stopAuto();
      this.stopAuto = null;
    }

    select(i) {
      if (i === this.index || !this.tabs[i]) return;
      const from = this.panels[this.index].style.getPropertyValue('--rf-range-pos');
      this.panels[i].style.setProperty('--rf-range-from', from);
      this.index = i;
      this.tabs.forEach((t, n) => {
        t.setAttribute('aria-selected', n === i ? 'true' : 'false');
        t.tabIndex = n === i ? 0 : -1;
      });
      this.panels.forEach((p, n) => { p.hidden = n !== i; });
      this.cards.forEach((c, n) => { c.hidden = n === i; });
      // On phones the tabs scroll sideways: bring the picked one to the middle.
      const tab = this.tabs[i];
      if (this.list.scrollWidth > this.list.clientWidth) {
        this.list.scrollTo({
          left: tab.offsetLeft - (this.list.clientWidth - tab.offsetWidth) / 2,
          behavior: reducedMotion() ? 'auto' : 'smooth',
        });
      }
    }
  });
})();
