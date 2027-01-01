// npm test: semak data, enjin carian dan penyemak petikan
const test = require('node:test'), A = require('node:assert/strict'), fs = require('fs'), path = require('path');
const R = path.join(__dirname, '..'), baca = f => JSON.parse(fs.readFileSync(path.join(R, f)));
const C = require('../js/carian.js'), AI = require('../js/ai.js'), { nilai } = require('./nilai.js');
const T = baca('data/jawapan.json'), K = baca('data/korpus.json'), P = new Map(K.petak.map(p => [p.id, p])), G = ['sm', 'sb', 'sw', 'kj'];
const semua = T.flatMap(t => G.flatMap(g => t.jaw[g].q.map(q => ({ t: t.id, g, ...q }))));
test('setiap topik ada jawapan untuk swasta (3 wilayah) dan Kerajaan', () => {
  for (const t of T) for (const g of G) { A.ok(t.jaw[g].a.length > 20, t.id + ' ' + g); A.ok(t.jaw[g].q.length || t.jaw[g].tiada || t.jaw[g].n, t.id + ' ' + g + ' tiada petikan'); }
});
test('setiap petikan wujud sebiji dalam teks rasmi', () => { for (const q of semua) A.ok(P.get(q.id).teks.includes(q.petik), q.t + ' ' + q.id); });
test('penyemak menolak petikan yang diubah', () => {
  let n = 0;
  for (const q of semua) {
    const k = q.petik.split(' '), m = k.length >> 1;
    for (const u of [[...k.slice(0, m), 'tidak', ...k.slice(m)], [...k.slice(0, m), ...k.slice(m + 1)], k.map(x => x.replace(/\d/, d => (+d + 1) % 10))].map(x => x.join(' '))) {
      if (C.rapi(u) === C.rapi(q.petik) || P.get(q.id).teks.includes(u)) continue;
      n++; A.equal(C.semakPetikan(u, P.get(q.id)), false, q.id + ': ' + u.slice(0, 80));
    }
  }
  A.ok(n > 400, 'hanya ' + n);
});
test('jawapan AI: petikan palsu, petak lain dan nombor asing dikesan', () => {
  const t = T.find(x => x.id === 'notis'), kon = AI.konteks([t], P, K.sumber, 'sm'), q = t.jaw.sm.q[0];
  const buat = x => AI.urai('```json\n' + JSON.stringify({ cukup: true, jawapan: 'Notis 4 minggu.', perkara: [], petikan: [{ id: q.id, teks: q.petik.slice(0, 120) }], tanya: '', ...x }) + '\n```');
  let s = AI.semak(buat({}), P, kon, ''); A.equal(s.ok.length, 1); A.ok(s.lulus); A.deepEqual(s.asing, []);
  s = AI.semak(buat({ petikan: [{ id: q.id, teks: 'The employer shall give twelve weeks notice to every employee.' }] }), P, kon, ''); A.equal(s.lulus, false);
  s = AI.semak(buat({ petikan: [{ id: 'sabah-11', teks: q.petik.slice(0, 120) }] }), P, kon, ''); A.equal(s.lulus, false);
  s = AI.semak(buat({ jawapan: 'Notis 37 minggu.' }), P, kon, ''); A.deepEqual(s.asing, ['37']);
  A.throws(() => AI.urai('Maaf, saya tidak boleh.'));
});
test('carian tidak jatuh bawah paras set pembangunan', () => {
  const r = nilai(baca('ujian/soalan_bina.json').soalan); A.ok(r.hit1 >= 76 && r.hit3 >= 85 && r.tolak >= 13, JSON.stringify({ ...r, salah: 0 }));
});
test('angka larian pertama sepadan dengan fail label', () => {
  const L = baca('ujian/label_bebas.json').filter(x => x.label && x.pertama), U = baca('data/ujian.json').pertama;
  A.equal(L.length, U.n); A.equal(L.filter(x => x.pertama.ok1).length, U.kaedah[0].h1); A.equal(L.filter(x => x.pertama.ok3).length, U.kaedah[0].h3);
});
test('terjemahan Inggeris lengkap dan nombornya sama', () => {
  const E = baca('data/inggeris.json'), nom = s => (String(s || '').replace(/(\d),(?=\d{3})/g, '$1').match(/\d+(?:\.\d+)?/g) || []).sort().join();
  for (const t of T) for (const g of G) { const a = t.jaw[g], b = E.topik[t.id].jaw[g]; A.ok(b.a && b.p.length === a.p.length && !!b.n === !!a.n, t.id + g); A.equal(nom(b.a + b.p.join(' ') + b.n), nom(a.a + a.p.join(' ') + a.n), t.id + g); }
  for (const p of K.petak) A.ok(E.petak[p.id].taj && E.petak[p.id].ruj, p.id);
  for (const k of Object.keys(K.sumber)) A.ok(E.sumber[k].n, k);
});
test('semua teks tetap laman ada versi Inggeris', () => {
  const D = require('../js/bahasa.js'), h = fs.readFileSync(path.join(R, 'index.html'), 'utf8').split('<body>')[1].replace(/<(script|svg)[\s\S]*?<\/\1>/g, '').replace(/<textarea[\s\S]*?<\/textarea>/g, '');
  for (const x of h.split(/<[^>]+>/).map(x => x.trim()).filter(x => x && !['BM', 'English', 'Sabah', 'Sarawak'].includes(x) && !x.startsWith('Memuatkan'))) A.ok(D[x], 'belum diterjemah: ' + x);
});
test('carian Inggeris: paras set pembangunan dan angka larian pertama', () => {
  const r = nilai(baca('ujian/soalan_bina_en.json').soalan, 'en'); A.ok(r.hit1 >= 61 && r.hit3 >= 66 && r.tolak >= 12, JSON.stringify({ ...r, salah: 0 }));
  const L = baca('ujian/label_bebas_en.json'), U = baca('data/ujian.json').inggeris.pertama, d = L.filter(x => x.label);
  A.deepEqual([d.length, d.filter(x => x.pertama.ok1).length, d.filter(x => x.pertama.ok3).length, L.length - d.length, L.filter(x => !x.label && !x.pertama.yakin).length], [U.n, U.h1, U.h3, U.luar.n, U.luar.tolak]);
});
