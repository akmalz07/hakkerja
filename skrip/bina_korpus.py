"""Bina data/korpus.json daripada teks rasmi yang dimuat turun (pdftotext -layout).
Guna: python3 -I skrip/bina_korpus.py <folder teks> <sec.json> <fail keluar>
Setiap petikan dipotong mengikut perkataan mula dan tamat dalam teks asal. Jika tidak jumpa, binaan gagal."""
import re,json,sys
SRC,SEC,OUT=sys.argv[1:4]
S=json.load(open(SEC))
JARAK={ # huruf berjarak daripada PDF
'F o r t h e p u r p o s e s o f t h i s s e c t i o n , s e c t i o n 6 0 ,':'For the purposes of this section, section 60,',
'T h e e m p l o y e r s h a l l i n f o r m t h e ':'The employer shall inform the ',
}
def norm(t):
    for h in [r'\b\d+ Laws of Malaysia (?:SABAH CAP\. ?67|SARAWAK CAP\. ?76|A(?:CT|ct) A?\d+)',r'\b\d+ Undang-Undang Malaysia (?:P\.U\. \(A\) 395/1993|Akta A?\d+)',
              r'Peraturan-Peraturan Pegawai Awam \d+ \(Kelakuan dan Tatatertib\)',r'(?<=[a-z,;]) \d+ P\.U\. \(A\) 1(?= )']:
        t=re.sub(h,' ',t)
    for a,b in JARAK.items(): t=t.replace(a,b)
    t=t.replace('undangundang','undang-undang').replace('dikehendakimengambil','dikehendaki mengambil')
    t=re.sub(r'\*NOTE—.*?(?= \((?:\d|[a-z]{1,2})\) )','',t).replace('*','')
    t=re.sub(r'(\w- )(?=undang |apa |Peraturan )',lambda m:m[1].strip(),t)
    t=re.sub(r'\b(\d{2,3}) ?([a-z]{1,2})(?=[.(, ]|$)',lambda m:m[1]+m[2].upper() if m[2] not in('of','or','to','in','is','by','as','an','at','if','it','be','no','do','on','ke','di','x') else m[0],t)
    t=re.sub(r'\((\d) ?([a-z])\)',lambda m:f'({m[1]}{m[2].upper()})',t)
    return re.sub(r'\s+',' ',t).strip()
def sec(l,n):
    L=[s for s in S[l] if s['no'].upper()==n.upper()]; assert L,(l,n)
    return norm(max(L,key=lambda s:len(s['text']))['text'])
def potong(t,a,b,kata=''):
    i=t.find(a); assert i>=0,('mula',kata,a)
    j=t.find(b,i); assert j>=0,('tamat',kata,b)
    return t[i:j+len(b)]
def pindaan(f,no,a,b):
    """teks yang dimasukkan oleh akta pindaan: buang lajur nota birai di kiri"""
    L=open(f'{SRC}/{f}.txt').read().replace('\f','\n').split('\n')
    pat=re.compile(rf'(?<![\d(]){no[:-1] if no[-1].isalpha() and not no[-2:].isalpha() else no[:len(no.rstrip("abcdefghijklmnopqrstuvwxyz"))]} ?{" ?".join(no[len(no.rstrip("abcdefghijklmnopqrstuvwxyz")):])} ?\. ')
    k=[i for i,l in enumerate(L) if pat.search(l) and not re.search('eksyen|section',l[:pat.search(l).start()])]; assert k,(f,no)
    i=k[-1] if len(k)==1 else k[0]; c=pat.search(L[i]).start(); out=[L[i][c:]]; birai=True; dahkosong=0
    for l in L[i+1:i+75]:
        if not l.strip():
            dahkosong+=1; continue
        if re.search(r'Labour Ordinance of|Laws of Malaysia|Undang-Undang Malaysia|Ordinan Buruh \w+ \(Pindaan\)',l) and re.search(r'\d',l): continue
        ind=len(l)-len(l.lstrip())
        if birai and ind<c-4:
            m=re.match(r'\s*\S.*?\s{2,}(?=\S)',l); m2=l[max(0,c-4):]
            if m and m.end()>=c-6: l=l[m.end():]
            elif len(l.rstrip())>c+8 : l=re.sub(r'^\S*\s','',m2) if not m2.startswith(' ') else m2
            else: continue
        elif dahkosong: birai=False
        out.append(l)
    return potong(norm(' '.join(out)),a,b,(f,no))
A='https://lom.agc.gov.my/ilims/upload/portal/akta/'
SUMBER={
'ea':dict(n='Akta Kerja 1955',k='Akta 265',t='Cetakan semula setakat 1 Ogos 2023',b='en',u=A+'outputaktap/1744567_BI/Reprint%20Act%20265%20%28Final%29.pdf'),
'sabah':dict(n='Ordinan Buruh Sabah',k='Bab 67',t='Teks setakat 1 Oktober 2023',b='en',u=A+'outputaktap/1859381_BI/Labour%20Ordinance%20of%20Sabah%20-%20Final%20%2831.10.2023%29.pdf'),
'a1753':dict(n='Akta Ordinan Buruh Sabah (Pindaan) 2025',k='Akta A1753',t='Berkuat kuasa 1 Mei 2025',b='en',u=A+'outputaktap/2759697_BM/Akta%20A1753%20Akta%20Ordinan%20Buruh%20Sabah%20%28Pindaan%29%202025.pdf'),
'swk':dict(n='Ordinan Buruh Sarawak',k='Bab 76',t='Teks setakat 1 Oktober 2024',b='en',u=A+'outputaktap/2162184_BI/Labour%20Ord.%20%5BSarawak%20Cap.76%5D%20as%20at%201%20Oct%202024%20Online%20Final.pdf'),
'a1754':dict(n='Akta Ordinan Buruh Sarawak (Pindaan) 2025',k='Akta A1754',t='Berkuat kuasa 1 Mei 2025',b='en',u=A+'outputaktap/2790645_BM/Akta%20A1754%20AKTA%20ORDINAN%20BURUH%20SARAWAK%20%28PINDAAN%29%202025.pdf'),
'ira':dict(n='Akta Perhubungan Perusahaan 1967',k='Akta 177',t='Teks setakat 1 November 2021',b='en',u=A+'outputaktap/1690019_BI/010721_Act%20177_final.pdf'),
'pgm':dict(n='Perintah Gaji Minimum 2024',k='P.U. (A) 376/2024',t='Kadar penuh mulai 1 Ogos 2025',b='ms',u=A+'outputp/2541500/PUA%20376.pdf'),
'ags':dict(n='Akta Antigangguan Seksual 2022',k='Akta 840',t='Teks BM asal',b='ms',u='https://lom.agc.gov.my/'),
'p395':dict(n='Peraturan-Peraturan Pegawai Awam (Kelakuan dan Tatatertib) 1993',k='P.U. (A) 395/1993',t='Dikemas kini hingga 15 September 2025',b='ms',u=A+'outputaktap/2207035_BM/P.U.%20%28A%29%20395.1993%20%28Dalam%20talian%202025%29.pdf'),
'p1':dict(n='Peraturan-Peraturan Pegawai Awam (Pelantikan, Kenaikan Pangkat dan Penamatan Perkhidmatan) 2012',k='P.U. (A) 1/2012',t='Teks warta 1 Januari 2012',b='ms',u=A+'outputp/pua_20120101_P.U.%20%28A%29%201.pdf'),
'sr5':dict(n='Pekeliling Perkhidmatan Sumber Manusia, Kemudahan Cuti',k='JPA SR.5',t='Versi dalam talian, Disember 2026',b='ms',u='https://docs.jpa.gov.my/docs/myppsm/PPSM/SR/Kemudahan-Cuti/'),
'sr4':dict(n='Pekeliling Perkhidmatan Sumber Manusia, Waktu Bekerja',k='JPA SR.4',t='Versi dalam talian, Disember 2026',b='ms',u='https://docs.jpa.gov.my/docs/myppsm/PPSM/SR/Waktu-Bekerja/'),
'sspa':dict(n='Pekeliling Perkhidmatan Bil. 1/2024 (SSPA)',k='PP 1/2024',t='Berkuat kuasa 1 Disember 2024',b='ms',u='https://docs.jpa.gov.my/docs/sspa/'),
}
K=[]
def tambah(id,s,ruj,taj,teks,u=None):
    assert id not in {k['id'] for k in K},id
    berj=re.search(r'(?:\b\w ){6,}',teks); assert not berj,(id,berj[0])
    K.append(dict(id=id,s=s,ruj=ruj,taj=taj,teks=teks,**({'u':u} if u else {})))
def akta(s,n,taj,a=None,b=None):
    t=sec(s,n); tambah(f'{s}-{n}',s,f'Seksyen {n}',taj,potong(t,a,b,(s,n)) if a else t)
def pecah(s,n,akh,taj,a,b,ruj):
    tambah(f'{s}-{n}{akh}',s,ruj,taj,potong(sec(s,n),a,b,(s,n)))
# ---- Akta Kerja
for n,t in [('8','Hak menyertai kesatuan sekerja'),('10','Kontrak bertulis'),('12','Notis penamatan kontrak'),('13','Penamatan tanpa notis'),('14','Penamatan atas sebab khas (salah laku)'),('15','Bila kontrak disifatkan dilanggar'),('19','Masa pembayaran gaji'),('20','Gaji semasa penamatan'),('24','Potongan gaji yang sah'),('25','Gaji dibayar melalui bank'),('37','Cuti dan elaun bersalin'),('41A','Sekatan menamatkan pekerja mengandung'),('59','Hari rehat'),('60','Kerja pada hari rehat'),('60A','Waktu bekerja'),('60C','Kerja syif'),('60D','Hari kelepasan'),('60E','Cuti tahunan'),('60F','Cuti sakit'),('60FA','Cuti paterniti'),('60P','Aturan kerja fleksibel'),('60Q','Permohonan aturan kerja fleksibel'),('69','Kuasa Ketua Pengarah menyiasat aduan'),('69F','Diskriminasi dalam pekerjaan'),('81A','Aduan gangguan seksual'),('81B','Siasatan aduan gangguan seksual'),('81D','Aduan gangguan seksual kepada Ketua Pengarah'),('101C','Anggapan siapa pekerja dan majikan')]: akta('ea',n,t)
ea=norm(open(f'{SRC}/ea2023_en.txt').read())
tambah('ea-90B','ea','Seksyen 90B','Buruh paksa',potong(ea,'90B . Any employer' if '90B . Any employer' in ea else '90B. Any employer','two years or to both.'))
# Jadual Pertama ialah jadual dua lajur; lajurnya dicantum semula dengan tangan dan disemak serpihannya
def jadual(id,s,ruj,f,a,b):
    asal=norm(open(f'{SRC}/{f}.txt').read()).replace(' ','')
    for w in (a+' '+b).split(): assert w.strip('.,').lower() in asal.lower(),(id,w)
    tambah(id,s,ruj,'Siapa dilindungi dan had gaji RM4,000',f'Employee: {a} Provision not applicable: {b}')
jadual('ea-J1','ea','Jadual Pertama, butiran 1 dan 1A','ea2023_en','1. Any person who has entered into a contract of service. 1A. Notwithstanding paragraph 1, the person whose wages exceeds four thousand ringgit a month.','Subsections 60(3), 60A(3), 60C(2A), 60D(3) and 60D(4) and section 60J')
jadual('a1753-J1','a1753','Jadual Pertama (baharu), butiran 1 dan 2','a1753_en','1. Any person who has entered into a contract of service 2. Notwithstanding paragraph 1, the person whose wages exceeds four thousand ringgit a month','Definitions of “normal hours of work” and “overtime” in section 2, subsections (6) and (10) of section 103, subsection (6) of section 104, subsection (5) of section 104A, subsections (2), (3), (4) and (5) of section 104C, section 104F and Part IVA')
jadual('a1754-J1','a1754','Jadual Pertama (baharu), butiran 1 dan 2','a1754_en','1. Any person who has entered into a contract of service 2. Notwithstanding paragraph 1, the person whose wages exceeds four thousand ringgit a month','Definitions of “normal hours of work” and “overtime” in section 2, and subsections (6), (7), (8), (9) and (10) of section 104, and subsection (6) of section 105, and subsections (2), (3), (4) and (5) of section 105C, and section 105F, and paragraph (r) of subsection (2) of section 130O')
# ---- Sabah & Sarawak (teks asas yang tidak dipinda)
for s,peta in {'sabah':{'notis':'11','tanpa':'12','salah':'13','kp':'7A','rehat':'104B','ct':'104D','potong':'113'},'swk':{'notis':'12','tanpa':'13','salah':'14','kp':'8A','rehat':'105B','ct':'105D','potong':'114'}}.items():
    for k,t in dict(notis='Notis penamatan kontrak',tanpa='Penamatan tanpa notis',salah='Penamatan atas sebab khas (salah laku)',kp='Kuasa Pengarah menyiasat aduan',rehat='Hari rehat',ct='Cuti tahunan',potong='Potongan gaji yang sah').items(): akta(s,peta[k],t)
akta('sabah','13A','Bila kontrak disifatkan dilanggar'); akta('swk','14A','Bila kontrak disifatkan dilanggar')
akta('sabah','9C','Hak menyertai kesatuan sekerja'); akta('swk','10C','Hak menyertai kesatuan sekerja')
pecah('sabah','83','x','Kelayakan elaun bersalin','(5) Notwithstanding','nine months immediately before her confinement','Seksyen 83(5)-(6)')
pecah('swk','84','x','Kelayakan elaun bersalin','(5) Notwithstanding','nine months immediately before her confinement','Seksyen 84(5)-(6)')
pecah('sabah','103','x','Kerja pada hari kelepasan','(6) Notwithstanding','three times his hourly rate of pay.','Seksyen 103(6)-(7)')
pecah('swk','104','x','Kerja pada hari kelepasan','(6) Notwithstanding','three times his hourly rate of pay.','Seksyen 104(6)-(7)')
for s,n in (('sabah','104'),('swk','105')):
    pecah(s,n,'a','Had waktu bekerja sehari','(1) Except as provided','ten hours in one day;',f'Seksyen {n}(1)(a)-(c)')
    pecah(s,n,'b','Bayaran kerja lebih masa','(6) For any overtime','rate of pay is fixed.',f'Seksyen {n}(6)')
    pecah(s,n,'c','Had 12 jam sehari','(11) Except','twelve hours in any one day.',f'Seksyen {n}(11)')
for s,n in (('sabah','104C'),('swk','105C')):
    pecah(s,n,'a','Hari rehat tidak boleh dipaksa','(1) Except','two or more shifts',f'Seksyen {n}(1)')
    t=sec(s,n); j=t.find('(2) An employee'); tambah(f'{s}-{n}b',s,f'Seksyen {n}(2)-(4)','Bayaran kerja pada hari rehat',t[j:].split(' (5) ')[0])
for s,n in (('sabah','104E'),('swk','105E')):
    pecah(s,n,'a','Cuti sakit','(1) An employee','five years or more;',f'Seksyen {n}(1)(aa)')
    t=sec(s,n); tambah(f'{s}-{n}b',s,f'Seksyen {n}(1)(ab)','Cuti sakit jika masuk wad',re.search(r'\(ab\) of sixty days[^:]*medical officer',t)[0])
# ---- Pindaan 2025
def ayat(f,a,b): return potong(norm(open(f'{SRC}/{f}.txt').read()),a,b,f)
def pin(s,no,taj,a,b,ruj=None): tambah(f'{s}-{no.upper()}',s,ruj or f'Seksyen {no.upper()} (baharu)',taj,pindaan(s+'_bm',no,a,b))
for s,L in {'a1753':[('18a','Diskriminasi dalam pekerjaan','(1) The Director','conviction.'),('18b','Buruh paksa','Any employer','two years or to both.'),('86a','Sekatan menamatkan pekerja mengandung','(1) Where','rest on the employer.'),('104ea','Cuti paterniti','(1) Subject','leave.”'),('108','Masa pembayaran gaji','(1) Subject','as he thinks fit.'),('108a','Gaji semasa penamatan','The wages','so terminates.'),('120a','Aturan kerja fleksibel','(1) Subject','collective agreement.'),('120b','Permohonan aturan kerja fleksibel','(1) The employee','of such refusal.'),('7r','Siasatan aduan gangguan seksual','(1) Upon','to the Director.')],
 'a1754':[('19a','Diskriminasi dalam pekerjaan','(1) The Director','conviction.'),('19b','Buruh paksa','Any employer','two years or to both.'),('92b','Sekatan menamatkan pekerja mengandung','(1) Where','rest on the employer.'),('105ea','Cuti paterniti','(1) Subject','leave.”'),('109','Masa pembayaran gaji','(1) Subject','as he thinks fit.'),('109a','Gaji semasa penamatan','(1) The wages','contract of service is terminated.'),('121a','Aturan kerja fleksibel','(1) Subject','collective agreement.'),('121b','Permohonan aturan kerja fleksibel','(1) The employee','of such refusal.'),('9b','Siasatan aduan gangguan seksual','(1) Upon','to the Director.')]}.items():
    for no,taj,a,b in L: pin(s,no,taj,a,b)
tambah('a1753-cb','a1753','Pindaan Seksyen 2(1)','Tempoh cuti bersalin 98 hari',ayat('a1753_bm','“eligible period” means','consecutive days;'))
tambah('a1754-cb','a1754','Seksyen 84(11)(b) (baharu)','Tempoh cuti bersalin 98 hari','“eligible period” means a period of maternity leave of not less than ninety-eight consecutive days.')
tambah('a1753-83','a1753','Seksyen 83(1) (baharu)','Hak cuti dan elaun bersalin',ayat('a1753_bm','(1) Every female employee shall be entitled—','respect of the eligible period.'))
tambah('a1754-84','a1754','Seksyen 84(1) (baharu)','Hak cuti dan elaun bersalin',ayat('a1754_bm','(1) Every female employee shall be entitled—','respect of the eligible period.'))
tambah('a1753-103','a1753','Pindaan Seksyen 103','Bilangan hari kelepasan am',ayat('a1753_bm','Seksyen 103 Ordinan dipinda—','first mentioned public holiday.'))
tambah('a1754-104','a1754','Pindaan Seksyen 104','Bilangan hari kelepasan am',ayat('a1754_bm','Seksyen 104 Ordinan dipinda','first mentioned public holiday.'))
tambah('a1753-104','a1753','Pindaan Seksyen 104','Had 45 jam seminggu',ayat('a1753_bm','Seksyen 104 Ordinan dipinda—','working at night”.'))
tambah('a1754-105','a1754','Pindaan Seksyen 105','Had 45 jam seminggu',ayat('a1754_bm','Seksyen 105 Ordinan dipinda—','working at night”.'))
# ---- lain-lain
akta('ira','20','Rayuan buang kerja tanpa sebab yang adil'); akta('ira','52','Perkhidmatan Kerajaan dikecualikan')
pg=norm(re.sub(r'\n *\d* *\n? *P\.U\. \(A\) 376','\n',open(f'{SRC}/pua376.txt').read()))
tambah('pgm-3','pgm','Perenggan 3','Kadar gaji minimum',potong(pg,'(1) Kadar gaji minimum yang kena dibayar kepada seseorang pekerja berkuat kuasa mulai 1 Februari 2025','RM98.08'))
tambah('pgm-2','pgm','Perenggan 2','Siapa yang dikecualikan',potong(pg,'Perintah ini tidak terpakai bagi','[Bab 76].'))
m=re.search(r'5\. \(1\) Kadar gaji minimum.{0,700}?RM98\.08',pg); tambah('pgm-5','pgm','Perenggan 5','Gaji minimum untuk semua majikan mulai 1 Ogos 2025',m[0][3:])
ag=norm(open(f'{SRC}/act840_bm.txt').read())
tambah('ags-2','ags','Seksyen 2','Maksud gangguan seksual',potong(ag,'“gangguan seksual” ertinya','kesejahteraannya;'))
tambah('ags-7','ags','Seksyen 7','Bidang kuasa Tribunal',potong(ag,'(1) Tribunal hendaklah mempunyai bidang kuasa','[Akta 254].'))
tambah('ags-19','ags','Seksyen 19','Award Tribunal',potong(ag,'(1) Tribunal hendaklah membuat awardnya','Tribunal bermula.'))
tambah('ags-20','ags','Seksyen 20','Perintah Tribunal',potong(ag,'(1) Dalam membuat suatu award','gangguan seksual itu; atau'))
for n,t in [('4A','Gangguan seksual'),('24','Tidak hadir bertugas'),('27','Emolumen semasa tidak hadir'),('34','Syarat prosiding buang kerja atau turun pangkat'),('36','Prosiding hukuman lebih ringan'),('37','Prosiding buang kerja atau turun pangkat'),('38','Jenis hukuman tatatertib'),('43','Tahan kerja untuk siasatan')]:
    x=sec('pua395',n); x=x.split(' BAHAGIAN IV')[0]; tambah(f'p395-{n}','p395',f'Peraturan {n}',t,x)
p3=norm(open(f'{SRC}/pua395_bm.txt').read())
tambah('p395-5','p395','Peraturan 5','Pekerjaan luar',potong(p3,'5. (1) Melainkan jika dan setakat','seorang pemegang jawatan.'))
tambah('p395-19','p395','Peraturan 19','Membuat pernyataan awam',potong(p3,'19. (1) Seseorang pegawai tidak boleh, secara lisan','mana-mana orang lain.'))
hal=open(f'{SRC}/pua1_2012.txt').read().split('\f')
p1=norm(' '.join(p for p in hal if len(re.findall(r'\b(hendaklah|dan|yang|bagi)\b',p))>len(re.findall(r'\b(shall|and|the|of)\b',p))))
for n,t,a,b in [('28','Tempoh percubaan','28. (1) Setiap','tempoh percubaan.'),('52','Peluang menunjukkan sebab','52. Perkhidmatan seseorang','ditamatkan.'),('53','Notis penamatan perkhidmatan','53. (1) Yang di-Pertuan','tiga puluh hari. Notis'),('54','Notis peletakan jawatan','54. (1) Tertakluk','perkhidmatan pegawai itu.'),('56','Pemendekan notis','56. Ketua Jabatan','Ketua Pengarah Perkhidmatan Awam.')]:
    tambah(f'p1-{n}','p1',f'Peraturan {n}',t,re.sub(r' Notis$','',potong(p1,a,b,n)))
P={k:{int(a):b for a,b in json.load(open(f'{SRC}/{f}')).items()} for k,f in (('sr5','sr5.json'),('sr4','sr4.json'))}
def hal_(k,n):
    t=re.sub(r'^\ufeff?\s*[\d ]*(Table of Contents)?[\d ]*(Kemudahan Cuti|Waktu Bekerja)\s*\d*','',P[k][n])
    t=re.sub(r'Made with FlippingBook.*$','',t,flags=re.S); t=re.sub(r'\s+',' ',t).strip().replace('undangundang','undang-undang')
    return re.sub(r'^\d+ (?=Jadual|\(|“|CERAIAN|Lampiran|BIL|Bil|\d+\.)','',t)
def jpa(k,c,taj,hl,a,b):
    t=' '.join(hal_(k,n) for n in hl); tambah(f'{k}-{c}',k,f'Ceraian SR.{c.rstrip("abc")}',taj,potong(t,a,b,c),f"{SUMBER[k]['u']}{hl[0]}/")
jpa('sr5','5.1.1','Kadar Cuti Rehat tahunan',[74],'Jadual 3:','1 - 20 20 hari *')
jpa('sr5','5.1.2','Cuti Separuh Gaji',[81],'5. Kemudahan','sanak saudara yang rapat di luar negara.')
jpa('sr5','5.1.6','Bawa ke hadapan cuti',[110],'3. Pegawai','akhir tahun ketiga.')
jpa('sr5','5.2.2','Cuti Menjaga Anak',[150,151],'5. Terdapat','6 (ii) di atas.')
jpa('sr5','5.3.1','Cuti Haji',[172],'3. Kemudahan','tempoh perkhidmatan;')
jpa('sr5','5.4.1','Cuti Bersalin',[184],'4. Kelayakan','dijangka bersalin.')
jpa('sr5','5.4.9','Cuti Sakit',[228],'4. Pelaksanaan','diluluskan oleh Ketua Jabatan;')
jpa('sr5','5.4.8','Cuti Sakit Lanjutan',[224],'5. Pelaksanaan','harapan untuk sembuh.')
jpa('sr5','5.4.10','Cuti Kecederaan',[231],'2. Kemudahan','habis digunakan.')
jpa('sr5','5.6.1','Cuti Gantian',[265],'3. Pelaksanaan','oleh Ketua Jabatan. PEMBATALAN')
jpa('sr5','5.7.1a','CTR Kelompok: had 20 hari',[269,270,271],'6. CTR Kelompok merupakan','pertimbangan Ketua Jabatan.')
jpa('sr5','5.7.1b','CTR Kelompok: isteri bersalin dan kematian',[273,274],'1. Isteri Bersalin','hingga 20 hari satu dalam (1) tahun kalendar.')
jpa('sr5','5.7.1c','CTR Kelompok: senarai urusan',[270],'Jadual 1:','dan Thaipusam)')
jpa('sr4','4.1.1','Waktu Bekerja Fleksi',[14],'5. Dengan','7 jam 30 minit')
jpa('sr4','4.1.2','Bekerja Dari Rumah',[33],'6. Pegawai','daripada Ketua Jabatan. 9.')
jpa('sr4','4.2.1','Pulang awal satu jam ketika mengandung',[90],'5. Pelaksanaan','kelulusan Ketua Jabatan.')
jpa('sr4','4.2.2','Meninggalkan pejabat dalam waktu bekerja',[98],'a) pegawai','mana yang lebih rendah.')
jpa('sr4','4.3.1a','Siapa layak Elaun Lebih Masa',[116],'9. Pegawai','kerja lebih masanya.')
jpa('sr4','4.3.1b','Formula dan pekali Elaun Lebih Masa',[117,118],'12. Kadar','*2 kali')
jpa('sr4','4.4.1','Waktu Bekerja Syif',[171],'7. Pelaksanaan','seminggu tertakluk kepada penyusunan giliran jadual bertugas.')
sp=norm(open(f'{SRC}/pp1_2024.txt').read())
tambah('sspa-43','sspa','Perenggan 43','Gaji Permulaan Terendah',potong(sp,'Susulan penetapan kelayakan masuk minimum','pegawai di Gred 1.'))
for k in K:
    for akhir in (' PEMBATALAN',' 9.'):
        if k['teks'].endswith(akhir): k['teks']=k['teks'][:-len(akhir)]
    k['teks']=k['teks'].rstrip('”').strip()
json.dump(dict(sumber=SUMBER,petak=K),open(OUT,'w'),ensure_ascii=False,indent=0)
print(len(K),'petak',sum(len(k['teks']) for k in K),'aksara')
