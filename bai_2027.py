"""Bài về quy định thi bằng lái mới từ 1/3/2027 và câu hỏi khách tìm trên Google. Số liệu theo Thông tư 108/2026/TT-BCA, tra lại ngày 2/1/2027.
Khi Cục CSGT công bố bộ câu hỏi mới: sửa bài bo-cau-hoi-thi-bang-lai-moi-2027 trước."""
from noidung_chung import bang
from bai_moi import viet,LICH
D='2027-01-02'
CB=('Bộ Công an: Thông tư 108/2026/TT-BCA về sát hạch, cấp giấy phép lái xe','https://congbao.chinhphu.vn/van-ban/thong-tu-so-108-2026-tt-bca-470055.htm')
DT=('Dân trí: quy trình sát hạch lái xe năm 2027','https://dantri.com.vn/o-to-xe-may/quy-trinh-sat-hach-lai-xe-nam-2027-co-gi-moi-20270101013950643.htm')
CF=('CafeF: từ 1/3/2027 thi bằng lái xe thay đổi những gì','https://cafef.vn/tu-1-3-2027-thi-bang-lai-xe-thay-doi-nhung-gi-188261221154418289.chn')
DN=('Cổng thông tin phường Phước Bình, Đồng Nai: thay đổi sát hạch ô tô từ 1/3/2027','https://phuocbinh.dongnai.gov.vn/vi/news/thong-tin-tuyen-truyen/tu-ngay-01-3-2027-thay-doi-noi-dung-sat-hach-giay-phep-lai-xe-o-to-1760.html')
S7=[
dict(url='thi-bang-lai-2027',muc='Quy định mới',k='chung',ngay=D,ngay_dang='2026-12-25',ten='Từ 1/3/2027 thi bằng lái xe thay đổi những gì? Bảng so sánh cũ và mới',
 tom='Đề lý thuyết dài hơn, bỏ câu điểm liệt, ô tô thi đường trường 5 km. Xem bảng theo từng hạng.',
 lead='Từ 1/3/2027, đề lý thuyết tăng số câu: xe máy A1, A từ 25 lên 40 câu, ô tô hạng B từ 30 lên 50 câu. Đề mới bỏ câu điểm liệt. Ô tô thi đường trường dài ít nhất 5 km. Thi trước ngày này vẫn theo cách cũ.',
 than='<div class="steps"><div><b>1/1/2027</b>Đi thi phải xác thực bằng căn cước gắn chip.</div><div class="now"><b>1/3/2027</b>Đề lý thuyết mới. Ô tô thi đường trường ít nhất 5 km, 12 bài.</div><div><b>1/1/2028</b>Xe máy A1, A thêm bài thực hành số 2, gồm 11 tình huống.</div></div>'+viet('''## Đề lý thuyết từng hạng thay đổi thế nào?''',
 bang(['Hạng','Đến 28/2/2027','Từ 1/3/2027'],['A1','25 câu, 19 phút<br>đúng từ 21','<b>40 câu, 27 phút<br>đúng từ 36</b>'],['A','25 câu, 19 phút<br>đúng từ 23','<b>40 câu, 27 phút<br>đúng từ 36</b>'],['B','30 câu, 20 phút<br>đúng từ 27','<b>50 câu, 33 phút<br>đúng từ 45</b>'],['C1','35 câu, 22 phút<br>đúng từ 32','<b>60 câu, 40 phút<br>đúng từ 54</b>'],['C','40 câu, 24 phút<br>đúng từ 36','<b>70 câu, 47 phút<br>đúng từ 63</b>'],['D1, D2, D','45 câu, 26 phút<br>đúng từ 41','<b>80 câu, 53 phút<br>đúng từ 72</b>']),
 '''## Câu điểm liệt còn không?
 Từ 1/3/2027 thì không. Trước ngày đó vẫn còn: sai câu điểm liệt là trượt, dù các câu khác đúng hết.
 ## Thi thực hành có đổi không?
 - <b>Xe máy:</b> năm 2027 vẫn thi vòng số 8 và các bài như hiện nay. Bài số 2 với 11 tình huống đến 1/1/2028 mới áp dụng.
 - <b>Ô tô:</b> đường trường tăng từ ít nhất 2 km lên 5 km, gồm 12 bài. Xem <a href="{r}thi-bang-lai-o-to-tu-1-3-2027/">thi ô tô sau 1/3/2027</a>.
 - <b>Mô phỏng ô tô:</b> đã bỏ từ 1/7/2026.
 ## Thi trượt trước 1/3, thi lại sau 1/3 thì theo đề nào?
 Thi lại trước 1/3/2027 thì theo cách cũ. Thi lại từ 1/3/2027 thì theo quy định mới. Vì vậy trượt lý thuyết ở kỳ cuối tháng 2 thì lần sau phải làm đề dài hơn.
 ## Nên ôn theo đề nào?
 Ôn theo ngày thi của bạn, không theo ngày đăng ký. Chưa biết ngày thi thì hỏi nơi bạn học.
 ## Đọc thêm
 - <a href="{r}bo-cau-hoi-thi-bang-lai-moi-2027/">Bộ câu hỏi thi bằng lái mới từ 1/3/2027</a>
 - <a href="{r}nen-thi-bang-lai-xe-may-truoc-1-3-2027/">Nên thi bằng lái xe máy trước hay sau 1/3/2027?</a>
 - <a href="{r}xac-thuc-dien-tu-khi-thi/">Đi thi phải mang căn cước gắn chip</a>'''),
 noi='Chưa biết mình thi theo đề cũ hay đề mới, bạn nhắn trung tâm để xem lịch.',nguon=[CB,DT,CF]),
dict(url='bo-cau-hoi-thi-bang-lai-moi-2027',muc='Quy định mới',k='chung',ngay=D,ten='Bộ câu hỏi thi bằng lái xe mới từ 1/3/2027: bao nhiêu câu, khác gì bộ 600 câu?',
 tom='Điều gì đã chắc, điều gì chưa công bố, và bây giờ nên ôn bộ nào.',
 lead='Từ 1/3/2027, bộ câu hỏi thi bằng lái được đổi theo hướng bớt học mẹo, thêm kiến thức luật và xử lý tình huống. Đến ngày 2/1/2027, chúng tôi chưa thấy cơ quan chức năng công bố trọn bộ câu hỏi mới. Thi trước 1/3 thì vẫn ôn bộ 600 câu.',
 than=viet('''## Điều gì đã chắc chắn?
 - Đề thi dài hơn: A1, A 40 câu, hạng B 50 câu, hạng C1 60 câu.
 - Phải đúng ít nhất 9 phần 10 số câu.
 - Không còn câu điểm liệt.
 - Nội dung thêm về luật giao thông, kỹ năng lái xe an toàn, văn hóa giao thông, phòng chống tác hại của rượu bia và phòng ngừa tai nạn.
 ## Bộ mới có tất cả bao nhiêu câu?
 Chưa rõ. Đừng nhầm số câu trong <b>một đề</b> với số câu của <b>cả bộ</b>. Con số 40 hay 50 câu là của một đề thi. Cả bộ bao nhiêu câu thì phải chờ thông báo chính thức.
 ## Bây giờ nên ôn bộ nào?''',bang(['Bạn thi khi nào?','Ôn gì?'],['Trước 1/3/2027','Bộ 600 câu hiện nay. Xe máy A1, A học 250 câu'],['Từ 1/3/2027','Học chắc luật, biển báo, sa hình trong bộ hiện nay, rồi chuyển sang bộ mới khi có'],['Chưa biết ngày','Hỏi nơi bạn học trước khi mua sách']),
 '''## Học bộ cũ có phí công không?
 Không. Biển báo, quyền ưu tiên, tốc độ vẫn là luật đang áp dụng. Cái nên bỏ là học thuộc theo mẹo "thấy chữ này chọn đáp án kia". Đổi câu chữ là mẹo sai ngay.
 ## Trên mạng bán "bộ đề 2027" có nên mua không?
 Khoan đã. Hỏi người bán lấy từ văn bản nào, của cơ quan nào. Không trả lời được thì đừng mua, và đừng bấm link lạ để tải.
 ## Ôn thế nào cho đỡ quên?
 1. Hiểu biển báo theo nhóm: cấm, nguy hiểm, hiệu lệnh, chỉ dẫn.
 1. Gặp sa hình thì nói ra xe nào được đi trước và vì sao.
 1. Câu nào sai thì đọc lại luật, đừng chỉ nhớ số đáp án.
 1. Làm thử đề ở mục <a href="{r}thi-thu-a1/">Ôn thi</a>, miễn phí, chấm điểm ngay.
 Trang Ôn thi đang dùng bộ câu hỏi hiện nay. Khi có bộ mới chính thức, chúng tôi sẽ cập nhật.'''),
 noi='Trung tâm có lớp lý thuyết online buổi tối, giáo viên giảng để hiểu chứ không chỉ đọc đáp án.',nguon=[CB,DT,('Báo Xây dựng: điểm mới về sát hạch lái xe từ 1/1/2027','https://baoxaydung.vn/nhung-diem-moi-dang-chu-y-ve-sat-hach-cap-giay-phep-lai-xe-tu-1-1-2027-192261231175222022.htm'),('Thư viện Pháp luật: bộ 600 câu hỏi sát hạch lái xe','https://thuvienphapluat.vn/hoi-dap-phap-luat/tai-ve-600-cau-ly-thuyet-moi-cua-bo-cong-an-2027-pdf-moi-nhat-dung-cho-sat-hach-lai-xe-co-gioi-duong-138073300.html')]),
dict(url='nen-thi-bang-lai-xe-may-truoc-1-3-2027',muc='Quy định mới',k='xm',ngay=D,ten='Nên thi bằng lái xe máy trước hay sau 1/3/2027?',
 tom='So đề cũ và đề mới của hạng A1, A, và cách tính xem nộp hồ sơ bây giờ có kịp không.',
 lead='Nếu đã sẵn sàng, bạn nên thi trước 1/3/2027 vì đề chỉ 25 câu và dùng bộ câu hỏi đang có sẵn để ôn. Chưa kịp thì cũng không sao, đề mới dài hơn nhưng bỏ câu điểm liệt.',
 than=viet(bang(['','Thi đến 28/2/2027','Thi từ 1/3/2027'],['Số câu','25 câu','40 câu'],['Thời gian','19 phút','27 phút'],['A1 cần đúng','21 câu','36 câu'],['A cần đúng','23 câu','36 câu'],['Được sai tối đa','A1: 4 câu<br>A: 2 câu','4 câu'],['Câu điểm liệt','Có 1 câu, sai là trượt','Không có'],['Thực hành','Vòng số 8 và các bài hiện nay','Vẫn như hiện nay']),
 '''## Đề nào dễ hơn?
 Mỗi bên có cái khó riêng. Đề cũ ngắn, có sẵn bộ câu để ôn, nhưng dính câu điểm liệt là trượt. Đề mới không có câu điểm liệt, nhưng dài hơn và câu hỏi được viết lại để bớt học mẹo.
 ## Nộp hồ sơ bây giờ có kịp thi trước 1/3 không?
 Có thể kịp nếu làm sớm. Sau khi làm hồ sơ thường chờ khoảng 2 tuần, tùy lịch của Phòng CSGT. Tháng 2/2027 có Tết Nguyên đán nên số kỳ thi có thể ít hơn. Đừng đợi đến giữa tháng 2 mới đi nộp.
 ## Lỡ trượt thì sao?
 Trượt lý thuyết mà thi lại từ 1/3/2027 thì làm đề mới. Vì vậy thi sớm còn có thêm cơ hội thi lại theo đề cũ. Xem <a href="{r}thi-truot-thi-lai/">cách đăng ký thi lại</a>.
 ## Có nên vội đi thi khi chưa thuộc bài không?
 Không. Thi trượt vẫn mất thời gian và tiền thi. Bạn <a href="{r}thi-thu-a1/">làm thử vài đề</a>, đạt đều rồi hãy yên tâm đi.
 ## Cần chuẩn bị gì ngay?
 1. <a href="{nophoso}" target="_blank" rel="noopener">Điền phiếu đăng ký</a>, ghi rõ "muốn thi trước 1/3".
 1. Xem thẻ căn cước gắn chip còn tốt không.
 1. Ôn mỗi ngày 30 phút, làm trước phần câu điểm liệt.
 1. Chủ nhật đến khám sức khỏe, chụp ảnh và tập xe chip.'''),
 noi='Nhắn trung tâm câu "muốn thi trước 1/3", văn phòng kiểm tra kỳ còn nhận hồ sơ cho bạn.',nguon=[CB,DT,CF]),
dict(url='thi-bang-lai-o-to-tu-1-3-2027',muc='Học ô tô',k='oto',ngay=D,anh=('xe-tap-lai','Học viên và giáo viên bên xe tập lái'),ten='Thi bằng lái ô tô từ 1/3/2027: 50 câu lý thuyết, đường trường 5 km, 12 bài',
 tom='Đăng ký học ô tô lúc này thì gần như chắc thi theo quy định mới. Xem cần học thêm gì.',
 lead='Học ô tô mất khoảng 3 tháng, nên đăng ký từ bây giờ thì bạn thi theo quy định mới. Hạng B thi 50 câu lý thuyết trong 33 phút, sa hình 11 bài, rồi chạy đường trường ít nhất 5 km với 12 bài.',
 than=viet('## Hạng B khác gì trước?',bang(['Phần thi','Đến 28/2/2027','Từ 1/3/2027'],['Lý thuyết','30 câu, 20 phút, đúng từ 27','<b>50 câu, 33 phút, đúng từ 45</b>'],['Câu điểm liệt','Có','<b>Không</b>'],['Mô phỏng','Đã bỏ','Đã bỏ'],['Sa hình','11 bài, đạt từ 80 điểm','11 bài, đạt từ 80 điểm'],['Đường trường','Ít nhất 2 km','<b>Ít nhất 5 km, 12 bài</b>']),
 '''Hạng C1 thi 60 câu trong 40 phút, đúng từ 54 câu. Sa hình C1 có 10 bài, đường trường cũng 12 bài.
 ## 12 bài đường trường là gì?
 1. Kiểm tra an toàn và xuất phát.
 1. Vượt xe.
 1. Tăng tốc, chuyển làn.
 1. Rẽ trái.
 1. Rẽ phải.
 1. Quay đầu.
 1. Tránh xe đi ngược chiều.
 1. Nhường đường cho người đi bộ, xe lăn qua đường.
 1. Dừng xe, mở cửa khi có tình huống nguy hiểm.
 1. Từ đường nhánh vào đường ưu tiên.
 1. Chấp hành đèn tín hiệu.
 1. Mở cửa xe và kết thúc.
 Bài đầu và bài cuối cố định. Các bài ở giữa có thể lặp lại và không theo thứ tự. Bài tăng tốc, chuyển làn và bài đèn tín hiệu tùy đoạn đường thi.
 ## Thế có khó hơn không?
 Dài hơn và sát việc lái thật hơn. Người học đủ số km đường trường, quen nhìn gương, xi nhan và nhường đường thì không lạ gì các bài này.
 ## Phải thi theo thứ tự nào?
 Lý thuyết, rồi sa hình, rồi đường trường. Đạt phần trước mới được thi phần sau.
 ## Học dở dang, thi trượt trước 1/3 thì sao?
 Thi lại từ 1/3/2027 thì phần chưa đạt thi theo quy định mới. Hỏi giáo viên ngày thi dự kiến để ôn cho đúng.
 ## Nên học thêm gì ngay từ đầu?
 - Tập vượt xe, chuyển làn cùng giáo viên, đừng chỉ chạy một đường thẳng cho đủ km.
 - Học lý thuyết để hiểu, vì <a href="{r}bo-cau-hoi-thi-bang-lai-moi-2027/">bộ câu hỏi mới bớt học mẹo</a>.
 - Xem bài <a href="{r}thi-duong-truong-hang-b/">thi đường trường hạng B cần làm gì</a>.'''),
 noi='Trung tâm khai giảng thường xuyên, học phí hạng B {B}, C1 {C1}. Nhắn để hỏi lớp gần nhất.',nguon=[CB,DT,CF,DN]),
dict(url='bang-lai-xe-may-co-het-han-khong',muc='Đổi bằng',k='doi',ngay=D,ten='Bằng lái xe máy có hết hạn không? Bằng giấy cũ có phải đổi không?',
 tom='Bằng A1, A dùng không thời hạn. Khi nào thì vẫn nên đổi sang thẻ nhựa.',
 lead='Không. Bằng lái xe máy hạng A1, A không có thời hạn, bạn không phải gia hạn. Bằng giấy bìa cũ còn giá trị cũng không bắt buộc phải đổi, nhưng nên đổi sang thẻ nhựa cho tiện.',
 than=viet(bang(['Loại bằng','Có hết hạn không?'],['Xe máy A1, A','Không thời hạn'],['Xe ba bánh B1','Không thời hạn'],['Bằng A1, A2 cũ','Không thời hạn, vẫn dùng được'],['Ô tô B, C1','Có, 10 năm']),
 '''## Sao có người nói bằng xe máy phải đổi?
 Vì cơ quan công an khuyến khích đổi bằng giấy bìa sang thẻ nhựa. Khuyến khích chứ không bắt buộc, nên bạn đừng lo bị phạt chỉ vì còn dùng bằng giấy.
 ## Khi nào nên đổi?
 - Bằng rách, mờ, không đọc được.
 - Thông tin trên bằng khác căn cước. Xem <a href="{r}bang-lai-sai-ten-ngay-sinh/">bằng sai tên, sai ngày sinh</a>.
 - Muốn đưa bằng lên VNeID mà hệ thống không tìm thấy bằng giấy cũ.
 - Cần làm giấy phép lái xe quốc tế.
 ## Đổi bằng có mất phí không?
 Lệ phí nhà nước là 115.000đ mỗi lần. Người có tài khoản VNeID mức 2 và đủ điều kiện được miễn khoản này đến hết 28/2/2027. Khám sức khỏe tính riêng. Bạn hỏi nơi nộp hồ sơ xem mình có được miễn không.
 ## Đổi sang thẻ mới có bị mất quyền lái xe 150 phân khối không?
 Bằng A1 cấp trước 2025 lái được xe dưới 175 cm³. Khi đổi, quyền này được giữ và ghi chú trên bằng mới. Xem <a href="{r}doi-bang-cu-sang-hang-moi/">bằng cũ đổi sang hạng mới</a>.
 ## Mất bằng xe máy thì có phải thi lại không?
 Xem bài <a href="{r}mat-bang-lai/">mất bằng lái xin cấp lại</a>.
 ## Bằng ô tô hết hạn thì sao?
 Ô tô thì khác, để quá hạn có thể phải thi lại. Xem <a href="{r}bang-lai-het-han/">bằng lái ô tô hết hạn</a>.
 ## Bị trừ hết điểm thì bằng còn dùng được không?
 Không thời hạn không có nghĩa là luôn dùng được. Bị trừ hết 12 điểm thì không được lái xe theo bằng đó cho đến khi phục hồi điểm.'''),
 noi='Trung tâm nhận làm hồ sơ đổi bằng, cấp lại bằng. Bạn chụp bằng cũ gửi qua Zalo để được xem trước.',nguon=[('CafeF: thông báo của Cục CSGT về đổi giấy phép lái xe','https://cafef.vn/cuc-csgt-co-thong-bao-moi-nhat-den-nguoi-co-giay-phep-lai-xe-188261120085908282.chn'),('LuatVietnam: 3 loại giấy phép lái xe không thời hạn','https://luatvietnam.vn/tin-van-ban-moi/3-loai-giay-phep-lai-xe-khong-thoi-han-tu-01-01-2025-186-99355-article.html'),CB]),
]
