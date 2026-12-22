/* Redesign hero (sections/rf-hero.liquid).
   rf-hero, the tension card: tapping a mattress marks it pressed and points the button and the line beside it at
   that mattress. Every option carries its own link, button text and line in data attributes. */
if (!customElements.get('rf-hero')) {
  customElements.define('rf-hero', class extends HTMLElement {
    connectedCallback() {
      this.opts = [...this.querySelectorAll('[data-rf-hero-opt]')];
      this.cta = this.querySelector('[data-rf-hero-cta]');
      this.note = this.querySelector('[data-rf-hero-note]');
      const pick = (e) => {
        const opt = e.target.closest('[data-rf-hero-opt]');
        if (opt && this.contains(opt)) this.select(opt);
      };
      this.addEventListener('click', pick);
      // Theme editor: picking a Mattress block in the sidebar selects it.
      this.addEventListener('shopify:block:select', pick);
      // iOS only shows :active (the pressed state) when a touchstart listener exists.
      this.addEventListener('touchstart', () => {}, { passive: true });
    }

    select(opt) {
      this.opts.forEach((o) => o.setAttribute('aria-pressed', o === opt ? 'true' : 'false'));
      this.cta.href = opt.dataset.url;
      this.cta.textContent = opt.dataset.cta;
      this.note.textContent = opt.dataset.note;
    }
  });
}
