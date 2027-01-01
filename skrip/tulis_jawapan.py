"""Jawapan BM yang ditulis tangan bagi setiap topik dan kumpulan, dengan petikan asal.
Guna: python3 -I skrip/tulis_jawapan.py data/korpus.json data/jawapan.json
Petikan diberi sebagai (petak, mula, tamat) dan dipotong terus daripada korpus, jadi ia tidak boleh tersalah salin."""
import json,sys
KOR,OUT=sys.argv[1:3]
T={k['id']:k['teks'] for k in json.load(open(KOR))['petak']}
TOPIK=[]; RALAT=[]
def pet(q):
    out=[]
    for x in q:
        id,a,b=x; t=T.get(id)
        if t is None: RALAT.append((id,'tiada petak')); continue
        i=t.find(a); j=t.find(b,i+(len(a) if a!=b else 0)) if i>=0 and a!=b else i
        if i<0 or j<0: RALAT.append((id,a if i<0 else b)); continue
        out.append(dict(id=id,petik=t[i:j+len(b)]))
    return out
def J(a,q=(),p=(),n='',tiada=False): return dict(a=a,p=list(p),q=pet(q),n=n,**({'tiada':True} if tiada else {}))
def topik(id,taj,kat,soalan,kata,sm,sb,sw,kj): TOPIK.append(dict(id=id,taj=taj,kat=kat,soalan=soalan,kata=kata,jaw=dict(sm=sm,sb=sb,sw=sw,kj=kj)))
def tiga(a,sm,sb,sw,p=(),n=''): return J(a,sm,p,n),J(a,sb,p,n),J(a,sw,p,n)
def sama_tiada(a,n=''): 
    x=lambda u:J(a.replace('{U}',u),n=n,tiada=True)
    return x('Akta Kerja 1955'),x('Ordinan Buruh Sabah'),x('Ordinan Buruh Sarawak')
H4000='Kadar ini tidak wajib di bawah undang-undang jika gaji anda melebihi RM4,000 sebulan. Semak kontrak anda.'
JPA='Ini peraturan untuk pegawai Persekutuan. Kakitangan negeri, badan berkanun dan pihak berkuasa tempatan perlu semak sama ada majikan mereka sudah menerima pakai pekeliling ini.'
DOM='Pekerja domestik dikecualikan daripada seksyen ini.'

# ================= BERHENTI DAN BUANG KERJA
s=lambda c:[(c,'(2) The length of such notice','five years or more on such date')]
topik('notis','Notis berhenti kerja','Berhenti dan buang kerja',
 ['Berapa lama notis kalau saya nak berhenti kerja?','Nak resign kena bagi notis berapa bulan?','Majikan nak tamatkan kontrak saya, berapa minggu notis?'],
 'notis berhenti resign letak jawatan peletakan penamatan kontrak minggu tempoh',
 *tiga('Ikut tempoh notis yang tertulis dalam kontrak. Kalau kontrak tidak sebut apa-apa, notis minimum ialah 4 minggu (kerja kurang 2 tahun), 6 minggu (2 hingga kurang 5 tahun) atau 8 minggu (5 tahun ke atas).',
  s('ea-12'),s('sabah-11'),s('swk-12'),
  ['Tempoh notis mesti sama untuk majikan dan pekerja.','Mana-mana pihak boleh mengetepikan hak mendapat notis.'],DOM),
 J('Pegawai lantikan tetap perlu beri notis bertulis 30 hari, atau bayar sebulan gaji sebagai ganti notis. Pegawai bukan tetap ikut syarat pelantikan; kalau syarat itu tidak sebut, 30 hari juga.',
  [('p1-54','(a) bagi pegawai yang dilantik secara tetap','ganti notis; dan'),('p1-54','(b) bagi pegawai yang dilantik selain','ganti notis.')],
  ['Hantar notis kepada Ketua Jabatan. Ketua Jabatan mesti keluarkan akuan terima.','Ketua Jabatan boleh pendekkan notis atas sebab tertentu, contohnya masalah kesihatan atau tawaran jawatan awam lain (Peraturan 56).'],
  'Peraturan ini untuk pegawai yang tertakluk kepada P.U. (A) 1/2012. Pegawai kontrak semak surat pelantikan.'))
s=lambda c:[(c,'(1) Either party','unexpired term of such notice.'),(c,'(2) Either party','condition of the contract of service.')]
topik('tanpa-notis','Berhenti serta-merta atau notis 24 jam','Berhenti dan buang kerja',
 ['Boleh tak saya berhenti serta-merta?','Resign 24 jam kena bayar apa?','Kalau tak habiskan notis kena ganti duit ke?'],
 'serta-merta serta merta 24 jam ganti rugi notis pampasan indemniti tanpa notis bayar balik sebulan gaji',
 *tiga('Boleh, dengan membayar pihak lain jumlah gaji bagi tempoh notis yang tidak dipenuhi. Notis juga tidak perlu jika pihak lain sengaja melanggar syarat kontrak.',
  s('ea-13'),s('sabah-12'),s('swk-13'),['Majikan yang tidak bayar gaji mengikut undang-undang disifatkan telah melanggar kontrak.']),
 J('Pegawai tetap boleh ganti notis 30 hari dengan sebulan gaji. Ketua Jabatan juga boleh membenarkan notis dipendekkan atas sebab tertentu.',
  [('p1-54','(a) bagi pegawai yang dilantik secara tetap','ganti notis; dan'),('p1-56','Ketua Jabatan boleh membenarkan','sebab yang berikut:')],
  ['Peletakan jawatan yang sudah berkuat kuasa tidak boleh ditarik balik (Peraturan 55).']))
s=lambda c:[(c,'(1) An employer may, on the grounds of misconduct','period of two weeks.')]
topik('buang-kerja','Dibuang kerja kerana salah laku','Berhenti dan buang kerja',
 ['Boleh ke majikan buang saya terus tanpa siasatan?','Bos pecat saya sebab salah laku, apa prosedurnya?','Apa itu siasatan dalaman atau domestic inquiry?'],
 'buang pecat dipecat salah laku siasatan dalaman domestic inquiry di tatatertib sebab proses prosedur',
 *tiga('Majikan boleh membuang pekerja tanpa notis kerana salah laku, tetapi hanya selepas siasatan yang wajar. Tanpa siasatan, tindakan itu boleh dipertikaikan.',
  s('ea-14'),s('sabah-13'),s('swk-14'),['Selain buang kerja, majikan boleh menurunkan pangkat atau mengenakan hukuman yang lebih ringan.','Gantung kerja tanpa gaji sebagai hukuman tidak boleh melebihi 2 minggu.']),
 J('Pegawai tidak boleh dibuang kerja atau diturunkan pangkat sebelum diberitahu alasannya secara bertulis dan diberi peluang yang munasabah untuk didengar.',
  [('p395-34','tiada seorang pegawai pun boleh dibuang kerja','peluang yang munasabah untuk didengar.')],
  ['Anda ada 21 hari untuk membuat representasi bertulis selepas menerima pertuduhan (Peraturan 37).','Ada pengecualian, contohnya jika pertuduhan jenayah sudah dibuktikan di mahkamah.'],JPA.replace('Ini peraturan','Ini peraturan tatatertib').replace('pekeliling','peraturan')))
ir=[('ira-20','(1) Where a workman','reinstated in his former employment;'),('ira-20','(1A) The Director General shall not entertain','sixty days of the dismissal')]
topik('tak-adil','Rayuan buang kerja tidak adil','Berhenti dan buang kerja',
 ['Saya dibuang kerja tanpa sebab, macam mana nak tuntut?','Berapa lama boleh failkan kes buang kerja tak adil?','Nak minta kerja balik selepas dipecat'],
 'unfair dismissal tidak adil tanpa sebab tuntut rayu rayuan perhubungan perusahaan mahkamah 60 hari kerja semula failkan kes',
 *tiga('Buat representasi bertulis kepada Jabatan Perhubungan Perusahaan dalam tempoh 60 hari dari tarikh dibuang kerja. Lewat daripada itu, kes tidak akan dilayan.',
  ir,ir,ir,['Representasi boleh difailkan di pejabat yang paling dekat dengan tempat kerja anda.','Kalau anda dibuang dengan notis, anda boleh failkan semasa notis masih berjalan, selewat-lewatnya 60 hari selepas notis tamat.','Akta 177 terpakai di Semenanjung, Sabah dan Sarawak.']),
 J('Laluan 60 hari di bawah Akta Perhubungan Perusahaan tidak terpakai kepada pekerja Kerajaan. Perlindungan anda datang daripada peraturan tatatertib: alasan bertulis dan peluang untuk didengar sebelum dibuang kerja.',
  [('ira-52','(1) Parts II, III, IV, V and VI shall not apply','by any statutory authority.'),('p395-34','tiada seorang pegawai pun boleh dibuang kerja','peluang yang munasabah untuk didengar.')],
  n='Cara merayu keputusan tatatertib belum ada dalam sumber laman ini. Rujuk unit sumber manusia atau urus setia lembaga tatatertib anda.'))
s=lambda c:[(c,'(2) For the purposes of an inquiry','half his wages for such period')]
topik('gantung','Digantung atau ditahan kerja','Berhenti dan buang kerja',
 ['Saya kena gantung kerja, dapat gaji tak?','Berapa lama majikan boleh gantung kerja masa siasatan?','Kena tahan kerja sementara siasatan'],
 'gantung digantung penggantungan tahan kerja ditahan suspend suspension separuh gaji siasatan',
 *tiga('Semasa siasatan, majikan boleh menggantung anda paling lama 2 minggu dan mesti membayar sekurang-kurangnya separuh gaji.',
  s('ea-14'),s('sabah-13'),s('swk-14'),['Jika siasatan tidak menemui salah laku, gaji yang ditahan mesti dibayar semula sepenuhnya.']),
 J('Pegawai yang disyaki melakukan kesalahan jenayah atau kesalahan tatatertib serius boleh ditahan kerja sehingga 2 bulan untuk memudahkan siasatan.',
  [('p395-43','Pihak Berkuasa Tatatertib yang berkenaan yang mempunyai bidang kuasa','penyiasatan terhadap pegawai itu.')],
  ['Tahan kerja yang lebih lama boleh dibuat jika prosiding jenayah atau tatatertib sudah dimulakan (Peraturan 44).']))
s=lambda c:[(c,'(1) An employer may, on the grounds of misconduct','after due inquiry')]
topik('tunjuk-sebab','Surat tunjuk sebab dan hukuman','Berhenti dan buang kerja',
 ['Dapat surat tunjuk sebab, berapa hari nak jawab?','Apa hukuman tatatertib yang boleh dikenakan?','Kena warning letter, apa hak saya?'],
 'surat tunjuk sebab show cause amaran warning letter tatatertib hukuman denda representasi jawab hari',
 *tiga('Undang-undang tidak menetapkan berapa hari untuk menjawab surat tunjuk sebab. Yang ditetapkan ialah majikan mesti membuat siasatan yang wajar sebelum menghukum.',
  s('ea-14'),s('sabah-13'),s('swk-14'),['Jawab secara bertulis, ikut tarikh dalam surat, dan simpan salinannya.']),
 J('Anda ada 21 hari dari tarikh dimaklumkan untuk membuat representasi bertulis. Hukuman yang boleh dikenakan ialah amaran, denda, lucut hak emolumen, tangguh pergerakan gaji, turun gaji, turun pangkat atau buang kerja.',
  [('p395-36','memberi pegawai itu peluang untuk membuat representasi bertulis','mengenai fakta itu.'),('p395-38','(a) amaran;','(g) buang kerja.')],
  ['Untuk penamatan perkhidmatan biasa (bukan tatatertib), tempoh tunjuk sebab ialah sekurang-kurangnya 14 hari (P.U. (A) 1/2012, Peraturan 52).']))
s=lambda c:[(c,'(2) An employee shall be deemed','during such absence.')]
topik('ponteng','Tidak hadir kerja tanpa cuti','Berhenti dan buang kerja',
 ['Apa jadi kalau saya ponteng kerja dua hari?','Tak datang kerja tanpa beritahu, boleh kena buang?','Gaji kena potong sebab tak hadir'],
 'ponteng tak datang tidak hadir absent awol tanpa cuti tanpa kebenaran dua hari berturut',
 *tiga('Jika anda tidak hadir lebih daripada 2 hari bekerja berturut-turut tanpa cuti, anda disifatkan melanggar kontrak. Ini tidak terpakai jika anda ada alasan munasabah dan sudah cuba memaklumkan majikan.',
  s('ea-15'),s('sabah-13A'),s('swk-14A')),
 J('Tidak hadir tanpa cuti atau sebab munasabah boleh membawa tindakan tatatertib, dan emolumen untuk tempoh itu terlucut hak jika anda didapati bersalah.',
  [('p395-24','Ketidakhadiran untuk bertugas','tindakan tatatertib.'),('p395-27','pegawai itu tidak berhak kepada apa-apa emolumen','tempoh ketidakhadirannya')]))
RT='https://jtksm.mohr.gov.my/sites/default/files/2023-03/8.%20EMPLOYMENT%20%28TERMINATION%20%26%20LAY%20OFF%20BENEFITS%29%20REGULATIONS%201980.pdf'
rs='Faedah penamatan ditetapkan oleh peraturan berasingan. Di Semenanjung dan Labuan, pekerja yang sudah berkhidmat 12 bulan ke atas layak menerima 10 hari gaji setahun (kurang 2 tahun), 15 hari (2 hingga kurang 5 tahun) atau 20 hari (5 tahun ke atas).'
topik('retrench','Diberhentikan kerana lebihan pekerja','Berhenti dan buang kerja',
 ['Syarikat buang pekerja sebab kurang bisnes, dapat pampasan tak?','Berapa pampasan retrenchment?','Kilang tutup, apa hak saya?'],
 'retrench retrenchment lebihan pekerja pampasan faedah penamatan vss tutup syarikat kilang layoff lay-off pemberhentian',
 J(rs+' Notis penamatan juga wajib.',[('ea-12','(3) Notwithstanding anything contained in subsection (2)','on the business for the purposes of which the employee was employed;')],
   n='Kadar faedah ini ringkasan daripada Peraturan-Peraturan Kerja (Faedah-Faedah Penamatan dan Rentikerja Sentara) 1980, bukan petikan asal. Semak teks penuhnya di laman JTKSM.'),
 J('Apabila perniagaan ditutup atau pekerja menjadi lebihan, notis penamatan tetap wajib. Faedah penamatan pula ditetapkan oleh kaedah-kaedah berasingan di bawah Ordinan, yang belum dimasukkan dalam laman ini.',[('sabah-11','(3) Notwithstanding anything contained in subsection (2)','on the business for the purposes of which the employee was employed;')],n='Untuk kadar faedah, hubungi Jabatan Tenaga Kerja Sabah.'),
 J('Apabila perniagaan ditutup atau pekerja menjadi lebihan, notis penamatan tetap wajib. Faedah penamatan pula ditetapkan oleh kaedah-kaedah berasingan di bawah Ordinan, yang belum dimasukkan dalam laman ini.',[('swk-12','(3) Notwithstanding anything contained in subsection (2)','on the business for the purposes of which the employee was employed;')],n='Untuk kadar faedah, hubungi Jabatan Tenaga Kerja Sarawak.'),
 J('Faedah penamatan dalam Akta Kerja ialah untuk pekerja swasta. Pemansuhan jawatan dalam perkhidmatan awam ada peraturan persaraan sendiri, yang belum ada dalam sumber laman ini.',tiada=True,n='Rujuk unit sumber manusia anda atau Jabatan Perkhidmatan Awam.'))
topik('percubaan','Tempoh percubaan','Berhenti dan buang kerja',
 ['Berapa lama tempoh percubaan?','Masa probation boleh kena buang tanpa notis ke?','Bila saya disahkan jawatan?'],
 'percubaan probation pengesahan sahkan confirm disahkan jawatan tempoh',
 *[J(f'{u} tidak menetapkan tempoh percubaan, jadi lihat kontrak anda. Pekerja dalam percubaan tetap seorang pekerja: notis minimum 4 minggu terpakai jika kontrak tidak menyebut tempoh notis.',[(c,'(a) four weeks’ notice','on the date on which the notice is given;')]) for u,c in (('Akta Kerja 1955','ea-12'),('Ordinan Buruh Sabah','sabah-11'),('Ordinan Buruh Sarawak','swk-12'))],
 J('Setiap pegawai yang dilantik perlu menjalani percubaan antara 6 hingga 24 bulan. Suruhanjaya boleh memendekkannya dalam keadaan khas.',
  [('p1-28','(1) Setiap pegawai yang dilantik','dua puluh empat bulan.')],['Jika perkhidmatan hendak ditamatkan, anda mesti diberi peluang menunjukkan sebab sekurang-kurangnya 14 hari (Peraturan 52).']))
topik('kontrak','Kontrak kerja dan surat tawaran','Kontrak dan perlindungan',
 ['Majikan tak bagi kontrak bertulis, sah ke?','Saya kerja tanpa surat tawaran','Kerja tak ada kontrak masih dilindungi undang-undang?'],
 'kontrak bertulis surat tawaran offer letter tiada kontrak perjanjian pekerja lepas freelance',
 J('Kontrak kerja yang melebihi sebulan mesti dibuat secara bertulis. Kalau tiada kontrak, undang-undang tetap boleh menganggap anda pekerja, contohnya jika majikan mengawal cara dan waktu kerja anda.',
  [('ea-10','(1) A contract of service for a specified period','shall be in writing.'),('ea-101C','(a) where his manner of work','control or direction of another person;')],
  ['Simpan bukti: slip gaji, mesej arahan kerja dan jadual waktu.']),
 *[J(f'Hubungi Jabatan Tenaga Kerja {g} untuk syarat kontrak bertulis. Anda tetap pekerja di bawah Ordinan jika anda sudah membuat kontrak perkhidmatan, tanpa mengira jumlah gaji.',[(c,'1. Any person who has entered','contract of service')],n='Seksyen khusus tentang kontrak bertulis dalam Ordinan belum dimasukkan dalam laman ini.') for g,c in (('Sabah','a1753-J1'),('Sarawak','a1754-J1'))],
 J('Pelantikan pegawai awam dibuat melalui surat pelantikan dan syarat skim perkhidmatan, bukan kontrak Akta Kerja. Sumber laman ini tidak memuatkan syarat surat itu.',tiada=True,n='Rujuk surat pelantikan anda atau unit sumber manusia.'))
topik('siapa','Siapa dilindungi undang-undang kerja','Kontrak dan perlindungan',
 ['Gaji saya lebih RM4000, Akta Kerja masih terpakai?','Adakah Akta Kerja melindungi semua pekerja?','Kakitangan kerajaan ikut Akta Kerja ke?'],
 'dilindungi perlindungan terpakai gaji lebih rm4000 4000 akta kerja semua pekerja skop liputan siapa layak',
 *[J(f'{u} melindungi semua orang yang ada kontrak perkhidmatan. Jika gaji anda melebihi RM4,000 sebulan, hak asas seperti cuti dan notis masih terpakai, tetapi beberapa bayaran tambahan tidak, contohnya kadar lebih masa dan kerja pada hari rehat.',[(c,'1. Any person who has entered','ringgit a month'),(c,'Provision not applicable:',e)],n='Pekerja domestik dikecualikan daripada beberapa seksyen.') for u,c,e in (('Akta Kerja 1955','ea-J1','section 60J'),('Ordinan Buruh Sabah','a1753-J1','Part IVA'),('Ordinan Buruh Sarawak','a1754-J1','section 130O'))],
 J('Cuti, waktu bekerja dan tatatertib pegawai awam diatur oleh pekeliling JPA dan peraturan pegawai awam. Bahagian utama Akta Perhubungan Perusahaan juga tidak terpakai kepada pekerja Kerajaan.',
  [('ira-52','(1) Parts II, III, IV, V and VI shall not apply','by any statutory authority.')],n='Akta Antigangguan Seksual 2022 terpakai kepada semua orang, termasuk pegawai awam.'))
s=lambda c:[(c,'(a) to join a registered trade union;','or otherwise; or')]
topik('kesatuan','Menyertai kesatuan sekerja','Kontrak dan perlindungan',
 ['Boleh ke majikan larang saya masuk union?','Nak join kesatuan sekerja'],
 'kesatuan sekerja union persatuan pekerja larang join masuk',
 *tiga('Majikan tidak boleh menggunakan kontrak untuk menyekat anda menyertai atau bergiat dalam kesatuan sekerja berdaftar.',s('ea-8'),s('sabah-9C'),s('swk-10C')),
 J('Hak berkesatuan pegawai awam diatur oleh Akta Kesatuan Sekerja 1959, yang belum ada dalam sumber laman ini.',tiada=True,n='Rujuk Jabatan Hal Ehwal Kesatuan Sekerja atau CUEPACS.'))
topik('kerja-luar','Kerja sampingan','Kontrak dan perlindungan',
 ['Boleh tak buat part time selain kerja tetap?','Penjawat awam boleh buat bisnes sampingan?','Nak buat Grab lepas waktu kerja'],
 'kerja sampingan part time separuh masa bisnes berniaga perniagaan grab side income pekerjaan luar dua kerja',
 *sama_tiada('{U} tidak melarang kerja sampingan. Semak kontrak anda, kerana banyak majikan memasukkan syarat eksklusif atau konflik kepentingan.'),
 J('Tidak boleh tanpa kebenaran. Anda perlu kebenaran bertulis daripada Ketua Jabatan sebelum berniaga atau mengambil kerja berupah di luar.',
  [('p395-5','(a) mengambil bahagian','firma atau individu persendirian;'),('p395-5','(2) Walau apa pun subperaturan (1)','dinyatakan dalam subperaturan itu')]))
topik('media-sosial','Mengkritik majikan atau Kerajaan secara terbuka','Kontrak dan perlindungan',
 ['Boleh ke penjawat awam kritik kerajaan di Facebook?','Kena tindakan sebab post di media sosial','Boleh viral kan bos di TikTok?'],
 'media sosial facebook tiktok twitter viral kritik komen kenyataan awam pernyataan post hantaran politik',
 *sama_tiada('{U} tidak menyebut tentang hantaran di media sosial. Majikan boleh menganggapnya salah laku jika ia melanggar kontrak atau polisi syarikat, tetapi siasatan yang wajar masih diperlukan sebelum hukuman.'),
 J('Pegawai awam tidak boleh membuat pernyataan awam, termasuk secara bertulis, yang memudaratkan dasar Kerajaan atau memalukan Kerajaan.',
  [('p395-19','(1) Seseorang pegawai tidak boleh, secara lisan','memburukkan nama Kerajaan;')]))
# ================= GAJI
s=lambda c:[(c,'not later than the seventh day','during such wage period')]
topik('gaji-lewat','Gaji lewat atau tidak dibayar','Gaji dan potongan',
 ['Gaji bulan ni belum masuk, bila majikan wajib bayar?','Bos lambat bayar gaji','Majikan tak bayar gaji dua bulan'],
 'gaji lewat lambat tak bayar belum masuk tidak dibayar tertunggak tunggakan bila tarikh gaji hari ketujuh',
 *[J('Gaji mesti dibayar selewat-lewatnya 7 hari selepas tempoh gaji berakhir. Bayaran lebih masa, hari rehat dan hari kelepasan am pula selewat-lewatnya pada akhir tempoh gaji berikutnya.',s(c)+[(d,'(1) An employer shall be deemed to have broken','to pay wages in accordance with')],['Kalau gaji tidak dibayar, majikan disifatkan melanggar kontrak.',f'Buat aduan di {pj}.']) for c,d,pj in (('ea-19','ea-15','Pejabat Tenaga Kerja terdekat'),('a1753-108','sabah-13A','Jabatan Tenaga Kerja Sabah'),('a1754-109','swk-14A','Jabatan Tenaga Kerja Sarawak'))],
 J('Tarikh pembayaran gaji pegawai awam tidak ditetapkan oleh Akta Kerja, dan pekeliling tentang tarikh gaji belum ada dalam sumber laman ini.',tiada=True,n='Jika gaji anda lewat, hubungi unit kewangan atau unit sumber manusia jabatan.'))
g=[('pgm-5','(1) Kadar gaji minimum yang kena dibayar','RM98.08')]
topik('gaji-minimum','Gaji minimum','Gaji dan potongan',
 ['Berapa gaji minimum sekarang?','Gaji saya RM1500 sebulan, sah ke?','Gaji minimum sejam berapa?','Gaji permulaan paling rendah penjawat awam berapa?'],
 'gaji minimum minima paling rendah rm1700 1700 1500 sejam sehari sebulan gaji permulaan terendah gpt',
 *tiga('RM1,700 sebulan, atau RM8.72 sejam. Mulai 1 Ogos 2025 kadar ini terpakai kepada semua majikan, termasuk yang ada kurang daripada 5 pekerja.',g,g,g,
  ['Kadar harian: RM65.38 (6 hari seminggu), RM78.46 (5 hari) atau RM98.08 (4 hari).','Pekerja domestik dikecualikan.'],'Kadar ini boleh disemak semula oleh Kerajaan. Pastikan tiada perintah baharu sebelum membuat tuntutan.'),
 J('Gaji Permulaan Terendah di bawah SSPA ialah RM1,500 sebulan untuk Gred 1. Angka ini gaji pokok dan belum termasuk elaun.',
  [('sspa-43','GPT ditambah baik kepada','Gred 1.')],n='Kadar ini daripada PP 1/2024. Pelarasan selepas itu, jika ada, belum dimasukkan dalam laman ini.'))
s=lambda c:[(c,'(1) No deductions shall be made','otherwise than in accordance with'),(c,'(2) It shall be lawful','by the employer’s mistake;')]
topik('potongan','Potongan gaji','Gaji dan potongan',
 ['Majikan potong gaji sebab barang rosak, boleh ke?','Apa potongan gaji yang dibenarkan?','Gaji kena potong tanpa kebenaran saya'],
 'potong potongan gaji deduct rosak hilang denda lewat pinjaman pendahuluan kebenaran',
 *tiga('Majikan hanya boleh membuat potongan yang dibenarkan undang-undang, contohnya gaji terlebih bayar, ganti notis, pendahuluan gaji dan potongan yang diwajibkan undang-undang lain.',
  s('ea-24'),s('sabah-113'),s('swk-114'),['Potongan lain perlu permintaan bertulis daripada anda, dan sesetengahnya perlu kelulusan Jabatan Tenaga Kerja juga.','Denda atau ganti rugi barang rosak tidak ada dalam senarai potongan yang dibenarkan secara automatik.']),
 J('Emolumen anda boleh dilucuthakkan jika anda didapati bersalah kerana tidak hadir tanpa cuti. Lucut hak emolumen dan denda juga antara hukuman tatatertib.',
  [('p395-27','pegawai itu tidak berhak kepada apa-apa emolumen','tempoh ketidakhadirannya'),('p395-38','(b) denda;','(c) lucut hak emolumen;')],['Anda mesti diberitahu secara bertulis tentang pelucuthakan itu.'],'Potongan lain seperti pinjaman perumahan belum ada dalam sumber laman ini.'))
topik('gaji-akhir','Gaji terakhir selepas berhenti','Gaji dan potongan',
 ['Bila majikan kena bayar gaji terakhir lepas saya resign?','Dah berhenti tapi gaji akhir belum dapat','Baki cuti boleh tukar duit bila berhenti?'],
 'gaji terakhir akhir last selepas berhenti resign baki cuti tukar duit final pay',
 J('Jika kontrak tamat dengan notis biasa, gaji yang tertunggak mesti dibayar selewat-lewatnya pada hari terakhir anda bekerja. Baki cuti tahunan yang layak juga mesti dibayar.',
  [('ea-20','shall be paid to such employee','so terminates.'),('ea-60E','(3A) If the contract of service has been terminated','every day of such leave')],['Baki cuti tidak dibayar jika anda dibuang kerja kerana salah laku.']),
 J('Jika kontrak tamat dengan notis biasa, gaji yang tertunggak mesti dibayar selewat-lewatnya pada hari terakhir anda bekerja.',[('a1753-108A','shall be paid to such employee','so terminates.')]),
 J('Jika kontrak tamat dengan notis biasa, gaji yang tertunggak mesti dibayar pada hari kontrak itu tamat. Jika majikan yang menamatkan dan itu tidak dapat dibuat, pada hari bekerja pertama selepasnya.',[('a1754-109A','(1) The wages, less lawful deductions','is terminated in accordance with'),('a1754-109A','or, if this is not possible','is terminated.')]),
 J('Peraturan pembayaran emolumen terakhir pegawai awam belum ada dalam sumber laman ini.',tiada=True,n='Tanya unit kewangan jabatan, terutama tentang baki cuti dan gaji bagi bulan terakhir.'))
# ================= WAKTU BEKERJA
topik('waktu-kerja','Waktu bekerja dan waktu rehat','Waktu bekerja',
 ['Berapa jam maksimum kerja seminggu?','Saya kerja 10 jam sehari, boleh ke?','Berapa lama waktu rehat masa kerja?','Waktu pejabat penjawat awam pukul berapa?'],
 'jam waktu bekerja sehari seminggu 45 48 maksimum had rehat makan tengah hari pejabat masuk pulang fleksi wbf',
 J('Had biasa ialah 8 jam sehari dan 45 jam seminggu. Anda juga mesti diberi rehat sekurang-kurangnya 30 minit selepas bekerja 5 jam berturut-turut.',
  [('ea-60A','(a) more than five consecutive hours','forty-five hours in one week')],['Dengan kerja lebih masa pun, jumlahnya tidak boleh melebihi 12 jam sehari kecuali dalam kecemasan tertentu.','Waktu kerja dalam sehari, termasuk rehat, tidak boleh direntang melebihi 10 jam.']),
 *[J('Had biasa ialah 8 jam sehari dan 45 jam seminggu (dahulu 48 jam, dipinda mulai 1 Mei 2025). Anda juga mesti diberi rehat sekurang-kurangnya 30 minit selepas bekerja 5 jam berturut-turut.',
  [(a,'(a) more than five consecutive hours','in one day;'),(b,'(b) dalam subseksyen (1)','“forty-five”')],['Dengan kerja lebih masa pun, jumlahnya tidak boleh melebihi 12 jam sehari kecuali dalam kecemasan tertentu.']) for a,b in (('sabah-104a','a1753-104'),('swk-105a','a1754-105'))],
 J('Waktu pejabat ialah 9 jam sehari termasuk rehat. Dengan Waktu Bekerja Fleksi, anda boleh masuk antara 7.30 hingga 9.00 pagi dan pulang antara 4.30 hingga 6.00 petang.',
  [('sr4-4.1.1','waktu pejabat adalah bermula dari pukul 7.30 pagi','4.30 petang.')],['Di Kedah, Kelantan dan Terengganu, hari Khamis ialah 7 jam 30 minit.'],JPA))
topik('syif','Kerja syif','Waktu bekerja',
 ['Kerja syif berapa jam maksimum?','Syif 12 jam sehari sah ke?','Jururawat kerja syif berapa jam seminggu?'],
 'syif shift giliran malam 12 jam bertugas purata',
 J('Pekerja syif boleh bekerja lebih 8 jam sehari, tetapi puratanya tidak boleh melebihi 45 jam seminggu dalam tempoh 3 minggu.',[('ea-60C','the average number of hours worked over any period of three weeks','forty-five per week.')],['Had keseluruhan 12 jam sehari masih terpakai.']),
 *[J('Had 12 jam sehari terpakai, walau apa pun jadual syif, kecuali dalam keadaan kecemasan tertentu. Had purata mingguan juga sudah dipinda daripada 48 kepada 45 jam.',[(a,'no employer shall require any employee','in any one day.')]) for a in ('sabah-104c','swk-105c')],
 J('Syif pegawai awam ialah 45 jam seminggu termasuk rehat, antara 8 hingga 12 jam sehari. Anda mesti diberi 1 hingga 3 hari rehat seminggu.',
  [('sr4-4.4.1','(i) jumlah jam bekerja seminggu','termasuk waktu rehat;'),('sr4-4.4.1','(iv) jumlah jam bekerja sehari','tempoh waktu bekerja tersebut;')],['Jika purata 4 minggu melebihi 45 jam, lebihan itu dikira kerja lebih masa.'],JPA))
ot='Sekurang-kurangnya 1.5 kali kadar gaji sejam anda untuk setiap jam lebih masa pada hari biasa.'
op=['Pada hari rehat, sekurang-kurangnya 2 kali kadar sejam. Pada hari kelepasan am, sekurang-kurangnya 3 kali.','Jumlah jam kerja sehari tidak boleh melebihi 12 jam.']
topik('lebih-masa','Bayaran kerja lebih masa (OT)','Waktu bekerja',
 ['Macam mana kira OT?','Berapa kadar overtime?','Bos suruh kerja lebih masa tapi tak bayar','Siapa layak elaun lebih masa penjawat awam?'],
 'ot overtime lebih masa elaun elm klm kadar kira pengiraan jam pekali tak bayar',
 *tiga(ot,[('ea-60A','(3)(a) For any overtime' if '(3)(a) For any overtime' in T['ea-60A'] else '(3) (a) For any overtime','rate of pay is fixed.')],[('sabah-104b','(6) For any overtime','rate of pay is fixed.')],[('swk-105b','(6) For any overtime','rate of pay is fixed.')],op,H4000),
 J('Elaun Lebih Masa dikira: (gaji pokok x 12) ÷ (313 x 8) x pekali x jumlah jam. Pekali hari bekerja biasa ialah 1⅛ (siang) atau 1¼ (malam).',
  [('sr4-4.3.1b','Gaji Pokok x 12 bulan','313 hari x 8 jam'),('sr4-4.3.1b','1. Kerja Siang','*2 kali')],
  ['Arahan kerja lebih masa mesti bertulis.','Pengurusan Tertinggi, Pengurusan dan Profesional serta beberapa pasukan beruniform tidak layak ELM. Sesetengahnya boleh dapat Cuti Gantian.'],JPA))
topik('hari-rehat','Hari rehat mingguan','Waktu bekerja',
 ['Berapa hari cuti dalam seminggu?','Boleh ke majikan paksa kerja hari Ahad?','Kerja hari rehat dapat bayaran berapa?'],
 'hari rehat off day ahad sabtu mingguan paksa kerja cuti seminggu bayaran rest day',
 *[J('Anda layak sekurang-kurangnya 1 hari rehat penuh setiap minggu, dan secara amnya tidak boleh dipaksa bekerja pada hari itu. Jika bekerja, pekerja bergaji bulanan dapat tambahan setengah hari gaji (kerja separuh hari atau kurang) atau sehari gaji (lebih daripada itu).',
   [(a,'(1) Every employee shall be allowed in each week','determined from time to time by the employer'),(b,'no employee shall be compelled to work on a rest day','two or more shifts'),(c,d,e)],['Pekerja bergaji harian dapat 1 atau 2 hari gaji.','Melebihi waktu biasa: sekurang-kurangnya 2 kali kadar sejam.'],H4000.replace('Kadar ini','Kadar bayaran ini')) for a,b,c,d,e in (('ea-59','ea-60','ea-60','(b) In the case of an employee employed on a monthly or weekly','one day’s wages at the ordinary rate of pay for work done on that day.'),('sabah-104B','sabah-104Ca','sabah-104Cb','(3) An employee','one day’s wages at the ordinary rate of pay for work done on that day.'),('swk-105B','swk-105Ca','swk-105Cb','(3) An employee','one day’s wages at the ordinary rate of pay for work done on that day.'))],
 J('Pegawai waktu pejabat bekerja 5 hari seminggu. Pegawai syif mesti diberi 1 hingga 3 hari rehat seminggu. Kerja yang diarahkan pada hari rehat dikira lebih masa dengan pekali 1¼ (siang) atau 1½ (malam).',
  [('sr4-4.4.1','(vi) pegawai juga hendaklah diberikan','dalam seminggu'),('sr4-4.3.1b','1. Kerja Siang','*2 kali')],n=JPA))
topik('fleksi','Kerja dari rumah dan waktu fleksibel','Waktu bekerja',
 ['Boleh ke saya minta kerja dari rumah?','Nak mohon WFH','Majikan tolak permohonan kerja fleksibel'],
 'wfh kerja dari rumah bdr bekerja dari rumah fleksibel fleksi hibrid remote mohon permohonan aturan kerja',
 *[J('Anda boleh memohon secara bertulis untuk mengubah waktu, hari atau tempat kerja. Majikan mesti menjawab dalam 60 hari, dan jika menolak, mesti beri alasan. Ini hak untuk memohon, bukan hak untuk diluluskan.',[(a,'an employee may apply','in relation to his employment.'),(b,'(2) Upon','approve or refuse the application.')]) for a,b in (('ea-60P','ea-60Q'),('a1753-120A','a1753-120B'),('a1754-121A','a1754-121B'))],
 J('Boleh, dengan permohonan dan kelulusan Ketua Jabatan. Bekerja Dari Rumah boleh dibuat sehari penuh atau separuh hari dan dikira sebagai hadir bertugas.',
  [('sr4-4.1.2','7. BDR memperuntukkan','hadir bertugas.'),('sr4-4.1.2','(iii) membuat permohonan','Ketua Jabatan.')],['Pegawai yang bekerja dari rumah tidak layak Elaun Lebih Masa.'],JPA))
topik('keluar-pejabat','Keluar sekejap waktu kerja','Waktu bekerja',
 ['Boleh keluar pejabat sekejap untuk urusan peribadi?','Nak ambil anak di sekolah masa waktu kerja','Time off waktu pejabat berapa jam?'],
 'keluar pejabat sekejap urusan peribadi persendirian time off time-off meninggalkan pejabat ambil anak sekolah bank',
 *sama_tiada('{U} tidak memberi hak khusus untuk keluar seketika pada waktu kerja. Ia bergantung pada budi bicara majikan atau polisi syarikat.'),
 J('Boleh dengan kelulusan Pegawai Penyelia terlebih dahulu. Hadnya 4 jam sehari atau separuh waktu bekerja sehari, mana yang lebih rendah.',
  [('sr4-4.2.2','d) tempoh maksimum yang dibenarkan','mana yang lebih rendah.')],['Jika melebihi had itu, pegawai perlu menggunakan cuti.','Penyelia boleh meminta anda menggantikan semula tempoh itu.'],JPA))
# ================= CUTI
s=lambda c:[(c,'(a) eight days for every twelve months','five years or more')]
topik('cuti-tahunan','Cuti tahunan atau cuti rehat','Cuti',
 ['Berapa hari cuti tahunan saya layak?','Annual leave berapa hari setahun?','Cuti rehat penjawat awam gred 29 berapa hari?'],
 'cuti tahunan annual leave al cuti rehat berapa hari setahun gred layak',
 *tiga('8 hari setahun (kerja kurang 2 tahun), 12 hari (2 hingga kurang 5 tahun) atau 16 hari (5 tahun ke atas). Ini minimum; kontrak anda boleh beri lebih.',
  s('ea-60E'),s('sabah-104D'),s('swk-105D'),['Cuti tahunan adalah tambahan kepada hari rehat dan hari kelepasan am.','Jika berhenti sebelum cukup setahun, cuti dikira mengikut bulan yang sudah genap.']),
 J('Bagi lantikan pertama mulai 1 Januari 2009: Gred 1 hingga 20 dapat 20 hari, naik kepada 25 hari selepas 10 tahun. Gred 21 ke atas dapat 25 hari.',
  [('sr5-5.1.1','31 - 54 25 hari 25 hari','1 - 20 20 hari 25 hari'),('sr5-5.1.1','(iv) bagi pegawai lantikan pertama','Jadual 3 di atas.')],['Lantikan lebih awal yang menolak opsyen boleh dapat 20 hingga 35 hari.','Kontrak dan sementara: 20 hari (Gred 1 hingga 20) atau 25 hari (Gred 21 ke atas).','Guru yang mengajar, tentera, polis dan penguat kuasa maritim ada peraturan berasingan.'],JPA))
s=lambda c,k:[(c,k,'cease to be entitled thereto')]
def cb(c):
    t=T[c]; a='(2) The employer shall grant' if '(2) The employer shall grant' in t else t[t.find('The employer shall grant and')-4:][:30]
    return [(c,a,'cease to be entitled thereto')]
topik('bawa-cuti','Bawa cuti ke tahun depan atau tukar duit','Cuti',
 ['Cuti tak habis boleh bawa ke tahun depan?','Baki cuti tahunan hangus ke?','Boleh tukar cuti jadi duit?'],
 'bawa hadapan carry forward tahun depan hangus luput baki cuti tak habis tukar duit encash kumpul',
 *tiga('Cuti mesti diambil dalam 12 bulan selepas tahun cuti itu tamat. Selepas itu ia luput, kecuali majikan minta anda tidak mengambilnya dan anda bersetuju secara bertulis; dalam kes itu anda dapat bayaran ganti.',
  cb('ea-60E'),cb('sabah-104D'),cb('swk-105D')),
 J('Jika cuti tidak dapat diambil kerana kepentingan perkhidmatan, baki dua tahun boleh dikumpul ke tahun ketiga. Cuti tahun pertama yang tidak habis akan luput pada akhir tahun ketiga.',
  [('sr5-5.1.6','dibenarkan mengumpul baki cuti','akhir tahun ketiga.')],n=JPA))
s=lambda c,w:[(c,'(i) of fourteen days','five years or more'),w]
topik('cuti-sakit','Cuti sakit (MC)','Cuti',
 ['Berapa hari MC setahun?','Cuti sakit dibayar gaji tak?','Masuk wad dapat cuti berapa hari?','Majikan tak terima MC klinik swasta'],
 'mc cuti sakit medical leave sakit demam klinik swasta wad hospital sijil sakit bayar gaji doktor',
 *tiga('14 hari setahun (kerja kurang 2 tahun), 18 hari (2 hingga kurang 5 tahun) atau 22 hari (5 tahun ke atas), semuanya bergaji. Jika perlu masuk wad, ada 60 hari lagi yang dikira berasingan.',
  s('ea-60F',('ea-60F','(bb) of sixty days','hospitalization is necessary')),s('sabah-104Ea',('sabah-104Eb','(ab) of sixty days','hospitalisation is necessary')),s('swk-105Ea',('swk-105Eb','(ab) of sixty days','hospitalisation is necessary')),
  ['Maklumkan majikan dalam 48 jam dari mula cuti sakit, jika tidak ia boleh dikira ponteng.','Jika majikan ada doktor panel, gunakan doktor itu dahulu kecuali tidak praktikal.']),
 J('Sehingga 180 hari dalam satu tahun kalendar, termasuk sijil sakit swasta. 90 hari pertama diluluskan oleh Ketua Jabatan, selebihnya oleh kuasa melulus yang lebih tinggi.',
  [('sr5-5.4.9','(iii) jumlah cuti sakit','tahun kalendar')],n=JPA))
topik('sakit-panjang','Sakit berpanjangan atau cedera semasa kerja','Cuti',
 ['Cuti sakit dah habis tapi belum sihat, macam mana?','Cedera masa kerja dapat cuti apa?','Sakit kronik cuti panjang'],
 'sakit lama panjang berpanjangan kronik kanser lanjutan cedera kemalangan kerja habis cuti sakit belum sembuh kecederaan',
 *tiga('Undang-undang memberi cuti sakit biasa dan 60 hari untuk kes wad. Selepas itu habis, tiada cuti tambahan yang wajib, jadi bincang dengan majikan. Kemalangan kerja pula dilindungi oleh PERKESO.',
  [('ea-60F','(bb) of sixty days','hospitalization is necessary')],[('sabah-104Eb','(ab) of sixty days','hospitalisation is necessary')],[('swk-105Eb','(ab) of sixty days','hospitalisation is necessary')],n='Faedah PERKESO tidak diliputi laman ini. Rujuk perkeso.gov.my.'),
 J('Selepas 180 hari cuti sakit dan cuti rehat habis, Cuti Sakit Lanjutan boleh diberi dengan perakuan Lembaga Perubatan: sehingga 90 hari separuh gaji setahun, kemudian tanpa gaji. Jika cedera semasa bertugas, ada Cuti Kecederaan bergaji penuh.',
  [('sr5-5.4.8','(iii) Cuti Sakit Lanjutan','tahun kalendar;'),('sr5-5.4.10','sebagai Cuti Sakit tambahan bergaji penuh','tercedera semasa bertugas.')],n=JPA))
topik('bersalin','Cuti bersalin','Cuti',
 ['Cuti bersalin berapa hari?','Elaun bersalin siapa layak?','Maternity leave 98 hari bila boleh mula?','Anak keenam dapat cuti bersalin tak?'],
 'bersalin maternity beranak 98 hari elaun bersalin anak kelahiran pantang mengandung mula',
 J('Sekurang-kurangnya 98 hari berturut-turut bagi setiap kelahiran. Elaun bersalin dibayar jika anda bekerja dengan majikan itu sekurang-kurangnya 90 hari dalam 9 bulan sebelum bersalin, dan masih bekerja dengannya pada bila-bila masa dalam 4 bulan sebelum bersalin.',
  [('ea-37','(ii) “eligible period” means','consecutive days.'),('ea-37','(i) she has been employed by the employer for a period of','four months immediately before her confinement')],['Cuti boleh bermula paling awal 30 hari sebelum tarikh bersalin.','Jika anda sudah ada 5 anak atau lebih yang masih hidup, cuti masih ada tetapi elaun tidak wajib.']),
 *[J('Sekurang-kurangnya 98 hari berturut-turut bagi setiap kelahiran (dahulu 60 hari, dipinda mulai 1 Mei 2025). Elaun bersalin bergantung pada tempoh anda bekerja dengan majikan itu sebelum bersalin.',
  [(a,'“eligible period” means','consecutive days'),(b,'(6) A female employee shall be entitled','nine months immediately before her confinement')],['Cuti boleh bermula paling awal 30 hari sebelum tarikh bersalin.','Jika anda sudah ada 5 anak atau lebih yang masih hidup, elaun tidak wajib.']) for a,b in (('a1753-cb','sabah-83x'),('a1754-cb','swk-84x'))],
 J('Anda boleh pilih antara 60 hingga 98 hari bagi setiap kelahiran, bergaji penuh, dengan jumlah 490 hari sepanjang perkhidmatan.',
  [('sr5-5.4.1','(i) kadar kelayakan Cuti Bersalin bergaji penuh','60 hingga 98 hari bagi setiap kelahiran;')],['Boleh dipendekkan kepada tidak kurang 42 hari dengan pengesahan doktor.','Boleh bermula 14 hari sebelum tarikh dijangka bersalin.','Terpakai kepada pegawai tetap, sementara dan kontrak.'],JPA))
topik('mengandung','Hak pekerja mengandung','Cuti',
 ['Boleh ke majikan buang saya sebab mengandung?','Kena berhenti kerja sebab pregnant','Mengandung boleh balik awal tak?'],
 'mengandung hamil pregnant buang berhenti diskriminasi pulang awal balik awal kandungan',
 *[J('Majikan melakukan kesalahan jika menamatkan pekerja kerana mengandung atau sakit akibat kehamilan. Penamatan hanya dibenarkan atas sebab pelanggaran kontrak, salah laku atau penutupan perniagaan, dan majikan yang perlu membuktikannya.',[(c,'Where a female employee is pregnant','except on the grounds of'),(c,'(2) Where the service of a female employee','rest on the employer.')]) for c in ('ea-41A','a1753-86A','a1754-92B')],
 J('Pegawai yang mengandung 22 minggu ke atas boleh dibenarkan pulang awal satu jam. Suami yang juga pegawai awam dan bekerja berdekatan boleh pulang bersama.',
  [('sr4-4.2.1','(ii) pegawai wanita yang mengandung','menggunakan kemudahan ini;')],['Hantar borang seminggu sebelum kemudahan digunakan.','Perkhidmatan pegawai tidak boleh ditamatkan sesuka hati; lihat topik buang kerja.'],JPA))
s=lambda c:[(c,'a married male employee shall be entitled to a paid paternity leave','each confinement.'),(c,'(a) he has been employed by the same','after the birth.')]
topik('cuti-bapa','Cuti isteri bersalin (paterniti)','Cuti',
 ['Isteri bersalin, suami dapat cuti berapa hari?','Paternity leave berapa hari?','Cuti bapa penjawat awam'],
 'isteri bersalin suami bapa paterniti paternity cuti ayah lelaki 7 hari',
 *tiga('7 hari berturut-turut bergaji bagi setiap kelahiran, sehingga 5 kelahiran. Anda mesti sudah bekerja sekurang-kurangnya 12 bulan dengan majikan itu.',s('ea-60FA'),s('a1753-104EA'),s('a1754-105EA'),['Maklumkan kehamilan kepada majikan 30 hari sebelum jangkaan bersalin, atau secepat mungkin selepas kelahiran.']),
 J('1 hingga 20 hari dalam setahun melalui CTR Kelompok, mengikut kelulusan Ketua Jabatan. Kemudahan ini terhad kepada 5 kali sepanjang perkhidmatan.',
  [('sr5-5.7.1b','(i) Diberikan kepada pegawai lelaki','isterinya bersalin;'),('sr5-5.7.1b','(iv) Dihadkan kepada lima (5) kali','tempoh perkhidmatan;')],['Had 20 hari itu dikongsi dengan CTR lain seperti kematian keluarga, umrah dan menjaga keluarga sakit.','Peraturan CTR Kelompok berkuat kuasa 18 Disember 2026.'],JPA))
topik('kematian','Cuti kematian keluarga','Cuti',
 ['Ayah meninggal, dapat cuti berapa hari?','Ada cuti kematian tak?','Compassionate leave'],
 'kematian meninggal dunia cuti ihsan compassionate bereavement ayah mak ibu bapa adik nenek datuk pengebumian jenazah',
 *sama_tiada('{U} tidak memperuntukkan cuti kematian. Ia bergantung pada kontrak atau polisi syarikat. Jika tiada, anda boleh menggunakan cuti tahunan.'),
 J('1 hingga 20 hari dalam setahun melalui CTR Kelompok, mengikut kelulusan Ketua Jabatan. Ia meliputi pasangan, ibu bapa, ibu bapa mentua, anak, adik-beradik, nenek dan datuk.',
  [('sr5-5.7.1b','(iii) Ahli keluarga terdekat adalah','datuk kepada pegawai;')],['Had 20 hari itu dikongsi dengan CTR lain dalam tahun yang sama.','Peraturan ini berkuat kuasa 18 Disember 2026.'],JPA))
topik('jaga-keluarga','Cuti menjaga keluarga sakit','Cuti',
 ['Mak masuk hospital, ada cuti untuk jaga?','Anak demam, boleh ambil cuti apa?','Cuti separuh gaji untuk jaga suami sakit'],
 'jaga menjaga keluarga sakit anak demam mak ayah hospital cuti separuh gaji ibu bapa pasangan',
 *sama_tiada('{U} tidak memperuntukkan cuti khas untuk menjaga keluarga yang sakit. Pilihan anda ialah cuti tahunan, polisi syarikat, atau memohon aturan kerja fleksibel.'),
 J('Ada dua laluan: CTR Kelompok (sehingga 20 hari setahun, bergantung pada kelulusan) dan Cuti Separuh Gaji, yang layak 30 hari bagi setiap tahun perkhidmatan, maksimum 180 hari sepanjang perkhidmatan.',
  [('sr5-5.1.2','6. Kadar Cuti Separuh Gaji','tempoh Cuti Separuh Gaji.'),('sr5-5.7.1a','Bilangan hari CTR Kelompok adalah maksimum','Ketua Jabatan.')],['Sertakan sijil sakit ahli keluarga daripada doktor berdaftar.'],JPA))
topik('jaga-anak','Cuti menjaga anak','Cuti',
 ['Nak sambung cuti jaga anak lepas bersalin','Cuti tanpa gaji jaga anak berapa lama?','Bapa boleh ambil cuti menjaga anak?'],
 'cuti menjaga anak jaga anak tanpa gaji lepas bersalin sambung lima tahun childcare parental',
 *sama_tiada('{U} tidak memperuntukkan cuti menjaga anak selepas cuti bersalin. Anda boleh memohon cuti tanpa gaji atau aturan kerja fleksibel, tertakluk kepada persetujuan majikan.'),
 J('Ibu boleh ambil sehingga 5 tahun (1,825 hari) tanpa gaji sepanjang perkhidmatan, bersambung daripada cuti bersalin. Ibu atau bapa juga boleh ambil sehingga 1 tahun (365 hari) yang tidak terikat dengan cuti bersalin, sebelum anak berumur 5 tahun.',
  [('sr5-5.2.2','(ii) tempoh keseluruhan kemudahan Cuti Menjaga Anak','tempoh perkhidmatan.'),('sr5-5.2.2','(ii) tempoh dibenarkan terhad','mengikut mana yang terdahulu;')],['Ia meliputi anak kandung, anak angkat, anak pelihara dan anak tiri tanggungan.'],JPA))
topik('haji-umrah','Cuti haji dan umrah','Cuti',
 ['Cuti haji berapa hari?','Nak pergi umrah boleh guna cuti apa?'],
 'haji umrah mekah cuti haji 40 hari',
 *sama_tiada('{U} tidak memperuntukkan cuti haji atau umrah. Semak kontrak atau guna cuti tahunan.'),
 J('Cuti Haji bergaji penuh sehingga 40 hari, sekali sepanjang perkhidmatan, untuk pegawai Islam yang berjawatan tetap. Umrah menggunakan CTR Kelompok, maksimum 20 hari setahun.',
  [('sr5-5.3.1','(ii) Ketua Jabatan boleh meluluskan Cuti Haji','Hari Kelepasan Am.'),('sr5-5.3.1','(iii) Cuti Haji hanya','tempoh perkhidmatan;')],n=JPA))
topik('ctr-lain','Cuti Tanpa Rekod untuk urusan lain','Cuti',
 ['Cuti peperiksaan penjawat awam','Kena hadir mahkamah sebagai saksi, guna cuti apa?','Cuti untuk mengundi'],
 'ctr kelompok tanpa rekod peperiksaan exam mahkamah saksi sapina koperasi musabaqah khidmat masyarakat plkn mengundi pilihan raya hemodialisis dialisis keagamaan perayaan good friday thaipusam lawatan kebudayaan',
 *sama_tiada('{U} tidak memperuntukkan cuti khas untuk peperiksaan, hadir mahkamah atau urusan seumpamanya. Semak kontrak, polisi syarikat atau guna cuti tahunan.'),
 J('CTR Kelompok meliputi 18 jenis urusan, termasuk peperiksaan, hadir mahkamah di luar, aktiviti koperasi, khidmat masyarakat, hari mengundi, hemodialisis, keagamaan dan perayaan. Jumlah semuanya maksimum 20 hari setahun dengan kelulusan Ketua Jabatan.',
  [('sr5-5.7.1c','Jumlah keseluruhan bilangan hari CTR Kelompok','maksimum 20 hari setahun kalendar'),('sr5-5.7.1a','(v) kelulusan permohonan','Ketua Jabatan.')],['Sesetengah urusan ada bilangan hari yang tetap. Semak Lampiran SR.5.7.1(A) untuk urusan anda.'],JPA))
topik('cuti-gantian','Cuti gantian','Cuti',
 ['Kerja hari cuti boleh dapat cuti ganti?','Cuti gantian luput bila?','Majikan bagi replacement leave bukan duit OT'],
 'cuti gantian ganti replacement leave off in lieu time off in lieu cg ganti cuti',
 *[J('Majikan boleh menggantikan sesetengah hari kelepasan am dengan hari lain, biasanya dengan persetujuan anda. Tetapi kerja lebih masa dan kerja pada hari kelepasan ada kadar bayaran yang ditetapkan, dan undang-undang tidak menyebut cuti sebagai pengganti bayaran itu.',q,n=H4000.replace('Kadar ini','Kadar bayaran ini')) for q in ([('ea-60D','by agreement between the employer and an employee any other day','public holidays provided for in paragraph (1)(a)')],[('sabah-103x','any employee may be required by his employer to work on any paid holiday','two days’ wages at the ordinary rate of pay;')],[('swk-104x','any employee may be required by his employer to work on any paid holiday','two days’ wages at the ordinary rate of pay;')])],
 J('9 jam kerja lebih masa bersamaan 1 hari Cuti Gantian, untuk pegawai yang tidak layak bayaran lebih masa. Gunakan dalam 6 bulan dari tarikh diluluskan.',
  [('sr5-5.6.1','(ii) Cuti Gantian yang boleh diluluskan','tahun semasa;')],n=JPA))
topik('cuti-umum','Hari kelepasan am (cuti umum)','Cuti',
 ['Berapa hari cuti umum yang majikan wajib bagi?','Majikan tak bagi cuti Hari Malaysia, boleh ke?','Cuti umum jatuh hari Ahad dapat ganti?'],
 'cuti umum public holiday hari kelepasan am berapa hari wajib merdeka hari malaysia pekerja deepavali raya gantian jatuh ahad',
 J('Sekurang-kurangnya 11 hari setahun yang bergaji. Lima daripadanya wajib: Hari Kebangsaan, Hari Keputeraan YDPA, Hari Keputeraan Raja atau Yang di-Pertua Negeri (atau Hari Wilayah), Hari Pekerja dan Hari Malaysia.',
  [('ea-60D','(a) on eleven of the gazetted public holidays','(v) Malaysia Day;')],['Cuti umum tambahan yang diisytihar di bawah seksyen 8 Akta Hari Kelepasan 1951 juga perlu diberi.','Jika cuti jatuh pada hari rehat, hari bekerja berikutnya menjadi cuti.']),
 J('Sekurang-kurangnya 15 hari setahun yang bergaji (dahulu 14). Lima daripadanya wajib, termasuk Hari Kebangsaan, Hari Pekerja dan Hari Malaysia.',[('a1753-103','(i) dengan menggantikan perkataan “fourteen”','perkataan “five”;'),('a1753-103','“(v) the Malaysia','Day')],['Jika cuti jatuh pada hari rehat, hari bekerja berikutnya menjadi cuti.']),
 J('Sekurang-kurangnya 18 hari setahun yang bergaji (dahulu 16). Enam daripadanya wajib, termasuk Hari Kebangsaan, Hari Pekerja, Hari Malaysia dan Hari Kemerdekaan Sarawak.',[('a1754-104','(i) dengan menggantikan perkataan “sixteen”','perkataan “six”;'),('a1754-104','“(v) the Malaysia Day','the Sarawak Independence Day')],['Jika cuti jatuh pada hari rehat, hari bekerja berikutnya menjadi cuti.']),
 J('Pejabat Kerajaan tutup pada hari kelepasan am yang diwartakan, tetapi senarai dan bilangannya tidak ada dalam sumber laman ini. Jika anda diarah bekerja pada hari itu, pekali lebih masa ialah 1¾ (siang) atau 2 (malam).',
  [('sr4-4.3.1b','1. Kerja Siang','*2 kali')],n=JPA))
s=lambda c:[(c,'(i) in the case of an employee employed on a monthly' if c=='ea-60D' else '(a) in the case of an employee employed on a monthly','two days’ wages at the ordinary rate of pay'),]
topik('kerja-cuti-umum','Bayaran kerja pada cuti umum','Waktu bekerja',
 ['Kerja masa public holiday dapat berapa kali gaji?','Kerja hari raya kena bayar triple ke?','Bayaran kerja cuti umum'],
 'kerja cuti umum public holiday ph triple double pay bayaran raya deepavali krismas kali gaji hari kelepasan',
 *tiga('Anda dapat gaji hari kelepasan itu seperti biasa, tambah 2 hari gaji lagi. Kerja melebihi waktu biasa pada hari itu dibayar sekurang-kurangnya 3 kali kadar sejam.',
  s('ea-60D')+[('ea-60D','not less than three times his hourly rate of pay','not less than three times his hourly rate of pay')],s('sabah-103x')+[('sabah-103x','not less than three times his hourly rate of pay','not less than three times his hourly rate of pay')],s('swk-104x')+[('swk-104x','not less than three times his hourly rate of pay','not less than three times his hourly rate of pay')],n=H4000),
 J('Kerja lebih masa pada hari kelepasan dikira dengan pekali 1¾ (siang) atau 2 (malam). Pegawai syif yang gilirannya jatuh pada hari kelepasan am juga layak bayaran tambahan pada kadar hari kelepasan.',
  [('sr4-4.3.1b','1. Kerja Siang','*2 kali')],n=JPA))
# ================= ADUAN DAN PERLINDUNGAN
tri=[('ags-7','(1) Tribunal hendaklah mempunyai bidang kuasa','oleh mana-mana orang.')]
topik('gangguan-seksual','Gangguan seksual','Aduan dan perlindungan',
 ['Bos sentuh saya, di mana nak buat aduan?','Kena gangguan seksual di tempat kerja','Rakan sekerja hantar mesej lucah'],
 'gangguan seksual sexual harassment sentuh raba lucah gatal tribunal adu aduan mesej',
 *[J(f'Majikan wajib menyiasat aduan gangguan seksual. Jika majikan enggan, anda mesti diberitahu sebabnya dalam 30 hari dan boleh membawa aduan itu ke {pj}. Anda juga boleh terus ke Tribunal Antigangguan Seksual.',[(c,'(1) Upon receipt of a complaint',e)]+tri,['Tribunal boleh memerintahkan pampasan sehingga RM250,000.','Simpan mesej, tarikh, tempat dan nama saksi. Dalam bahaya segera, hubungi 999.']) for c,e,pj in (('ea-81B','prescribed by the Minister.','Jabatan Tenaga Kerja'),('a1753-7R','prescribed by the Minister.','Jabatan Tenaga Kerja Sabah'),('a1754-9B','prescribed by the Minister.','Jabatan Tenaga Kerja Sarawak'))],
 J('Gangguan seksual oleh pegawai awam ialah kesalahan tatatertib, di dalam atau di luar pejabat. Anda boleh mengadu kepada Ketua Jabatan, dan juga terus ke Tribunal Antigangguan Seksual.',
  [('p395-4A','(1) Seseorang pegawai tidak boleh melakukan gangguan seksual','meminta layanan seksual daripada orang itu;')]+tri,['Tribunal boleh memerintahkan pampasan sehingga RM250,000.','Simpan mesej, tarikh, tempat dan nama saksi. Dalam bahaya segera, hubungi 999.']))
topik('diskriminasi','Diskriminasi di tempat kerja','Aduan dan perlindungan',
 ['Majikan layan saya berbeza sebab bangsa','Tak naik gaji sebab perempuan, boleh adu?','Diskriminasi di tempat kerja'],
 'diskriminasi berat sebelah bangsa kaum jantina agama perempuan oku layan berbeza tidak adil',
 *[J(f'{pj} boleh menyiasat dan memutuskan pertikaian tentang diskriminasi dalam pekerjaan, lalu mengeluarkan perintah. Majikan yang ingkar boleh didenda sehingga RM50,000.',[(c,'(1) The Director',e),(c,'(2) An employer who fails','fifty thousand ringgit')],['Seksyen ini untuk orang yang sudah bekerja, bukan untuk temu duga.']) for c,e,pj in (('ea-69F','make an order.','Ketua Pengarah Tenaga Kerja'),('a1753-18A','make an order.','Pengarah Tenaga Kerja Sabah'),('a1754-19A','resolve the matter','Pengarah Tenaga Kerja Sarawak'))],
 J('Saluran aduan diskriminasi untuk pegawai awam belum ada dalam sumber laman ini.',tiada=True,n='Mulakan dengan Ketua Jabatan, unit integriti atau unit sumber manusia anda.'))
s=lambda c,d:[(c,d,'between such employee and his employer;')]
topik('aduan','Cara dan tempat membuat aduan','Aduan dan perlindungan',
 ['Di mana saya boleh buat aduan pasal majikan?','Nak report majikan ke pejabat buruh','Siapa boleh tolong tuntut gaji saya?'],
 'aduan adu report lapor pejabat buruh tenaga kerja jtk jtksm tuntut tuntutan tempat mahkamah buruh',
 *[J(f'Buat aduan di {pj}. Mereka boleh menyiasat pertikaian gaji dan bayaran lain, lalu memerintahkan majikan membayar.',s(c,d),['Bawa kontrak, slip gaji, penyata bank dan rekod waktu kerja.','Untuk buang kerja tidak adil, laluannya ialah Jabatan Perhubungan Perusahaan dan hadnya 60 hari.']) for c,d,pj in (('ea-69','(1) The Director General may inquire','Pejabat Tenaga Kerja terdekat'),('sabah-7A','(1) The Director may inquire','Jabatan Tenaga Kerja Sabah'),('swk-8A','(1) The Director may inquire','Jabatan Tenaga Kerja Sarawak'))],
 J('Pegawai awam biasanya bermula dengan Ketua Jabatan atau unit sumber manusia. Saluran rasmi yang khusus belum ada dalam sumber laman ini.',tiada=True,n='Untuk gangguan seksual, anda boleh terus ke Tribunal Antigangguan Seksual.'))
s=lambda c:[(c,'Any employer who threatens','two years or to both.')]
topik('kerja-paksa','Kerja paksa dan ugutan','Aduan dan perlindungan',
 ['Majikan kurung dan paksa saya kerja','Majikan ugut tak bagi keluar asrama','Apa itu buruh paksa?'],
 'paksa buruh paksa ugut kurung ancam tipu asrama tak bagi keluar forced labour pasport',
 *tiga('Mengugut, menipu atau memaksa pekerja untuk bekerja dan menghalang mereka keluar dari tempat kerja ialah jenayah. Hukumannya denda sehingga RM100,000, penjara sehingga 2 tahun, atau kedua-duanya.',s('ea-90B'),s('a1753-18B'),s('a1754-19B'),['Jika anda dalam bahaya, hubungi 999 segera.']),
 J('Sumber laman ini tidak ada peruntukan buruh paksa yang khusus untuk pegawai awam. Jika anda diugut atau dikurung, itu perkara polis.',tiada=True,n='Dalam bahaya, hubungi 999 segera.'))
if RALAT:
    for r in RALAT: print('RALAT',r)
    sys.exit(1)
json.dump(TOPIK,open(OUT,'w'),ensure_ascii=False,indent=0)
print(len(TOPIK),'topik',sum(len(j['q']) for t in TOPIK for j in t['jaw'].values()),'petikan')
guna={q['id'] for t in TOPIK for j in t['jaw'].values() for q in j['q']}; print('petak tak dipetik:',[k for k in T if k not in guna])
