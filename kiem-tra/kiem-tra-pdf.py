"""Đọc dấu gạch chân trên bản PDF của Cục CSGT, chỉ in số liệu để đối chiếu."""
import pymupdf as fitz
import urllib.request, re, hashlib, sys
from collections import Counter
urls=[
'https://pbgdpl.quangninh.gov.vn/wp-content/uploads/2025/06/cong-van-2262-csgt-p5-2025-cua-cuc-canh-sat-giao-thong-ve-su-dung-bo-600-cau-hoi-sat-hach-lai-xe.pdf',
'https://csgt.bocongan.gov.vn/upload/services/725823572_600%20c%C3%A2u%20h%E1%BB%8Fi%20d%C3%B9ng%20cho%20s%C3%A1t%20h%E1%BA%A1ch%20GPLX%20c%C6%A1%20gi%E1%BB%9Bi%20%C4%91%C6%B0%E1%BB%9Dng%20b%E1%BB%99.pdf']
def check(buf):
 doc=fitz.open(stream=buf,filetype='pdf')
 print('PDF',len(doc),hashlib.sha256(buf).hexdigest())
 rows={};current=0
 for p in doc:
  rects=[d['rect'] for d in p.get_drawings() if d['rect'].height<2.6 and d['rect'].width>5]
  lines=[]
  for b in p.get_text('dict',flags=0)['blocks']:
   for l in b.get('lines',[]):
    sp=l['spans'];txt=''.join(s['text'] for s in sp).strip()
    if txt: lines.append((round(sp[0]['origin'][1],1),l['bbox'][0],txt))
  for y,x,t in sorted(lines):
   h=re.match(r'^Câu\s*(\d{1,3})[.:\s]',t)
   if h and int(h[1])==current+1:
    current+=1;rows[current]=[p.number+1,[],[],[]]
   if not current:continue
   if current==600 and p.number+1>rows[current][0]:break
   a=re.match(r'^([1-4])\s*[.)-]',t)
   if not a:continue
   r=rows[current];n=int(a[1]);r[1].append(n)
   hits=[round(d.y0-y,2) for d in rects if d.x0<=x+25 and d.x1>=x+5 and 0<d.y0-y<6]
   if hits:r[2].append(n)
   r[3].append((int(x),int(y),hits))
  if (0<current<=8) or (not current and 'Câu 1.' in p.get_text()):
   print('TEST',p.number+1,[(int(x),int(y),t[:6]) for y,x,t in sorted(lines)[:18]],[[round(i,1) for i in r] for r in rects[:10]])
 print('TOTAL',current,'MARK',Counter(len(v[2]) for v in rows.values()))
 print('KEYS',' '.join('%d:%d:%s:%s'% (k,v[0],''.join(map(str,v[1])),''.join(map(str,v[2]))) for k,v in rows.items()))
 for k,v in [(k,v) for k,v in rows.items() if len(v[2])!=1 or v[1] not in [[1,2],[1,2,3],[1,2,3,4]]][:20]:print('ISSUE',k,v)
for i,url in enumerate(urls):
 try:
  with urllib.request.urlopen(url,timeout=22) as f:
   buf=f.read(65000000)
  if not buf.startswith(b'%PDF'):print('NOTPDF',i,len(buf));continue
  check(buf)
 except Exception as e:print('READ-FAIL',i,type(e).__name__,str(e)[:90])
