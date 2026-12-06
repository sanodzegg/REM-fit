/* Redesign nav (sections/rf-nav.liquid).
   - Desktop (1024px+, see rf-nav.css): each mega menu trigger is a disclosure button. Click opens it, click again or
     Escape closes it, opening another closes the first. Hover does nothing (decided 4 Dec).
   - Under 1024px: the burger opens the drawer, which slides in from the left and fills the screen below the bar.
     Its categories are an accordion, one open at a time, animated by CSS (grid rows).
   - Panels, the drawer and the scrim are shown by CSS from state set here (data-open, or aria-expanded on each
     drawer category button), so they animate open and closed.
   - While anything is open: page scroll is locked and a scrim covers the page. Clicking the scrim or
     anywhere outside, pressing Escape, tabbing out of the nav or crossing the 1024px breakpoint closes it.
   - Basket: opens Rebuy Smart Cart when it's loaded, otherwise follows the link to /cart. The count
     updates on Rebuy's cart change event.
   - Theme editor: selecting a Mega menu block opens its panel (or its drawer category under 1024px). Selecting
     the Quiz button block under 700px, where the bar button is hidden, opens the drawer. */
if (!customElements.get('rf-nav')) {
  class RfNav extends HTMLElement {
    connectedCallback() {
      this.desktop = window.matchMedia('(min-width: 1024px)');
      this.burger = this.querySelector('[data-rf-nav-burger]');
      this.drawer = this.querySelector('[data-rf-nav-drawer]');
      this.scrim = this.querySelector('[data-rf-nav-scrim]');
      this.cartLink = this.querySelector('[data-rf-nav-cart]');
      this.openTrigger = null;

      this.onClick = this.handleClick.bind(this);
      this.onKeydown = (e) => {
        if (e.key !== 'Escape' || !this.isOpen()) return;
        const back = this.openTrigger || this.burger;
        this.closeAll();
        if (back) back.focus();
      };
      this.onFocusOut = (e) => {
        if (e.relatedTarget && !this.contains(e.relatedTarget)) this.closeAll();
      };
      this.onDocClick = (e) => {
        if (!this.contains(e.target)) this.closeAll();
      };
      this.onResize = () => this.measure();
      this.onBreakpoint = () => this.closeAll();
      this.onPageShow = () => this.closeAll();
      this.onCartChange = (e) => this.updateCount(e);

      this.addEventListener('click', this.onClick);
      this.addEventListener('focusout', this.onFocusOut);
      // iOS Safari only applies :active (the pressed state in rf-nav.css) when there's a touchstart listener.
      this.addEventListener('touchstart', () => {}, { passive: true });
      document.addEventListener('keydown', this.onKeydown);
      this.desktop.addEventListener('change', this.onBreakpoint);
      window.addEventListener('pageshow', this.onPageShow);
      document.addEventListener('rebuy:cart.change', this.onCartChange);

      if (window.Shopify && window.Shopify.designMode) {
        this.onBlockSelect = (e) => this.showBlock(e.target);
        this.onBlockDeselect = (e) => {
          if (this.contains(e.target)) this.closeAll();
        };
        document.addEventListener('shopify:block:select', this.onBlockSelect);
        document.addEventListener('shopify:block:deselect', this.onBlockDeselect);
      }
    }

    disconnectedCallback() {
      this.unlock();
      document.removeEventListener('keydown', this.onKeydown);
      this.desktop.removeEventListener('change', this.onBreakpoint);
      window.removeEventListener('pageshow', this.onPageShow);
      document.removeEventListener('rebuy:cart.change', this.onCartChange);
      if (this.onBlockSelect) {
        document.removeEventListener('shopify:block:select', this.onBlockSelect);
        document.removeEventListener('shopify:block:deselect', this.onBlockDeselect);
      }
    }

    handleClick(e) {
      const el = e.target.closest(
        '[data-rf-mm-trigger], [data-rf-nav-burger], [data-rf-nav-scrim], [data-rf-dr-trigger], [data-rf-nav-cart]'
      );
      if (!el || !this.contains(el)) return;
      if (el.hasAttribute('data-rf-mm-trigger')) this.toggleMega(el);
      else if (el.hasAttribute('data-rf-nav-burger')) this.toggleDrawer();
      else if (el.hasAttribute('data-rf-nav-scrim')) this.closeAll();
      else if (el.hasAttribute('data-rf-dr-trigger')) this.toggleCategory(el);
      else if (el.hasAttribute('data-rf-nav-cart')) this.openCart(e);
    }

    panelFor(button) {
      return document.getElementById(button.getAttribute('aria-controls'));
    }

    isDrawerOpen() {
      return !!this.burger && this.burger.getAttribute('aria-expanded') === 'true';
    }

    isOpen() {
      return !!this.openTrigger || this.isDrawerOpen();
    }

    toggleMega(button) {
      if (this.openTrigger === button) {
        this.closeAll();
        return;
      }
      // Straight from one panel to another: swap them without the reveal (rf-nav.css, data-switching).
      const switching = !!this.openTrigger;
      if (switching) this.setAttribute('data-switching', '');
      this.closeAll(true);
      const panel = this.panelFor(button);
      if (!panel) return;
      button.setAttribute('aria-expanded', 'true');
      panel.setAttribute('data-open', '');
      this.openTrigger = button;
      this.lock();
      if (switching) {
        requestAnimationFrame(() => requestAnimationFrame(() => this.removeAttribute('data-switching')));
      }
    }

    toggleDrawer() {
      if (this.isDrawerOpen()) {
        this.closeAll();
        return;
      }
      this.closeAll(true);
      if (!this.drawer) return;
      this.burger.setAttribute('aria-expanded', 'true');
      this.drawer.setAttribute('data-open', '');
      this.lock();
    }

    // Accordion, one open at a time. The CSS opens the panel that follows a button with aria-expanded="true" and
    // animates its grid row, so this only flips the state.
    toggleCategory(button) {
      const wasOpen = button.getAttribute('aria-expanded') === 'true';
      this.querySelectorAll('[data-rf-dr-trigger][aria-expanded="true"]').forEach((b) => b.setAttribute('aria-expanded', 'false'));
      if (!wasOpen) button.setAttribute('aria-expanded', 'true');
    }

    closeAll(keepLock) {
      if (this.openTrigger) {
        this.openTrigger.setAttribute('aria-expanded', 'false');
        const panel = this.panelFor(this.openTrigger);
        if (panel) panel.removeAttribute('data-open');
        this.openTrigger = null;
      }
      if (this.isDrawerOpen()) {
        this.burger.setAttribute('aria-expanded', 'false');
        this.drawer.removeAttribute('data-open');
      }
      if (!keepLock) this.unlock();
    }

    // Where the bar ends on screen. The CSS sizes the drawer (and caps a mega panel) to the viewport
    // height below it, so it's measured again on resize, e.g. when a phone rotates.
    measure() {
      const bottom = Math.max(0, this.getBoundingClientRect().bottom);
      this.style.setProperty('--rf-nav-bottom', bottom + 'px');
    }

    lock() {
      this.measure();
      if (this.scrim) this.scrim.setAttribute('data-open', '');
      document.documentElement.classList.add('rf-nav-lock');
      document.addEventListener('click', this.onDocClick);
      window.addEventListener('resize', this.onResize);
    }

    unlock() {
      if (this.scrim) this.scrim.removeAttribute('data-open');
      document.documentElement.classList.remove('rf-nav-lock');
      document.removeEventListener('click', this.onDocClick);
      window.removeEventListener('resize', this.onResize);
    }

    openCart(e) {
      const smartCart = window.Rebuy && window.Rebuy.SmartCart;
      if (!smartCart || typeof smartCart.show !== 'function') return;
      e.preventDefault();
      this.closeAll();
      smartCart.show();
    }

    updateCount(e) {
      const detail = (e && e.detail) || {};
      const cart = detail.cart && (detail.cart.cart || detail.cart);
      if (cart && typeof cart.item_count === 'number') {
        this.setCount(cart.item_count);
        return;
      }
      const root = (window.Shopify && window.Shopify.routes && window.Shopify.routes.root) || '/';
      fetch(root + 'cart.js')
        .then((r) => r.json())
        .then((c) => this.setCount(c.item_count))
        .catch(() => {});
    }

    setCount(n) {
      const badge = this.querySelector('[data-rf-nav-count]');
      if (badge) {
        badge.textContent = n;
        badge.hidden = n < 1;
      }
      if (this.cartLink) {
        this.cartLink.setAttribute('aria-label', n === 1 ? 'Basket, 1 item' : 'Basket, ' + n + ' items');
      }
    }

    showBlock(target) {
      if (!target || !target.closest) return;
      // Quiz button block: the bar button is hidden under 700px, so show the drawer card instead.
      const quiz = target.closest('[data-rf-nav-quiz]');
      if (quiz && this.contains(quiz)) {
        // From 1024 to 1279px it's hidden too, but the orange quiz icon shows instead and there's no drawer to open.
        if (!quiz.getClientRects().length && !this.desktop.matches && !this.isDrawerOpen()) this.toggleDrawer();
        return;
      }
      const panel = target.closest('[data-rf-mm-panel]');
      if (!panel || !this.contains(panel)) return;
      if (this.desktop.matches) {
        const trigger = this.querySelector('[aria-controls="' + panel.id + '"]');
        if (trigger && this.openTrigger !== trigger) this.toggleMega(trigger);
        return;
      }
      if (!this.isDrawerOpen()) this.toggleDrawer();
      const cat = this.querySelector('[data-rf-dr-trigger][data-index="' + panel.dataset.index + '"]');
      if (cat && cat.getAttribute('aria-expanded') !== 'true') this.toggleCategory(cat);
    }
  }

  customElements.define('rf-nav', RfNav);
}
