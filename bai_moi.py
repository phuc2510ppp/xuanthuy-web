"""Các bài viết sâu. Viết gọn: dòng '## ' là tiêu đề, '- ' là gạch đầu dòng, '1. ' là bước, còn lại là đoạn văn."""
from noidung_chung import bang,anh
def viet(*p):
    o=[];ds=None
    def dong():
        nonlocal ds
        if ds:o.append('</ul>' if ds=='ul' else '</ol>');ds=None
    for x in p:
        if x.startswith('<'): dong();o.append(x);continue
        for l in filter(None,(s.strip() for s in x.split('\n'))):
            if l.startswith('## '): dong();o.append(f'<h2>{l[3:]}</h2>')
            elif l[:2] in('- ','1.'):
                k='ul' if l[0]=='-' else 'ol'
                if ds!=k: dong();o.append('<ul>' if k=='ul' else '<ol class="st">');ds=k
                o.append(f'<li>{l[2:].strip()}</li>')
            else: dong();o.append(f'<p>{l}</p>')
    dong();return '<div class="art">'+''.join(o)+'</div>'
N='2026-12-25'
TT108=('Thư viện Pháp luật: Thông tư 108/2026/TT-BCA','https://thuvienphapluat.vn/van-ban/Giao-thong-Van-tai/Thong-tu-108-2026-TT-BCA-sat-hach-cap-giay-phep-lai-xe-704772.aspx')
TRA=('Phòng CSGT Công an tỉnh Ninh Bình: tra kết quả và lịch sát hạch','https://tracuuketquasathach.congan.ninhbinh.gov.vn/')
LICH=('Thông báo lịch sát hạch tháng 1/2027 của Phòng CSGT Công an tỉnh Ninh Bình','https://www.facebook.com/photo/?fbid=122166773870996361')
DB=('Cục Đường bộ Việt Nam: danh sách cơ sở đào tạo lái xe','https://drvn.gov.vn/upload/2006538/fck/view.pdf')
MOI=[
dict(url='san-thi-phu-ly-ha-nam',muc='Sân thi',k='chung',ngay='2027-01-02',ten='Các sân thi bằng lái xe ở Hà Nam hiện nay: địa chỉ, thi hạng gì?',
 tom='Hà Nam cũ hiện có hai sân thi, đều ở phường Hà Nam, Phủ Lý cũ. Nơi nào thi xe máy, nơi nào thi ô tô, và cách chuẩn bị trước khi đến.',
 lead='Theo lịch tháng 1/2027, Hà Nam cũ có hai sân thi bằng lái xe, đều ở phường Hà Nam (Phủ Lý cũ): sân Việt Úc ở tổ dân phố Mạc và Trung tâm đào tạo sát hạch lái xe Hà Nam ở Hoàng Lý. Tháng 1/2027, xe máy thi ngày 17/1 và 26/1, ô tô thi ngày 14/1, 20/1 và 29/1.',
 than=viet(bang(['Nơi thi','Địa chỉ','Thi gì trong tháng 1/2027'],['<b>Trường trung cấp nghề GT và XD Việt Úc</b>','Tổ dân phố Mạc, phường Hà Nam<br><span class="small">trước là thôn Mạc, xã Tiên Tân, Phủ Lý</span>','Ô tô: 14/1, 20/1, 29/1<br>Xe máy: 26/1'],['<b>Trung tâm đào tạo sát hạch lái xe Hà Nam</b>','Hoàng Lý, phường Hà Nam','Xe máy: 17/1, 26/1']),
 '''Lịch do Phòng CSGT báo và có thể đổi. Bạn xem <a href="{r}lich-thi/">lịch thi đầy đủ cả tỉnh</a> trước khi sắp xếp công việc.
 ## Sân Việt Úc
 Tên đầy đủ là Trường trung cấp nghề Giao thông và Xây dựng Việt Úc. Địa chỉ cũ là thôn Mạc, xã Tiên Tân, thành phố Phủ Lý. Sân này có cả kỳ thi ô tô và xe máy. <a href="https://www.google.com/maps/search/?api=1&amp;query=Trung+t%C3%A2m+%C4%91%C3%A0o+t%E1%BA%A1o+v%C3%A0+s%C3%A1t+h%E1%BA%A1ch+l%C3%A1i+xe+Vi%E1%BB%87t+%C3%9Ac" target="_blank" rel="noopener">Mở bản đồ sân Việt Úc</a>.
 ## Trung tâm đào tạo sát hạch lái xe Hà Nam
 Sân ở Hoàng Lý, tháng 1/2027 thi xe máy. Trên Google Maps có vài điểm tên gần giống nhau, dễ đi nhầm. Bạn hãy hỏi nơi mình học để lấy đúng vị trí trước ngày thi.
 ## Phường Hà Nam có phải Phủ Lý cũ không?
 Đúng. Sau khi sáp nhập, một phần thành phố Phủ Lý cũ thành phường Hà Nam, thuộc tỉnh Ninh Bình. Giấy báo thi bây giờ ghi "phường Hà Nam", nhiều người tưởng là nơi khác.
 ## Tôi thi ở sân nào?
 Bạn không tự chọn sân. Nơi bạn học gửi danh sách lên Phòng CSGT, có lịch rồi mới biết ngày và sân. Học ở Xuân Thủy thì trung tâm nhắn cho bạn trước.
 ## Hai sân này thi có khác nhau không?
 Bài thi giống nhau, vì chấm theo một quy định chung. Khác nhau ở mặt sân, độ dốc, chỗ quay xe và chiếc xe bạn được giao. Vì vậy nên đến sớm, đi bộ một vòng để nhìn đường vào, đường ra của từng bài.
 ## Đến sân cần nhớ gì?
 - Mang thẻ căn cước gắn chip, thẻ còn nguyên.
 - Đến sớm hơn giờ hẹn. Buổi sáng sân làm việc từ 6h00, buổi chiều từ 13h15.
 - Từ 1/1/2027 phải <a href="{r}xac-thuc-dien-tu-khi-thi/">xác nhận danh tính bằng thiết bị</a> trước khi thi.
 - Gửi điện thoại, đồng hồ thông minh bên ngoài phòng thi.
 - Đi giày dép bám chân, đừng đi dép lê.
 ## Có được tập trước tại sân thi không?
 Phòng CSGT nhắc người thi liên hệ trung tâm sát hạch để xếp giờ tập trước ngày thi. Bạn cũng nên tập quen xe gắn chip trước đó. Trung tâm Xuân Thủy có sân riêng ở đường Phú Quý, KĐT Tiến Lộc, <a href="{tapxe}" target="_blank" rel="noopener">hẹn giờ tập tại đây</a>.
 ## Thi xong xem điểm ở đâu?
 Công an tỉnh có trang tra kết quả riêng. Xem <a href="{r}tra-ket-qua-thi-bang-lai/">cách tra kết quả thi</a>.'''),
 noi='Bạn có thể đăng ký một mình và học lý thuyết online. Khi làm hồ sơ, bạn tự đến hoặc chọn xe đón theo nhóm. Trung tâm sẽ nhắn ngày giờ và địa điểm thi.',
 nguon=[LICH,DB,TRA]),
dict(url='san-thi-ninh-binh',muc='Sân thi',k='chung',ngay=N,ten='Các sân thi bằng lái xe ở tỉnh Ninh Bình',
 tom='12 điểm thi xe máy, ô tô có lịch trong tháng 1/2027, chia theo khu Hà Nam cũ, Ninh Bình cũ và Nam Định cũ.',
 lead='Tháng 1/2027, tỉnh Ninh Bình có 12 điểm thi bằng lái. Khu Hà Nam cũ có 2 điểm, Ninh Bình cũ có 4 điểm, Nam Định cũ có 6 điểm. Có điểm chỉ thi xe máy, có điểm chỉ thi ô tô.',
 than=viet('## Khu Hà Nam cũ',bang(['Nơi thi','Ở đâu','Thi gì'],['Trường TC nghề GT và XD Việt Úc','TDP Mạc, phường Hà Nam','Ô tô và xe máy'],['TT đào tạo sát hạch lái xe Hà Nam','Hoàng Lý, phường Hà Nam','Xe máy']),
 'Chi tiết từng nơi ở bài <a href="{r}san-thi-phu-ly-ha-nam/">các sân thi ở Hà Nam hiện nay</a>.\n## Khu Ninh Bình cũ',bang(['Nơi thi','Ở đâu','Thi gì'],['TT GDNN Nam Tam Điệp','Phường Trung Sơn','Ô tô và xe máy'],['Trường GTVT, cơ sở Hoa Lư','Phường Hoa Lư','Xe máy'],['TT dạy nghề GTVT Thành Nam','Đường Triệu Việt Vương, phường Hoa Lư','Ô tô và xe máy'],['Trường CĐ Cơ điện, nông nghiệp và Môi trường','TDP Đồi cao 2, phường Yên Thắng','Ô tô']),
 '## Khu Nam Định cũ',bang(['Nơi thi','Ở đâu','Thi gì'],['Trường GTVT','Phường Trường Thi','Ô tô và xe máy'],['Trường GTVT','Xã Hải Hưng','Xe máy'],['Trường Trung cấp Đại Lâm','Quốc lộ 10, phường Thiên Trường','Ô tô và xe máy'],['TT đào tạo, sát hạch lái xe Yên Phong','Xã Ý Yên','Xe máy'],['Trường Trung cấp công nghệ số 8','Phường Vị Khê','Xe máy'],['TT số 3, Trường CĐ nghề số 20','Phường Vị Khê','Xe máy']),
 '''Cột "Thi gì" lấy theo lịch tháng 1/2027. Tháng khác có thể khác. Ngày cụ thể xem ở <a href="{r}lich-thi/">lịch thi tháng 1/2027</a>.
 ## Tôi ở Hà Nam cũ có phải xuống Ninh Bình, Nam Định thi không?
 Thường không cần, vì phường Hà Nam có đủ kỳ thi xe máy và ô tô. Tuy vậy sân nào là theo danh sách được duyệt, nên bạn hỏi lại nơi mình học.
 ## Muốn đổi sang sân gần nhà hơn thì sao?
 Bạn không tự đổi được. Hãy nói với nơi bạn học ngay từ lúc nộp hồ sơ, đừng đợi đến khi có danh sách.
 ## Có lịch rồi mà bận thì sao?
 Báo nơi học càng sớm càng tốt để được xếp kỳ sau. Bỏ thi thì <a href="{r}gia-thi-a1/">phí thi đã nộp không lấy lại được</a>.
 ## Hỏi chính thức ở đâu?
 Phòng CSGT Công an tỉnh Ninh Bình ở đường Đinh Tất Miễn, phường Hoa Lư. Số hỏi về bằng lái là 0908 310 186.'''),
 noi='Bạn ở quanh Phủ Lý thì học ngay gần nhà. Trung tâm lo hồ sơ, xếp danh sách thi và nhắn lịch cho bạn.',
 nguon=[LICH,DB,TRA]),
dict(url='tra-ket-qua-thi-bang-lai',muc='Thủ tục',k='xm',ngay=N,ten='Tra kết quả thi bằng lái xe Ninh Bình ở đâu?',
 tom='Trang tra kết quả của Công an tỉnh, cần nhập gì và khi nào có bằng trên điện thoại.',
 lead='Bạn vào trang tra kết quả sát hạch của Phòng CSGT Công an tỉnh Ninh Bình, chọn hạng xe, nơi thi, rồi nhập số báo danh và ngày thi.',
 than=viet('''## Các bước tra kết quả
 1. Mở <a href="https://tracuuketquasathach.congan.ninhbinh.gov.vn/" style="overflow-wrap:anywhere">tracuuketquasathach.congan.ninhbinh.gov.vn</a>.
 1. Chọn <b>Mô tô</b> nếu thi xe máy, <b>Ô tô</b> nếu thi ô tô.
 1. Chọn nơi bạn đã thi.
 1. Nhập số báo danh và ngày thi.
 1. Bấm <b>Tra cứu</b>.
 ## Không nhớ số báo danh thì sao?
 Hỏi lại nơi bạn học, họ giữ danh sách. Lần sau, có số báo danh thì bạn chụp lại ngay.
 ## Tra không thấy kết quả là trượt à?
 Chưa chắc. Có thể kết quả chưa được đưa lên, hoặc bạn chọn nhầm nơi thi, nhầm ngày. Thử lại sau, vẫn không thấy thì gọi 0908 310 186 của Phòng CSGT.
 ## Đỗ rồi bao lâu có bằng?
 Bằng điện tử có sau khoảng 2 giờ kể từ khi có kết quả đỗ. Bằng thẻ có sau, bạn hỏi nơi học ngày nhận.
 ## Xem bằng trên điện thoại thế nào?
 Mở VNeID, vào ví giấy tờ và thêm giấy phép lái xe. Làm theo bài <a href="{r}bang-lai-tren-vneid/">bằng lái trên VNeID</a>.
 ## Trượt thì làm gì tiếp?
 Đỗ lý thuyết mà trượt thực hành thì chỉ thi lại thực hành trong vòng 1 năm. Xem <a href="{r}thi-truot-thi-lai/">cách thi lại</a>.'''),
 noi='Học viên của trung tâm vào mục nhập học để xem hồ sơ của mình, hoặc nhắn Zalo hỏi số báo danh.',
 nguon=[TRA,('Công an tỉnh Ninh Bình: có số giấy phép lái xe sau 2 giờ','https://congan.ninhbinh.gov.vn/phong-canh-sat-giao-thong-cong-an-tinh-ninh-binh-sau-1-nam-sap-nhap-dot-pha-cai-cach-tthc-sinh-so-gplx-sau-2-gio-da-chinh-thuc-dua-vao-thong-tu-cua-bca')]),
dict(url='thi-thuc-hanh-a1',muc='Ôn thi',k='xm',ngay_dang=N,ngay='2026-12-30',phim_a1=True,anh=('san-tap-xe-chip','Sân tập xe gắn chip của trung tâm'),ten='Hướng dẫn thi sa hình A1 qua 4 bài liên hoàn',
 tom='Xem video 2 phút 14 giây của GPLX Xuân Thủy để nhớ lối ra vòng số 8, cách chuyển bài và những lỗi cần tránh khi thi xe máy A1.',
 lead='Ra khỏi vòng số 8 ở đâu? Xem từ giây 32 để theo xe qua nửa hình số 3, rồi cua vào đường thẳng. Bạn có thể chọn từng đoạn bên dưới video.',
 than=viet('''## Từ vòng số 8 đến vạch kết thúc
 1. <b>Vòng số 8.</b> Khi có hiệu lệnh, đi đến cửa vào và rẽ phải. Đi trọn một vòng số 8 rồi đi tiếp nửa hình số 3 đến cửa ra. Trong video, đường màu xanh lá chỉ đoạn đi tiếp này.
 1. <b>Đường thẳng.</b> Ra khỏi hình, nhìn về đầu đường hẹp. Cua theo lối nối và chỉnh cả hai bánh thẳng hàng trước khi vào giữa hai vạch.
 1. <b>Đường có vạch cản.</b> Trong video, xe vòng sang phải ở cuối đường thẳng, rồi lần lượt đi qua các khoảng trống giữa năm vạch cản xen kẽ.
 1. <b>Đường gồ ghề.</b> Qua vạch cản cuối, xe vòng sang trái, vào giữa hai vạch giới hạn và đi hết các gờ trước khi về đích.
 Sơ đồ và người lái trong video là hình minh họa. Khi đến sân, bạn đi theo mũi tên và hướng dẫn tại sân vì vị trí các đoạn cua có thể khác.
 Muốn tập thử tại Phủ Lý, Ninh Bình? Bạn có thể <a href="{tapxe}" target="_blank" rel="noopener">hẹn giờ tập xe chip</a> tại sân Phú Quý hoặc <a href="{nophoso}">đăng ký học xe máy</a>.
 ## Thi thực hành A1 cần bao nhiêu điểm?
 Thang điểm là 100. Bạn cần đạt từ 80 điểm và không mắc lỗi bị đình chỉ sát hạch.''',bang(['Lỗi','Kết quả'],['Bánh xe đè vạch','Trừ 5 điểm mỗi lần'],['Chống chân xuống đất','Trừ 5 điểm mỗi lần'],['Xe chết máy','Trừ 5 điểm mỗi lần'],['Quá 10 phút','Trừ 5 điểm mỗi phút'],['Đi sai thứ tự bài','<b>Trượt ngay</b>'],['Cả hai bánh ra khỏi hình','<b>Trượt ngay</b>'],['Đổ xe','<b>Trượt ngay</b>']),
 '''## Đi vòng số 8 thế nào cho chắc?
 1. <b>Vào số thấp và giữ ga đều.</b> Lúc mạnh lúc nhẹ thì xe giật, dễ chống chân.
 1. <b>Mắt nhìn trước 2–3 mét</b> theo hướng muốn đi. Cúi nhìn bánh trước là tay lái loạng choạng.
 1. <b>Cho bánh trước đi gần vạch ngoài.</b> Bánh sau luôn cắt vào trong, đi sát vạch trong là bánh sau đè vạch.
 1. <b>Rà nhẹ phanh sau</b> nếu xe trôi nhanh, đừng bóp phanh trước khi đang bẻ lái.
 1. <b>Người ngồi thẳng, vai thả lỏng.</b> Xe nghiêng một chút là bình thường.
 ## Ba phần còn lại có gì cần để ý?''',anh('3d-thang','Vạch đường thẳng: rộng 60 cm, dài 18 m (hình minh họa)'),anh('3d-can','Đường có vạch cản: cứ 4,5 m một vạch, lách trái phải (hình minh họa)'),anh('3d-go-ghe','Đường gồ ghề: dài 15 m, gờ cao 5 cm (hình minh họa)'),'''
 - <b>Đường thẳng:</b> chỉnh xe thẳng trước khi vào, nhìn xa, đi đều ga.
 - <b>Đường có vạch cản:</b> đi chậm, bẻ lái sớm một nhịp để bánh sau kịp theo.
 - <b>Đường gồ ghề:</b> giữ chắc tay lái, ga đều, đừng nhả hết ga giữa chừng.
 ## Thi bằng xe gì?
 Tại trung tâm, hạng A1 tập và thi bằng xe số, hạng A bằng xe côn hoặc xe ga. Xe thi có gắn chip, đè vạch là máy tự trừ điểm.
 ## Sang năm 2027 bài thi có khác không?
 Từ 1/3/2027, vòng số 8 chỉ được đi trong 3 phút, quá 15 giây trừ 5 điểm. Máy và giám khảo còn tính thêm lỗi quên xi nhan, quên chỉnh gương, lái một tay, không cài quai mũ. Từ 1/1/2028 có thêm bài thứ hai gồm 11 tình huống trên đường. Xem <a href="{r}thi-bang-lai-2027/">các thay đổi từ 2027</a>.
 ## Tập bao nhiêu là đủ?
 Đi được vòng số 8 năm lần liền không chống chân thì tương đối yên tâm. Nên tập một buổi trên xe gắn chip, vì xe máy ở nhà nặng nhẹ khác xe thi.'''),
 noi='Sân tập xe chip của trung tâm ở đường Phú Quý, KĐT Tiến Lộc. Bạn hẹn giờ tập online hoặc nhắn Zalo.',
 nguon=[('Bộ Công an, Thông tư 12/2025/TT-BCA, Phụ lục II','https://congbaocdn.chinhphu.vn/CongBaoCP/VanBan/2025/2/44366/55281-1-2025471-47212-2025-tt-bca.pdf'),('Bộ Công an, Thông tư 108/2026/TT-BCA và thời điểm áp dụng','https://chinhphu.vn/?classid=0&docid=218725&pageid=27160'),('Chính phủ: QCVN 15:2026/BCA về sân sát hạch','https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/1.-qcvn-15-2026.pdf'),('Thư viện Pháp luật: điểm đỗ thực hành A1 từ 1/3/2027','https://thuvienphapluat.vn/hoi-dap-phap-luat/tu-132027-thi-bang-lai-a1-bao-nhieu-diem-dau-thuc-hanh-138099575.html'),TT108]),
dict(url='on-ly-thuyet-a1',muc='Ôn thi',k='xm',ngay='2026-12-30',anh=('lop-ly-thuyet','Một buổi học lý thuyết tại trung tâm'),ten='Ôn 250 câu lý thuyết A1 thế nào để đỗ ngay lần đầu?',
 tom='Bộ câu hỏi chia mấy phần, câu điểm liệt là gì, lịch ôn 7 ngày và lớp học online.',
 lead='Đến hết 28/2/2027, đề A1 có 25 câu lấy từ bộ 250 câu, làm trong 19 phút, đúng 21 câu là đỗ. Trong đề có 1 câu điểm liệt, sai câu này là trượt dù các câu khác đúng hết.',
 than=viet('<p><a href="{r}thi-thu-a1/">Ôn thi và mở đề thi thử A1</a></p>','## 250 câu chia thế nào?',bang(['Phần','Số câu ôn','Học ra sao'],['Luật, văn hóa, kỹ thuật lái','125','Đọc hiểu, nhớ các con số tuổi, tốc độ'],['Biển báo','90','Học theo nhóm hình dạng, màu'],['Sa hình, ai được đi trước','35','Học thứ tự ưu tiên']),
 '''## Câu điểm liệt là gì?
 Là những câu về lỗi rất nguy hiểm, ví dụ uống rượu bia rồi lái xe. Bộ câu hỏi có 20 câu như vậy, mỗi đề có 1 câu. Bạn học thuộc 20 câu này trước tiên.
 ## Lịch ôn trong 7 ngày
 1. <b>Ngày 1:</b> 20 câu điểm liệt và phần khái niệm.
 1. <b>Ngày 2–3:</b> luật, tốc độ, độ tuổi, nồng độ cồn.
 1. <b>Ngày 4–5:</b> biển báo. Mỗi ngày 45 câu.
 1. <b>Ngày 6:</b> sa hình.
 1. <b>Ngày 7:</b> làm đề thử liên tục. Câu nào sai thì ghi lại, học riêng câu đó.
 Mỗi ngày bỏ ra 30–45 phút là theo được. Người đi làm ca có thể kéo ra 10 ngày.
 ## Nhớ biển báo sao cho nhanh?
 - Tròn viền đỏ: cấm.
 - Tam giác vàng viền đỏ: báo nguy hiểm phía trước.
 - Tròn xanh: bắt buộc phải làm theo.
 - Vuông hoặc chữ nhật xanh: chỉ dẫn.
 ## Ngã tư, ai được đi trước?
 Xét lần lượt: xe đã vào ngã tư, xe ưu tiên, đường ưu tiên, bên phải không vướng, rồi rẽ phải trước, đi thẳng, rẽ trái sau.
 ## Có học online được không?
 Được. Hạng A1 và A được tự học lý thuyết sau khi đăng ký. Trung tâm có <a href="{hoconline}" target="_blank" rel="noopener">lớp lý thuyết online</a>, vào xem lịch học rồi chọn lớp. Thích học trực tiếp thì đến lớp 12h30 Chủ nhật.
 ## Có bằng ô tô rồi có phải thi lý thuyết A1 không?
 Không, nếu bằng ô tô còn hạn thì được miễn lý thuyết khi thi A1, A.
 ## Không giỏi máy tính có thi được không?
 Được. Bài thi chỉ cần bấm chọn đáp án. Trung tâm cho thi thử trên máy trước, <a href="https://www.youtube.com/watch?v=AT4ZTuDyluc">xem video thi thử</a> để hình dung.
 ## Từ 1/3/2027 thì sao?
 Đề tăng lên 40 câu, làm trong 27 phút, phải đúng 36 câu, và bỏ câu điểm liệt. Muốn thi đề 25 câu thì nên nộp hồ sơ sớm. Xem <a href="{r}thi-bang-lai-2027/">so sánh đề cũ và mới</a>.'''),
 noi='Đăng ký xong, bạn vào lớp lý thuyết online ôn dần, rảnh lúc nào học lúc đó. Bận đi làm vẫn theo được.',
 nguon=[('CafeF: thi bằng lái xe thay đổi gì từ 1/3/2027','https://cafef.vn/tu-1-3-2027-thi-bang-lai-xe-thay-doi-nhung-gi-188261221154418289.chn'),TT108]),
dict(url='ngay-di-thi-bang-lai',muc='Ôn thi',k='xm',ngay=N,ten='Ngày đi thi bằng lái xe: mang gì, làm gì, mấy giờ xong?',
 tom='Từng bước trong ngày thi, đồ cần mang và những lỗi vặt làm nhiều người mất lượt.',
 lead='Bạn mang thẻ căn cước gắn chip, đến sớm và để điện thoại bên ngoài phòng thi. Thi lý thuyết trước, đỗ rồi mới sang thi thực hành. Thi xe máy thường xong trong một buổi, còn chờ lâu hay nhanh là do số người thi.',
 than=viet('''## Tối hôm trước
 - Xem lại giờ hẹn, địa chỉ sân và số báo danh.
 - Để sẵn thẻ căn cước gắn chip vào ví. Thẻ gãy, hỏng chip thì phải làm lại từ trước.
 - Không uống rượu bia. Có cồn trong người là không được thi.
 - Mở VNeID xem tài khoản còn đăng nhập được không.
 ## Trong ngày thi
 1. <b>Đến sân.</b> Buổi sáng làm việc từ 6h00, buổi chiều từ 13h15.
 1. <b>Tìm tên trong danh sách,</b> nhớ số báo danh và nghe phổ biến quy định.
 1. <b>Xác nhận danh tính</b> bằng thiết bị. Quy định này có từ 1/1/2027.
 1. <b>Thi lý thuyết</b> trên máy, có kết quả ngay.
 1. <b>Đỗ lý thuyết thì thi thực hành.</b> Thi ô tô thì lúc nhận xe phải xác nhận danh tính lần nữa.
 1. <b>Nghe kết quả</b> và ký giấy tờ theo hướng dẫn.
 ## Những lỗi vặt hay làm mất lượt
 - Quên căn cước, hoặc chỉ mang ảnh chụp.
 - Mang điện thoại, đồng hồ thông minh vào phòng thi.
 - Bỏ đi ăn đúng lúc gọi tên.
 - Vội đề máy khi chưa nghe hiệu lệnh.
 ## Run quá thì làm sao?
 Hít thở chậm vài nhịp trước khi lên xe. Bạn được sai 4 lỗi nhỏ, nên lỡ đè vạch một lần thì cứ đi tiếp, đừng dừng lại xem và đừng để một lỗi làm mình cuống.
 ## Đi thi bằng xe máy của mình khi chưa có bằng?
 Không nên. Bạn chưa có bằng mà tự lái đến sân thi vẫn bị phạt như bình thường. Hãy nhờ người nhà chở hoặc đi cùng người đã có bằng.
 ## Có xe đón ngày thi không?
 Có. Xe của trung tâm đưa đón ra sân thi, miễn phí. Giờ và chỗ lên xe được nhắn trong nhóm Zalo của lớp. Học viên ô tô được giáo viên đưa đón, không thu thêm tiền.
 ## Đỗ rồi về làm gì?
 Khoảng 2 giờ sau có bằng điện tử. Xem <a href="{r}tra-ket-qua-thi-bang-lai/">cách tra kết quả</a> và <a href="{r}bang-lai-tren-vneid/">đưa bằng vào VNeID</a>.'''),
 noi='Trước ngày thi, trung tâm nhắn cho bạn ngày giờ, địa chỉ sân và nhắc đồ cần mang.',
 nguon=[LICH,TT108]),
dict(url='hoc-bang-xe-may-mat-bao-lau',muc='Thủ tục',k='xm',ngay=N,ten='Học bằng lái xe máy mất bao lâu thì được thi?',
 tom='Phần nào làm xong trong một buổi, phần nào phải chờ và cách để được thi sớm.',
 lead='Phần bạn phải bỏ công chỉ khoảng một buổi làm hồ sơ, tập xe và vài tối ôn lý thuyết. Phần còn lại là chờ kỳ thi. Khu Phủ Lý tháng 1/2027 có hai đợt thi xe máy, ngày 17/1 và 26/1.',
 than=viet(bang(['Việc','Mất bao lâu'],['Khám sức khỏe, chụp ảnh, tập xe chip','Một buổi, 16h00–16h30 Chủ nhật có mặt'],['Ôn lý thuyết online','Khoảng 7–10 ngày, mỗi ngày 30–45 phút'],['Chờ kỳ thi','Thường khoảng 2 tuần, tùy lịch của Phòng CSGT'],['Thi','Một buổi'],['Có bằng điện tử','Khoảng 2 giờ sau khi đỗ']),
 '''## Sao nộp hồ sơ rồi mà chưa được thi ngay?
 Nơi dạy phải gom hồ sơ, lập danh sách gửi Phòng CSGT. Được duyệt rồi mới có ngày thi. Hồ sơ nộp sát ngày thường phải sang kỳ sau.
 ## Làm sao để được thi sớm?
 1. Nộp hồ sơ sớm, đừng đợi đến sát ngày thi mới hỏi.
 1. Xem lại họ tên, ngày sinh trên giấy tờ có khớp căn cước không. Sai một chữ là phải sửa lại hồ sơ.
 1. Đi khám sức khỏe và chụp ảnh trong cùng một buổi.
 1. Ôn lý thuyết ngay từ lúc đăng ký.
 ## Người đi làm cả tuần có học được không?
 Được. Bạn học lý thuyết online lúc 20h thứ Ba và tự đến trung tâm lúc 16h00–16h30 Chủ nhật. Nếu cần đi vào ngày khác, bạn có thể hỏi lịch xe đón theo nhóm.
 ## Có chỗ nào thi hộ hoặc lấy bằng ngay không?
 Không có. Ai hứa "bao đỗ", "không cần thi" là lừa đảo. Bằng giả tra trên hệ thống là lộ, tiền mất mà còn bị xử lý.
 ## Có nên thi trước 1/3/2027 không?
 Nếu bạn đã đủ tuổi thì nên. Trước ngày này đề lý thuyết có 25 câu, sau đó <a href="{r}thi-bang-lai-2027/">tăng lên 40 câu</a>.'''),
 noi='Bạn nhắn Zalo hỏi kỳ thi gần nhất rồi điền phiếu đăng ký. Bạn tự đến lúc 16h00–16h30 Chủ nhật hoặc chọn xe đón theo nhóm nếu cần.',
 nguon=[LICH,TT108]),
dict(url='hoc-bang-lai-hang-a',muc='Các hạng',k='xm',ngay='2026-12-30',ten='Học bằng A để lái SH, Exciter, Winner và xe phân khối lớn',
 tom='Cách đi bốn phần sa hình hạng A, các đoạn nối, điểm khác khi tập xe côn tay và xe tay ga.',
 lead='Bằng cấp từ 2025, xe trên 125 cm³ là phải có hạng A, gồm cả SH 150, Exciter 150, Winner X. Đủ 18 tuổi học thẳng hạng A được, không cần có A1 trước. Học phí tại Xuân Thủy là {A}.',
 than=viet('## Xe của bạn cần bằng nào?',bang(['Xe','Bằng cần có'],['Wave, Dream, Vision, Air Blade 125','A1 là đủ'],['SH 150/160, Air Blade 160, Vario 160','<b>A</b>'],['Exciter 150/155, Winner X','<b>A</b>'],['Xe phân khối lớn 300, 500, 1000 cm³','<b>A</b>'],['Xe điện trên 11 kW','<b>A</b>']),
 '''Không chắc xe mình bao nhiêu phân khối thì xem dòng "Dung tích" trên cà vẹt.
 ## Tôi có bằng A1 cũ, đi SH 150 được không?
 Được, nếu bằng cấp trước 1/1/2025. Bằng A1 cũ lái được xe dưới 175 cm³. Bằng A1 thi từ 2025 trở đi thì chỉ đến 125 cm³. Xem <a href="{r}doi-bang-cu-sang-hang-moi/">bảng đổi hạng cũ sang mới</a>.
 ## Thi hạng A khó hơn A1 ở đâu?''',bang(['','A1','A'],['Lý thuyết đến 28/2/2027','Đúng 21/25 câu','Đúng <b>23/25</b> câu'],['Lý thuyết từ 1/3/2027','Đúng 36/40 câu','Đúng 36/40 câu'],['Xe tập, xe thi tại trung tâm','Xe số','Xe côn hoặc xe ga'],['Bài thực hành','4 phần, từ 80 điểm','4 phần, từ 80 điểm']),
 '''## Đi sa hình hạng A theo lối nào?
 Cả xe côn tay và xe tay ga đều đi theo vạch của sân sát hạch. Lúc tập, bạn hãy đứng ở vị trí giáo viên cho phép và nhìn trọn một lượt, nhất là đoạn nối giữa hai hình.
 1. <b>Hình số 8.</b> Từ cửa vào, rẽ phải, đi trọn một vòng số 8 rồi đi tiếp nửa hình số 3 tới cửa ra. Đừng rẽ ra ngay lần đầu qua giao điểm.
 1. <b>Vạch đường thẳng.</b> Theo lối nối tới bài tiếp theo. Căn xe thẳng với cửa vào trước khi đi giữa hai vạch.
 1. <b>Đường có vạch cản.</b> Theo hướng dẫn trên sân, lần lượt đi qua các khoảng trống và chú ý cả đường đi của bánh sau.
 1. <b>Đường gồ ghề.</b> Qua đoạn nối cuối, đưa xe vào đúng lối và đi hết phần gồ ghề rồi mới kết thúc.
 ## Đổi từ xe ga sang xe côn tay cần làm quen gì?
 - <b>Xe côn tay.</b> Tay trái điều khiển côn. Trước khi vào hình, nhờ giáo viên chỉ vị trí phanh sau, cách chọn số và điểm côn bắt đầu truyền lực. Tập khởi hành và dừng trên đoạn thẳng trước.
 - <b>Xe tay ga.</b> Đừng mang thói quen bóp côn sang xe ga. Hãy xác định chức năng từng tay phanh trên chiếc xe đang tập, thử phản ứng của tay ga ở tốc độ thấp dưới sự hướng dẫn của giáo viên.
 ## Có được chọn xe thi không?
 Xe dùng để tập và xe được bố trí hôm thi có thể khác nhau. Bạn nên hỏi loại xe của đợt thi trước khi <a href="{tapxe}" target="_blank" rel="noopener">hẹn buổi tập xe chip</a>. Video <a href="{r}thi-thuc-hanh-a1/#video-a1">đường chạy A1</a> chỉ để xem thứ tự và cách nối các phần.
 ## Nếu thi từ ngày 1/3/2027
 Theo Phụ lục I của Thông tư 108, bạn bật xi nhan trái trước vạch xuất phát, tắt khi có hiệu lệnh. Qua đoạn thẳng, bật xi nhan phải rồi tắt khi vào phần vạch cản. Qua vạch cản, bật xi nhan trái rồi tắt khi vào phần gồ ghề. Bài tình huống giả định có mốc áp dụng riêng từ 1/1/2028.
 ## Nên học A1 hay học thẳng A?
 Bằng A lái được cả xe của hạng A1. Nếu bạn định mua xe trên 125 cm³ trong vài năm tới thì học thẳng A, đỡ phải thi hai lần. Còn chỉ đi Wave, Vision thì A1 là đủ và rẻ hơn.
 ## Đã có bằng rồi, học thêm A bao nhiêu tiền?
 Người đã có giấy phép lái xe học hạng A là 1.930.000đ. Mức này trung tâm đang công bố, chưa gồm tiền khám sức khỏe.
 ## Lái xe trên 125 cm³ khi chỉ có A1 mới thì bị phạt bao nhiêu?
 Bị tính như không có bằng phù hợp, phạt 6–8 triệu đồng. Xem <a href="{r}khong-co-bang-lai-phat-bao-nhieu/">bảng mức phạt</a>.'''),
 noi='Trung tâm có xe côn, xe ga gắn chip để tập hạng A. Bạn nhắn Zalo cho biết đang đi xe gì để được chọn đúng hạng.',
 nguon=[('Dân trí: các hạng giấy phép lái xe theo luật mới','https://dansinh.dantri.com.vn/dien-dan-dan-sinh/chi-tiet-doi-va-cap-lai-giay-phep-lai-xe-theo-phan-hang-moi-tu-2025-20240902232226932.htm'),('Bộ Công an, Thông tư 12/2025/TT-BCA, Phụ lục II áp dụng đến hết 28/2/2027','https://congbao.chinhphu.vn/van-ban/thong-tu-so-12-2025-tt-bca-44366.htm'),('Bộ Công an, Thông tư 108/2026/TT-BCA về sát hạch và cấp giấy phép lái xe','https://congbao.chinhphu.vn/van-ban/thong-tu-so-108-2026-tt-bca-470055.htm')]),
dict(url='khong-co-bang-lai-phat-bao-nhieu',muc='Quy định mới',k='xm',ngay=N,ten='Không có bằng lái xe bị phạt bao nhiêu tiền?',
 tom='Mức phạt xe máy, ô tô khi không có bằng, quên mang bằng, và khi cho người khác mượn xe.',
 lead='Không có bằng mà lái xe máy đến 125 cm³ bị phạt 2–4 triệu đồng, xe trên 125 cm³ phạt 6–8 triệu đồng, ô tô phạt 18–20 triệu đồng. Quên mang bằng thì nhẹ hơn nhiều.',
 than=viet(bang(['Lỗi','Xe máy','Ô tô'],['Không có bằng','Đến 125 cm³: <b>2–4 triệu</b><br>Trên 125 cm³: <b>6–8 triệu</b>','<b>18–20 triệu</b>'],['Có bằng nhưng quên mang','200.000–300.000đ','300.000–400.000đ'],['Cho người không có bằng mượn xe','Cá nhân: <b>8–10 triệu</b>','Cá nhân: <b>28–30 triệu</b>']),
 '''Mức phạt theo Nghị định 168/2024/NĐ-CP. Nghị định 238/2026/NĐ-CP sửa một số điểm từ 15/8/2026.
 ## Có bị giữ xe không?
 Có thể. CSGT được tạm giữ xe khi người lái không có bằng.
 ## Bố mẹ cho con mượn xe thì ai bị phạt?
 Cả hai. Con bị phạt vì lái xe khi chưa đủ điều kiện, người giao xe cũng bị phạt. Khoản phạt người cho mượn xe máy còn cao hơn người lái.
 ## Người 16, 17 tuổi đi xe máy thì sao?
 Từ đủ 16 đến dưới 18 tuổi chỉ được đi xe gắn máy, tức xe đến 50 cm³ hoặc xe điện đến 4 kW. Lái xe lớn hơn bị phạt 400.000–600.000đ.
 ## Bằng để trên VNeID có tính là mang theo không?
 Có. Mở VNeID cho CSGT xem là được. Xem <a href="{r}bang-lai-tren-vneid/">cách đưa bằng vào VNeID</a>.
 ## Bằng hết hạn có tính như không có bằng không?
 Ô tô quá hạn dưới 1 năm bị phạt 8–10 triệu đồng, quá từ 1 năm trở lên thì phạt nặng hơn. Xem <a href="{r}bang-lai-het-han/">bằng hết hạn phải làm gì</a>.
 ## So với tiền học thì sao?
 Học phí A1 tại trung tâm là {A1}. Một lần bị phạt vì không có bằng ít nhất đã 2 triệu đồng.'''),
 noi='Bạn có thể tự đăng ký và đến làm hồ sơ một mình. Nếu muốn đi xe của trung tâm, bạn chọn xe đón theo nhóm trên phiếu.',
 nguon=[('LuatVietnam: mức phạt không có giấy tờ xe, bằng lái năm 2026','https://luatvietnam.vn/giao-thong/khong-mang-giay-to-xe-bi-phat-bao-nhieu-theo-quy-dinh-863-107145-article.html'),('CafeF: quy định xử phạt mới từ 15/8/2026','https://cafef.vn/quy-dinh-moi-ve-xu-phat-vi-pham-giao-thong-ap-dung-tu-ngay-15-8-tat-ca-nguoi-dan-chu-y-188260730065435832.chn')]),
dict(url='xe-dien-co-can-bang-lai',muc='Các hạng',k='xm',ngay=N,ten='Đi xe máy điện, xe đạp điện có cần bằng lái không?',
 tom='Xe điện nào không cần bằng, xe nào cần A1 hoặc A, bao nhiêu tuổi được đi.',
 lead='Xe máy điện đến 4 kW và chạy không quá 50 km/h thì không cần bằng, nhưng phải đủ 16 tuổi. Xe mạnh hơn, đến 11 kW, cần bằng A1. Trên 11 kW cần bằng A.',
 than=viet(bang(['Loại xe','Bằng lái','Tuổi'],['Xe đạp điện, có bàn đạp, không quá 25 km/h','Không cần','Chưa có quy định tuổi'],['Xe máy điện đến 4 kW, không quá 50 km/h','Không cần','Từ 16'],['Xe điện trên 4 đến 11 kW','<b>A1</b>','Từ 18'],['Xe điện trên 11 kW','<b>A</b>','Từ 18']),
 '''## Xem công suất xe ở đâu?
 Xem trên giấy đăng ký xe, tem thông số gắn ở thân xe hoặc sách hướng dẫn. Lấy số "công suất lớn nhất", tính bằng kW. Có hãng ghi bằng W, 4.000 W là 4 kW.
 ## Xe chạy dưới 50 km/h nhưng trên 4 kW thì sao?
 Vẫn cần bằng. Phải đạt cả hai điều kiện, không quá 4 kW và không quá 50 km/h, thì mới được miễn.
 ## Xe máy điện có phải đăng ký biển số không?
 Có. Không cần bằng lái không có nghĩa là không cần biển số. Bạn cũng phải đội mũ bảo hiểm.
 ## Con tôi học cấp 3 nên mua xe nào?
 Đủ 16 tuổi thì chọn xe đến 4 kW và không quá 50 km/h. Hỏi cửa hàng cho xem giấy tờ ghi rõ công suất, đừng chỉ nghe nói "xe học sinh".
 ## Đủ 18 tuổi có nên thi A1 không?
 Nên, vì có A1 là đi được cả xe điện đến 11 kW lẫn xe xăng đến 125 cm³. Bằng không có thời hạn, thi một lần dùng mãi.
 ## Đi xe cần bằng mà chưa có thì bị phạt bao nhiêu?
 Giống xe xăng: xe điện đến 11 kW phạt 2–4 triệu đồng, trên 11 kW phạt 6–8 triệu đồng. Xem <a href="{r}khong-co-bang-lai-phat-bao-nhieu/">bảng mức phạt</a>.'''),
 noi='Không chắc xe của mình có cần bằng không, bạn chụp tem thông số xe gửi Zalo để hỏi.',
 nguon=[('VietNamNet: xe máy điện cần giấy phép gì năm 2026','https://vietnamnet.vn/xe-may-dien-co-phai-dang-ky-bien-so-khong-va-can-gplx-gi-trong-nam-2026-2486106.html'),('LuatVietnam: trường hợp mô tô điện phải có bằng lái','https://luatvietnam.vn/tin-van-ban-moi/tu-01-01-2025-truong-hop-dieu-khien-mo-to-dien-phai-co-giay-phep-lai-xe-186-99295-article.html')]),
dict(url='can-thi-mu-mau-co-hoc-lai-xe-duoc-khong',muc='Thủ tục',k='chung',ngay=N,ten='Cận thị, mù màu có học bằng lái xe được không?',
 tom='Mắt cần đạt mấy phần mười cho từng hạng và lưu ý khi đi khám sức khỏe lái xe.',
 lead='Cận thị vẫn học được, miễn là đeo kính nhìn đủ mức. Xe máy A1 cần nhìn bằng hai mắt từ 4/10, ô tô hạng B từ 5/10. Người không phân biệt được đỏ, vàng, xanh lá cây thì không đủ điều kiện.',
 than=viet(bang(['Hạng','Mắt cần đạt khi đeo kính'],['A1, B1','Hai mắt từ <b>4/10</b>'],['A, B','Hai mắt từ <b>5/10</b>'],['C1','Mắt tốt từ <b>8/10</b>, mắt kém từ <b>5/10</b>, kính không quá 8 đi-ốp']),
 '''Đây là mức trong Thông tư 36/2024/TT-BYT của Bộ Y tế. Bài này không thay được kết luận của bác sĩ. Bạn đủ sức khỏe hay không là do nơi khám quyết định sau khi đo mắt.
 ## Cận 7, 8 độ có học ô tô được không?
 Hạng B không giới hạn số độ, chỉ xét bạn đeo kính vào nhìn được bao nhiêu. Hạng C1 thì có giới hạn 8 đi-ốp.
 ## Đi khám cần chuẩn bị gì cho mắt?
 - Mang theo kính đang đeo. Kính mờ, trầy hoặc cũ độ thì thay trước.
 - Ngủ đủ, đừng nhìn điện thoại nhiều trước khi đo.
 - Nói với bác sĩ nếu bạn từng mổ mắt.
 ## Lúc thi có phải đeo kính không?
 Nếu bạn đạt nhờ đeo kính thì phải đeo khi tập, khi thi và khi lái xe. Nên mang một cặp dự phòng.
 ## Mù màu nhẹ thì sao?
 Quy định xét việc nhận ra ba màu đỏ, vàng, xanh lá cây. Nhiều người chỉ nhầm một vài sắc độ. Bạn nên đi khám chuyên khoa mắt trước khi đóng tiền học.
 ## Người khuyết tật tay, chân có học được không?
 Có trường hợp được. Người khuyết tật xin bằng A1 hoặc B được miễn khám cơ xương khớp theo thông tư, nhưng xe phải phù hợp với tình trạng cơ thể. Hãy hỏi nơi khám trước.
 ## Đang uống thuốc hoặc có bệnh nền?
 Nói thật với bác sĩ khi khám. Một số bệnh và thuốc gây buồn ngủ ảnh hưởng trực tiếp đến an toàn của bạn và người khác.'''),
 noi='Khám sức khỏe làm chung buổi với chụp ảnh và tập xe. Bạn đi khám trước rồi quyết định học cũng được.',
 nguon=[('LuatVietnam: Thông tư 36/2024/TT-BYT về sức khỏe người lái xe','https://luatvietnam.vn/y-te/thong-tu-36-2024-tt-byt-tieu-chuan-suc-khoe-doi-voi-nguoi-lai-xe-nguoi-dieu-khien-xe-may-chuyen-dung-373779-d1.html'),('Báo Lào Cai: quy định khám sức khỏe người lái xe từ 2025','https://baolaocai.vn/nhung-thay-doi-moi-ve-quy-dinh-kham-suc-khoe-voi-nguoi-lai-xe-tu-nam-2025-post393560.html')]),
dict(url='hoc-bang-lai-cho-cong-nhan-dong-van',muc='Thủ tục',k='xm',ngay=N,anh=('xe-20-cho-do','Học viên lên xe 20 chỗ của trung tâm'),ten='Công nhân KCN Đồng Văn, Duy Tiên học bằng lái thế nào cho tiện?',
 tom='Đăng ký cá nhân, học lý thuyết online và tự đến chiều Chủ nhật. Nhóm làm cùng ca có thể hẹn xe đón.',
 lead='Bạn có thể đăng ký một mình, không cần chờ đồng nghiệp. Với xe máy, bạn học lý thuyết online lúc 20h thứ Ba và tự đến trung tâm lúc 16h00–16h30 Chủ nhật để khám sức khỏe, chụp ảnh và tập xe chip.',
 than=viet('''## Nếu muốn đi xe của trung tâm thì hẹn ngày nào?
 Bạn tích ô “Đi theo nhóm, cần xe đón” trên phiếu. Nhóm từ 3 người có thể hẹn ngày nghỉ trong tuần. Nếu đi một hoặc hai người, bạn có thể nhờ trung tâm ghép chuyến.
 ## Một buổi đi theo xe của trung tâm gồm những gì?
 1. Xe đón tại cổng công ty hoặc phòng trọ.
 1. Khám sức khỏe, chụp ảnh, làm giấy tờ.
 1. Tập xe gắn chip tại sân.
 1. Xe chở cả nhóm về.
 Chi tiết ở trang <a href="{r}dua-don/">xe đưa đón</a>.
 ## Làm ca đêm thì học lý thuyết lúc nào?
 Lúc nào rảnh thì mở điện thoại học. Mỗi lần 15–20 phút, vài câu một, khoảng một tuần là quen đề. Xem <a href="{r}on-ly-thuyet-a1/">lịch ôn 7 ngày</a>.
 ## Hộ khẩu tỉnh khác có học ở đây được không?
 Bạn cứ mang căn cước hoặc VNeID. Học và thi bằng lái không bắt buộc phải ở đúng nơi thường trú. Có vướng gì về giấy tờ thì nhắn Zalo hỏi trước.
 ## Đi thi có phải xin nghỉ không?
 Có thể phải xin nghỉ một buổi, vì ngày thi do Phòng CSGT xếp. Tháng 1/2027, sân ở phường Hà Nam có kỳ thi xe máy vào Chủ nhật 17/1 và thứ Ba 26/1. Hãy hỏi kỳ Chủ nhật nếu bạn khó xin nghỉ.
 ## Cả tổ muốn đi cùng thì sao?
 Từ 5 người thì xếp nhiều xe 5 chỗ hoặc xe 20 chỗ, hẹn riêng một ngày. Một người đứng ra nhắn Zalo số người, cổng công ty và ngày muốn đi là được.
 ## Hết bao nhiêu tiền?
 Hạng A1 là {A1}, hạng A là {A}, chưa gồm tiền khám sức khỏe. Xem <a href="{r}gia-thi-a1/">chi tiết các khoản</a>.'''),
 noi='Bạn điền phiếu ngay khi muốn học. Chỉ khi cần xe đón, bạn mới cần nhắn thêm số người, nơi đón và ngày nghỉ.',
 nguon=[LICH]),
dict(url='sa-hinh-o-to-hang-b',muc='Học ô tô',k='oto',ngay=N,anh=('xe-tap-lai','Xe tập lái và học viên tại sân sát hạch'),ten='11 bài sa hình ô tô hạng B và lỗi hay bị trừ điểm',
 tom='Từng bài thi trong sân, lỗi trừ 5 điểm, lỗi trượt ngay và mẹo giữ điểm.',
 lead='Thi sa hình hạng B gồm 11 bài đi liền nhau trong 18 phút, còn từ 80 trên 100 điểm là đỗ. Đa số lỗi trừ 5 điểm. Riêng dừng xe trên dốc và ghép xe có lỗi làm bạn trượt ngay.',
 than=viet(bang(['Bài','Hay mất điểm vì','Trượt ngay khi'],['1. Xuất phát','Quên dây an toàn, quên xi nhan trái','Quá 30 giây chưa qua vạch'],['2. Dừng nhường người đi bộ','Dừng non hoặc quá vạch',''],['3. Dừng và đi tiếp trên dốc','Dừng chưa tới vạch','Dừng quá vạch, tụt dốc quá 50 cm, quá 30 giây chưa đi'],['4. Vệt bánh xe, đường vuông góc','Bánh đè vạch','Bánh bên phải không đi qua vệt'],['5. Ngã tư có đèn','Vượt đèn đỏ trừ 10, quên xi nhan','Quá 30 giây sau đèn xanh chưa qua'],['6. Đường vòng quanh co','Bánh đè vạch','Đi sai hình'],['7. Lùi ghép xe vào nơi đỗ (ghép dọc)','Đè vạch, quá 2 phút','Xe chưa vào hẳn mà đã đi ra'],['8. Ghép xe ngang','Đè vạch, quá 2 phút','Xe chưa vào hẳn mà đã đi ra'],['9. Dừng nơi có đường sắt','Dừng non hoặc quá vạch',''],['10. Đổi số trên đường bằng','Không lên số hoặc không đủ tốc độ',''],['11. Kết thúc','Quên xi nhan phải','Không qua vạch kết thúc']),
 '''Thứ tự các bài ở giữa có thể khác nhau tùy sân. Trước ngày thi, giáo viên dẫn bạn đi đúng thứ tự của sân đó.
 ## Một lượt thi sa hình ô tô diễn ra thế nào?
 1. Gọi tên, bạn lên đúng xe được giao. Trên xe chỉ có bạn, thiết bị đọc lệnh qua loa.
 1. Chỉnh ghế, gương, thắt dây an toàn, bật xi nhan trái.
 1. Có lệnh xuất phát thì đi qua vạch, tắt xi nhan.
 1. Làm lần lượt từng bài. Sai chỗ nào loa đọc trừ điểm ngay chỗ đó.
 1. Giữa đường có thể có hiệu lệnh nguy hiểm: phanh dừng ngay, bật đèn khẩn cấp, hết thì tắt rồi đi tiếp.
 1. Bật xi nhan phải, qua vạch kết thúc. Đủ 80 điểm là đỗ.''',anh('3d-doc','Bài dốc: dừng đúng vạch rồi đi tiếp trong 30 giây (hình minh họa)'),'''## Bài nào khó nhất?
 Nhiều người ngại <b>bài dốc</b>, nhất là với xe số sàn. Nhả côn chưa tới mà đã nhả phanh là xe tụt. Cách làm: nhả côn từ từ đến khi đầu xe rung nhẹ, giữ yên chân côn, rồi mới nhả phanh và thêm ga.
 ''',anh('3d-ghep-doc','Ghép dọc: mỗi bên xe chỉ còn khoảng 30 cm (hình minh họa)'),'''## Ghép xe sao cho không đè vạch?
 Xem kỹ từng bước ở bài <a href="{r}bai-doc-va-ghep-xe-o-to/">bài dốc và ghép xe</a>.
 1. Dừng xe đúng mốc giáo viên chỉ, xe thẳng.
 1. Lùi thật chậm. Chậm thì còn sửa được.
 1. Nhìn gương hai bên liên tục, đừng chỉ nhìn một bên.
 1. Thấy sắp đè vạch thì dừng, tiến lên chỉnh lại.
 ## Mẹo giữ điểm
 - Xe luôn đi chậm. Tốc độ không được quá 24 km/h.
 - Rẽ bên nào bật xi nhan bên đó, mỗi lần quên mất 5 điểm.
 - Đủ 18 phút cho cả bài, đừng vội. Quá giờ thì cứ 3 giây trừ 1 điểm.
 - Nghe loa báo lỗi thì bỏ qua, tập trung bài tiếp theo.
 ## Số tự động có dễ hơn không?
 Có. Bài dốc nhẹ hơn hẳn vì xe không tụt và không chết máy do côn. Đang phân vân thì xem <a href="{r}b-so-tu-dong-hay-so-san/">nên học số tự động hay số sàn</a>.
 ## Thi xong sa hình thì đến phần nào?
 Đỗ sa hình thì thi lái trên đường. Xem <a href="{r}thi-bang-lai-o-to/">cả ba phần thi hạng B</a>.'''),
 noi='Giáo viên kèm từng bài sa hình, học 1 kèm 1 hoặc nhóm 2–4 người, kèm đến khi bạn thi xong phần đường trường.',
 nguon=[('Thư viện Pháp luật: điểm đỗ thực hành hạng B','https://thuvienphapluat.vn/hoi-dap-phap-luat/tu-132027-thi-bang-lai-b-bao-nhieu-diem-dau-thuc-hanh-138098174.html'),TT108]),
dict(url='chay-dat-la-gi',muc='Học ô tô',k='oto',ngay=N,ten='Chạy DAT là gì? Học lái ô tô phải chạy bao nhiêu km?',
 tom='Số km từng hạng, thiết bị ghi thế nào, chạy ban đêm ra sao và mẹo xếp lịch cho người đi làm.',
 lead='DAT là máy gắn trên xe tập lái, ghi lại ai lái, lái bao lâu và bao nhiêu km. Phải chạy đủ trên đường thì mới được thi: B số tự động 710 km, B số sàn 810 km, C1 825 km.',
 than=viet(bang(['Hạng','Chạy trên đường','Tập trong sân','Tổng'],['B số tự động','<b>710 km</b>','240 km','950 km'],['B số sàn','<b>810 km</b>','240 km','1.050 km'],['C1','<b>825 km</b>','225 km','1.050 km']),
 '''Số km theo Thông tư 17/2026/TT-BXD, có từ 1/7/2026.
 ## Máy DAT hoạt động thế nào?
 Trước khi chạy, bạn đăng nhập và máy chụp ảnh khuôn mặt. Trong lúc chạy, máy ghi quãng đường và gửi về nơi quản lý. Vì vậy không ai chạy hộ được.
 ## Có phải lái ban đêm không?
 Có một phần, khoảng 4 giờ, tính từ 18h đến 5h sáng. Người mới lái đừng ngại, có giáo viên ngồi cạnh và xe có phanh phụ.
 ## Một ngày chạy được bao nhiêu?
 Mỗi lượt không quá 4 giờ. Người đi làm thường chia ra chạy vào cuối tuần. Bạn nói trước lịch rảnh để giáo viên xếp.
 ## Tiền chạy DAT có tính riêng không?
 Tại Xuân Thủy, học phí đã gồm quãng đường chạy DAT. Khi hỏi nơi khác, bạn nên hỏi rõ câu này, vì có nơi báo học phí thấp rồi thu thêm tiền xăng, tiền xe.
 ## Chạy sao cho đỡ mệt?
 - Ngủ đủ, ăn nhẹ trước khi đi.
 - Đi đường ít xe trước, đường đông sau.
 - Ghi lại lỗi giáo viên nhắc sau mỗi buổi.
 - Buồn ngủ thì nói ngay để dừng nghỉ.
 ## Thiếu km thì sao?
 Chưa đủ thì chưa được xét đi thi. Bạn hỏi giáo viên số km còn thiếu sau mỗi buổi để không bị dồn cuối khóa.'''),
 noi='Học phí đã gồm chạy DAT. Bạn nộp trước 50%, phần còn lại nộp khi có lịch chạy đường trường.',
 nguon=[('Chính phủ: Thông tư 17/2026/TT-BXD','https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/4/17-bxd.pdf'),('Bộ Xây dựng: điểm mới trong đào tạo lái xe','https://moc.gov.vn/vn/tin-tuc/1232/94048/nhieu-diem-moi-trong-dao-tao-lai-xe.aspx')]),
dict(url='di-lam-hoc-lai-o-to',muc='Học ô tô',k='oto',ngay=N,anh=('dao-tao','Lớp lý thuyết, xe tập và đội ngũ của trung tâm'),ten='Người đi làm học lái ô tô thế nào cho kịp trong 3 tháng?',
 tom='Lịch học cuối tuần, ngoài giờ, từng giai đoạn của khóa học và các ưu đãi đang có.',
 lead='Đi làm giờ hành chính vẫn học được. Lý thuyết học online, thực hành xếp vào cuối tuần hoặc ngoài giờ. Khóa mở sau khoảng 7 ngày từ khi nộp hồ sơ và thi sau khoảng 3 tháng.',
 than=viet('## Ba tháng học những gì?',bang(['Giai đoạn','Học gì','Học lúc nào'],['Tuần 1–2','Nộp hồ sơ, vào lớp, bắt đầu lý thuyết','Online, buổi tối'],['Tháng 1','Làm quen xe, tập trong sân, cabin 120 phút','Cuối tuần, ngoài giờ'],['Tháng 2','Chạy đường trường, có máy ghi km','Cuối tuần, có buổi tối'],['Tháng 3','Ôn 600 câu, luyện sa hình, thi thử','Tối và cuối tuần']),
 '''Bảng trên để bạn dễ hình dung. Lịch thật do giáo viên xếp theo giờ rảnh của bạn.
 ## Mỗi tuần cần bao nhiêu thời gian?
 Nên dành 1–2 buổi thực hành, còn lý thuyết mỗi tối 20–30 phút. Nghỉ quá lâu giữa hai buổi là tay lái quên nhanh.
 ## Học một mình hay học nhóm?
 - <b>1 kèm 1:</b> dễ xếp giờ, được lái nhiều hơn trong một buổi.
 - <b>Nhóm 2–4 người:</b> đi cùng đồng nghiệp cho vui, được xem người khác mắc lỗi.
 ## Bận đột xuất thì dời lịch được không?
 Được. Bạn báo sớm để thầy xếp buổi khác.
 ## Nhà xa trung tâm thì sao?
 Giáo viên có thể đến khu bạn ở và tập ở bãi gần đó. Bạn nhắn địa chỉ để hỏi trước.
 ## Đang có ưu đãi gì?
 - Đi từ 2 người: giảm 500.000đ mỗi người.
 - Người thân của học viên cũ: giảm 500.000đ.
 - Từng học A1, A tại trung tâm: giảm 950.000đ.
 - Đăng ký 14h–16h Chủ nhật: giảm thêm 200.000đ.
 Bạn hỏi lại khi đăng ký xem các ưu đãi có được cộng với nhau không.
 ## Đóng tiền thế nào?
 Học phí hạng B là {B}, C1 là {C1}. Nộp trước 50%, còn lại nộp khi có lịch chạy đường trường. Hỏi thêm về lệ phí thi trước khi đóng.
 ## Có lo ngày thi không?
 Có giáo viên đưa đón ngày thi, không thu thêm tiền. Trước đó bạn được thi thử trên máy.
 ## Đăng ký thế nào?
 1. Nhắn Zalo hoặc <a href="{formoto}" target="_blank" rel="noopener">điền phiếu đăng ký học ô tô</a> của trung tâm.
 1. Mang căn cước hoặc VNeID đến làm hồ sơ.
 1. Nhận lịch lớp và bắt đầu <a href="{hoconline}" target="_blank" rel="noopener">học lý thuyết online</a>.'''),
 noi='Bạn nhắn Zalo giờ làm và ngày nghỉ của mình để được xếp thử một lịch học.',
 nguon=[('Phiếu đăng ký học lái ô tô của trung tâm','https://forms.gle/RFe4dc29gJBNsjcF9')]),
]
THU_TU=['lich-thi', 'dia-chi-thi-bang-lai-xe-phu-ly-ha-nam', 'trung-tam-thi-bang-lai-xe-uy-tin-ha-nam', 'san-thi-phu-ly-ha-nam', 'lich-thi-bang-lai-xe-ha-nam', 'thi-bang-lai-2027', 'nen-thi-bang-lai-xe-may-truoc-1-3-2027', 'bo-cau-hoi-thi-bang-lai-moi-2027', 'thi-bang-lai-o-to-tu-1-3-2027', 'thi-bang-lai-xe-may-ha-nam', 'thi-bang-lai-xe-kim-bang-thanh-liem-binh-luc-ly-nhan', 'hoc-lai-xe-o-to', 'cach-nhan-ra-lua-dao-hoc-lai-xe', 'buoi-dau-hoc-lai-o-to', 'hoc-may-buoi-thi-lai-duoc-o-to', 'phu-nu-hoc-lai-o-to-so-san-hay-tu-dong', 'chua-biet-di-xe-may-thi-a1', 'sinh-vien-nguoi-tinh-khac-thi-bang-lai-ha-nam', 'hoc-lai-o-to-dong-hoc-phi-may-dot', 'co-bang-xe-may-hoc-o-to-duoc-mien-gi', 'bo-tuc-tay-lai-o-to', 'hoc-bang-c1-lai-xe-tai', 'dang-ky-thi-bang-lai-xe-may', 'dang-ky-hoc-lai-xe-o-to', 'cach-tra-phat-nguoi', 'cach-tra-giay-phep-lai-xe', 'cach-nop-phat-giao-thong-online', 'cach-xem-diem-bang-lai-xe', 'meo-on-600-cau-ly-thuyet-o-to', 'thi-duong-truong-hang-b', 'xac-thuc-dien-tu-khi-thi', 'bang-lai-xe-may-co-het-han-khong', 'doi-bang-o-dau', 'bang-lai-sai-ten-ngay-sinh', 'di-thi-bang-lai-bi-run', 'lich-thi-xe-may-ninh-binh', 'lich-thi-o-to-ninh-binh', 'thi-thuc-hanh-a1', 'hoc-bang-lai-xe-may-ninh-binh', 'di-thi-bang-lai-mang-gi-mac-gi', 'meo-nho-250-cau-ly-thuyet-a1', 'thi-bang-lai-xe-may-co-kho-khong', 'hoc-lai-o-to-co-kho-khong', 'kinh-nghiem-hoc-thi-bang-lai-o-to', 'tuan-dau-tu-lai-o-to', 'bai-doc-va-ghep-xe-o-to', 'chuyen-noi-thi-bang-lai-ve-ha-nam', 'bang-a1-di-duoc-xe-gi', 'thi-xe-may-duoc-chon-xe-khong', 'nguoi-lon-tuoi-hoc-lai-xe', 'sa-hinh-hang-c1', 'on-ly-thuyet-a1', 'di-lam-hoc-lai-o-to', 'san-thi-ninh-binh', 'hoc-bang-xe-may-mat-bao-lau', 'ngay-di-thi-bang-lai', 'sa-hinh-o-to-hang-b', 'khong-co-bang-lai-phat-bao-nhieu', 'hoc-bang-lai-hang-a', 'chay-dat-la-gi', 'hoc-bang-lai-cho-cong-nhan-dong-van', 'thi-a1-can-gi', 'gia-thi-a1', 'tra-ket-qua-thi-bang-lai', 'xe-dien-co-can-bang-lai', 'can-thi-mu-mau-co-hoc-lai-xe-duoc-khong']
