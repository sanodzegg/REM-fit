/* Footer (sections/rf-footer.liquid).
   rf-footer: on phones the link columns are an accordion, one open at a time, and "Read more" shows the whole SEO
   text. Both only flip aria-expanded; rf-footer.css does the rest. */
(() => {
  if (customElements.get('rf-footer')) return;

  customElements.define('rf-footer', class extends HTMLElement {
    connectedCallback() {
      this.more = this.querySelector('[data-rf-foot-more]');

      this.addEventListener('click', (e) => {
        const button = e.target.closest('[data-rf-foot-col], [data-rf-foot-more]');
        if (!button) return;
        const open = button.getAttribute('aria-expanded') !== 'true';
        if (button === this.more) button.setAttribute('aria-expanded', open);
        else this.openColumn(open ? button : null);
      });
      // Tabbing to a link in the cut-off SEO text shows all of it.
      this.querySelector('.rf-foot__seo-body')?.addEventListener('focusin', () => this.more?.setAttribute('aria-expanded', 'true'));
      // Theme editor: picking a block in the sidebar opens its column or the SEO text.
      this.addEventListener('shopify:block:select', (e) => {
        const button = e.target.querySelector('[data-rf-foot-col]');
        if (button) this.openColumn(button);
        else this.more?.setAttribute('aria-expanded', 'true');
      });
    }

    openColumn(button) {
      this.querySelectorAll('[data-rf-foot-col]').forEach((b) => b.setAttribute('aria-expanded', b === button));
    }
  });
})();
