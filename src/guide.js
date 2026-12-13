(() => {
  const root = document.getElementById('t1');
  const get = id => document.getElementById(id);
  const states = {
    usual: ['01 / 05 · Feedback', 'The signal adjusts itself',
      'A meal raises blood glucose. Beta cells in clusters called islets release insulin along with C-peptide. As glucose falls, the signal eases.',
      'Your beta cells', 'Rises with a meal', 'Absent in this example',
      'Beta cells', 'Islet', 'Insulin + C-peptide', 'paths', 'Explore the three research paths'],
    loss: ['02 / 05 · Autoimmunity', 'The signal weakens',
      'Some T cells mistakenly target beta cells. Fewer working cells are left to respond to a meal. The surviving cells may still make a little insulin. Progression varies from person to person.',
      'Remaining beta cells', 'Low or absent', 'Targets beta cells',
      'Cell loss', 'Residual cell', 'Less secretion', 'tn10', 'Can we delay progression?'],
    supply: ['03 / 05 · Management', 'Insulin can come from outside',
      'A pump or injection supplies insulin that helps muscle take up glucose and slows glucose release by the liver. It adds no C-peptide and does not restore the missing cells.',
      'Pump or injection', 'None from the medicine', 'Still unresolved',
      'Cell loss', 'Residual cell', 'Supplied insulin', 'paths', 'What would restore production?'],
    graft: ['04 / 05 · Replacement', 'New cells can sense glucose',
      'A graft of functioning islets can respond to a meal. Cells from another person face two threats. The immune system may recognize donated tissue as foreign and may again target beta cells.',
      'Transplanted islets', 'Graft can release it', 'Graft needs protection',
      'New cells', 'Graft', 'Insulin + C-peptide', 'zimislecel', 'What happened in 12 recipients?'],
    goal: ['05 / 05 · Research goal', 'Can the cells keep working?',
      'Imagine a graft with enough output and lasting protection without suppressing the whole immune system. The ring marks a goal. A barrier, targeted tolerance and modified cells are different approaches.',
      'Functioning graft', 'Would rise with food', 'Control remains a goal',
      'Hypothesis', 'Protection', 'Desired response', 'up421', 'What has one case shown?']
  };
  function choose(mode) {
    root.dataset.mode = mode;
    const values = states[mode];
    ['step','state-title','state-copy','source','peptide','risk','beta-label','state-label','vessel-label']
      .forEach((id, i) => { get(id).textContent = values[i]; });
    get('islet-caption').textContent = values[2];
    get('related').href = '#' + values[9];
    get('related').textContent = values[10] + ' ↓';
    root.querySelectorAll('button[data-mode]').forEach(b => b.setAttribute('aria-pressed', b.dataset.mode === mode));
  }
  function filter(track) {
    let count = 0;
    root.querySelectorAll('[data-track]').forEach(row => {
      row.hidden = track !== 'All' && row.dataset.track !== track;
      if (!row.hidden) count++;
    });
    root.querySelectorAll('[data-filter]').forEach(b => b.setAttribute('aria-pressed', b.dataset.filter === track));
    get('shown').textContent = count + ' studies';
  }
  function reveal(hash) {
    const target = get(hash.slice(1));
    if (!target || !target.matches('#t1 details[data-track]')) return;
    if (target.hidden) filter('All');
    target.open = true;
    target.scrollIntoView({block: 'start'});
    target.querySelector('summary').focus({preventScroll:true});
  }
  root.querySelectorAll('.choices,.filters').forEach(bar => bar.hidden = false);
  root.addEventListener('click', event => {
    const node = event.target.closest('button,a');
    if (!node) return;
    if (node.dataset.mode) choose(node.dataset.mode);
    if (node.dataset.filter) filter(node.dataset.filter);
    if (node.getAttribute('href')?.startsWith('#')) reveal(node.hash);
  });
  window.addEventListener('hashchange', () => reveal(location.hash));
  choose('usual');
  filter('All');
  if (location.hash) reveal(location.hash);
})();
