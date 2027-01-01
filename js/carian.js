/* Enjin carian: BM25 atas topik, dengan kamus bahasa pasar dan pemotong imbuhan ringkas.
   Jalan dalam pelayar dan Node. Tiada panggilan rangkaian. */
(function (akar, bina) {
  if (typeof module === 'object' && module.exports) module.exports = bina();
  else akar.Carian = bina();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';
  // Kata yang muncul dalam hampir semua soalan dan tidak membantu memilih topik
  const HENTI = new Set(('yang dan di ke dari daripada untuk pada dengan ini itu ada adakah ialah adalah saya aku kami kita anda awak dia mereka beliau ' +
    'boleh bolehkah tidak tak tiada apa apakah bagaimana macam mana bila berapa siapa manakah siapakah bilakah berapakah adakah kenapa mengapa kalau jika sekiranya sebab kerana atau juga lagi sudah dah telah akan nak hendak ingin mahu mau ' +
    'ke tu ni je saja sahaja pun la lah kan ya tuan puan encik cik hak kena dapat bagi beri buat guna sebagai oleh dalam atas semasa masa tempoh ' +
    'the a an of to in is are my i can do does how what when for on if me be it will').split(' '));
  // Bahasa pasar, singkatan dan Inggeris kepada istilah yang dipakai dalam korpus
  const KAMUS = {
    bos: 'majikan', boss: 'majikan', company: 'syarikat', kompeni: 'syarikat', syarikat: 'majikan syarikat', hr: 'majikan',
    resign: 'berhenti notis', quit: 'berhenti', letak: 'berhenti', fire: 'buang', fired: 'buang', pecat: 'buang', dipecat: 'buang', terminate: 'penamatan notis', sack: 'buang', kick: 'buang', singkir: 'buang',
    retrench: 'lebihan pampasan', retrenchment: 'lebihan pampasan', vss: 'lebihan pampasan', layoff: 'lebihan pampasan',
    ot: 'lebih_masa', overtime: 'lebih_masa', elm: 'lebih_masa', klm: 'lebih_masa', lembur: 'lebih_masa',
    mc: 'cuti_sakit', demam: 'sakit', sick: 'sakit', medical: 'sakit', annual: 'cuti_tahunan', al: 'cuti_tahunan', leave: 'cuti', rehat: 'rehat',
    maternity: 'bersalin', beranak: 'bersalin', pantang: 'bersalin', melahirkan: 'bersalin', paternity: 'paterniti', pregnant: 'mengandung', hamil: 'mengandung', kehamilan: 'mengandung',
    bini: 'isteri', wife: 'isteri', laki: 'suami', ayah: 'bapa', abah: 'bapa', mak: 'ibu', emak: 'ibu', mama: 'ibu', baby: 'bayi anak',
    salary: 'gaji', upah: 'gaji', payslip: 'gaji', emolumen: 'gaji', lambat: 'lewat', delay: 'lewat', tertunggak: 'lewat', tunggakan: 'lewat',
    deduct: 'potong', tolak: 'potong', ditolak: 'potong', probation: 'percubaan', confirm: 'pengesahan', sah: 'sah', union: 'kesatuan',
    wfh: 'bekerja_dari_rumah', bdr: 'bekerja_dari_rumah', remote: 'bekerja_dari_rumah', hibrid: 'bekerja_dari_rumah', hybrid: 'bekerja_dari_rumah', shift: 'syif', public: 'umum', holiday: 'kelepasan', ph: 'cuti_umum',
    sexual: 'seksual', harassment: 'gangguan', raba: 'gangguan_seksual', lucah: 'gangguan_seksual', cabul: 'gangguan_seksual', complain: 'aduan', report: 'aduan', lapor: 'aduan', adu: 'aduan', mengadu: 'aduan',
    suspend: 'gantung', ponteng: 'tidak_hadir', absent: 'tidak_hadir', mati: 'kematian', meninggal: 'kematian', wafat: 'kematian', arwah: 'kematian', meninggalnya: 'kematian',
    encash: 'tukar_duit', duit: 'duit', wang: 'duit', hangus: 'luput', lesap: 'luput', burn: 'luput', carry: 'hadapan', forward: 'hadapan', hadapan: 'hadapan',
    parttime: 'sampingan', freelance: 'sampingan kontrak', bisnes: 'perniagaan sampingan', business: 'perniagaan', niaga: 'perniagaan sampingan', berniaga: 'perniagaan sampingan', grab: 'sampingan', fb: 'facebook', ig: 'media_sosial', instagram: 'media_sosial', tiktok: 'media_sosial', facebook: 'media_sosial', twitter: 'media_sosial', viral: 'media_sosial',
    minima: 'minimum', minimal: 'minimum', triple: 'kali_ganda', double: 'kali_ganda', warning: 'amaran', showcause: 'tunjuk_sebab', dibuang: 'buang', union: 'kesatuan', offday: 'hari_rehat', off: 'hari_rehat', cabut: 'berhenti', blah: 'berhenti', lunch: 'rehat', break: 'rehat', wad: 'wad hospital', kanser: 'kronik', strok: 'sakit', jatuh: 'cedera jatuh', tercedera: 'cedera', agen: 'majikan', kutuk: 'kritik', lawak: 'lucah', pegang: 'sentuh', kumpul: 'kumpul hadapan', lepas: 'selepas', ugut: 'paksa', ancam: 'paksa', kurung: 'paksa', berhenti: 'berhenti'
  };
  const FRASA = [
    [/lebih ?masa/g, 'lebih_masa'], [/cuti sakit|sijil sakit/g, 'cuti_sakit sakit'], [/cuti (tahunan|rehat)/g, 'cuti_tahunan'], [/cuti (umum|am)\b|hari kelepasan( am)?|public holiday/g, 'cuti_umum'],
    [/kerja dari rumah|bekerja dari rumah|work from home/g, 'bekerja_dari_rumah'], [/hari rehat( mingguan)?|off ?day|rest day/g, 'hari_rehat'], [/hari raya|deepavali|krismas|tahun baru|hari (pekerja|malaysia|kebangsaan|merdeka|wesak)/g, 'cuti_umum'], [/(gaji|salary)( \w+)? (tak|tidak|belum) (masuk|bayar|dapat)|(tak|tidak|belum) (bayar|dapat|terima) (gaji|salary)/g, 'gaji lewat lewat'], [/(tahun (lepas|lalu)|tahun depan)/g, 'tahun hadapan'],
    [/gangguan seksual/g, 'gangguan_seksual'], [/tunjuk sebab|show ?cause/g, 'tunjuk_sebab'], [/(tak|tidak|x) (datang|hadir|pergi|masuk) ?(kerja|bertugas)?/g, 'tidak_hadir'], [/media sosial|social media/g, 'media_sosial'],
    [/part ?-?time|separuh masa/g, 'sampingan'], [/time ?-?off/g, 'keluar_pejabat'], [/(keluar|meninggalkan|tinggalkan) pejabat/g, 'keluar_pejabat'], [/tukar (jadi |kepada )?(duit|wang)/g, 'tukar_duit'],
    [/24 jam|serta ?-?merta|on the spot/g, 'serta_merta'], [/jaga (anak|baby|bayi)|menjaga anak/g, 'jaga_anak'], [/tak ?adil|tidak adil|unfair/g, 'tidak_adil'], [/tanpa gaji|unpaid/g, 'tanpa_gaji'],
    [/separuh gaji|half pay|\bcsg\b/g, 'separuh_gaji jaga keluarga'], [/(bekerja|kerja) bukan pejabat|\bwbbp\b/g, 'syif syif'], [/cuti tanpa rekod|\bctr\b( kelompok)?/g, 'ctr'], [/isteri (saya )?(bersalin|beranak|melahirkan)|bini beranak/g, 'isteri_bersalin paterniti'], [/cuti menjaga anak/g, 'jaga_anak'], [/cuti bersalin|maternity leave/g, 'cuti_bersalin bersalin'], [/cuti (ganti|gantian)\b|replacement leave|ganti cuti/g, 'cuti_gantian'],
    [/kerja paksa|buruh paksa|forced labou?r/g, 'paksa buruh_paksa'], [/public service|penjawat awam|kakitangan (kerajaan|awam)|pegawai (awam|kerajaan)/g, ' ']
  ];
  const AWAL = ['memper', 'diper', 'menge', 'penge', 'meng', 'meny', 'peng', 'peny', 'mem', 'men', 'pem', 'pen', 'ber', 'ter', 'per', 'me', 'di', 'pe', 'ke', 'se'];
  const AKHIR = ['kannya', 'annya', 'nya', 'kan', 'lah', 'kah', 'an', 'ku', 'mu', 'i'];
  function akarKata(k) {
    if (k.length <= 4 || k.includes('_') || /\d/.test(k)) return k;
    let w = k;
    for (const s of AKHIR) if (w.endsWith(s) && w.length - s.length >= 4) { w = w.slice(0, -s.length); break; }
    // bunyi sengau: memotong -> potong, menuntut -> tuntut, menyambung -> sambung
    const sengau = [['memper', ''], ['mem', 'p'], ['pem', 'p'], ['meny', 's'], ['peny', 's'], ['men', 't'], ['pen', 't']];
    for (const [p, g] of sengau) if (g && w.startsWith(p) && /[aeiou]/.test(w[p.length] || '') && w.length - p.length >= 4) return g + w.slice(p.length);
    for (const p of AWAL) if (w.startsWith(p) && w.length - p.length >= 4) { w = w.slice(p.length); break; }
    return w;
  }
  function tokenMS(teks, kembang = true) {
    let t = (' ' + String(teks).toLowerCase() + ' ').replace(/[’'`]/g, '').replace(/rm\s?(\d)[, ]?(\d{3})/g, 'rm$1$2').replace(/(\d),(\d{3})/g, '$1$2').replace(/-/g, ' ');
    for (const [p, g] of FRASA) t = t.replace(p, ' ' + g + ' ');
    const out = [];
    for (const w of t.split(/[^a-z0-9_]+/)) {
      if (!w || w.length < 2) continue;
      const g = kembang && Object.prototype.hasOwnProperty.call(KAMUS, w) ? KAMUS[w].split(' ') : [w];
      for (const x of g) if (!HENTI.has(x)) out.push(akarKata(x));
    }
    return out;
  }
  /* Bahasa Inggeris: senarai kata, frasa dan pemotong akhiran sendiri */
  const HENTI_EN = new Set(('a an the i me my we our us you your he she it its they them their is are was were be been being am do does did doing have has had having can could may might must shall should will would ' +
    'of to in on at for from by with about as into if or and but not no so than then that this these those there here what when where which who whom whose why how any some all each every other such only own same too very just also ' +
    'get gets got give gives given take takes taken make makes made want wants need needs let lets per much many long tell told say says said put go goes going use used still now please help know ask asked employee employees employer employers worker workers staff company boss malaysia malaysian act employment 1955 during happen happens eligible qualify requirements rules according legal legally law laws right rights allowed entitled').split(' '));
  const KAMUS_EN = {
    fire: 'dismiss', fired: 'dismiss', firing: 'dismiss', sack: 'dismiss', sacked: 'dismiss', axed: 'dismiss', dismissed: 'dismiss', dismissal: 'dismiss', quit: 'resign', quitting: 'resign', resignation: 'resign', wage: 'salary', wages: 'salary', paycheck: 'salary', remuneration: 'salary', emoluments: 'salary', ot: 'overtime',
    laid: 'retrench', layoff: 'retrench', layoffs: 'retrench', redundancy: 'retrench', redundant: 'retrench', retrenchment: 'retrench', severance: 'retrench', vacation: 'annual_leave', al: 'annual_leave', mc: 'sick_leave', sick: 'sick', ill: 'sick', unwell: 'sick', hospitalisation: 'hospital', hospitalization: 'hospital', hospitalised: 'hospital', hospitalized: 'hospital', ward: 'hospital', warded: 'hospital',
    pregnancy: 'pregnant', expecting: 'pregnant', haj: 'hajj', wfh: 'work_from_home', remote: 'work_from_home', remotely: 'work_from_home', hybrid: 'work_from_home', flexi: 'flexible', phs: 'public_holiday', holidays: 'public_holiday', unions: 'union', dad: 'father', mum: 'mother', mom: 'mother', baby: 'child', kid: 'child', kids: 'child', children: 'child', son: 'child', daughter: 'child', died: 'death', dies: 'death', dead: 'death', deceased: 'death', funeral: 'death', bereavement: 'death', harassed: 'harassment', harass: 'harassment', harassing: 'harassment', groped: 'harassment', molested: 'harassment',
    complain: 'complaint', complaints: 'complaint', report: 'complaint', lodge: 'complaint', discriminate: 'discrimination', discriminated: 'discrimination', racist: 'discrimination', sexist: 'discrimination', suspended: 'suspend', suspension: 'suspend', absence: 'absent', absenteeism: 'absent', awol: 'absent', probationary: 'probation', probationer: 'probation', probationers: 'probation', oil: 'replacement_leave', contractor: 'contract', dispute: 'complaint', limitation: 'unfair days',  deductions: 'deduct', deduction: 'deduct', deducted: 'deduct', expire: 'forward', expires: 'forward', encash: 'encash', encashment: 'encash', cash: 'encash', threatens: 'threat', threatened: 'threat', threaten: 'threat', forced: 'force', forces: 'force', unjust: 'unfair', wrongful: 'unfair', wrongfully: 'unfair', unfairly: 'unfair', moonlight: 'side_job', moonlighting: 'side_job', freelance: 'side_job', sideline: 'side_job', rm: '', labor: 'labour', nights: 'night'
  };
  const FRASA_EN = [[/\bwork(ing)? (on |during )?(a |the )?public holidays?\b/g, ' work_ph public_holiday '], [/\b(annual|vacation|paid) leave\b|\bleave entitlement\b/g, ' annual_leave '], [/\b(sick|medical) leave\b|\bmedical certificates?\b|\bsick days?\b/g, ' sick_leave sick '], [/\b(public|gazetted|national) holidays?\b|\bhari raya\b|\b(christmas|deepavali|chinese new year|labour day|workers day|malaysia day|merdeka)\b/g, ' public_holiday '], [/\brest days?\b|\boff ?days?\b|\bdays? off\b|\bweekly holiday\b/g, ' rest_day '],
    [/\b(work|works|working) from home\b/g, ' work_from_home '], [/\b(working|work) (hours?|hrs)\b|\bhours? (of|i) work\b/g, ' working_hours '], [/\bover ?time\b|\bextra hours?\b/g, ' overtime '], [/\b(let go|terminated?|termination)\b/g, ' terminate '], [/\b(part[ -]?time|side (job|business|hustle|income)|second job|outside (job|work|employment))\b/g, ' side_job '], [/\b(replacement leave|time off in lieu|off in lieu|leave in lieu|replacement day)\b/g, ' replacement_leave '],
    [/\b(carry|carried|bring|roll) (forward|over)\b/g, ' forward '], [/\b(pay|payment|salary|wages?) in lieu\b/g, ' in_lieu '], [/\bshow[ -]?cause\b/g, ' show_cause '], [/\bforced labou?r\b/g, ' force forced_labour '], [/\bminimum (wages?|salary|pay)\b/g, ' minimum_wage '], [/\b(maternity) leave\b/g, ' maternity '], [/\bpaternity leave\b/g, ' paternity '], [/\b(civil|public) (servants?|service|officers?|sector)\b|\bgovernment (staff|employees?|servants?|officers?)\b|\bprivate sector\b/g, ' '],
    [/\b(did ?nt|not|dont|havent|hasnt|without|never) (being )?(get |been |received? |got )?(paid|pay|paying)\b|\bunpaid (salary|wages?)\b|\b(pays?|paid) (me )?late\b|\blate (pay|payment|salary|wages?)\b/g, ' late_pay salary '], [/\b(salary|wages?) (are|is|was|were) (unpaid|not paid|late)\b/g, ' late_pay salary '], [/\blegal action\b/g, ' complaint claim '], [/\b(unpaid|no[ -]pay) leave\b/g, ' unpaid_leave '], [/\b(last|final) (pay|salary|wages?|paycheck|month)\b/g, ' final_pay salary '], [/\bnotice period\b/g, ' notice ']];
  const akarEN = k => k.length <= 3 || k.includes('_') || /\d/.test(k) ? k : k.replace(/(sses)$/, 'ss').replace(/ies$/, 'y').replace(/([^s])s$/, '$1').replace(/(ations?|ing|ed|ment)$/, m => k.length - m.length >= 4 ? '' : m).replace(/e$/, '');
  function tokenEN(teks) {
    let t = (' ' + String(teks).toLowerCase() + ' ').replace(/[’'`]/g, '').replace(/rm\s?(\d)[, ]?(\d{3})/g, 'rm$1$2').replace(/(\d),(\d{3})/g, '$1$2');
    for (const [p, g] of FRASA_EN) t = t.replace(p, g);
    const out = [];
    for (const w of t.split(/[^a-z0-9_]+/)) { if (w.length < 2) continue; const x = Object.prototype.hasOwnProperty.call(KAMUS_EN, w) ? KAMUS_EN[w] : w; for (const y of x.split(' ')) if (y && !HENTI_EN.has(y)) out.push(akarEN(y)); }
    return out;
  }
  const CIRI_EN = /\b(the|my|is|are|i|can|how|what|when|do|does|if|for|of|to|an|much|many|have|get|will|who|where|should|im|not|days|leave|pay|work|boss fired|without|and)\b/g;
  const CIRI_MS = /\b(saya|boleh|berapa|apa|tak|tidak|kalau|macam|mana|bila|nak|dapat|kena|yang|untuk|hari|cuti|kerja|gaji|adakah|siapa|bagaimana|sebab|dan|ke|bos|majikan|aku|di|dengan|lepas|tahun|bulan|ada|sakit)\b/g;
  const kiraCiri = (s, r) => (String(s).toLowerCase().match(r) || []).length;
  const tekaBahasa = s => { const e = kiraCiri(s, CIRI_EN), m = kiraCiri(s, CIRI_MS); return e === m ? null : e > m ? 'en' : 'ms'; };
  const KUMPULAN_EN = { sm: 'Private sector, Peninsular Malaysia and Labuan', sb: 'Private sector, Sabah', sw: 'Private sector, Sarawak', kj: 'Government' };
  const KUMPULAN = { sm: 'Swasta, Semenanjung dan Labuan', sb: 'Swasta, Sabah', sw: 'Swasta, Sarawak', kj: 'Kerajaan' };
  function tekaKumpulan(s) {
    const t = ' ' + s.toLowerCase() + ' ';
    if (/penjawat awam|(kakitangan|pegawai|pekerja|sektor|staf|kerja) (kerajaan|awam)|\bgred \d|\bctr\b|ketua jabatan|perkhidmatan awam|\bjpa\b|\bcikgu\b|\bguru\b|civil servants?|public (servants?|officers?|service)|government (staff|employees?|officers?|servants?|workers?)|work for the government/.test(t)) return 'kj';
    if (/\bsabah\b|kota kinabalu|sandakan|tawau/.test(t)) return 'sb';
    if (/\bsarawak\b|kuching|\bmiri\b|\bsibu\b|bintulu/.test(t)) return 'sw';
    return null;
  }
  const LUAR = /\b(kwsp|epf|perkeso|socso|sip|pencen|bersara|persaraan|cukai|lhdn|pcb|permit kerja|visa|sewa|saman trafik|cerai|harta|pinjaman rumah|scam|p-?hailing|gig|pension|retirement|income tax|work permit|tenant|divorce|driving licence|house loan)\b/;
  class Enjin {
    constructor(topik, pil = {}) {
      const token = this.token = pil.bahasa === 'en' ? tokenEN : tokenMS;
      this.topik = topik; this.k1 = pil.k1 ?? 1.2; this.b = pil.b ?? 0.5; this.had = pil.had ?? 0.3; this.hadSkor = pil.hadSkor ?? 5; this.asing = pil.asing ?? 1; this.hadTinggi = pil.hadTinggi ?? 9; this.berat = pil.berat ?? { taj: 4, soalan: 2, kata: 2, jaw: 0.2 };
      this.dok = topik.map(t => {
        const beg = new Map(); let n = 0;
        const tambah = (s, w) => { for (const x of token(s)) { beg.set(x, (beg.get(x) || 0) + w); n += w; } };
        tambah(t.taj, this.berat.taj); t.soalan.forEach(s => tambah(s, this.berat.soalan)); tambah(t.kata, this.berat.kata);
        for (const g of ['sm', 'kj']) { const j = t.jaw[g]; if (j && !j.tiada) tambah(j.a + ' ' + j.p.join(' '), this.berat.jaw); }
        return { beg, n };
      });
      this.purata = this.dok.reduce((a, d) => a + d.n, 0) / this.dok.length;
      this.df = new Map();
      for (const d of this.dok) for (const k of d.beg.keys()) this.df.set(k, (this.df.get(k) || 0) + 1);
    }
    idf(k) { const n = this.df.get(k) || 0; return Math.log(1 + (this.dok.length - n + 0.5) / (n + 0.5)); }
    cari(soalan, k = 3) {
      const q = [...new Set(this.token(soalan))];
      // kata yang tiada langsung dalam korpus dikira ringan supaya nama dan butiran cerita tidak menjatuhkan keyakinan
      const jumlah = q.reduce((a, t) => a + (this.df.has(t) ? this.idf(t) : this.asing), 0) || 1;
      const skor = this.dok.map((d, i) => {
        let s = 0, liput = 0;
        for (const t of q) { const f = d.beg.get(t); if (!f) continue; const w = this.idf(t); s += w * f * (this.k1 + 1) / (f + this.k1 * (1 - this.b + this.b * d.n / this.purata)); if (f >= 1) liput += w; }
        return { i, id: this.topik[i].id, skor: s, liput: liput / jumlah };
      }).sort((a, b) => b.skor - a.skor);
      const atas = skor[0];
      const luar = LUAR.test(soalan.toLowerCase());
      return { hasil: skor.slice(0, k).filter(x => x.skor > 0), yakin: !luar && !!atas && ((atas.skor > this.hadSkor && atas.liput >= this.had) || atas.skor > this.hadTinggi), luar, kumpulan: tekaKumpulan(soalan), token: q };
    }
  }
  /* Pilih indeks ikut bahasa soalan, bukan ikut bahasa paparan. topikEN ialah inggeris.json, disusun sama seperti topik BM. */
  class Dwibahasa {
    constructor(topik, en) {
      this.ms = new Enjin(topik);
      this.en = new Enjin(topik.map(t => ({ id: t.id, ...en.topik[t.id], jaw: Object.fromEntries(Object.entries(en.topik[t.id].jaw).map(([g, j]) => [g, { ...j, tiada: t.jaw[g].tiada }])) })), { bahasa: 'en' });
    }
    cari(s, k = 3, lalai = 'ms') {
      const t = tekaBahasa(s), b = t || lalai, r = { ...this[b].cari(s, k), bahasa: b };
      if (t || r.yakin) return r;
      const c = b === 'ms' ? 'en' : 'ms', r2 = this[c].cari(s, k); return r2.yakin ? { ...r2, bahasa: c } : r; // bahasa tidak jelas: cuba kedua-duanya
    }
  }
  /* Penyemak petikan: petikan mesti wujud sebiji dalam petak korpus yang dinyatakan */
  const rapi = s => String(s).replace(/[“”"]/g, '"').replace(/[‘’`]/g, "'").replace(/[–—]/g, '-').replace(/\s+/g, ' ').trim().replace(/^["'.… ]+|["'.…, ;:]+$/g, '');
  function semakPetikan(petikan, petak) {
    const p = rapi(petikan), t = rapi(petak && petak.teks || '');
    return p.length >= 8 && t.includes(p);
  }
  return { Enjin, Dwibahasa, token: tokenMS, tokenEN, tekaBahasa, KUMPULAN_EN, akarKata, tekaKumpulan, semakPetikan, rapi, KUMPULAN };
});
