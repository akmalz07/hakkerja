// Guna: node ujian/nilai.js <fail soalan> [--salah]
const fs = require('fs'), path = require('path'); const R = path.join(__dirname, '..');
const { Enjin, Dwibahasa } = require('../js/carian.js');
const topik = JSON.parse(fs.readFileSync(R + '/data/jawapan.json'));
function nilai(senarai, pil) {
  const e = pil === 'en' ? new Dwibahasa(topik, JSON.parse(fs.readFileSync(R + '/data/inggeris.json'))).en : new Enjin(topik, pil); let n = 0, h1 = 0, h3 = 0, diam = 0, luar = 0, tolak = 0; const salah = [];
  for (const [s, g, t] of senarai) {
    const r = e.cari(s, 3), ids = r.hasil.map(x => x.id), T = Array.isArray(t) ? t : [t];
    if (t === null) { luar++; if (!r.yakin) tolak++; else salah.push(['LUAR', s, ids[0], r.hasil[0].skor.toFixed(1), r.hasil[0].liput.toFixed(2)]); continue; }
    n++; const a = T.includes(ids[0]), b = ids.some(i => T.includes(i)); if (a) h1++; if (b) h3++; if (!r.yakin) diam++;
    if (!a || !r.yakin) salah.push([a ? 'ragu' : b ? 'no2-3' : 'SALAH', s, T.join('|'), '->', ids.join(','), r.hasil[0] ? r.hasil[0].liput.toFixed(2) : '-']);
  }
  return { n, hit1: h1, hit3: h3, ragu: diam, luar, tolak, salah };
}
module.exports = { nilai };
if (require.main === module) {
  const d = JSON.parse(fs.readFileSync(process.argv[2])); const r = nilai(d.soalan, d.bahasa);
  if (process.argv.includes('--salah')) r.salah.forEach(x => console.log(x.join(' | '))); delete r.salah; console.log(r);
}
