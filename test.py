import re,subprocess,time
from pathlib import Path
from playwright.sync_api import sync_playwright
S=subprocess.Popen(['python3','-m','http.server','8123','-d','public'],stderr=subprocess.DEVNULL);time.sleep(1)
B='http://localhost:8123/';P=Path('public');bad=[]
pages=['/'.join(f.relative_to(P).parts[:-1]) for f in P.rglob('index.html')]
for f in P.rglob('*.html'):
    s=f.read_text()
    if re.search(r'class="wait"|\{r\}|\{zalo\}|\{(A1|A|B|C1|nophoso|tapxe|nhaphoc|hoconline|formoto|webcu|nhomxemay|nhomoto)\}',s) or (re.search('<input|<form',s) and 'dang-ky-' not in str(f) and str(f)!='public/index.html'): bad.append((str(f),'sót'))
    for h in re.findall(r'(?:href|src)="([^"]+)"',s):
        if re.match('https?:|tel:',h): continue
        t=h.split('#')[0].split('?')[0]; q=(P/t.lstrip('/')) if t.startswith('/') else f.parent/t
        if not (q/'index.html' if q.is_dir() else q).exists(): bad.append((str(f),h))
try:
  with sync_playwright() as p:
    b=p.chromium.launch()
    for w in(360,1200):
        g=b.new_context(viewport={'width':w,'height':800},permissions=['clipboard-read','clipboard-write']).new_page();ext=[]
        g.on('pageerror',lambda e:bad.append(('js',str(e))));g.on('request',lambda r:ext.append(r.url) if 'localhost' not in r.url and 'google' not in r.url else 0)
        g.on('response',lambda r:bad.append((r.status,r.url)) if r.status>399 and 'localhost' in r.url else 0)
        for u in pages:
            g.goto(B+(u+'/' if u else ''))
            if g.evaluate('document.documentElement.scrollWidth>innerWidth'): bad.append((w,u,'tràn'))
        print(w,'gọi ra ngoài:',ext)
        g.goto(B+'dua-don/');g.select_option('#so','3');g.select_option('#kv','Kim Bảng');g.screenshot(path=f'/tmp/h{w}.png',full_page=True)
        g.evaluate("document.querySelector('#gui').addEventListener('click',e=>e.preventDefault())");g.click('#gui');g.wait_for_timeout(200)
        print(g.evaluate('navigator.clipboard.readText()'),'|',g.inner_text('#done'))
        g.goto(B+'lich-thi/');g.click('#mo');g.click('text=Hỏi lịch xe đón');g.click('text=2 người');g.click('.ch >> text=Phủ Lý');g.click('.ch >> text=thứ Bảy');print(g.get_attribute('.ch a','href'));g.screenshot(path=f'/tmp/b{w}.png')
        g.goto(B+'dua-don/');g.screenshot(path=f'/tmp/v{w}.png',full_page=True);g.goto(B+'doi-bang/');g.screenshot(path=f'/tmp/t{w}.png',full_page=True);g.goto(B+'tin-tuc/');g.screenshot(path=f'/tmp/d{w}.png',full_page=True);g.goto(B+'thi-bang-lai-2027/');g.screenshot(path=f'/tmp/a{w}.png',full_page=True)
finally: S.kill()
print('LỖI:',bad)
