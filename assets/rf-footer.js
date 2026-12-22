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
      // Newsletter with a Klaviyo list: send the email straight to it. Without the list, the form posts to Shopify.
      this.addEventListener('submit', (e) => {
        const form = e.target.closest('[data-rf-foot-klaviyo]:not([data-rf-foot-klaviyo=""])');
        if (form) this.subscribe(e, form);
      });
      // Theme editor: picking a block in the sidebar opens its column or the SEO text.
      this.addEventListener('shopify:block:select', (e) => {
        const button = e.target.querySelector('[data-rf-foot-col]');
        if (button) this.openColumn(button);
        else this.more?.setAttribute('aria-expanded', 'true');
      });
    }

    async subscribe(e, form) {
      e.preventDefault();
      const msg = form.querySelector('[data-rf-foot-msg]');
      const button = form.querySelector('button');
      const email = form.elements['contact[email]'].value.trim();
      button.disabled = true;
      try {
        const res = await fetch(`https://a.klaviyo.com/client/subscriptions/?company_id=${form.dataset.rfFootKey}`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/vnd.api+json', revision: '2026-07-15' },
          body: JSON.stringify({ data: {
            type: 'subscription',
            attributes: {
              custom_source: 'Footer',
              profile: { data: { type: 'profile', attributes: { email, subscriptions: { email: { marketing: { consent: 'SUBSCRIBED' } } } } } }
            },
            relationships: { list: { data: { type: 'list', id: form.dataset.rfFootKlaviyo } } }
          } })
        });
        if (!res.ok) throw new Error(res.status);
        msg.textContent = msg.dataset.ok;
        form.reset();
        window.klaviyo?.identify?.({ email });
      } catch {
        msg.textContent = msg.dataset.error;
      }
      button.disabled = false;
    }

    openColumn(button) {
      this.querySelectorAll('[data-rf-foot-col]').forEach((b) => b.setAttribute('aria-expanded', b === button));
    }
  });
})();
