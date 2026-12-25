#!/usr/bin/env python3
"""Dựng web tĩnh vào public/. Sửa giá, Zalo, địa chỉ trong config.json; sửa bài trong noidung.py."""
import json,shutil,html,re
from pathlib import Path
R=Path(__file__).parent; C=json.loads((R/'config.json').read_text('utf-8')); P=R/'public'
from noidung import BAI,HOI,trang_chu,hoc_phi,chinh_sach,lien_he,gioi_thieu,anh
B=C['dia_chi_web'].rstrip('/'); Z='https://zalo.me/'+C['zalo']; T='tel:'+C['dien_thoai'].replace(' ','')
D=lambda s:'/'.join(str(int(x)) for x in reversed(s.split('-')))
E=html.escape
shutil.rmtree(P,ignore_errors=True); P.mkdir()
shutil.copytree(R/'src/fonts',P/'fonts'); shutil.copytree(R/'src/anh',P/'anh')
fc=''.join(f'@font-face{{font-family:"Be Vietnam Pro";font-weight:{w};font-display:swap;src:url(fonts/be-vietnam-pro-{s}-{w}-normal.woff2) format("woff2");unicode-range:{u}}}\n' for w in(400,600,800) for s,u in(('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'),('latin','U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD')))
(P/'style.css').write_text(fc+(R/'src/base.css').read_text('utf-8'),'utf-8')
shutil.copy(R/'src/app.js',P/'app.js')
import hashlib
V=lambda f:hashlib.md5((P/f).read_bytes()).hexdigest()[:8]
VC,VJ=V('style.css'),V('app.js')
(P/'icon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="15" fill="#1f5eff"/><path d="M10 26q1-8 8-8h27q5 0 7 5l4 9v13H10z" fill="#fff"/><path d="M16 23h12v9H16zM32 23h11l4 9H32z" fill="#17306f"/><circle cx="21" cy="46" r="6" fill="#0f172a" stroke="#fff" stroke-width="2"/><circle cx="45" cy="46" r="6" fill="#0f172a" stroke="#fff" stroke-width="2"/></svg>')
NAV=[('','Trang chủ'),('gioi-thieu/','Giới thiệu'),('hoc-phi/','Học phí'),('huong-dan/','Hướng dẫn'),('hoi-dap/','Hỏi đáp'),('lien-he/','Liên hệ')]
urls=[]
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('<','\\u003c')+'</script>'
def trang(path,title,desc,body,on=None,data=(),ngay=None,index=True,r=None,og='san-tap-xe-chip'):
    r='../'*path.count('/') if r is None else r
    for k,v in C['gia'].items(): body=body.replace('{'+k+'}',v)
    body=body.replace('{r}',r).replace('{zalo}',Z).replace('{tel}',T)
    nav=''.join(f'<a href="{r+u or "./"}"{" aria-current=page" if u==on else ""}>{t}</a>' for u,t in NAV)
    qa=json.dumps([[q,re.sub('<[^>]+>','',a)] for q,a in HOI],ensure_ascii=False).replace('<','\\u003c')
    full=f'{title} | {C["ten_web"]}' if path else title
    h=f'''<!DOCTYPE html>
<html lang="vi"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(full)}</title>
<meta name="description" content="{E(desc)}">
{f'<link rel="canonical" href="{B}/{path}">' if index else '<meta name="robots" content="noindex">'}
<meta property="og:type" content="{'article' if ngay else 'website'}"><meta property="og:locale" content="vi_VN"><meta property="og:site_name" content="{C['ten_web']}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:url" content="{B}/{path}">
<meta property="og:image" content="{B}/anh/{og}.webp">
<meta name="theme-color" content="#0f172a"><link rel="icon" href="{r}icon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{r}style.css?v={VC}">{''.join(map(ld,data))}</head>
<body data-zalo="{Z}">
<header><div class="in"><a class="brand" href="{r or './'}"><b>{C['ten_web']}</b><span>Học và thi bằng lái tại Phủ Lý, Hà Nam cũ</span></a><nav aria-label="Menu chính">{nav}<a href="{r}#dang-ky">Đăng ký</a></nav></div></header>
<main>{body}</main>
<footer class="band"><div class="in"><div><h2>{C['ten_web']}</h2><p>Trang tuyển sinh riêng, giới thiệu học viên cho trung tâm và nhận hoa hồng. Đây không phải trang của cơ quan nhà nước.</p></div><div><p><b>Nơi học và nộp hồ sơ</b><br>Trung tâm đào tạo thi cấp GPLX Hà Nam (Xuân Thủy)<br>{C['dia_chi']}</p><p><a href="{C['ban_do']}">Xem trên Google Maps</a></p></div><div><p><b>Tư vấn và đăng ký</b><br><a href="{Z}" target="_blank" rel="noopener">Nhắn Zalo {C['dien_thoai']}</a><br><a href="{T}">Gọi {C['dien_thoai']}</a></p><p><a href="{r}quyen-rieng-tu/">Quyền riêng tư</a></p></div></div></footer>
<div class="bot"><div class="pan" id="pan" role="dialog" aria-label="Hỏi nhanh" hidden><h2>Hỏi nhanh</h2><div class="log" id="log" aria-live="polite"></div><div class="ch" id="ch"></div></div></div>
<nav class="bar" aria-label="Thao tác nhanh"><div><a class="a" href="{Z}" target="_blank" rel="noopener">Nhắn Zalo</a><a class="b" href="{T}">Gọi điện</a><button type="button" id="mo" aria-expanded="false" aria-controls="pan">Hỏi nhanh</button></div></nav>
<script type="application/json" id="qa">{qa}</script><script src="{r}app.js?v={VJ}"></script>
</body></html>'''
    f=P/path/'index.html' if path!='404' else P/'404.html'; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(h,'utf-8')
    if index: urls.append((path,ngay or C['cap_nhat']))
def vun(*x): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":f'{B}/{u}'} for i,(n,u) in enumerate(x)]}
trang('',f'Thi bằng lái xe ở Phủ Lý, có xe đón | {C["ten_web"]}',f'Học và thi bằng lái A1, A, B, C1 tại Phủ Lý. A1 học phí {C["gia"]["A1"]}, nhóm từ 3 người có xe đón, lý thuyết học online. Đăng ký qua Zalo.',trang_chu(C,(R/'src/bus.svg').read_text('utf-8')),'',[{"@context":"https://schema.org","@type":"WebSite","name":C['ten_web'],"url":B+'/',"inLanguage":"vi"}])
trang('hoc-phi/','Học phí thi bằng lái A1, A, B, C1 ở Phủ Lý',f'Học phí từng hạng tại Xuân Thủy: A1 {C["gia"]["A1"]}, A {C["gia"]["A"]}, B {C["gia"]["B"]}, C1 {C["gia"]["C1"]}. Cách đóng và ưu đãi nhóm.',hoc_phi(C),'hoc-phi/',[vun(('Trang chủ',''),('Học phí','hoc-phi/'))])
b0,*bs=BAI
the=lambda b:f'<a href="{{r}}{b["url"]}/" data-c="{b["muc"]}"><small>{b["muc"]}, {D(b["ngay"])}</small><b>{b["ten"]}</b><span>{b["tom"]}</span></a>'
cats=['Tất cả']+list(dict.fromkeys(b['muc'] for b in BAI))
art2='<div class="art2" aria-hidden="true"><div><b>25</b>câu, đến 28/2/2027</div><svg viewBox="0 0 70 40" fill="none" stroke="#93c5fd" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 20H62M46 5L63 20 46 35"/></svg><div class="to"><b>40</b>câu, từ 1/3/2027</div></div>'
trang('huong-dan/','Hướng dẫn thủ tục giấy phép lái xe','Hướng dẫn thi, đổi, cấp lại giấy phép lái xe và lịch thi cho người ở Phủ Lý, Hà Nam cũ. Cập nhật khi quy định thay đổi.',
 '<div class="band"><div class="in"><h1>Hướng dẫn thủ tục GPLX</h1><p>Dành cho người ở Phủ Lý và khu vực Hà Nam cũ. Có quy định mới, chúng tôi sửa lại bài và ghi ngày cập nhật.</p><div class="cats" id="cats" role="group" aria-label="Chuyên mục">'+''.join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}">{c}</button>' for i,c in enumerate(cats))+f'</div><div class="paper" id="paper"><a class="top" href="{{r}}{b0["url"]}/" data-c="{b0["muc"]}">{art2}<small>{b0["muc"]}, {D(b0["ngay"])}</small><h2>{b0["ten"]}</h2><span>{b0["tom"]}</span></a><div class="side">'+''.join(map(the,bs))+'</div></div></div></div>','huong-dan/',[vun(('Trang chủ',''),('Hướng dẫn thủ tục','huong-dan/'))])
for b in BAI:
    khac=[x for x in BAI if x is not b]; i=BAI.index(b); khac=(khac[i:]+khac[:i])[:3]
    ng=''.join(f'<li><a href="{u}">{t}</a></li>' for t,u in b['nguon'])
    trang(b['url']+'/',b['ten'],b['tom'],f'''<div class="band"><article class="in"><div class="art"><p class="crumb"><a href="{{r}}huong-dan/">Hướng dẫn thủ tục</a>, {b["muc"].lower()}</p><h1>{b["ten"]}</h1><p class="small">Cập nhật <time datetime="{b["ngay"]}">{D(b["ngay"])}</time></p><p class="lead">{b["lead"]}</p>{anh(*b["anh"],to=True) if b.get("anh") else ""}</div>{b["than"]}{f'<div class="art"><h2>Nguồn tham khảo</h2><ul class="small">{ng}</ul></div>' if ng else ''}</article></div>
<div class="band about"><div class="in"><div><h2>Học ở đâu tại Phủ Lý?</h2><p>{b["noi"]}</p><p>Trung tâm đào tạo thi cấp GPLX Hà Nam (Xuân Thủy), {C["dia_chi"]}.</p><div class="row"><a class="btn y" href="{{zalo}}" target="_blank" rel="noopener">Nhắn Zalo tư vấn</a><a class="btn o" href="{{r}}gioi-thieu/">Xem trung tâm</a></div></div><ul><li>Nhóm từ 3 người học xe máy có xe đón</li><li>Lý thuyết A1, A học online</li><li>4,9 sao từ 216 đánh giá trên Google Maps (24/12/2026)</li></ul></div></div>
<div class="band"><div class="in"><h2>Bài khác</h2><div class="more">{"".join(f'<a href="{{r}}{x["url"]}/">{x["ten"]}</a>' for x in khac)}</div></div></div>''','huong-dan/',
    [{"@context":"https://schema.org","@type":"Article","headline":b['ten'],"description":b['tom'],"datePublished":b['ngay'],"dateModified":b['ngay'],"inLanguage":"vi","mainEntityOfPage":f'{B}/{b["url"]}/',"image":f'{B}/anh/{(b.get("anh") or ("san-tap-xe-chip",))[0]}.webp',"author":{"@type":"Organization","name":C['ten_web'],"url":B+'/'}},vun(('Trang chủ',''),('Hướng dẫn thủ tục','huong-dan/'),(b['ten'],b['url']+'/'))],ngay=b['ngay'],og=(b.get('anh') or ('san-tap-xe-chip',))[0])
trang('hoi-dap/','Hỏi đáp về học và thi bằng lái','Học phí A1, xe đón, giấy tờ, học lý thuyết, thi trượt, bằng hết hạn: trả lời ngắn các câu hay hỏi khi học lái xe ở Phủ Lý.','<div class="band"><div class="in faq"><h1>Hỏi đáp</h1>'+''.join(f'<details open><summary>{q}</summary><p>{a}</p></details>' for q,a in HOI)+'<div class="row" style="margin-top:24px"><a class="btn" href="{zalo}" target="_blank" rel="noopener">Hỏi thêm qua Zalo</a></div></div></div>','hoi-dap/',[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in HOI]}])
trang('gioi-thieu/','Giới thiệu trung tâm GPLX Xuân Thủy ở Phủ Lý','Trung tâm đào tạo thi cấp GPLX Hà Nam (Xuân Thủy): văn phòng, lớp lý thuyết, sân tập xe chip, xe tập lái, địa chỉ và bản đồ.',gioi_thieu(C),'gioi-thieu/',[vun(('Trang chủ',''),('Giới thiệu','gioi-thieu/'))],og='van-phong')
trang('lien-he/','Liên hệ và chỉ đường đến trung tâm GPLX Xuân Thủy',f'{C["dia_chi"]}. Zalo và điện thoại {C["dien_thoai"]}. Giờ mở cửa và đường đi.',lien_he(C),'lien-he/',[vun(('Trang chủ',''),('Liên hệ','lien-he/'))])
trang('quyen-rieng-tu/','Quyền riêng tư','Trang này không thu, không lưu thông tin cá nhân của người xem.',chinh_sach(C))
trang('404','Không tìm thấy trang','Trang không tồn tại.','<div class="band"><div class="in"><h1>Không tìm thấy trang này</h1><p>Địa chỉ có thể đã đổi. Bạn xem danh sách bài hướng dẫn hoặc nhắn Zalo để hỏi.</p><div class="row"><a class="btn" href="{r}huong-dan/">Xem hướng dẫn</a><a class="btn o" href="{r}">Về trang chủ</a></div></div></div>',index=False,r='/')
(P/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{B}/{u}</loc><lastmod>{d}</lastmod></url>\n' for u,d in urls)+'</urlset>\n')
(P/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {B}/sitemap.xml\n')
print(len(urls),'trang')
