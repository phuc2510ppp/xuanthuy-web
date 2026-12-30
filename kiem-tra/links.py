from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit,urldefrag
from concurrent.futures import ThreadPoolExecutor
import hashlib,subprocess,json
urls={}
class Links(HTMLParser):
 def handle_starttag(self,t,l):
  a=dict(l)
  if t=='a': self.save(a.get('href',''))
  if t=='div' and a.get('id')=='ch':
   for k in ('data-xemay','data-oto'): self.save(a.get(k,''))
 def save(self,url):
  if not url.startswith(('https://','http://')) or urlsplit(url).hostname in ('xuanthuygplx.vn','www.xuanthuygplx.vn'):return
  urls.setdefault(url,[]).append(f.parent.name)
for f in sorted(Path('public').rglob('*.html')):Links().feed(f.read_text('utf8'))
def visit(u):
 key=hashlib.sha256(u.encode()).hexdigest()[:16]
 if u in excluded:return (key,'NO_POST')
 r=subprocess.run(['curl','--proto','=https,http','--proto-redir','=https,http','--location','--silent','--max-redirs','8','--max-time','19','--connect-timeout','8','--output','/dev/null','--write-out','%{http_code}',urldefrag(u)[0]],capture_output=True,text=True)
 return (key,r.stdout if not r.returncode else 'E'+str(r.returncode))
excluded={json.loads(Path('config.json').read_text('utf8')).get('nhan_dang_ky')}
if __name__=='__main__':
 with ThreadPoolExecutor(max_workers=7) as pool:
  for key,status in pool.map(visit,sorted(urls)):print('URLXT',key,status,flush=True)
 print('COUNT',len(urls))
