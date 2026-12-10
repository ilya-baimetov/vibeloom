// Theme toggle, same as the consulting site: <html data-theme>, saved in localStorage "vl-theme".
// Both sites share the vibeloom.ai origin, so the chosen theme carries across.
(() => {
  for (const button of document.querySelectorAll('[data-theme-toggle]')) {
    button.addEventListener('click', () => {
      const root = document.documentElement;
      const next = root.dataset.theme === 'dark' ? 'light' : 'dark';
      root.dataset.theme = next;
      try { localStorage.setItem('vl-theme', next); } catch {}
    });
  }
})();

// Copy buttons: <button data-copy="#selector"> copies that element's text.
(() => {
  for (const button of document.querySelectorAll('[data-copy]')) {
    button.addEventListener('click', async () => {
      const source = document.querySelector(button.dataset.copy);
      if (!source) return;
      try {
        await navigator.clipboard.writeText(source.textContent.trim());
        const label = button.textContent;
        button.textContent = 'Copied';
        setTimeout(() => { button.textContent = label; }, 1600);
      } catch {}
    });
  }
})();
