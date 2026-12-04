// Mobile menu
document.querySelector('.burger')?.addEventListener('click', () => document.querySelector('.links').classList.toggle('open'));

// Tabs (results page)
document.querySelectorAll('[role=tablist]').forEach(list => {
  const tabs = [...list.querySelectorAll('[role=tab]')];
  const show = t => tabs.forEach(x => {
    const on = x === t; x.setAttribute('aria-selected', on);
    document.getElementById(x.getAttribute('aria-controls')).hidden = !on;
  });
  tabs.forEach(t => t.addEventListener('click', () => show(t)));
});

// Text size (helps older users); remembered in the browser
(() => { const cur = document.documentElement.className || '';
  document.querySelectorAll('.tsize button').forEach(b => { b.setAttribute('aria-pressed', b.dataset.size === cur);
    b.addEventListener('click', () => { document.documentElement.className = b.dataset.size;
      try { localStorage.setItem('mh-text', b.dataset.size); } catch (e) {}
      document.querySelectorAll('.tsize button').forEach(x => x.setAttribute('aria-pressed', x === b)); }); }); })();

// Check-in: one gentle question at a time
const form = document.getElementById('assessForm');
if (form) {
  form.classList.add('wizard');
  const steps = [...form.querySelectorAll('.step')]; let i = 0;
  const bar = document.querySelector('.progress i'), txt = document.getElementById('progText');
  const back = document.getElementById('backBtn');
  const show = n => { i = Math.max(0, Math.min(steps.length - 1, n));
    steps.forEach((s, k) => s.classList.toggle('active', k === i));
    bar.style.width = (100 * (i + 1) / steps.length) + '%';
    txt.textContent = i < steps.length - 1 ? 'Question ' + (i + 1) + ' of ' + (steps.length - 1) : 'Almost done';
    back.style.visibility = i === 0 ? 'hidden' : 'visible'; window.scrollTo({ top: 0, behavior: 'smooth' }); };
  back.addEventListener('click', () => show(i - 1));
  form.addEventListener('change', e => { if (e.target.type === 'radio') setTimeout(() => show(i + 1), 260); });
  show(0);
}

// Optional in-page YouTube player (needs YOUTUBE_API_KEY on the server)
document.querySelectorAll('[data-play]').forEach(btn => btn.addEventListener('click', async () => {
  const holder = btn.closest('.item').querySelector('.embed'); if (holder.dataset.loaded) { holder.innerHTML = ''; delete holder.dataset.loaded; return; }
  btn.disabled = true; const old = btn.textContent; btn.textContent = 'Loading…';
  try {
    const r = await (await fetch('/api/yt/?q=' + encodeURIComponent(btn.dataset.play))).json();
    if (r.items && r.items.length) {
      holder.innerHTML = '<iframe class="player" src="https://www.youtube-nocookie.com/embed/' + r.items[0].id + '" allow="accelerometer; encrypted-media; picture-in-picture" allowfullscreen title="' + r.items[0].title.replace(/"/g, '') + '"></iframe><p class="small muted">' + r.items[0].title.replace(/</g, '&lt;') + ' · ' + r.items[0].channel.replace(/</g, '&lt;') + '</p>';
      holder.dataset.loaded = 1;
    } else holder.innerHTML = '<p class="small muted">Couldn\'t load a player – use “Open on YouTube”.</p>';
  } catch (e) { holder.innerHTML = '<p class="small muted">Couldn\'t load a player – use “Open on YouTube”.</p>'; }
  btn.disabled = false; btn.textContent = old;
}));

// Breathing guide
const orb = document.getElementById('orb');
if (orb) {
  const patterns = { box: [['Breathe in', 4], ['Hold', 4], ['Breathe out', 4], ['Hold', 4]], '478': [['Breathe in', 4], ['Hold', 7], ['Breathe out', 8]], calm: [['Breathe in', 4], ['Breathe out', 6]] };
  let timer = null, running = false;
  const label = document.getElementById('orbLabel'), count = document.getElementById('orbCount'), btn = document.getElementById('startBreath');
  async function run() {
    const p = patterns[document.getElementById('pattern').value]; let round = 0;
    while (running) { for (const [name, secs] of p) {
        if (!running) break; label.textContent = name;
        orb.style.transitionDuration = secs + 's'; orb.style.transform = name === 'Breathe in' ? 'scale(1.35)' : name === 'Breathe out' ? 'scale(.8)' : orb.style.transform;
        for (let s = secs; s > 0 && running; s--) { count.textContent = s; await new Promise(r => setTimeout(r, 1000)); } }
      round++; document.getElementById('rounds').textContent = round + ' round' + (round > 1 ? 's' : '') + ' completed'; }
  }
  btn.addEventListener('click', () => { running = !running; btn.textContent = running ? 'Stop' : 'Start';
    if (running) run(); else { label.textContent = 'Ready'; count.textContent = ''; orb.style.transform = 'scale(1)'; } });
}


// iPhone/Apple-style emoji: swap emoji characters for bundled Apple emoji images
(() => {
  const base = document.body.dataset.emoji; if (!base) return;
  const RE = /(?:[\u{1F000}-\u{1FAFF}]|[\u2190-\u2BFF]\uFE0F)\uFE0F?(?:\u200D(?:[\u{1F000}-\u{1FAFF}]|[\u2190-\u2BFF])\uFE0F?)*/gu;
  const hex = e => [...e].map(c => c.codePointAt(0).toString(16));
  function img(e) {
    const cps = hex(e), tries = [cps.join('-'), cps.filter(c => c !== 'fe0f').join('-')].filter((v, i, a) => a.indexOf(v) === i);
    const el = document.createElement('img'); el.className = 'emoji'; el.alt = e; el.draggable = false; el.setAttribute('loading', 'lazy');
    let k = 0; el.src = base + tries[0] + '.png';
    el.onerror = () => { k++; if (k < tries.length) el.src = base + tries[k] + '.png'; else el.replaceWith(document.createTextNode(e)); };
    return el;
  }
  function walk(node) {
    const w = document.createTreeWalker(node, NodeFilter.SHOW_TEXT, { acceptNode: n =>
      /^(SCRIPT|STYLE|TEXTAREA|OPTION|TITLE|NOSCRIPT)$/.test(n.parentNode.nodeName) ? NodeFilter.FILTER_REJECT : (RE.lastIndex = 0, RE.test(n.nodeValue) ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT) });
    const nodes = []; while (w.nextNode()) nodes.push(w.currentNode);
    nodes.forEach(n => { const frag = document.createDocumentFragment(); let last = 0; const t = n.nodeValue; RE.lastIndex = 0; let m;
      while ((m = RE.exec(t))) { frag.append(t.slice(last, m.index), img(m[0])); last = m.index + m[0].length; }
      frag.append(t.slice(last)); n.replaceWith(frag); });
  }
  walk(document.body);
  new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(n => { if (n.nodeType === 1 && n.nodeName !== 'IMG') walk(n); }))).observe(document.body, { childList: true, subtree: true });
})();
