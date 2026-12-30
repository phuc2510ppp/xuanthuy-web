#!/usr/bin/env python3
"""Dựng web tĩnh vào public/. Sửa giá, Zalo, địa chỉ trong config.json; sửa bài trong noidung.py."""
import json,shutil,html,re
from pathlib import Path
R=Path(__file__).parent; C=json.loads((R/'config.json').read_text('utf-8')); P=R/'public'
from noidung_chung import video_a1
from noidung import BAI,HOI,trang_chu,hoc_phi,chinh_sach,lien_he,gioi_thieu,anh,dua_don,doi_bang,HOI_DOI
from noidung import dang_ky_xe_may,dang_ky_o_to,on_thi
B=C['dia_chi_web'].rstrip('/'); Z='https://zalo.me/'+C['zalo']; T='tel:'+C['dien_thoai'].replace(' ','')
D=lambda s:'/'.join(str(int(x)) for x in reversed(s.split('-')))
E=html.escape
shutil.rmtree(P,ignore_errors=True); P.mkdir()
shutil.copytree(R/'src/fonts',P/'fonts'); shutil.copytree(R/'src/anh',P/'anh')
fc=''.join(f'@font-face{{font-family:"Be Vietnam Pro";font-weight:{w};font-display:swap;src:url(fonts/be-vietnam-pro-{s}-{w}-normal.woff2) format("woff2");unicode-range:{u}}}\n' for w in(400,600,800) for s,u in(('vietnamese','U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'),('latin','U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD')))
(P/'style.css').write_text(fc+(R/'src/base.css').read_text('utf-8'),'utf-8')
shutil.copy(R/'src/app.js',P/'app.js')
shutil.copytree(R/'src/video',P/'video')
import hashlib
V=lambda f:hashlib.md5((P/f).read_bytes()).hexdigest()[:8]
# Ảnh chỉ được tải từng câu. Các gói nguồn không được phát hành cùng trang.
import zipfile
thi=R/'src/thi'
out=P/'thi'
out.mkdir()
bank=json.loads((thi/'cau-hoi.json').read_text('utf-8'))
assert len(bank['key'])==len(bank['count'])==601
seen=set()
for archive in sorted(thi.glob('cau-*.zip')):
    with zipfile.ZipFile(archive) as pack:
        for name in pack.namelist():
            assert re.fullmatch(r'[1-9][0-9]{0,2}\.webp',name)
            n=int(name[:-5])
            assert n not in seen and 1<=n<=600 and 1<=bank['key'][n]<=bank['count'][n]<=4
            data=pack.read(name)
            assert data[8:12]==b'WEBP'
            (out/name).write_bytes(data)
            seen.add(n)
assert len(seen)==600
bundle='(() => {\nconst bank='+json.dumps(bank)+', rules='+json.dumps(C['thi_thu'])+';\n'
bundle+=(thi/'de.mjs').read_text('utf-8').replace('export function','function')
bundle+='\n'+(thi/'thi.js').read_text('utf-8')+'\n})();'
(out/'thi.js').write_text(bundle,'utf-8')
VC,VJ=V('style.css'),V('app.js')
NAV=[('','Trang chủ'),('thi-thu-a1/','Ôn thi'),('gioi-thieu/','Giới thiệu'),('dua-don/','Đưa đón'),('hoc-phi/','Học phí'),('tin-tuc/','Tin tức'),('hoi-dap/','Hỏi đáp'),('lien-he/','Liên hệ')]
urls=[]
def ld(o): return '<script type="application/ld+json">'+json.dumps(o,ensure_ascii=False).replace('<','\\u003c')+'</script>'
_q=C['chu_quan']  # ô nào để trống thì không hiện
CQ='<p><b>Đơn vị chủ quản</b><br>'+'<br>'.join([_q['ten'],f'Tên giao dịch: {_q["ten_giao_dich"]}']+[f'{t}: {_q[k]}' for k,t in(('so_dang_ky','Số đăng ký kinh doanh'),('ma_so_thue','Mã số thuế')) if _q[k]]+[f'Trụ sở: {_q["tru_so"]}',f'Điện thoại: {C["dien_thoai"]}']+([f'Email: {_q["email"]}'] if _q['email'] else []))+'</p>'
def trang(path,title,desc,body,on=None,data=(),ngay=None,index=True,r=None,og='san-tap-xe-chip'):
    r='../'*path.count('/') if r is None else r
    for k,v in C['gia'].items(): body=body.replace('{'+k+'}',v)
    for k,v in C['lien_ket'].items():
        if not v.startswith('http'): v=r+v; body=body.replace('"{'+k+'}" target="_blank" rel="noopener"','"'+v+'"')
        body=body.replace('{'+k+'}',E(v))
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
<meta name="google-site-verification" content="{C['google_xac_minh']}">
<meta name="theme-color" content="#2a2a7c"><link rel="icon" href="{r}anh/logo.png" type="image/png"><link rel="apple-touch-icon" href="{r}anh/logo.png">
<link rel="stylesheet" href="{r}style.css?v={VC}">{''.join(map(ld,data))}</head>
<body data-zalo="{Z}">
<header><div class="in"><a class="brand" href="{r or './'}"><img src="{r}anh/logo.webp" width="144" height="144" alt="Logo trung tâm đào tạo thi cấp GPLX Xuân Thủy"><span class="ten"><b>{C['ten_web']}</b><span>Học và thi bằng lái tại Phủ Lý, Ninh Bình</span></span></a><a class="lh so" href="{T}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1.02z"/></svg><b>{C['dien_thoai']}</b></a><a class="lh" href="{C['ban_do']}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5.25 7 13 7 13s7-7.75 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.500a2.5 2.500 0 0 1 0 5z"/></svg><span>{C['dia_chi']}</span></a></div></header>
<nav class="menu" aria-label="Menu chính"><div class="in"><button type="button" id="mo-menu" aria-expanded="false" aria-controls="muc" aria-label="Menu chính" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5h18M3 12h18M3 19h18"/></svg></button><div class="mn" id="muc">{nav}</div><div class="dk2"><a href="{r}dang-ky-xe-may/"{' aria-current=page' if path=='dang-ky-xe-may/' else ''}><svg viewBox="0 0 26 24" aria-hidden="true"><circle cx="5" cy="16" r="3.6"/><circle cx="21" cy="16" r="3.6"/><path d="M5 16l4-6h7l-5 6H5m16 0L16 5h-3M9 10L5 8H2"/></svg><span>Đăng ký <span>xe máy</span></span></a><a class="oto" href="{r}dang-ky-o-to/"{' aria-current=page' if path=='dang-ky-o-to/' else ''}><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 17v-5l2-2 2-5h10l2 5 2 2v5H3zm2-7h14M5 17v2m14-2v2M6 14h2m8 0h2"/></svg><span>Đăng ký <span>ô tô</span></span></a>
<a class="tap-chip" href="{E(C['lien_ket']['tapxe'])}" target="_blank" rel="noopener" aria-label="Đăng ký tập xe chip xe máy A1, A (mở thẻ mới)">
<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M7 3v4m10-4v4M3 10h18m-12 5 2 2 4-4"/></svg>
<span><span class="dk-text">Đăng ký </span>tập xe chip<small>Xe máy A1, A</small></span></a></div></div></nav>
<main>{body}</main>
<footer class="band"><div class="in"><div><img class="lg" src="{r}anh/logo.webp" width="144" height="144" alt="" loading="lazy"><h2>{C['ten_web']}</h2>{CQ}<p>Đây không phải trang của cơ quan nhà nước.</p></div><div><p><b>Nơi học và nộp hồ sơ</b><br>Trung tâm đào tạo thi cấp GPLX Hà Nam (Xuân Thủy)<br>{C['dia_chi']}</p><p><a href="{C['ban_do']}">Xem trên Google Maps</a></p></div><div><p><b>Tư vấn và đăng ký</b><br><a href="{Z}" target="_blank" rel="noopener">Nhắn Zalo {C['dien_thoai']}</a><br><a href="{T}">Gọi {C['dien_thoai']}</a></p><p><a href="{r}dang-ky-xe-may/">Đăng ký xe máy</a><br><a href="{r}dang-ky-o-to/">Đăng ký ô tô</a><br><a href="{E(C['lien_ket']['hoconline'])}" target="_blank" rel="noopener">Học lý thuyết online</a><br><a href="{E(C['lien_ket']['nhaphoc'])}" target="_blank" rel="noopener">Xem hồ sơ của tôi</a></p><p><a href="{r}thi-thuc-hanh-a1/#video-a1">Video hướng dẫn thi A1</a></p><p><a href="{r}doi-bang/">Dịch vụ đổi bằng</a></p><p><a href="{r}quyen-rieng-tu/">Quyền riêng tư</a></p></div></div></footer>
<div class="bot"><div class="pan" id="pan" role="dialog" aria-label="Hỏi nhanh" hidden><h2>Hỏi nhanh</h2><div class="log" id="log" aria-live="polite"></div><div class="ch" id="ch" data-goc="{r}" data-xemay="{E(C['lien_ket']['nhomxemay'])}" data-oto="{E(C['lien_ket']['nhomoto'])}"></div></div></div>
<nav class="bar" aria-label="Liên hệ nhanh"><a class="a" href="{Z}" target="_blank" rel="noopener" aria-label="Nhắn Zalo" title="Nhắn Zalo">Zalo</a><a class="b" href="{T}" aria-label="Gọi điện" title="Gọi điện"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6.6 10.8a15 15 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1.02z"/></svg></a><button type="button" id="mo" aria-expanded="false" aria-controls="pan" aria-label="Hỏi nhanh" title="Hỏi nhanh"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 3h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2h-8l-5 4v-4H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2z"/></svg></button></nav>
<script type="application/json" id="qa">{qa}</script><script src="{r}app.js?v={VJ}"></script>
<script type="module" src="https://static.cloudflareinsights.com/beacon.min.js" data-cf-beacon='{{"token": "{C['cloudflare_token']}"}}'></script>
</body></html>'''
    f=P/path/'index.html' if path!='404' else P/'404.html'; f.parent.mkdir(parents=True,exist_ok=True); f.write_text(h,'utf-8')
    if index: urls.append((path,ngay or C['cap_nhat']))
def vun(*x): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":f'{B}/{u}'} for i,(n,u) in enumerate(x)]}
trang('',f'Học và thi bằng lái xe ở Phủ Lý, Ninh Bình | {C["ten_web"]}',f'Học và thi bằng lái A1, A, B, C1 tại Phủ Lý, tỉnh Ninh Bình (Hà Nam cũ). A1 học phí {C["gia"]["A1"]}, học lý thuyết online. Đăng ký cá nhân, tự đến hoặc chọn xe đón theo nhóm.',trang_chu(C,(R/'src/bus.svg').read_text('utf-8')),'',[{"@context":"https://schema.org","@type":"WebSite","name":C['ten_web'],"alternateName":["Xuân Thủy GPLX","Trung tâm đào tạo thi cấp GPLX Hà Nam (Xuân Thủy)",B.split('//')[1]],"url":B+'/',"inLanguage":"vi"}])
trang('hoc-phi/','Học phí bằng lái A1, A, B, C1 ở Phủ Lý, Ninh Bình',f'Học phí từng hạng tại Xuân Thủy: A1 {C["gia"]["A1"]}, A {C["gia"]["A"]}, B {C["gia"]["B"]}, C1 {C["gia"]["C1"]}. Cách đóng và ưu đãi nhóm.',hoc_phi(C),'hoc-phi/',[vun(('Trang chủ',''),('Học phí','hoc-phi/'))])
b0,*bs=BAI
the=lambda b:f'<a href="{{r}}{b["url"]}/" data-c="{b["muc"]}"><small>{b["muc"]}, {D(b["ngay"])}</small><b>{b["ten"]}</b><span>{b["tom"]}</span></a>'
cats=['Tất cả']+list(dict.fromkeys(b['muc'] for b in BAI))
art2='<div class="art2" aria-hidden="true"><div><small>Xe máy<br>P. Hà Nam</small><b>17/1</b><b>26/1</b></div><i></i><div class="to"><small>Ô tô<br>P. Hà Nam</small><b>14/1</b><b>20/1</b><b>29/1</b></div></div>'
trang('tin-tuc/','Tin tức giấy phép lái xe: lịch thi, quy định mới, đổi bằng','Lịch thi bằng lái tỉnh Ninh Bình, quy định mới về thi, đổi bằng, cấp lại, các hạng giấy phép lái xe. Cập nhật khi có thay đổi.',
 '<div class="band"><div class="in"><h1>Tin tức giấy phép lái xe</h1><p>Lịch thi tỉnh Ninh Bình, quy định mới, đổi bằng và các hạng. Quy định thay đổi thì chúng tôi sửa bài và ghi lại ngày cập nhật.</p><div class="cats" id="cats" role="group" aria-label="Chuyên mục">'+''.join(f'<button type="button" aria-pressed="{"true" if i==0 else "false"}">{c}</button>' for i,c in enumerate(cats))+f'</div><div id="paper"><div class="paper"><a class="top" href="{{r}}{b0["url"]}/" data-c="{b0["muc"]}">{art2}<small>{b0["muc"]}, {D(b0["ngay"])}</small><h2>{b0["ten"]}</h2><span>{b0["tom"]}</span></a><div class="side">'+''.join(map(the,bs[:3]))+'</div></div><div class="side luoi">'+''.join(map(the,bs[3:]))+'</div></div></div></div>','tin-tuc/',[vun(('Trang chủ',''),('Tin tức','tin-tuc/'))])
L=lambda k,t:f'<a href="{{{k}}}" target="_blank" rel="noopener">{t}</a>'
loai=lambda b:b.get('k') or ('oto' if b['muc']=='Học ô tô' else 'doi' if b['muc']=='Đổi bằng' else 'chung' if b['muc'] in('Các hạng','Quy định mới') else 'xm')
SAO='4,9 sao từ 216 đánh giá trên Google Maps (24/12/2026)'
CUOI={'xm':('Đang tính học bằng xe máy ở Phủ Lý?',[f'{L("hoconline","Học lý thuyết online")}, rảnh lúc nào học lúc đó','<a href="{r}dua-don/">Chọn xe đón theo nhóm</a> nếu cần',f'{L("tapxe","Hẹn giờ tập xe chip")} trước khi thi','Học phí A1 {A1}, A {A}, chưa gồm khám sức khỏe',SAO],('nophoso','Nộp hồ sơ online')),
'oto':('Đang tính học lái ô tô ở Phủ Lý?',['Học phí hạng B {B}, C1 {C1}, nộp trước 50%','Đã gồm tiền <a href="{r}chay-dat-la-gi/">chạy DAT</a>',f'{L("hoconline","Lý thuyết học online")}, thực hành cuối tuần hoặc ngoài giờ','Đi từ 2 người giảm 500.000đ mỗi người','Giáo viên đưa đón ngày thi'],('formoto','Điền phiếu học ô tô')),
'doi':('Cần đổi bằng ở Phủ Lý?',['Nhận làm hồ sơ đổi bằng, cấp lại bằng','Phí liên hệ, báo trước khi làm','Bằng xe máy và ô tô','Bằng do công an cấp',SAO],('doi','Xem dịch vụ đổi bằng')),
'chung':('Cần học bằng lái ở Phủ Lý?',['Xe máy: A1 {A1}, A {A}','Ô tô: B {B}, C1 {C1}',f'{L("hoconline","Lý thuyết học online")}','<a href="{r}dua-don/">Chọn xe đón theo nhóm</a> nếu cần',SAO],None)}
def cuoi_doi(b,h,ds): return f'<div class="band about"><div class="in"><div><h2>{h}</h2><p>{b["noi"]}</p><p>Trung tâm đào tạo thi cấp GPLX Hà Nam (Xuân Thủy), {C["dia_chi"]}.</p><div class="row"><a class="btn y" href="{{zalo}}" target="_blank" rel="noopener">Nhắn Zalo hỏi phí</a><a class="btn o" href="{{r}}doi-bang/">Xem dịch vụ đổi bằng</a></div></div><ul>'+''.join(f'<li>{x}</li>' for x in ds)+'</ul></div></div>'
def cuoi(b):
    h,ds,nut=CUOI[loai(b)]
    if nut and nut[0]=='doi': return cuoi_doi(b,h,ds)
    return f'<div class="band about"><div class="in"><div><h2>{h}</h2><p>{b["noi"]}</p><p>Trung tâm đào tạo thi cấp GPLX Hà Nam (Xuân Thủy), {C["dia_chi"]}.</p><div class="row"><a class="btn y" href="{{zalo}}" target="_blank" rel="noopener">Nhắn Zalo tư vấn</a>'+(f'<a class="btn o" href="{{{nut[0]}}}" target="_blank" rel="noopener">{nut[1]}</a>' if nut else '<a class="btn o" href="{r}gioi-thieu/">Xem trung tâm</a>')+'</div></div><ul>'+''.join(f'<li>{x}</li>' for x in ds)+'</ul></div></div>'
for b in BAI:
    khac=[x for x in BAI if x is not b]; i=BAI.index(b); khac=khac[i:]+khac[:i]; khac=sorted(khac,key=lambda x:loai(x)!=loai(b))[:4]
    ng=''.join(f'<li><a href="{u}">{t}</a></li>' for t,u in b['nguon'])
    trang(b['url']+'/',b['ten'],b['tom'],f'''<div class="band"><article class="in"><div class="art"><p class="crumb"><a href="{{r}}tin-tuc/">Tin tức</a>, {b["muc"].lower()}</p><h1>{b["ten"]}</h1><p class="small">Cập nhật <time datetime="{b["ngay"]}">{D(b["ngay"])}</time></p><p class="lead">{b["lead"]}</p>{video_a1(C,moc=True) if b.get("phim_a1") else anh(*b["anh"],to=True) if b.get("anh") else ""}</div>{b["than"]}{f'<div class="art"><h2>Nguồn tham khảo</h2><ul class="small">{ng}</ul></div>' if ng else ''}</article></div>
{cuoi(b)}
<div class="band"><div class="in"><h2>Bài khác</h2><div class="more">{"".join(f'<a href="{{r}}{x["url"]}/">{x["ten"]}</a>' for x in khac)}</div></div></div>''','tin-tuc/',
    [{"@context":"https://schema.org","@type":"Article","headline":b['ten'],"description":b['tom'],"datePublished":b.get("ngay_dang",b["ngay"]),"dateModified":b['ngay'],"inLanguage":"vi","mainEntityOfPage":f'{B}/{b["url"]}/',"image":f'{B}/anh/{(b.get("anh") or ("san-tap-xe-chip",))[0]}.webp',"author":{"@type":"Organization","name":C['ten_web'],"url":B+'/',"logo":B+'/anh/logo.png'}},vun(('Trang chủ',''),('Tin tức','tin-tuc/'),(b['ten'],b['url']+'/'))],ngay=b['ngay'],og=(b.get('anh') or ('san-tap-xe-chip',))[0])
trang('hoi-dap/','Hỏi đáp về học và thi bằng lái','Học phí A1, xe đón, giấy tờ, học lý thuyết, thi trượt, bằng hết hạn: trả lời ngắn các câu hay hỏi khi học lái xe ở Phủ Lý.','<div class="band"><div class="in faq"><h1>Hỏi đáp</h1>'+''.join(f'<details open><summary>{q}</summary><p>{a}</p></details>' for q,a in HOI)+'<div class="row" style="margin-top:24px"><a class="btn" href="{zalo}" target="_blank" rel="noopener">Hỏi thêm qua Zalo</a></div></div></div>','hoi-dap/',[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":re.sub('<[^>]+>','',a)}} for q,a in HOI]}])
trang('thi-thu-a1/','Thi thử lý thuyết lái xe máy và ô tô','Chọn hạng bằng, luyện đề ngẫu nhiên trên bộ 600 câu, xem điểm và ôn lại câu sai ngay sau mỗi bài.',on_thi(C['thi_thu'],V('thi/thi.js')),'thi-thu-a1/',[vun(('Trang chủ',''),('Ôn thi','thi-thu-a1/'))],og='lop-ly-thuyet')
trang('gioi-thieu/','Trung tâm GPLX Xuân Thủy ở Phủ Lý, Ninh Bình','Trung tâm đào tạo thi cấp GPLX Hà Nam (Xuân Thủy): văn phòng, lớp lý thuyết, sân tập xe chip, xe tập lái, địa chỉ và bản đồ.',gioi_thieu(C),'gioi-thieu/',[vun(('Trang chủ',''),('Giới thiệu','gioi-thieu/'))],og='van-phong')
trang('dua-don/','Xe đưa đón học lái xe ở Phủ Lý, Ninh Bình: giờ đón, phạm vi, quy trình','Xe đón tất cả các ngày trong tuần, trong khoảng 30–40 km quanh Phủ Lý, đưa đi làm hồ sơ, khám sức khỏe, tập xe rồi chở về. Nhóm từ 3 người, ít hơn thì ghép.',dua_don(C),'dua-don/',[vun(('Trang chủ',''),('Đưa đón','dua-don/'))],og='xe-dua-don')
trang('doi-bang/','Dịch vụ đổi bằng lái xe ở Phủ Lý, Ninh Bình','Nhận làm hồ sơ đổi bằng, cấp lại bằng lái xe máy, ô tô tại Phủ Lý. Giấy tờ cần có, các bước, thời gian. Phí liên hệ Zalo 0986 106 999.',doi_bang(C),None,[vun(('Trang chủ',''),('Đổi bằng','doi-bang/')),{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in HOI_DOI]}],og='van-phong')
trang('lien-he/','Liên hệ và chỉ đường đến trung tâm GPLX Xuân Thủy',f'{C["dia_chi"]}. Zalo và điện thoại {C["dien_thoai"]}. Giờ mở cửa và đường đi.',lien_he(C),'lien-he/',[vun(('Trang chủ',''),('Liên hệ','lien-he/'))])
trang('dang-ky-xe-may/','Đăng ký học và thi bằng lái xe máy A1, A ở Phủ Lý, Ninh Bình',f'Điền phiếu đăng ký học, thi bằng lái xe máy tại GPLX Xuân Thủy. A1 học phí {C["gia"]["A1"]}, A {C["gia"]["A"]}. Trung tâm gọi lại để xếp lịch.',dang_ky_xe_may(C),None,[vun(('Trang chủ',''),('Đăng ký xe máy','dang-ky-xe-may/'))])
trang('dang-ky-o-to/','Đăng ký học lái xe ô tô hạng B, C1 ở Phủ Lý, Ninh Bình',f'Đăng ký học lái ô tô tại GPLX Xuân Thủy. Hạng B {C["gia"]["B"]}, C1 {C["gia"]["C1"]}, nộp trước 50%, học cuối tuần hoặc ngoài giờ.',dang_ky_o_to(C),None,[vun(('Trang chủ',''),('Đăng ký ô tô','dang-ky-o-to/'))],og='xe-tap-lai')
trang('quyen-rieng-tu/','Quyền riêng tư','Trang nhận thông tin gì khi bạn điền phiếu đăng ký, dùng vào việc gì, và cách yêu cầu sửa hoặc xóa.',chinh_sach(C))
trang('404','Không tìm thấy trang','Trang không tồn tại.','<div class="band"><div class="in"><h1>Không tìm thấy trang này</h1><p>Địa chỉ có thể đã đổi. Bạn xem danh sách bài hướng dẫn hoặc nhắn Zalo để hỏi.</p><div class="row"><a class="btn" href="{r}tin-tuc/">Xem tin tức</a><a class="btn o" href="{r}">Về trang chủ</a></div></div></div>',index=False,r='/')
(P/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'<url><loc>{B}/{u}</loc><lastmod>{d}</lastmod></url>\n' for u,d in urls)+'</urlset>\n')
(P/'so-do-trang.xml').write_text((P/'sitemap.xml').read_text())  # tên thứ hai cho Search Console, vì sitemap.xml bị báo không tìm nạp được
# Tệp xác minh Google Search Console cho xuanthuygplx.vn, không xóa
(P/'googlea475a8e7fbf15ab2.html').write_text('google-site-verification: googlea475a8e7fbf15ab2.html')
(P/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {B}/sitemap.xml\nSitemap: {B}/so-do-trang.xml\n')
print(len(urls),'trang')
