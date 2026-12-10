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
      const text = source.textContent.trim();
      let ok = false;
      try { await navigator.clipboard.writeText(text); ok = true; } catch {
        const range = document.createRange();
        range.selectNodeContents(source);
        const sel = getSelection();
        sel.removeAllRanges(); sel.addRange(range);
        try { ok = document.execCommand('copy'); } catch {}
        sel.removeAllRanges();
      }
      if (ok) {
        const label = button.textContent;
        button.textContent = 'Copied';
        setTimeout(() => { button.textContent = label; }, 1600);
      }
    });
  }
})();

// Contents drawer (mobile): close it when a section link is chosen.
(() => {
  const sidebar = document.querySelector('.vl-sidebar');
  const scrim = document.querySelector('.vl-scrim');
  if (!sidebar) return;
  sidebar.addEventListener('click', (e) => {
    if (e.target.closest('a[href^="#"]') && sidebar.classList.contains('is-open')) {
      sidebar.classList.remove('is-open');
      if (scrim) scrim.classList.remove('is-show');
    }
  });
})();
