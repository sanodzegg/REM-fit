/* Redesign hero firmness picker (sections/rf-hero.liquid). Tapping a chip marks it pressed, shows that
   mattress's details and moves the gauge; rf-hero.css animates the gauge from --rf-hero-pos. The details
   container is aria-live, so screen readers hear the newly shown mattress. */
if (!customElements.get('rf-hero')) {
  customElements.define('rf-hero', class extends HTMLElement {
    connectedCallback() {
      this.addEventListener('click', (e) => {
        const chip = e.target.closest('[data-rf-hero-chip]');
        if (chip && this.contains(chip)) this.select(chip);
      });
      // iOS only shows :active (the chip's pressed state) when a touchstart listener exists.
      this.addEventListener('touchstart', () => {}, { passive: true });
    }

    select(chip) {
      const index = chip.dataset.index;
      this.querySelectorAll('[data-rf-hero-chip]').forEach((c) => c.setAttribute('aria-pressed', c === chip ? 'true' : 'false'));
      this.querySelectorAll('[data-rf-hero-read]').forEach((r) => { r.hidden = r.dataset.index !== index; });
      this.style.setProperty('--rf-hero-pos', chip.dataset.pos);
    }
  });
}
