"""Copertine dei post 005-014 (01/12/2026). Coordinate verificate a vista sulle scansioni."""
import sys; sys.path.insert(0,'/home/claude/repo/tools')
from copertina import cover
R='/home/claude/repo/posts/'
def P(d,f): return R+d+'/'+f
J=[
 # Columella 7.12: "Sit autem coloris unius, isque magis eligatur albus in pastorali, niger in villatico"
 ('2026-12-02-1200-005','source-page.jpg',(40,700,1960,3100),["Why Roman farmers","wanted a white dog","and a black one."],'COLUMELLA · ROME · c. AD 60',
   [(850,1225,1940,1292),(80,1300,1005,1366)],700),
 # Saadi, Bani Adam (prima riga del poema)
 ('2026-12-02-1730-006','source-scan.jpg',(0,0,1100,1375),["A Persian poem","that now hangs","at the UN."],'SAADI · SHIRAZ · 1258',
   [(140,465,745,560)],760),
 # Cronaca anglosassone 793: "fyrene dracan..."
 ('2026-12-03-1200-007','source-scan.jpg',(0,0,1100,1375),["First, fiery dragons","in the sky.","Then, the Vikings."],'ANGLO-SAXON CHRONICLE · AD 793',
   [(225,557,800,597),(88,600,228,640)],760),
 # Hyakunin isshu n. 1 (tutta la poesia nel cartiglio)
 ('2026-12-03-1730-008','source-page.jpg',(5300,250,7600,3125),["Japan’s favourite","poetry book opens","in a rice field."],'HOKUSAI · JAPAN · c. 1835',
   [(6575,590,7140,1105)],700),
 # Hitopadesha, verso 40 (due righe in devanagari)
 ('2026-12-04-1200-009','source-scan.jpg',(0,0,1140,1425),["A fool looks wise","until he opens","his mouth."],'HITOPADESHA · INDIA · c. 900',
   [(10,283,985,352),(10,543,1125,612)],760),
 # Esiodo, Opere 383-384
 ('2026-12-04-1730-010','source-scan.jpg',(100,0,1340,1550),["Before calendars,","Greek farmers","read the stars."],'HESIOD · GREECE · c. 700 BC',
   [(455,238,1300,298),(530,313,665,367),(455,393,1300,457),(530,458,665,507)],700),
 # Cicerone, De officiis 2.77: "Habere enim quaestui rem publicam non modo turpe est, sed sceleratum etiam et nefarium"
 ('2026-12-05-1200-014','source-scan.jpg',(0,0,1440,1800),["Getting rich from","public office?","Criminal."],'CICERO · ROME · 44 BC',
   [(330,455,1412,522),(45,540,835,607)],700),
 # Ippocrate, Epidemie I, malato 4: inizio del caso + "πῦρ ἔλαβε μετὰ ῥίγεος"
 ('2026-12-05-1730-013','source-scan.jpg',(0,0,1179,1474),["She gave birth safely.","Then came","the fever."],'HIPPOCRATES · GREECE · c. 400 BC',
   [(120,232,1179,292),(480,452,1179,512)],680),
]
if __name__=='__main__':
    for d,src,box,hook,label,hl,gs in J:
        cover(P(d,src),box,hook,label,P(d,'slide-01-cover.jpg'),hl,gs)
        print('ok',d)
