#!/usr/bin/env python3
"""Bina data/inggeris.json daripada terjemahan skrip/terjemah_*.tsv. Gagal jika ada teks BM tanpa terjemahan atau nombor yang berbeza.
Guna: python3 -I skrip/bina_inggeris.py <folder projek>"""
import json, re, sys
R = sys.argv[1].rstrip('/') + '/'
baca = lambda f: json.load(open(R + f, encoding='utf-8'))
tsv = lambda f: [l.rstrip('\n').split('\t') for l in open(R + 'skrip/' + f, encoding='utf-8') if l.strip()]
T, K = baca('data/jawapan.json'), baca('data/korpus.json')
M = dict(tsv('terjemah_jawapan.tsv')); P = dict(tsv('terjemah_petak.tsv')); Q = {r[0]: r for r in tsv('terjemah_topik.tsv')}
nom = lambda s: sorted(re.findall(r'\d+(?:\.\d+)?', re.sub(r'(\d),(?=\d{3})', r'\1', s)))
def t(s):
    if not s: return s
    e = M[s]; assert nom(s) == nom(e), (s, e); return e
KAT = {'Berhenti dan buang kerja': 'Leaving and dismissal', 'Kontrak dan perlindungan': 'Contracts and protection', 'Gaji dan potongan': 'Pay and deductions', 'Waktu bekerja': 'Working hours', 'Cuti': 'Leave', 'Aduan dan perlindungan': 'Complaints and safety'}
S = {
 'ea': ('Employment Act 1955', 'Reprint as at 1 August 2023', 'Act 265'), 'sabah': ('Sabah Labour Ordinance', 'Text as at 1 October 2023', 'Cap. 67'),
 'a1753': ('Labour Ordinance of Sabah (Amendment) Act 2025', 'In force from 1 May 2025', 'Act A1753'), 'swk': ('Sarawak Labour Ordinance', 'Text as at 1 October 2024', 'Cap. 76'),
 'a1754': ('Labour Ordinance of Sarawak (Amendment) Act 2025', 'In force from 1 May 2025', 'Act A1754'), 'ira': ('Industrial Relations Act 1967', 'Text as at 1 November 2021', 'Act 177'),
 'pgm': ('Minimum Wages Order 2024', 'Full rate from 1 August 2025', 'P.U. (A) 376/2024'), 'ags': ('Anti-Sexual Harassment Act 2022', 'Original Malay text', 'Act 840'),
 'p395': ('Public Officers (Conduct and Discipline) Regulations 1993', 'Updated to 15 September 2025', 'P.U. (A) 395/1993'),
 'p1': ('Public Officers (Appointment, Promotion and Termination of Service) Regulations 2012', 'Gazetted text of 1 January 2012', 'P.U. (A) 1/2012'),
 'sr5': ('Human Resources Service Circular, Leave', 'Online version, December 2026', 'JPA SR.5'), 'sr4': ('Human Resources Service Circular, Working Hours', 'Online version, December 2026', 'JPA SR.4'),
 'sspa': ('Service Circular No. 1/2024 (SSPA)', 'In force from 1 December 2024', 'PP 1/2024')}
def ruj(r):
    for a, b in (('Pindaan Seksyen', 'Amendment to Section'), ('Seksyen', 'Section'), ('Jadual Pertama', 'First Schedule'), ('butiran', 'items'), ('(baharu)', '(new)'), (' dan ', ' and '), ('Perenggan', 'Paragraph'), ('Peraturan', 'Regulation'), ('Ceraian', 'Paragraph')): r = r.replace(a, b)
    return r
out = {'topik': {}, 'petak': {p['id']: {'ruj': ruj(p['ruj']), 'taj': P[p['taj']]} for p in K['petak']}, 'sumber': {k: dict(zip('ntk', S[k])) for k in K['sumber']}}
for x in T:
    q = Q[x['id']]
    out['topik'][x['id']] = {'taj': t(x['taj']), 'kat': KAT[x['kat']], 'kata': q[1], 'soalan': q[2:], 'jaw': {g: {'a': t(j['a']), 'p': [t(i) for i in j['p']], 'n': t(j.get('n'))} for g, j in x['jaw'].items()}}
json.dump(out, open(R + 'data/inggeris.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
print(len(out['topik']), 'topik,', len(out['petak']), 'petak')
