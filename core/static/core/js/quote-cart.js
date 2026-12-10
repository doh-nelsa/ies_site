(() => {
  const categories = {
    scaffolding: { en: 'Scaffolding tools & consumables', fr: 'Outils et consommables pour échafaudage' },
    welding: { en: 'Welding tools & consumables', fr: 'Outils et consommables de soudure' },
    insulation: { en: 'Insulation materials', fr: 'Matériaux d’isolation' },
    blasting: { en: 'Blasting & painting supplies', fr: 'Matériel de sablage et de peinture' },
    ppe: { en: 'Personal protective equipment', fr: 'Équipements de protection individuelle' },
    'rope-access': { en: 'Rope access equipment', fr: 'Équipements d’accès sur corde' },
    fittings: { en: 'Fittings & flanges', fr: 'Raccords et brides' }
  };
  const storageKey = 'ies-quote-cart';
  const dialog = document.getElementById('quote-cart');
  const openButton = document.getElementById('cart-open');
  const closeButton = document.getElementById('cart-close');
  const badge = document.getElementById('cart-count');
  const itemsContainer = document.getElementById('cart-items');
  const emptyMessage = document.getElementById('cart-empty');
  const clearButton = document.getElementById('cart-clear');
  const notes = document.getElementById('cart-notes');
  const requestLink = document.getElementById('cart-request');
  if (!dialog || !openButton || !badge || !itemsContainer) return;

  let selected = [];
  try {
    const saved = JSON.parse(localStorage.getItem(storageKey) || '[]');
    if (Array.isArray(saved)) selected = [...new Set(saved.filter(id => Object.hasOwn(categories, id)))];
  } catch { selected = []; }

  const language = () => document.documentElement.lang === 'fr' ? 'fr' : 'en';
  const message = (en, fr) => language() === 'fr' ? fr : en;

  function updateRequestLink() {
    const isFrench = language() === 'fr';
    const itemLines = selected.length
      ? selected.map(id => `• ${categories[id][language()]}`).join('\n')
      : message('No product categories selected yet.', 'Aucune catégorie de produits sélectionnée pour le moment.');
    const note = notes?.value.trim();
    const body = [
      message('Please provide a quote for these product categories:', 'Merci de nous transmettre un devis pour ces catégories de produits :'),
      itemLines,
      note ? `${message('Project details', 'Détails du projet')}:\n${note}` : ''
    ].filter(Boolean).join('\n\n');
    const params = new URLSearchParams({
      subject: message('Product quote request for IES', 'Demande de devis produits pour IES'),
      body
    });
    requestLink.href = `mailto:info@industrialessentialssupplier.com?${params.toString()}`;
    requestLink.setAttribute('aria-label', message('Prepare a quote request by email', 'Préparer une demande de devis par e-mail'));
  }

  function render() {
    const isFrench = language() === 'fr';
    itemsContainer.replaceChildren();
    selected.forEach(id => {
      const row = document.createElement('div');
      row.className = 'cart-item';
      const name = document.createElement('p');
      name.className = 'cart-item-name';
      name.textContent = categories[id][language()];
      const remove = document.createElement('button');
      remove.type = 'button';
      remove.className = 'cart-remove';
      remove.textContent = message('Remove', 'Retirer');
      remove.setAttribute('aria-label', message(`Remove ${categories[id].en} from cart`, `Retirer ${categories[id].fr} du panier`));
      remove.addEventListener('click', () => {
        selected = selected.filter(item => item !== id);
        saveAndRender();
      });
      row.append(name, remove);
      itemsContainer.append(row);
    });
    badge.textContent = String(selected.length);
    badge.setAttribute('aria-label', message(`${selected.length} selected categories`, `${selected.length} catégories sélectionnées`));
    openButton.setAttribute('aria-label', message(`Open quote cart, ${selected.length} items`, `Ouvrir le panier de devis, ${selected.length} article${selected.length > 1 ? 's' : ''}`));
    emptyMessage.hidden = selected.length > 0;
    clearButton.disabled = selected.length === 0;
    document.querySelectorAll('[data-add-to-cart]').forEach(button => {
      const id = button.dataset.addToCart;
      const isSelected = selected.includes(id);
      const label = button.querySelector('span');
      if (label) label.textContent = isSelected ? message('Added to cart', 'Ajouté au panier') : message('Add to cart', 'Ajouter au panier');
      button.setAttribute('aria-pressed', String(isSelected));
      button.setAttribute('aria-label', message(
        `${isSelected ? 'Remove' : 'Add'} ${categories[id].en} ${isSelected ? 'from' : 'to'} cart`,
        `${isSelected ? 'Retirer' : 'Ajouter'} ${categories[id].fr} ${isSelected ? 'du' : 'au'} panier`
      ));
      const mark = button.querySelector('.category-add-mark');
      if (mark) mark.textContent = isSelected ? '✓' : '+';
    });
    updateRequestLink();
  }

  function saveAndRender() {
    try { localStorage.setItem(storageKey, JSON.stringify(selected)); } catch { /* Cart remains available until this page is closed. */ }
    render();
  }

  document.querySelectorAll('[data-add-to-cart]').forEach(button => {
    button.addEventListener('click', () => {
      const id = button.dataset.addToCart;
      if (!categories[id]) return;
      if (selected.includes(id)) selected = selected.filter(item => item !== id);
      else selected = [...selected, id];
      saveAndRender();
    });
  });
  openButton.addEventListener('click', () => dialog.showModal());
  closeButton.addEventListener('click', () => dialog.close());
  dialog.addEventListener('click', event => {
    if (event.target === dialog) dialog.close();
  });
  clearButton.addEventListener('click', () => {
    selected = [];
    if (notes) notes.value = '';
    saveAndRender();
  });
  notes?.addEventListener('input', updateRequestLink);
  window.addEventListener('ies:language-change', render);
  render();
})();
