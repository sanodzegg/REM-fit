/* Reviews (sections/rf-reviews.liquid).
   rf-reviews, the card deck: the arrows, or a swipe on touch screens, bring the next or previous card to the front
   (they wrap round). Each card's
   data-pos is its place in the stack (0 front, 3 hidden at the back) and only the front card's text shows, so the
   polite live region reads the new review. The deck never changes height (rf-reviews.css). */
(() => {
  if (customElements.get('rf-reviews')) return;

  customElements.define('rf-reviews', class extends HTMLElement {
    connectedCallback() {
      this.cards = [...this.querySelectorAll('.rf-reviews__card')];
      if (this.cards.length < 2) return;
      this.count = this.querySelector('[data-rf-reviews-n]');
      this.index = 0;

      this.addEventListener('click', (e) => {
        const step = e.target.closest('[data-rf-reviews-step]');
        if (step) this.select(this.index + Number(step.dataset.rfReviewsStep));
      });
      // Swipe on touch screens: left for the next card, right for the previous one. Mostly vertical moves are left
      // to page scrolling (touch-action: pan-y in rf-reviews.css).
      const deck = this.querySelector('.rf-reviews__deck');
      let start = null;
      deck.addEventListener('pointerdown', (e) => {
        start = e.pointerType === 'mouse' ? null : { x: e.clientX, y: e.clientY };
      });
      deck.addEventListener('pointerup', (e) => {
        if (!start) return;
        const dx = e.clientX - start.x;
        const dy = e.clientY - start.y;
        start = null;
        if (Math.abs(dx) > 40 && Math.abs(dx) > Math.abs(dy)) this.select(this.index + (dx < 0 ? 1 : -1));
      });
      deck.addEventListener('pointercancel', () => { start = null; });
      // Theme editor: picking a Review block in the sidebar brings its card to the front.
      this.addEventListener('shopify:block:select', (e) => {
        const i = this.cards.indexOf(e.target.closest('.rf-reviews__card'));
        if (i > -1) this.select(i);
      });
    }

    select(i) {
      const n = this.cards.length;
      this.index = (i + n) % n;
      this.cards.forEach((card, k) => {
        const pos = (k - this.index + n) % n;
        card.dataset.pos = Math.min(pos, 3);
        card.querySelector('.rf-reviews__body').hidden = pos !== 0;
      });
      if (this.count) this.count.textContent = this.index + 1;
    }
  });
})();
