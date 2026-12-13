#!/usr/bin/env python3
"""Kiem tra tinh toan ven: danh sach 159 muc + anh net. In PASS/FAIL."""
import json,hashlib,os,sys
from PIL import Image
FAIL=[]
def f(m): FAIL.append(m); print('  FAIL:',m)
# 1. hash danh sach
L=json.load(open('danh_sach_chuan_159.json'))
h=hashlib.sha256(json.dumps(L,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
want=open('danh_sach_chuan_159.sha256').read().strip()
print('1. Hash danh sach:',h)
if h!=want: f('danh sach bi sua! hash khac')
# 2. so luong
for g,n in (('P',70),('N',55),('Q',34)):
    if len(L[g])!=n: f(f'{g} co {len(L[g])} muc, phai la {n}')
print('2. So muc: P=%d N=%d Q=%d (tong %d)'%(len(L['P']),len(L['N']),len(L['Q']),sum(len(L[g]) for g in L)))
# 3. so lien tuc 1..n
for g in L:
    for i,it in enumerate(L[g],1):
        if it['n']!=i: f(f'{g}: so thu tu loi tai muc {i} -> {it["n"]}')
print('3. So thu tu lien tuc: OK' if not FAIL else '3. So thu tu: CO LOI')
# 4. anh: ton tai + do net
site='site/anh3'
G=json.load(open('_site7.json'))
for g in ('P','N','Q'):
    for x in G[g]:
        for b in x['anh']:
            p=os.path.join(site,b)
            if not os.path.exists(p): f(f'thieu file {b}'); continue
            try: w,hh=Image.open(p).size
            except: f(f'khong doc duoc {b}'); continue
            if min(w,hh)<560: f(f'ANH MO {b} = {w}x{hh}')
print('4. Anh: kiem tra xong')
# 5. khong duoc co char_* o tab nguoi choi
for x in G['P']:
    for b in x['anh']:
        if b.startswith('char_'): f(f'nguoi choi {x["ten"]} dang gan {b}')
print('5. Tab nguoi choi: khong co char_*' if not any('nguoi choi' in m for m in FAIL) else '5. LOI')
print()
if FAIL:
    print('=== KET QUA: %d LOI ==='%len(FAIL))
    for m in FAIL: print(' -',m)
    sys.exit(1)
print('=== KET QUA: PASS TOAN BO ===')
