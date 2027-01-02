"""Bài theo đúng câu học viên hay gõ Google: thi bằng lái ở Phủ Lý, Hà Nam. Mỗi bài trả lời một câu hỏi riêng, không viết trùng nhau.
Lịch thi khu Hà Nam cũ do lich.py tự tạo."""
from noidung_chung import bang
from bai_moi import viet,LICH,TRA,TT108
D='2027-01-02'
MAP='https://maps.app.goo.gl/frsiFv85x7BLcYgw7'
VU='https://www.google.com/maps/search/?api=1&amp;query=Trung+t%C3%A2m+%C4%91%C3%A0o+t%E1%BA%A1o+v%C3%A0+s%C3%A1t+h%E1%BA%A1ch+l%C3%A1i+xe+Vi%E1%BB%87t+%C3%9Ac'
GM=('Google Maps: vị trí và đánh giá của trung tâm',MAP)
def a(u,t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
HN=[
dict(url='dia-chi-thi-bang-lai-xe-phu-ly-ha-nam',muc='Sân thi',k='chung',ngay=D,anh=('van-phong','Văn phòng nhận hồ sơ tại số 99 Thiên Phú'),ten='Địa chỉ thi bằng lái xe tại Phủ Lý, Hà Nam: đăng ký ở đâu, thi ở đâu?',
 tom='Nơi nộp hồ sơ, sân tập xe chip và hai sân thi ở Phủ Lý, Hà Nam. Có địa chỉ cũ và mới.',
 lead='Bạn đăng ký tại trung tâm Xuân Thủy, số 99 Thiên Phú, KĐT Tiến Lộc, Phủ Lý. Ngày thi thì đến một trong hai sân ở phường Hà Nam: sân Việt Úc hoặc Trung tâm đào tạo sát hạch lái xe Hà Nam.',
 than=viet(bang(['Bạn cần','Đến đâu','Địa chỉ'],['Nộp hồ sơ, học lý thuyết','GPLX Xuân Thủy','Số 99 Thiên Phú, KĐT Tiến Lộc, phường Phù Vân<br>'+a(MAP,'Mở bản đồ')],['Tập xe chip','Sân tập của Xuân Thủy','Đường Phú Quý, KĐT Tiến Lộc<br><a href="{tapxe}" target="_blank" rel="noopener">Hẹn giờ tập</a>'],['Thi ô tô, xe máy','Sân Việt Úc','Tổ dân phố Mạc, phường Hà Nam<br>'+a(VU,'Mở bản đồ')],['Thi xe máy','TT đào tạo sát hạch lái xe Hà Nam','Hoàng Lý, phường Hà Nam']),
 '''## Sao không đến thẳng sân thi để đăng ký?
 Sân thi là nơi tổ chức thi. Muốn thi thì phải có hồ sơ và có tên trong danh sách gửi lên Phòng CSGT. Nơi bạn đăng ký học sẽ làm phần này cho bạn.
 ## Tôi được chọn sân thi không?
 Không. Có lịch rồi mới biết thi ngày nào, ở sân nào. Học ở Xuân Thủy thì ngày thi, sân thi và số báo danh được nhắn trong nhóm Zalo của lớp.
 ## Đi sân thi bằng gì?
 Học viên xe máy có xe của trung tâm đưa đón ra sân thi, miễn phí. Học viên ô tô được giáo viên đưa đón.
 ## Hà Nam sáp nhập rồi, địa chỉ có đổi không?
 Chỗ vẫn như cũ, chỉ đổi tên phường và tỉnh. Hà Nam nay thuộc tỉnh Ninh Bình. Thành phố Phủ Lý không còn, nên giấy báo thi ghi "phường Hà Nam, tỉnh Ninh Bình".
 ## Đăng ký cần mang gì?
 Căn cước hoặc điện thoại có VNeID. Ảnh thẻ chụp tại chỗ. Muốn đỡ phải chờ thì <a href="{nophoso}" target="_blank" rel="noopener">điền phiếu xe máy</a> hoặc <a href="{formoto}" target="_blank" rel="noopener">phiếu ô tô</a> trước khi đến.
 ## Xem thêm
 - <a href="{r}san-thi-phu-ly-ha-nam/">Các sân thi bằng lái ở Hà Nam hiện nay</a>
 - <a href="{r}lich-thi-bang-lai-xe-ha-nam/">Lịch thi bằng lái xe ở Hà Nam</a>
 - <a href="{r}thi-bang-lai-xe-may-ha-nam/">Thi bằng lái xe máy ở Hà Nam hết bao nhiêu tiền</a>'''),
 noi='Bạn cứ nhắn đang ở xã, phường nào và muốn thi hạng gì. Trung tâm chỉ đường và báo kỳ thi gần nhất.',nguon=[LICH,TRA,GM]),
dict(url='trung-tam-thi-bang-lai-xe-uy-tin-ha-nam',muc='Trung tâm',k='chung',ngay=D,anh=('lop-ly-thuyet','Lớp lý thuyết tại trung tâm Xuân Thủy'),ten='Trung tâm học và thi bằng lái xe uy tín tại Hà Nam: GPLX Xuân Thủy',
 tom='Giới thiệu trung tâm Xuân Thủy ở Phủ Lý: học phí, lớp học, sân tập, xe đưa đón và đánh giá của học viên.',
 lead='GPLX Xuân Thủy là trung tâm học và thi bằng lái xe tại Phủ Lý, Hà Nam, nhận học viên xe máy A1, A và ô tô B, C1. Học phí báo rõ từ đầu, có sân tập xe chip riêng và xe đưa đón ngày thi.',
 than=viet('''## Vì sao học viên chọn Xuân Thủy?
 - <b>Có địa chỉ thật.</b> Văn phòng ở số 99 Thiên Phú, KĐT Tiến Lộc, Phủ Lý. Bạn đến xem lớp, xem sân rồi hãy đăng ký.
 - <b>Được học viên đánh giá tốt.</b> 4,9 sao từ 222 đánh giá trên '''+a(MAP,'Google Maps')+''', xem ngày 2/1/2027. Bạn mở ra đọc từng nhận xét.
 - <b>Học phí ghi rõ.</b> Bảng giá để công khai, khoản nào đóng riêng thì nói trước.
 - <b>Có sân tập xe gắn chip.</b> Xe tự chấm điểm, bạn biết mình mất điểm ở bài nào để tập lại.
 - <b>Bận vẫn học được.</b> Lý thuyết học online buổi tối, hoặc đến lớp chiều Chủ nhật.
 - <b>Ngày thi có xe đưa đón,</b> không thu thêm tiền.
 ## Học phí bao nhiêu?''',bang(['Hạng','Lái xe gì','Học phí'],['A1','Xe máy đến 125 cm³','{A1}'],['A','Xe máy trên 125 cm³','{A}'],['B','Ô tô số tự động hoặc số sàn','{B}'],['C1','Xe tải đến 7,5 tấn','{C1}']),
 '''Học phí xe máy chưa gồm tiền khám sức khỏe. Ô tô nộp trước 50%. Xem <a href="{r}hoc-phi/">chi tiết học phí và ưu đãi</a>.
 ## Trung tâm có tự tổ chức thi không?
 Không. Kỳ thi do Phòng CSGT Công an tỉnh tổ chức ở sân sát hạch. Trung tâm lo phần hồ sơ, dạy học, cho tập xe, báo lịch và đưa bạn đi thi.
 ## Có bao đỗ không?
 Không. Nơi nào hứa bao đỗ thì bạn nên tránh. Xuân Thủy giúp bạn bằng cách ôn đúng câu hay sai và tập lại bài còn yếu. Thi chưa đạt thì được hướng dẫn <a href="{r}thi-truot-thi-lai/">đăng ký thi lại</a>.
 ## Làm sao biết một trung tâm có uy tín?
 Dù học ở đâu, bạn cũng nên hỏi năm câu này:
 1. Văn phòng ở đâu, tôi đến xem được không?
 1. Học phí gồm những gì, còn khoản nào phải đóng thêm?
 1. Có phiếu thu không?
 1. Có xe gắn chip để tập trước khi thi không?
 1. Bao giờ có lịch thi, ai báo cho tôi?
 Trả lời rõ cả năm câu thì yên tâm hơn nhiều.
 ## Trung tâm nhận học viên ở đâu?
 Phủ Lý, Duy Tiên, Đồng Văn, Kim Bảng, Thanh Liêm, Bình Lục, Lý Nhân và các nơi lân cận. Ở xa có thể chọn <a href="{r}dua-don/">xe đón theo nhóm</a>. Người tỉnh khác đang làm việc ở đây cũng đăng ký được.
 ## Giờ mở cửa
 Thứ Hai đến thứ Sáu 7h30–17h00, thứ Bảy 7h30–22h00, Chủ nhật 7h00–18h00. Gọi trước 0986 106 999 để có người đón.'''),
 noi='Bạn ghé số 99 Thiên Phú xem lớp và sân tập trước, ưng thì đăng ký.',nguon=[GM]),
dict(url='thi-bang-lai-xe-may-ha-nam',muc='Chi phí',k='xm',ngay=D,anh=('san-tap-xe-chip','Sân tập xe gắn chip của trung tâm trên đường Phú Quý'),ten='Thi bằng lái xe máy ở Hà Nam: đăng ký ở đâu, bao nhiêu tiền, khi nào thi?',
 tom='Học phí A1, A, nơi đăng ký ở Phủ Lý, điều kiện và thời gian chờ thi.',
 lead='Ở Hà Nam, bạn đăng ký thi bằng lái xe máy tại trung tâm Xuân Thủy, số 99 Thiên Phú, Phủ Lý. Học phí A1 là {A1}, hạng A là {A}, chưa gồm khám sức khỏe. Làm hồ sơ xong khoảng 2 tuần thì có lịch thi.',
 than=viet(bang(['Câu hỏi','Trả lời nhanh'],['Đăng ký ở đâu?','Số 99 Thiên Phú, KĐT Tiến Lộc, Phủ Lý, hoặc <a href="{nophoso}" target="_blank" rel="noopener">điền phiếu online</a>'],['Bao nhiêu tiền?','A1: {A1}<br>A: {A}'],['Bao nhiêu tuổi?','Đủ 18 tuổi'],['Mang gì?','Căn cước hoặc VNeID'],['Bao lâu được thi?','Khoảng 2 tuần sau khi làm hồ sơ, tùy lịch của Phòng CSGT'],['Thi ở đâu?','Sân thi tại phường Hà Nam']),
 '''## Nên thi A1 hay A?
 Đi Wave, Vision, Lead, Air Blade 125 thì học <b>A1</b>, xe đến 125 cm³. Đi Exciter, Winner, SH 150 hoặc xe to hơn thì học <b>A</b>. Chưa chắc xe mình bao nhiêu phân khối thì xem trên giấy đăng ký xe, hoặc đọc <a href="{r}bang-a1-di-duoc-xe-gi/">bằng A1 đi được xe gì</a>.
 ## Học và thi gồm những gì?
 1. Điền phiếu, văn phòng gọi lại làm hồ sơ.
 1. Học lý thuyết online 20h tối thứ Ba.
 1. Chủ nhật, 16h00–16h30 đến trung tâm khám sức khỏe, chụp ảnh, tập xe chip.
 1. Chờ lịch thi trong nhóm Zalo của lớp.
 1. Đi thi lý thuyết, đỗ thì thi tiếp thực hành.
 Xem kỹ ở bài <a href="{r}dang-ky-thi-bang-lai-xe-may/">quy trình từ làm hồ sơ đến ngày thi</a>.
 ## Có phải đóng thêm tiền gì không?
 Có tiền khám sức khỏe, đóng riêng tại nơi khám. Muốn tập thêm xe chip ngoài buổi học thì hỏi phí trước khi đặt giờ. Xem <a href="{r}gia-thi-a1/">các khoản phí thi A1</a>.
 ## Đã có bằng ô tô, thi thêm xe máy có rẻ hơn không?
 Có. Đã có bằng lái thì học A1 là 600.290đ, học A là 1.930.000đ. Bạn mang bằng đến để văn phòng kiểm tra.
 ## Không biết chữ nhiều, lớn tuổi có thi được không?
 Nhiều người lâu không đi học vẫn thi được, chỉ cần ôn đều. Xem <a href="{r}nguoi-lon-tuoi-hoc-lai-xe/">trên 50 tuổi học lái xe</a>, rồi thử vài đề ở mục <a href="{r}thi-thu-a1/">Ôn thi</a>.
 ## Tháng này thi ngày nào?
 Xem <a href="{r}lich-thi-bang-lai-xe-ha-nam/">lịch thi bằng lái xe ở Hà Nam</a>.'''),
 noi='Điền phiếu trước Chủ nhật để văn phòng kịp làm hồ sơ cho bạn.',nguon=[LICH,TT108]),
dict(url='thi-bang-lai-xe-kim-bang-thanh-liem-binh-luc-ly-nhan',muc='Thủ tục',k='chung',ngay=D,anh=('xe-dua-don','Xe đưa đón học viên của trung tâm'),ten='Ở Kim Bảng, Thanh Liêm, Bình Lục, Lý Nhân thi bằng lái xe ở đâu?',
 tom='Người ở các huyện cũ của Hà Nam đăng ký, học và thi bằng lái ở đâu cho gần, đi lại mấy lần.',
 lead='Lịch tháng 1/2027 không có điểm thi nào ở Kim Bảng, Thanh Liêm, Bình Lục hay Lý Nhân. Bạn thi tại phường Hà Nam, khu Phủ Lý cũ. Đăng ký và học ở Phủ Lý, phần lý thuyết học online tại nhà.',
 than=viet('''## Phải đi lại mấy lần?
 Thi xe máy thường chỉ cần hai lần: một buổi làm hồ sơ kèm tập xe, và một buổi đi thi. Lý thuyết học online nên không phải chạy lên lớp.
 Học ô tô thì đi nhiều hơn vì phải tập lái. Nhà xa, giáo viên có thể đến gần chỗ bạn ở để tập. Bạn hỏi trước khi đăng ký.
 ## Đi lên Phủ Lý bằng cách nào?
 - <b>Tự đến:</b> số 99 Thiên Phú, KĐT Tiến Lộc. '''+a(MAP,'Mở bản đồ')+'''.
 - <b>Đi theo nhóm:</b> từ 3 người, xe của trung tâm đón tận nơi, làm xong chở về. Đi ít hơn thì được ghép. Xe đón trong khoảng 30–40 km quanh Phủ Lý, tất cả các ngày trong tuần. Xem <a href="{r}dua-don/">giờ đón</a>.
 Ngày thi có xe đưa đón ra sân thi miễn phí. Chỗ lên xe được nhắn trong nhóm Zalo của lớp.
 ## Huyện bỏ rồi thì ghi địa chỉ thế nào?
 Bạn ghi theo căn cước hoặc theo tên xã, phường mới. Không chắc thì cứ nói tên cũ, văn phòng ghi giúp.
 ## Ở Duy Tiên, Đồng Văn thì sao?
 Cũng thi ở phường Hà Nam. Người làm công ty xem bài <a href="{r}hoc-bang-lai-cho-cong-nhan-dong-van/">công nhân Đồng Văn, Duy Tiên học bằng lái</a>.
 ## Có bắt buộc thi ở gần nhà không?
 Không bắt buộc. Sân thi theo danh sách được duyệt. Người ở huyện nào cũng đăng ký ở Phủ Lý được.
 ## Rủ cả xóm đi thì có lợi gì?
 Đủ 3 người là có xe đón riêng. Với ô tô, nhóm từ 2 người đăng ký cùng nhau được giảm 500.000đ mỗi người.
 ## Xem thêm
 - <a href="{r}dia-chi-thi-bang-lai-xe-phu-ly-ha-nam/">Địa chỉ thi bằng lái xe tại Phủ Lý, Hà Nam</a>
 - <a href="{r}thi-bang-lai-xe-may-ha-nam/">Thi bằng lái xe máy ở Hà Nam</a>
 - <a href="{r}hoc-lai-xe-o-to/">Học lái xe ô tô ở Phủ Lý, Hà Nam</a>'''),
 noi='Nhắn cho trung tâm biết bạn ở xã nào và đi mấy người, văn phòng xếp ngày và xe cho tiện.',nguon=[LICH,TRA]),
]
