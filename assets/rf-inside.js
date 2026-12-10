/* What's inside (sections/rf-inside.liquid).
   rf-inside, the cutaway: a pin, a part in the list or the arrows show that part. Its pin and list entry are marked
   pressed, its text shows in the card and the dots follow. The card never changes height (rf-inside.css). */
(() => {
  if (customElements.get('rf-inside')) return;

  customElements.define('rf-inside', class extends HTMLElement {
    connectedCallback() {
      this.panels = [...this.querySelectorAll('.rf-inside__panel')];
      if (this.panels.length < 2) return;
      this.picks = [...this.querySelectorAll('[data-rf-inside-pick]')];
      this.dots = [...this.querySelectorAll('.rf-inside__dots i')];
      this.index = 0;

      this.addEventListener('click', (e) => {
        const pick = e.target.closest('[data-rf-inside-pick]');
        if (pick) return this.select(Number(pick.dataset.rfInsidePick));
        const step = e.target.closest('[data-rf-inside-step]');
        if (step) this.select((this.index + Number(step.dataset.rfInsideStep) + this.panels.length) % this.panels.length);
      });
      // Theme editor: picking a Part block in the sidebar shows it.
      this.addEventListener('shopify:block:select', (e) => {
        const i = this.panels.indexOf(e.target.closest('.rf-inside__panel'));
        if (i > -1) this.select(i);
      });
    }

    select(i) {
      if (i === this.index || !this.panels[i]) return;
      this.index = i;
      this.picks.forEach((p) => p.setAttribute('aria-pressed', Number(p.dataset.rfInsidePick) === i ? 'true' : 'false'));
      this.panels.forEach((p, n) => { p.hidden = n !== i; });
      this.dots.forEach((d, n) => d.classList.toggle('is-on', n === i));
    }
  });
})();
