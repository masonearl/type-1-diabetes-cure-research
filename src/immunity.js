(() => {
  const root = document.getElementById('autoimmunity');
  const byId = id => document.getElementById(id);
  const buttons = Array.from(root.querySelectorAll('[data-immune-step]'));
  const panel = root.querySelector('.immune-lab');
  const header = byId('immune-headline');
  const source = byId('immune-cite');
  const scenes = {
    restraint: {
      label: 'Immune tolerance', title: header.textContent,
      copy: byId('immune-copy').textContent,
      observation: byId('immune-observation').textContent,
      citation: source.textContent, url: source.getAttribute('href'),
      description: byId('immune-description').textContent
    },
    recognition: {
      label: 'At the cell surface', title: 'What does a T cell see?',
      copy: 'A beta cell displays tiny pieces of its proteins, called peptides, in a holder called HLA class I. A CD8 T cell can recognize a particular peptide and holder together through its receptor.',
      observation: 'In human cell studies, a target was a piece of the protein used to make insulin. Displaying peptides is routine. A match alone does not explain an attack.',
      citation: 'See the molecular study ↗', url: 'https://pubmed.ncbi.nlm.nih.gov/22245737/',
      description: 'A T-cell receptor faces a peptide held by an HLA class I molecule on the beta cell surface.'
    },
    injury: {
      label: 'Inside an islet', title: 'An immune response causes injury',
      copy: 'When immune restraint fails, an activated CD8 T cell that recognizes the beta cell can deliver signals that trigger cell death. Inflammation and other immune cells can add to the damage.',
      observation: 'In a 2026 preprint, researchers reported more strongly beta-cell-reactive CD8 T cells in donated pancreases from people with T1D. Researchers are still investigating why the response starts.',
      citation: 'Read the donor preprint ↗', url: 'https://pubmed.ncbi.nlm.nih.gov/42327043/',
      description: 'An activated CD8 T cell contacts a beta cell. Marks at the contact surface indicate injury.'
    },
    function: {
      label: 'After a meal', title: 'Less insulin is available',
      copy: 'With fewer functioning beta cells, the same meal can prompt a weaker insulin response. Muscle takes up less glucose in response to insulin and the liver may release more glucose.',
      observation: 'Some cells may still make insulin after diagnosis. Try changing immune activity and the number of working cells separately below.',
      citation: 'Try the two controls ↓', url: '#immune-experiment',
      description: 'Two illustrative islets after the same meal. The group with fewer functioning cells releases less insulin.'
    }
  };
  const back = byId('immune-back');
  const next = byId('immune-next');
  let selected = 0;
  function select(index) {
    if (index < 0 || index >= buttons.length) return;
    selected = index;
    const name = buttons[index].dataset.immuneStep;
    const scene = scenes[name];
    panel.dataset.scene = name;
    buttons.forEach((button, i) => button.setAttribute('aria-pressed', String(i === index)));
    byId('immune-position').textContent = '0' + (index + 1) + ' / 04 · ' + scene.label;
    header.textContent = scene.title;
    byId('immune-copy').textContent = scene.copy;
    byId('immune-observation').textContent = scene.observation;
    byId('immune-description').textContent = scene.description;
    source.href = scene.url;
    source.textContent = scene.citation;
    back.disabled = index === 0;
    next.textContent = index === buttons.length - 1 ? 'Start over ↺' : 'Next · ' + buttons[index + 1].textContent + ' →';
  }
  buttons.forEach((button, i) => button.addEventListener('click', () => select(i)));
  function advance(index) {
    select(index);
    const bar = root.querySelector('.immune-steps');
    if (bar.getBoundingClientRect().top < 0) {
      buttons[index].focus({preventScroll:true});
      bar.scrollIntoView({block:'start'});
    }
  }
  next.addEventListener('click', () => advance((selected + 1) % buttons.length));
  back.addEventListener('click', () => advance(selected - 1));
  const result = root.querySelector('.experiment-result');
  const findings = {
    active_few: ['Little reserve, ongoing damage', 'The remaining cells may still make some insulin. Replacing cells could restore output, but a new graft also needs protection.', 'zimislecel', 'What did replacement achieve?'],
    quiet_few: ['Preserved cells can still be too few', 'Quieting an attack can spare remaining cells. It cannot by itself bring lost cells back. Try changing the number of working cells.', 'protect', 'How did researchers measure preservation?'],
    active_many: ['Working cells can be at risk', 'Glucose can still be in the usual range while autoimmunity is present. Researchers ask whether slowing the attack can delay clinical disease.', 'tn10', 'How did TN-10 measure delay?'],
    quiet_many: ['A goal for long-term recovery', 'Enough protected cells could respond to meals. For a graft, researchers also need to address donor rejection, safety and how long function lasts.', 'up421', 'What has protection achieved so far?']
  };
  function compare() {
    const {assault, reserve} = result.dataset;
    const [title, copy, study, question] = findings[assault + '_' + reserve];
    byId('result-name').textContent = title;
    byId('result-copy').textContent = copy;
    byId('result-link').textContent = question + ' ↓';
    byId('result-link').href = '#' + study;
    root.querySelectorAll('fieldset button').forEach(b => {
      const on = b.dataset.assault === assault || b.dataset.reserve === reserve;
      b.setAttribute('aria-pressed', String(on));
    });
  }
  root.querySelectorAll('fieldset button').forEach(button => {
    button.addEventListener('click', () => {
      if (button.dataset.assault) result.dataset.assault = button.dataset.assault;
      if (button.dataset.reserve) result.dataset.reserve = button.dataset.reserve;
      compare();
    });
  });
  compare();
  select(0);
  root.querySelectorAll('[hidden]').forEach(el => el.hidden = false);
})();
