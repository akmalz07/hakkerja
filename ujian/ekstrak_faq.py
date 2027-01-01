"""Ambil soalan (bukan jawapan) daripada FAQ rasmi JPA. Guna: python3 -I ekstrak_faq.py faqcuti.pdf faqkerja.pdf keluar.json"""
import re,subprocess,sys,json
def teks(f,w): return subprocess.run(['pdftotext','-layout','-x','60','-y','0','-W',str(w),'-H','700',f,'-'],capture_output=True,text=True).stdout
def pecah(t,awal):
    out=[];kepala='';sub=None
    for l in t.replace('\f','\n').split('\n'):
        if re.search(r'Kemaskini sehingga|SOALAN|^\s*SO$|PEKELILING|^\s*WAK|^\s*\d+$|^(DASAR BEKERJA|WAKTU BEKERJA B|BIL)',l) : continue
        m=re.match(r'\s{0,3}(\d+)\.\s+(.*)',l)
        n=re.match(r'\s{3,9}([a-h])\)\s+(.*)',l)
        if m: out.append([m[1],m[2]]); kepala=m[2]; sub=None
        elif n and out: out.append([re.match(r'\d+',out[-1][0])[0]+n[1],n[2]])
        elif out and l.strip(): out[-1][1]+=' '+l.strip()
    bersih=lambda b: re.split(r' (?:i{1,3}\. )?Cuti Separuh Gaji$| i*\.? ?Cuti Tanpa Rekod Kelompok \(| \d+ CTR Kelompok [^?]*$|iii\.$',re.sub(r'\s+',' ',b).strip())[0].strip()
    return [[a,b] for a,b in ((a,bersih(b)) for a,b in out) if '?' in b]
c=pecah(teks(sys.argv[1],324),0); k=pecah(teks(sys.argv[2],290),0)
# FAQ cuti: bahagian iii bermula semula dari nombor 1
i=[j for j,x in enumerate(c) if x[0]=='20'][0]+1
json.dump({'cuti':c[:i],'ctr':c[i:],'kerja':k},open(sys.argv[3],'w'),ensure_ascii=False,indent=0)
