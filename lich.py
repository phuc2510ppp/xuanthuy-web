"""Tách lịch thi chung thành lịch xe máy và lịch ô tô. Tháng mới: chỉ sửa bài lich-thi và THANG."""
import re
THANG='1/2027'
def vung(noi): return 0 if 'phường Hà Nam' in noi else 1 if re.search('Trung Sơn|Hoa Lư|Yên Thắng',noi) else 2
TEN=['Phủ Lý và khu Hà Nam cũ','Ninh Bình cũ','Nam Định cũ']
def ngay(L):
    d=list(dict.fromkeys(re.search('<b>(.*?)</b>',r).group(1) for r in L))
    return d[0] if len(d)==1 else ', '.join(d[:-1])+' và '+d[-1]
def tach(b):
    H=re.findall(r'<tr data-d=.*?</tr>',b['than'],re.S)
    C=lambda r:re.findall(r'<td>(.*?)</td>',r,re.S)
    moto=[r for r in H if re.match('A',C(r)[2])]; oto=[r for r in H if r not in moto]
    o=[]
    for L,u,xe,k in((moto,'lich-thi-xe-may-ninh-binh','xe máy','xm'),(oto,'lich-thi-o-to-ninh-binh','ô tô','oto')):
        V=[[r for r in L if vung(C(r)[1])==i] for i in range(3)]
        xm=k=='xm'
        t=''.join(f'<h2>{TEN[i]}: thi {xe} ngày {ngay(v)}</h2><div class="scroll"><table><thead><tr><th>Ngày</th><th>Nơi thi</th><th>Hạng</th><th>Số người thi</th></tr></thead><tbody>'+''.join(v)+'</tbody></table></div>' for i,v in enumerate(V) if v)
        t+='<h2>Có chắc chắn thi đúng ngày này không?</h2><p>Đây là lịch dự kiến của Phòng CSGT, có thể đổi. Gần ngày thi, nơi bạn học sẽ nhắn lại. Xem <a href="{r}lich-thi/">ảnh thông báo gốc</a>.</p><h2>Bây giờ nộp hồ sơ có kịp thi tháng này không?</h2><p>Tùy danh sách của kỳ đó đã chốt chưa. Bạn nhắn Zalo hỏi, đừng đợi sát ngày.</p><h2>Thi ở đâu gần Phủ Lý?</h2><p>Tại phường Hà Nam. Xem <a href="{r}san-thi-phu-ly-ha-nam/">địa chỉ hai sân thi</a>.</p>'
        t+=('<h2>Chuẩn bị gì trước khi thi?</h2><ul><li><a href="{r}on-ly-thuyet-a1/">Ôn 250 câu lý thuyết</a></li><li><a href="{r}thi-thuc-hanh-a1/">Tập 4 bài thực hành</a></li><li><a href="{r}ngay-di-thi-bang-lai/">Đồ cần mang ngày đi thi</a></li></ul>' if xm else '<h2>Chuẩn bị gì trước khi thi?</h2><ul><li><a href="{r}thi-bang-lai-o-to/">Ba phần thi hạng B</a></li><li><a href="{r}sa-hinh-o-to-hang-b/">11 bài sa hình</a></li><li>B01 trong bảng là hạng B số tự động</li></ul>')
        o.append(dict(url=u,muc='Lịch thi',k=k,ngay=b['ngay'],ten=f'Lịch thi bằng lái {xe} tháng {THANG} tại Ninh Bình',
         tom=f'{len(L)} kỳ thi {xe} trong tỉnh. Khu Phủ Lý thi ngày {ngay(V[0])}.',
         lead=f'Tháng {THANG}, tỉnh Ninh Bình có {len(L)} kỳ thi bằng lái {xe}, vào các ngày {ngay(L)}. Ở Phủ Lý (Hà Nam cũ), bạn thi tại phường Hà Nam ngày {ngay(V[0])}.',
         than='<div class="art">'+t+'</div>',noi=b['noi'],nguon=b['nguon']))
    # Bài riêng cho khu Hà Nam cũ, tự lấy từ lịch chung
    v=lambda L:[r for r in L if vung(C(r)[1])==0]
    m,t=v(moto),v(oto)
    bg=lambda L:'<div class="scroll"><table><thead><tr><th>Ngày</th><th>Nơi thi</th><th>Hạng</th><th>Số người thi</th></tr></thead><tbody>'+''.join(L)+'</tbody></table></div>'
    o.append(dict(url='lich-thi-bang-lai-xe-ha-nam',muc='Lịch thi',k='chung',ngay='2027-01-02',ten=f'Lịch thi bằng lái xe ở Hà Nam tháng {THANG}: xe máy, ô tô',
     tom=f'Xe máy thi ngày {ngay(m)}. Ô tô thi ngày {ngay(t)}. Đều tại phường Hà Nam, Phủ Lý cũ.',
     lead=f'Tháng {THANG}, khu Hà Nam cũ thi bằng lái xe máy ngày {ngay(m)}, thi ô tô ngày {ngay(t)}. Tất cả thi tại phường Hà Nam, tức Phủ Lý cũ.',
     than='<div class="art"><h2>Lịch thi xe máy</h2>'+bg(m)+'<h2>Lịch thi ô tô</h2>'+bg(t)+'<p>Đây là lịch dự kiến của Phòng CSGT Công an tỉnh Ninh Bình, có thể đổi. Bảng này chỉ gồm khu Hà Nam cũ. Xem <a href="{r}lich-thi/">lịch đầy đủ cả tỉnh và ảnh thông báo gốc</a>.</p>'
      '<h2>Bây giờ đăng ký có kịp thi không?</h2><p>Xe máy thường chờ khoảng 2 tuần sau khi làm hồ sơ, nên kỳ gần quá có thể đã chốt danh sách. Ô tô phải học xong khóa, khoảng 3 tháng. Bạn nhắn trung tâm để hỏi kỳ còn kịp.</p>'
      '<h2>Tôi thi ngày nào trong các ngày này?</h2><p>Nơi bạn học sẽ báo. Học ở Xuân Thủy thì ngày thi và số báo danh được nhắn trong nhóm Zalo của lớp.</p>'
      '<h2>Thi ở sân nào, đi thế nào?</h2><p>Xem <a href="{r}san-thi-phu-ly-ha-nam/">các sân thi bằng lái xe ở Hà Nam</a>. Học viên xe máy có xe của trung tâm đưa đón ra sân thi, miễn phí.</p>'
      '<h2>Trước ngày thi cần làm gì?</h2><ul><li><a href="{r}thi-thu-a1/">Làm thử đề lý thuyết</a></li><li><a href="{r}ngay-di-thi-bang-lai/">Xem ngày thi mang gì, làm gì</a></li><li><a href="{r}xac-thuc-dien-tu-khi-thi/">Kiểm tra thẻ căn cước gắn chip</a></li></ul></div>',
     noi='Cần tìm kỳ thi gần nhất còn nhận hồ sơ, bạn nhắn trung tâm để kiểm tra.',nguon=b['nguon']))
    return o
