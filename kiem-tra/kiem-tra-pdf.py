"""Đọc dấu gạch chân trên bản PDF của Cục CSGT, chỉ in số liệu để đối chiếu."""
import pymupdf as fitz
import urllib.request, re, hashlib, sys
from collections import Counter
urls=[
'https://pbgdpl.quangninh.gov.vn/wp-content/uploads/2025/06/cong-van-2262-csgt-p5-2025-cua-cuc-canh-sat-giao-thong-ve-su-dung-bo-600-cau-hoi-sat-hach-lai-xe.pdf',
'https://csgt.bocongan.gov.vn/upload/services/725823572_600%20c%C3%A2u%20h%E1%BB%8Fi%20d%C3%B9ng%20cho%20s%C3%A1t%20h%E1%BA%A1ch%20GPLX%20c%C6%A1%20gi%E1%BB%9Bi%20%C4%91%C6%B0%E1%BB%9Dng%20b%E1%BB%99.pdf']
def check(buf):
 doc=fitz.open(stream=buf,filetype='pdf')
 assert hashlib.sha256(buf).hexdigest()=='0fe2438586cfe41338a21d07127b07a32a7c1600fba01530563d9064ec3f2b2e'
 rows={};q=0
 for page in doc:
  if page.number<9: continue
  words=sorted(page.get_text('words'),key=lambda w:(round(w[1]),w[0]))
  marks=[d['rect'] for d in page.get_drawings() if d['rect'].height<3 and d['rect'].width>5]
  for i,w in enumerate(words):
   x,y,r,b,t=w[:5]
   if t=='Câu' and i+1<len(words):
    n=re.match(r'(\d+)',words[i+1][4])
    if n and int(n[1])==q+1:
     q+=1
     rows[q]=[[],[]]
   if q and re.fullmatch(r'[1-4][.)]',t):
    z=rows[q];z[0].append(int(t[0]))
    if any(abs(m.x0-x)<3 and b-5<m.y0<b+1 for m in marks):z[1].append(int(t[0]))
 print('PDF',q,Counter(len(z[1]) for z in rows.values()))
 print('KEYS',' '.join('%d:%s:%s'%(i,''.join(map(str,sorted(z[0]))),''.join(map(str,z[1]))) for i,z in rows.items()))
with urllib.request.urlopen(urls[0],timeout=55) as f:check(f.read(65000000))
