'use strict';
{
  const $ = s => document.querySelector(s), BHS = { ms: Carian.KUMPULAN, en: Carian.KUMPULAN_EN };
  const el = (t, a = {}, ...anak) => { const e = document.createElement(t); for (const [k, v] of Object.entries(a)) if (v != null) k === 'klik' ? e.addEventListener('click', v) : k in e && k !== 'list' ? e[k] = v : e.setAttribute(k, v); e.append(...anak.filter(x => x != null && x !== '')); return e; };
  const ul = a => a && a.length ? el('ul', {}, ...a.map(x => el('li', {}, x))) : null;
  const simpan = (k, v) => { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch { return null; } };
  let bhs = simpan('hp-bahasa') === 'en' ? 'en' : 'ms', EN = null;
  const L = (ms, en) => bhs === 'en' ? en : ms, G = new Proxy({}, { get: (_, g) => BHS[bhs][g] });
  const taj = t => L(t, 0) ? t.taj : EN.topik[t.id].taj;
  const jwb = (t, g) => L(t, 0) ? t.jaw[g] : { ...EN.topik[t.id].jaw[g], q: t.jaw[g].q, tiada: t.jaw[g].tiada };
  const src = k => L(k, 0) ? S[k] : { ...S[k], ...EN.sumber[k] };
  let T = [], P = new Map(), S = {}, enjin, sample = null, kunci = '', kawal = null;
  const dalamArtifak = !!(self.claude && self.claude.use);
  let kini = { soalan: '', topik: null, r: null };
  const kump = () => $('input[name=kump]:checked').value;
  const setKump = g => { $('#k-' + g).checked = true; simpan('hp-kump', g); };
  const topik = id => T.find(t => t.id === id);

  const CONTOH = { ms: [['Bos tak bayar OT, boleh ke?', 'sm'], ['Kena buang kerja notis 24 jam', 'sm'], ['Cuti isteri bersalin berapa hari?', 'kj'], ['Penjawat awam boleh buat bisnes sampingan?', 'kj'], ['Gaji lewat dua minggu di Kuching', 'sw'], ['Berapa hari MC setahun?', 'sb']],
    en: [['My boss does not pay OT, is that allowed?', 'sm'], ['I was fired with 24 hours’ notice', 'sm'], ['How many days is paternity leave?', 'kj'], ['Can a civil servant run a side business?', 'kj'], ['My salary is two weeks late in Kuching', 'sw'], ['How many MC days a year?', 'sb']] };
  const MULA = { ms: $('#soalan').value, en: 'How long is my notice if I want to quit?' };
  const contoh = () => $('#contoh').replaceChildren(...CONTOH[bhs].map(([s, g]) => el('button', { type: 'button', klik: () => { $('#soalan').value = s; setKump(g); tanya(true); } }, s)));
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6, l = document.createElementNS('http://www.w3.org/2000/svg', 'line'); const r = i % 3 ? 70 : 64; for (const [k, v] of Object.entries({ x1: 146 + r * Math.sin(a), y1: 166 - r * Math.cos(a), x2: 146 + 77 * Math.sin(a), y2: 166 - 77 * Math.cos(a), 'stroke-width': i % 3 ? 3 : 6 })) l.setAttribute(k, v); $('#tanda').append(l); }
  const jam = () => { const d = new Date(), m = d.getMinutes(), h = d.getHours() + m / 60; $('#jm').setAttribute('transform', `rotate(${m * 6} 146 166)`); $('#jj').setAttribute('transform', `rotate(${h * 30} 146 166)`); };
  jam(); setInterval(jam, 20000);

  function petikan(id, teks) {
    const p = P.get(id), s = src(p.s), d = L(p, 0) || EN.petak[id];
    return el('figure', {}, el('figcaption', {}, `${d.ruj}, ${s.n}`, el('small', {}, `${d.taj}. ${s.k}. ${s.t}.`)),
      el('blockquote', { lang: s.b, tabIndex: 0 }, '“' + teks + '”'),
      el('a', { href: p.u || s.u, target: '_blank', rel: 'noopener' }, s.b === 'en' ? L('Buka teks rasmi (Bahasa Inggeris)', 'Open the official text') : L('Buka teks rasmi', 'Open the official text (Malay)')));
  }
  const tajukPetik = q => { const b = new Set(q.map(x => S[P.get(x.id).s].b)); return b.size > 1 ? L('Petikan undang-undang, bahasa asal', 'Quotes in their original language') : b.has('en') ? L('Petikan undang-undang, teks asal Bahasa Inggeris', 'What the law says') : L('Petikan peraturan, teks asal', 'What the rules say, original Malay text'); };

  function papar(t, pilihan = {}) {
    const g = kump(), j = jwb(t, g), lain = g === 'kj' ? 'sm' : 'kj', jl = jwb(t, lain);
    kini.topik = t;
    const teka = kini.r && kini.r.kumpulan;
    const wilayahSama = teka === g || !teka;
    const amaran = wilayahSama ? null : el('div', { className: 'amaran' }, el('span', {}, L(`Soalan anda macam tentang ${G[teka]}, tetapi jawapan ini untuk ${G[g]}.`, `Your question seems to be about ${G[teka]}, but this answer is for ${G[g]}.`)), el('button', { className: 'btn', klik: () => { setKump(teka); papar(t); } }, L('Tukar ke ', 'Switch to ') + G[teka]));
    const hampir = kini.r ? kini.r.hasil.filter(h => h.id !== t.id).slice(0, 2) : [];
    const kiri = el('div', {}, el('p', { className: 'untuk' }, (kini.soalan ? '“' + kini.soalan + '” ' : '') + L('Jawapan untuk ', 'Answer for ') + G[g]),
      el('h2', {}, taj(t)), el('p', { className: 'utamaj' }, j.a), ul(j.p), j.n ? el('p', { className: 'nota' }, L('Nota: ', 'Note: ') + j.n) : null,
      kotakAI([t, ...hampir.map(h => topik(h.id))], g),
      hampir.length ? el('div', { className: 'pilih' }, el('h3', {}, L('Bukan ini yang anda maksudkan?', 'Not what you meant?')), ...hampir.map(h => el('button', { className: 'btn', klik: () => papar(topik(h.id), { fokus: true }) }, taj(topik(h.id))))) : null);
    const kanan = el('div', { className: 'petik' }, el('h3', {}, j.q.length ? tajukPetik(j.q) : L('Tiada peruntukan khusus', 'No specific provision')), ...(j.q.length ? j.q.map(q => petikan(q.id, q.petik)) : [el('p', {}, L('Tiada petikan kerana sumber yang disemak tidak mempunyai peruntukan khusus tentang perkara ini.', 'There is no quote because the sources checked have no specific provision on this.'))]));
    const banding = el('div', { className: 'tanding' }, el('h3', {}, L('Bandingkan swasta dan Kerajaan', 'Compare private and Government')), el('div', { className: 'lajur' }, ...(g === 'kj' ? [['sm', jl], ['kj', j]] : [[g, j], ['kj', jl]]).map(([k, x]) => el('div', {}, el('h4', {}, G[k]), el('p', {}, x.a), k !== g ? el('button', { className: 'btn', klik: () => { setKump(k); papar(t, { fokus: true }); } }, k === 'kj' ? L('Lihat petikan Kerajaan', 'See Government quotes') : L('Lihat petikan swasta', 'See private-sector quotes')) : null))));
    $('#hasil').replaceChildren(...[tawarBahasa(), amaran, el('div', { className: 'jawab' }, kiri, kanan), banding].filter(Boolean));
    if (!pilihan.mula) history.replaceState(null, '', '#' + t.id + '-' + g);
    if (pilihan.fokus) fokus();
  }
  // soalan dalam bahasa lain daripada paparan: tawarkan pertukaran
  function tawarBahasa() {
    const b = kini.soalan && Carian.tekaBahasa(kini.soalan); if (!b || b === bhs) return null;
    return el('div', { className: 'amaran' }, el('span', { lang: b }, b === 'en' ? 'Your question is in English.' : 'Soalan anda dalam Bahasa Melayu.'), el('button', { className: 'btn', lang: b, klik: () => setBahasa(b) }, b === 'en' ? 'Show the answer in English' : 'Papar jawapan dalam BM'));
  }
  function fokus() { const h = $('#hasil'); h.focus({ preventScroll: true }); h.scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion:reduce)').matches ? 'auto' : 'smooth' }); }

  function taPasti(r) {
    const g = kump(), ada = r.hasil.map(h => topik(h.id));
    kini.topik = null; history.replaceState(null, '', location.pathname + location.search);
    $('#hasil').replaceChildren(el('div', {}, tawarBahasa(), el('p', { className: 'untuk' }, `“${kini.soalan}” ${G[g]}`), el('h2', {}, r.luar ? L('Soalan ini mungkin di luar liputan', 'This question may be outside what I cover') : L('Saya tidak pasti topik mana yang anda maksudkan', 'I am not sure which topic you mean')),
      el('p', { className: 'utamaj' }, r.luar ? L('KWSP, PERKESO, pencen, cukai, pekerja gig dan perkara lain di luar undang-undang pekerjaan tidak ada dalam sumber saya.', 'EPF, SOCSO, pensions, tax, gig work and matters outside employment law are not in my sources.') : ada.length ? L('Pilih yang paling dekat, atau tulis semula soalan dengan perkataan lain.', 'Pick the closest one, or ask again in different words.') : L('Tiada satu pun topik yang sepadan. Cuba tulis semula, atau lihat senarai topik di bawah.', 'No topic matches. Try asking again, or see the list of topics below.')),
      el('div', { className: 'pilih' }, ...ada.map(t => el('button', { className: 'btn', klik: () => papar(t, { fokus: true }) }, taj(t)))), ada.length && !r.luar ? kotakAI(ada, g) : null));
  }

  function kotakAI(senarai, g) {
    if (!kini.soalan || (dalamArtifak && !sample)) return null;
    const hasil = el('div', { className: 'hasilai', 'aria-live': 'polite' }), soalan = kini.soalan;
    const jalan = async () => {
      kawal?.abort(); const k = kawal = new AbortController(), b = bhs;
      btn.disabled = true; hasil.replaceChildren(el('p', {}, L('Claude sedang membaca peraturan yang berkaitan…', 'Claude is reading the related rules…')));
      try {
        const kon = AI.konteks(senarai, P, S, g, b === 'en' ? EN : null);
        const teks = sample ? await AI.guna_sample(sample, soalan, g, kon, k.signal, b) : await AI.guna_kunci(kunci, soalan, g, kon, k.signal, b);
        let o; try { o = AI.urai(teks); } catch { throw { kod: 'rosak' }; }
        paparAI(hasil, o, AI.semak(o, P, kon, soalan));
      } catch (e) {
        if (k.signal.aborted) return;
        const kod = e && (e.code || e.kod);
        if (kod === 'not_granted') { sample = null; kotak.remove(); return; }
        const sebab = { rate_limited: L('Had penggunaan Claude sudah dicapai. Cuba lagi sebentar.', 'The Claude usage limit has been reached. Try again shortly.'), rosak: L('Jawapan AI tidak lengkap, jadi ia tidak dipaparkan.', 'The AI answer was incomplete, so it is not shown.'), kunci: L('Kunci API itu tidak diterima.', 'That API key was not accepted.') }[kod] || L('Claude tidak dapat menjawab sekarang.', 'Claude cannot answer right now.');
        hasil.replaceChildren(el('p', { className: 'tolak' }, sebab + L(' Jawapan biasa laman ini masih boleh dipakai.', ' You can still use this site’s built-in answers.')));
      } finally { btn.disabled = false; }
    };
    const btn = el('button', { className: 'btn isi', klik: () => { if (!sample) { kunci = medan.value.trim(); if (!kunci) { medan.focus(); return; } } jalan(); } }, L('Jawab ikut situasi saya dengan AI', 'Answer for my situation with AI'));
    const medan = el('input', { type: 'password', id: 'api-key', autocomplete: 'off', placeholder: 'sk-ant-…', value: kunci });
    const kotak = el('div', { className: 'ai' }, el('h3', {}, L('Situasi anda lebih khusus?', 'Is your situation more specific?')), el('p', {}, L('Claude membaca peraturan yang dijumpai dan menjawab soalan anda sendiri. Setiap petikannya disemak perkataan demi perkataan dengan teks rasmi.', 'Claude reads the rules that were found and answers your own question. Each of its quotes is checked word for word against the official text.')),
      dalamArtifak ? null : el('label', { htmlFor: 'api-key' }, L('Kunci API Claude anda. Ia kekal dalam tab ini dan hanya dihantar ke Anthropic.', 'Your Claude API key. It stays in this tab and is sent only to Anthropic.')), dalamArtifak ? null : medan, btn, hasil);
    return kotak;
  }
  function paparAI(h, o, s) {
    if (!s.lulus) { h.replaceChildren(el('p', { className: 'tolak' }, L('Jawapan AI ditahan kerana tiada satu pun petikannya sepadan dengan teks rasmi. Guna jawapan biasa laman ini.', 'The AI answer was held back because none of its quotes match the official text. Use this site’s built-in answer.'))); return; }
    h.replaceChildren(...[el('h3', {}, o.cukup ? L('Jawapan AI untuk situasi anda', 'AI answer for your situation') : L('Sumber tidak cukup untuk menjawab sepenuhnya', 'The sources are not enough for a full answer')), el('p', {}, o.jawapan), ul(o.perkara),
      ...s.ok.map(q => petikan(q.id, Carian.rapi(q.teks))),
      s.tolak.length ? el('p', { className: 'tolak' }, L(`${s.tolak.length} petikan dibuang kerana tidak sepadan dengan teks rasmi.`, `Quotes removed because they do not match the official text: ${s.tolak.length}.`)) : null,
      s.asing.length ? el('p', { className: 'tolak' }, L(`Semak semula nombor ini: ${s.asing.join(', ')}. Ia tiada dalam sumber atau soalan anda, mungkin hasil kiraan AI.`, `Double-check these numbers: ${s.asing.join(', ')}. They are not in the sources or your question, so the AI may have calculated them.`)) : null,
      o.tanya ? el('p', {}, L('Untuk jawapan lebih tepat, tambah dalam soalan anda: ', 'For a more exact answer, add this to your question: ') + o.tanya) : null,
      el('p', { className: 'nota' }, s.ok.length ? L(`${s.ok.length} petikan disahkan sama dengan teks rasmi. Huraian AI masih boleh silap.`, `Quotes confirmed to match the official text: ${s.ok.length}. The AI’s explanation can still be wrong.`) : L('Huraian AI boleh silap.', 'The AI’s explanation can be wrong.'))].filter(Boolean));
  }

  function tanya(skrol, mula) {
    const s = $('#soalan').value.trim(); if (!s) { $('#soalan').focus(); return; }
    if (!enjin) return;
    kawal?.abort(); const r = enjin.cari(s, 3, bhs); kini = { soalan: s, topik: null, r };
    r.yakin ? papar(topik(r.hasil[0].id), { mula }) : taPasti(r);
    if (skrol) { const j = $('.jam'); j.classList.remove('tebuk'); void j.offsetWidth; j.classList.add('tebuk'); fokus(); }
  }
  $('#borang').addEventListener('submit', e => { e.preventDefault(); tanya(true); });
  $('#soalan').addEventListener('keydown', e => { if (e.key === 'Enter' && !e.shiftKey && !e.isComposing) { e.preventDefault(); tanya(true); } });
  document.querySelectorAll('input[name=kump]').forEach(r => r.addEventListener('change', () => { simpan('hp-kump', r.value); if (kini.topik) papar(kini.topik); else if (kini.r) taPasti(kini.r); }));

  let U = null;
  // teks tetap: BM dibaca daripada HTML sekali, kemudian ditukar ikut bahasa
  const nod = []; { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); while (w.nextNode()) { const x = w.currentNode.data.trim(); if (x && Object.hasOwn(TEKS_EN, x) && !w.currentNode.parentElement.closest('script')) nod.push([w.currentNode, x]); } }
  function tetap() {
    document.documentElement.lang = bhs; document.title = L('Pembantu hak pekerja', TEKS_EN['Pembantu hak pekerja']);
    nod.forEach(([n, x]) => { n.data = L(x, TEKS_EN[x]); });
    $('#soalan').placeholder = L('Contoh: bos tak bayar OT, apa saya boleh buat?', 'Example: my boss does not pay OT, what can I do?');
    for (const b of ['ms', 'en']) $('#b-' + b).setAttribute('aria-pressed', b === bhs);
    contoh();
    $('#senarai').replaceChildren(...[...new Set(T.map(t => t.kat))].map(c => { const ahli = T.filter(t => t.kat === c); return el('div', {}, el('h3', {}, L(c, EN.topik[ahli[0].id].kat)), ...ahli.map(t => el('button', { type: 'button', klik: () => { kini = { soalan: '', topik: null, r: null }; papar(t, { fokus: true }); } }, taj(t)))); }));
    const K = ['Keyword search (BM25)', 'Both combined', 'Meaning-based model (multilingual-e5-small)'], N = ['JPA FAQ, leave (Government)', 'JPA FAQ, unrecorded leave (Government)', 'JPA FAQ, working hours (Government)', 'Law firm FAQ (private)'];
    $('#c-kaedah').replaceChildren(...U.pertama.kaedah.map((x, i) => bar(L(x.n, K[i]), x.h1, U.pertama.n, !i)));
    $('#c-sumber').replaceChildren(...U.pertama.sumber.map((x, i) => bar(L(x.n + (x.k === 'kj' ? ' (Kerajaan)' : ' (swasta)'), N[i]), x.h1, x.jum, true)), bar(L('5 laman berbahasa Inggeris (swasta)', '5 English-language sites (private)'), U.inggeris.pertama.h1, U.inggeris.pertama.n, true));
    $('#s-senarai').replaceChildren(...Object.keys(S).map(src).map(s => el('li', {}, el('a', { href: s.u, target: '_blank', rel: 'noopener' }, s.n), el('small', {}, `${s.k}. ${s.t}.`))));
  }
  function setBahasa(b) {
    if (!EN || b === bhs) return; const lama = bhs; bhs = b; simpan('hp-bahasa', b); kawal?.abort(); tetap();
    if (kini.soalan === MULA[lama] && $('#soalan').value.trim() === MULA[lama]) { $('#soalan').value = MULA[b]; tanya(false, true); } else if (kini.topik) papar(kini.topik, { mula: true }); else if (kini.r) taPasti(kini.r);
  }
  $('#b-ms').addEventListener('click', () => setBahasa('ms')); $('#b-en').addEventListener('click', () => setBahasa('en'));

  const bar = (n, h, j, w) => el('div', {}, el('p', {}, el('span', {}, n), el('b', {}, `${h} / ${j}`)), el('div', { className: 'bar' }, el('i', { className: w ? 'w' : '', style: `width:${h / j * 100}%` })));
  const hash = () => { const m = location.hash.match(/^#(.+)-(sm|sb|sw|kj)$/), t = m && topik(m[1]); if (!t) return false; kini = { soalan: '', topik: null, r: null }; setKump(m[2]); papar(t, { mula: true }); return true; };

  // dalam artifak: kekalkan soalan yang belum dihantar apabila versi baharu dimuatkan
  const hot = self.claude && self.claude.hot; hot?.snapshot?.(() => ({ s: $('#soalan').value })); hot?.ready?.(d => { if (d && typeof d.s === 'string') $('#soalan').value = d.s; });

  (async () => {
    try {
      const ambil = f => fetch(f).then(r => { if (!r.ok) throw new Error(f); return r.json(); });
      const [j, k, u, en] = await Promise.all(['data/jawapan.json', 'data/korpus.json', 'data/ujian.json', 'data/inggeris.json'].map(ambil));
      T = j; P = new Map(k.petak.map(p => [p.id, p])); S = k.sumber; EN = en; U = u; enjin = new Carian.Dwibahasa(T, EN); if (bhs === 'en') { if ($('#soalan').value === MULA.ms) $('#soalan').value = MULA.en; } tetap();
      const g = simpan('hp-kump'); if (g && G[g]) setKump(g);
      if (!hash()) tanya(false, true);
      addEventListener('hashchange', hash);
    } catch (e) { console.error(e); $('#hasil').replaceChildren(el('p', {}, L('Teks undang-undang gagal dimuatkan. Muat semula halaman ini.', 'The legal texts failed to load. Reload this page.'))); return; }
    if (dalamArtifak) { sample = await self.claude.use('sample').catch(() => null); if (sample && kini.soalan) { const y = scrollY; kini.topik ? papar(kini.topik, { mula: true }) : taPasti(kini.r); scrollTo(0, y); } }
  })();
}
