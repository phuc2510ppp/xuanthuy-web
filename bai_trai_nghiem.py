"""Bài về trải nghiệm học và thi. Cách viết giống bai_moi.py. Ảnh 3d-* là hình minh họa tự dựng theo kích thước QCVN 15:2026/BCA."""
from noidung_chung import bang,anh
from bai_moi import viet,N,TT108,TRA,LICH
QC=('Chính phủ: QCVN 15:2026/BCA về trung tâm sát hạch lái xe','https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/7/1.-qcvn-15-2026.pdf')
TAM=('Báo Lào Cai: vì sao càng thi lái xe càng run','https://baolaocai.vn/thi-bang-lai-xe-truot-18-lan-vi-sao-cang-thi-cang-run-post910511.html')
MH=' (hình minh họa)'
TN=[
dict(url='tuan-dau-tu-lai-o-to',muc='Học ô tô',k='oto',ngay='2026-12-30',ten='Tuần đầu tự lái ô tô sau khi có bằng nên đi đâu?',
 tom='Một lịch tập lái bảy ngày, từ đường quen đến chỗ đỗ xe. Cách xử lý khi lỡ lối rẽ hoặc có xe sau bấm còi.',
 lead='Chuyến đầu tiên nên là một vòng ngắn trên đường bạn đã quen, có chỗ đỗ hợp lệ ở cả hai đầu. Chọn lúc trời sáng, đường ít xe và không có cuộc hẹn sát giờ. Bạn có thể lặp lại cùng tuyến vài lần trước khi đi xa hơn.',
 than=viet('''## Trước khi ra khỏi chỗ đỗ
 Chỉ tự lái khi đã có giấy phép còn hiệu lực phù hợp với chiếc xe. Nếu trước đây bạn chỉ học trên xe của trường, hãy dành vài phút làm quen với xe nhà khi xe đang đỗ an toàn. Chỉnh ghế, gương, cài dây an toàn và tìm trước nút đèn, gạt mưa, phanh đỗ.
 Hãy đặt lộ trình trước khi đi. Chọn sẵn một điểm dừng hợp lệ để nghỉ nếu thấy căng thẳng. Khi có người đi cùng, thống nhất để họ nhắc đường sớm và từng việc một.
 ## Lịch gợi ý cho bảy ngày
 Đây là gợi ý để bạn lựa chọn theo mức độ tự tin. Bạn có thể dành cả tuần cho hai buổi đầu nếu cần.
 - <b>Ngày 1 và 2.</b> Đi một vòng quen rồi về. Giữ làn, nhìn xa và để khoảng cách an toàn với xe trước. Sau khi đỗ, nhớ lại chỗ nào bạn đã phải phanh vội.
 - <b>Ngày 3 và 4.</b> Chọn đường có một giao lộ quen. Đọc biển và chọn làn từ sớm. Nhìn gương và kiểm tra điểm mù trước khi chuyển làn ở nơi cho phép.
 - <b>Ngày 5.</b> Tới bãi đỗ được phép sử dụng, chọn ô rộng và tập đưa xe vào rồi ra. Nếu mất dấu người đi bộ hoặc vật cản, hãy dừng để kiểm tra.
 - <b>Ngày 6.</b> Thử một phần đường từ nhà tới nơi làm việc ngoài giờ cao điểm. Tìm trước cổng vào và chỗ quay về.
 - <b>Ngày 7.</b> Đi lại tuyến dễ nhất, tự nhận xét một điều đã làm tốt và một điều muốn nhờ giáo viên hướng dẫn thêm.
 ## Lỡ lối rẽ hoặc bị xe sau giục thì sao?
 Nếu đã qua lối rẽ, cứ đi tiếp đúng làn tới vị trí có thể đổi hướng hợp lệ. Đừng phanh gấp hay cắt ngang làn để kịp rẽ. Khi xe sau bấm còi, hãy kiểm tra tình hình xung quanh và chỉ thay đổi hướng khi an toàn.
 ## Khi nào nên hoãn chuyến đi?
 Nếu buồn ngủ, mất tập trung hoặc mưa khiến bạn khó nhìn rõ, hãy hoãn chuyến. Nếu đã đi, tìm nơi an toàn được phép dừng để nghỉ. Bạn có thể xem lại <a href="{r}thi-duong-truong-hang-b/">các tình huống đã tập trên đường</a> trước buổi sau.'''),
 noi='Nếu vẫn ngại một thao tác cụ thể như ghép xe hoặc chuyển làn, bạn có thể hỏi Xuân Thủy cách ôn lại với giáo viên.',
 nguon=[('Luật Trật tự, an toàn giao thông đường bộ, quy tắc giao thông và điều kiện của người lái xe','https://xaydungchinhsach.chinhphu.vn/toan-van-luat-trat-tu-an-toan-giao-thong-duong-bo-119240909105718285.htm')]),

dict(url='bang-lai-sai-ten-ngay-sinh',muc='Đổi bằng',k='doi',ngay='2026-12-30',ten='Bằng lái sai tên hoặc ngày sinh thì sửa ở đâu?',
 tom='Cách đối chiếu thông tin, chuẩn bị giấy tờ và chọn nơi nộp hồ sơ đổi bằng khi thông tin trên bằng khác căn cước.',
 lead='Nếu bằng lái do Việt Nam cấp ghi sai họ tên, tên đệm hoặc ngày sinh so với căn cước, bạn làm thủ tục đổi giấy phép lái xe. Bạn có thể nộp trực tuyến trên Cổng Dịch vụ công quốc gia hoặc ứng dụng VNeID.',
 than=viet('''## Kiểm tra xem thông tin sai ở đâu
 Đặt bằng lái cạnh căn cước và so từng chữ trong họ tên, cả dấu tiếng Việt, rồi so ngày, tháng và năm sinh. Chẳng hạn, nếu ngày và tháng bị đảo trên bằng, hãy ghi rõ hai giá trị khi khai lý do đổi.
 Nếu thẻ bằng lái đã đúng mà chỉ ứng dụng hiển thị sai, hãy đề nghị nơi quản lý giấy phép kiểm tra dữ liệu trước khi làm hồ sơ đổi thẻ. Nếu căn cước sai, bạn cần hỏi cơ quan cấp căn cước trước.
 ## Cần chuẩn bị gì?
 - Giấy tờ có thông tin đúng để cơ quan tiếp nhận đối chiếu. Hãy chuẩn bị cả bằng đang có và căn cước hoặc hộ chiếu phù hợp với trường hợp của bạn.
 - Giấy khám sức khỏe lái xe còn hiệu lực dạng điện tử. Nếu lỗi kỹ thuật khiến cơ quan tiếp nhận không dùng được bản điện tử, Điều 21 cho phép dùng bản giấy do cơ sở đủ điều kiện cấp.
 ## Nộp online hay đến trực tiếp?
 1. Vào <a href="https://dichvucong.gov.vn/">Cổng Dịch vụ công quốc gia</a> hoặc VNeID, tìm thủ tục đổi giấy phép lái xe. Chọn lý do phù hợp và kê khai theo giấy tờ đã đối chiếu.
 1. Nếu chưa có định danh mức 2, chưa có dữ liệu bằng lái trên hệ thống hoặc Cổng Dịch vụ công quốc gia bị lỗi, bạn có thể đến Phòng Cảnh sát giao thông hoặc Công an cấp xã có bố trí điểm tiếp nhận.
 1. Trước khi xác nhận hồ sơ, kiểm tra lại tên và ngày sinh. Giữ mã hồ sơ hoặc giấy hẹn để tra cứu.
 ## Ở Phủ Lý thì nên đến đâu?
 Xem <a href="{r}doi-bang-o-dau/">các điểm tiếp nhận tại Ninh Bình</a> và gọi xác nhận trước khi đi. Trung tâm Xuân Thủy hỗ trợ hướng dẫn hồ sơ. Cơ quan có thẩm quyền mới thực hiện việc đổi bằng.
 Bạn không cần đăng ảnh căn cước hoặc bằng lái lên nhóm lớp hay phần bình luận để hỏi thủ tục.'''),
 noi='Khi cần tư vấn, bạn chỉ cần nói bằng đang sai mục nào và bạn muốn nộp trực tuyến hay trực tiếp.',
 nguon=[('Bộ Công an, Thông tư 108/2026/TT-BCA Điều 21 về đổi giấy phép lái xe','https://congbao.chinhphu.vn/van-ban/thong-tu-so-108-2026-tt-bca-470055.htm')]),

dict(url='thi-duong-truong-hang-b',muc='Học ô tô',k='oto',ngay='2026-12-30',ten='Thi đường trường hạng B cần làm những gì?',
 tom='Phân biệt bài thi trước và từ ngày 1/3/2027. Xem từng việc từ lúc nhận xe tới khi dừng và mở cửa.',
 lead='Trước tiên, hãy xem ngày thi trên giấy báo. Đến hết 28/2/2027, đoạn đường thi hạng B dài tối thiểu 2 km. Từ 1/3/2027, quãng đường tối thiểu là 5 km với 12 bài theo quy định mới.',
 than=viet('''## Nếu thi đến hết ngày 28/2/2027
 Bạn thực hiện bốn nội dung gồm xuất phát, tăng số và tăng tốc, giảm số và giảm tốc, cuối cùng là kết thúc bài. Các phần tăng và giảm có thể lặp lại. Hãy tập với giáo viên trên đúng loại xe số sàn hoặc tự động mà bạn đăng ký.
 ## Nếu thi từ ngày 1/3/2027
 Danh sách dưới đây theo Phụ lục III của Thông tư 108/2026/TT-BCA. Ngoài bài đầu và bài cuối, thứ tự các bài có thể thay đổi và một bài có thể gặp nhiều lần. Bài 3 và 11 phụ thuộc điều kiện hạ tầng và tổ chức giao thông trên tuyến.
 1. <b>Kiểm tra xe và xuất phát.</b> Quan sát quanh xe, kiểm tra điểm mù, chỉnh ghế và gương, thắt dây an toàn. Kiểm tra bảng đồng hồ. Chờ hiệu lệnh và quan sát trước khi cho xe đi.
 1. <b>Tăng tốc vượt xe.</b> Quan sát hai phía và phía sau, giữ khoảng cách, báo hiệu và chờ tín hiệu cho phép. Chỉ vượt khi đủ điều kiện an toàn.
 1. <b>Tăng tốc, chuyển làn.</b> Kiểm tra vị trí được chuyển làn, nhìn gương và điểm mù. Bật tín hiệu trước khi chuyển, giữ khoảng cách với xe khác.
 1. <b>Rẽ trái.</b> Chọn làn theo biển và vạch, giảm tốc, báo hướng rẽ và quan sát xe đi ngược chiều.
 1. <b>Rẽ phải.</b> Kiểm tra phía phải trước khi rẽ, đặc biệt là xe máy đi sát bên và người đang qua đường.
 1. <b>Quay đầu.</b> Chọn nơi được phép quay, báo hiệu, quan sát cả hai hướng và chỉ chuyển hướng khi an toàn.
 1. <b>Tránh xe ngược chiều.</b> Nhìn đoạn đường phía trước, điều chỉnh tốc độ và giữ khoảng trống bên xe.
 1. <b>Nhường đường.</b> Chú ý người đi bộ và người dùng xe lăn qua đường. Giảm tốc, dừng nhường đường khi cần.
 1. <b>Dừng khi gặp nguy hiểm.</b> Tập phản ứng với hiệu lệnh cùng giáo viên. Chỉ đi tiếp khi an toàn và đúng hiệu lệnh.
 1. <b>Ra đường chính hoặc đường ưu tiên.</b> Giảm tốc, quan sát các hướng và nhường xe trên đường chính, đường ưu tiên.
 1. <b>Đi qua nơi có đèn tín hiệu.</b> Quan sát đèn dành cho hướng mình đi và vị trí vạch dừng.
 1. <b>Dừng và mở cửa.</b> Khi có lệnh kết thúc, nhìn gương phải, báo hiệu và dừng sát lề đúng quy định. Giữ xe đứng yên bằng phanh đỗ. Quan sát gương trái, hé cửa khi an toàn rồi nhìn trực tiếp phía sau trước khi bước ra.
 ## Nên tập lại phần nào sau mỗi buổi?
 Hãy ghi lại một tình huống giáo viên phải nhắc, chẳng hạn chưa nhìn gương phải khi chuẩn bị rẽ. Buổi sau, nhờ thầy cô kiểm tra lại chính thao tác đó. Nếu bạn còn nhầm hai phần thi, xem thêm <a href="{r}sa-hinh-o-to-hang-b/">bài thi trong sân hạng B</a>.'''),
 noi='Khi đăng ký học ô tô ở Xuân Thủy, bạn cho biết mình dự định lái xe số sàn hay tự động để được tư vấn buổi tập phù hợp.',
 nguon=[('Bộ Công an, Thông tư 108/2026/TT-BCA về sát hạch và cấp giấy phép lái xe','https://congbao.chinhphu.vn/van-ban/thong-tu-so-108-2026-tt-bca-470055.htm'),('Bộ Công an, Phụ lục IV của Thông tư 12/2025/TT-BCA, phần áp dụng đến hết 28/2/2027','https://congbao.chinhphu.vn/van-ban/thong-tu-so-12-2025-tt-bca-44366.htm')]),

dict(url='meo-on-600-cau-ly-thuyet-o-to',muc='Học ô tô',k='oto',ngay='2026-12-30',ten='Cách ôn 600 câu lý thuyết ô tô cho người đi làm',
 tom='Lịch ôn 20 câu mỗi ngày, cách đọc hình giao lộ và cách ghi lại câu dễ nhầm để hôm sau tự kiểm tra.',
 lead='Nếu học được 20 câu mới mỗi ngày, bạn sẽ đi hết bộ 600 câu trong 30 ngày. Trước khi sang bài mới, hãy làm lại các câu hôm qua bạn phải đoán, kể cả những câu đã chọn đúng.',
 than=viet('''## Chia 600 câu thành từng chặng
 Đây là lịch gợi ý theo bộ câu hỏi Cục Cảnh sát giao thông công bố năm 2025. Bạn có thể chia một ngày thành hai lượt, mỗi lượt 10 câu. Nếu lớp có thông báo đổi tài liệu, hãy đối chiếu bộ đề dùng cho ngày thi của mình.''',bang(['Ngày ôn','Số câu trong tài liệu','Cách học'],['1–9','1–180','Gạch dưới điều kiện của từng quy tắc.'],['10–15','181–300','Chia nhóm văn hóa, cứu hộ, kỹ thuật và cấu tạo xe.'],['16–24','301–480','Đặt các biển gần giống nhau cạnh nhau.'],['25–30','481–600','Ôn nốt biển báo rồi vẽ lại các giao lộ.']),'''
 ## Mỗi câu sai chỉ cần ghi một dòng
 Kẻ ba cột vào sổ gồm số câu, chỗ đã đọc nhầm và lý do chọn lại. Chẳng hạn, bạn ghi “Mình nhìn đúng biển nhưng bỏ sót biển phụ”. Hôm sau, che đáp án và giải thích lại bằng lời của mình.
 ## 60 câu thường gọi là câu điểm liệt nằm ở đâu?
 Xem danh sách tình huống mất an toàn nghiêm trọng trong tài liệu ở cuối bài. Đây là những câu nằm trong bộ 600. Bạn đánh dấu riêng để xem lại, đừng đợi học hết cả bộ mới bắt đầu.
 ## Phân biệt biển báo và đọc sơ đồ thế nào?
 - Với hai biển gần giống nhau, che phần đáp án rồi chỉ ra một chi tiết khác nhau trong hình. Tiếp đó, đọc kỹ câu hỏi đang nói tới xe nào và hướng nào.
 - Với hình giao lộ, lần theo đường đi của từng xe bằng đầu bút. Tìm đèn, biển báo và vạch kẻ trước khi xếp thứ tự. Nếu trả lời sai, thử vẽ lại đúng chỗ hai hướng xe gặp nhau.
 ## Khi nào nên bấm giờ?
 Sau một lượt ôn, hãy làm đề trộn câu theo hạng bằng của bạn. Nếu sai cả nhóm câu cùng chủ đề, quay lại nhóm đó trước khi làm đề tiếp. Học viên hạng B có thể <a href="{r}thi-bang-lai-o-to/">xem cấu trúc đề theo ngày thi</a> hoặc vào <a href="{hoconline}" target="_blank" rel="noopener">lớp học trực tuyến</a>.'''),
 noi='Khi hỏi giáo viên, bạn gửi cả số câu và phần bạn còn phân vân để thầy cô giải thích đúng chỗ.',
 nguon=[('Cổng Thông tin điện tử Chính phủ hướng dẫn sử dụng bộ 600 câu hỏi','https://xaydungchinhsach.chinhphu.vn/huong-dan-su-dung-bo-600-cau-hoi-dung-de-sat-hach-lai-xe-co-gioi-duong-bo-119250513110514585.htm'),('Danh sách 60 câu về tình huống mất an toàn nghiêm trọng','https://xaydungchinhsach.chinhphu.vn/60-cau-hoi-ve-xu-ly-tinh-huong-mat-an-toan-giao-thong-nghiem-trong-119250513145731021.htm')]),

dict(url='dang-ky-thi-bang-lai-xe-may',muc='Thủ tục',k='xm',ngay='2026-12-30',anh=('van-phong','Văn phòng nhận hồ sơ tại số 99 Thiên Phú'),ten='Đăng ký thi bằng lái xe máy A1, A: quy trình từ làm hồ sơ đến ngày thi',
 tom='Nộp hồ sơ online, học lý thuyết tối thứ Ba, Chủ nhật đến khám và tập xe, khoảng 2 tuần sau đi thi.',
 lead='Bạn điền phiếu online, học lý thuyết qua mạng, rồi đến trung tâm một buổi chiều Chủ nhật để khám sức khỏe, chụp ảnh và tập xe chip. Khoảng 2 tuần sau có lịch thi. Ngày thi có xe đưa đón miễn phí.',
 than=viet(bang(['Bước','Việc của bạn','Khi nào'],['1','<a href="{nophoso}" target="_blank" rel="noopener">Điền phiếu đăng ký online</a>','Lúc nào cũng được'],['2','Học lý thuyết online','20h tối thứ Ba hằng tuần'],['3','Khám sức khỏe, chụp ảnh, tập xe chip','16h00–16h30 Chủ nhật có mặt'],['4','Chờ lịch thi và số báo danh','Khoảng 2 tuần'],['5','Đi thi','Theo lịch, có xe đưa đón']),
 '''## Bước 1: nộp hồ sơ online
 Bạn điền họ tên, số điện thoại và hạng muốn học vào <a href="{nophoso}" target="_blank" rel="noopener">phiếu đăng ký xe máy</a>. Văn phòng gọi lại hỏi thêm rồi làm trước hồ sơ, nên hôm đến không phải ngồi viết giấy tờ.
 - <b>Hạng A1:</b> xe đến 125 cm³, học phí {A1}.
 - <b>Hạng A:</b> xe trên 125 cm³, học phí {A}.
 - Học phí chưa gồm tiền khám sức khỏe. Bạn đóng tiền trực tiếp tại trung tâm, không phải chuyển trước.
 - Bạn cần đủ 18 tuổi.
 ## Bước 2: học lý thuyết online
 Bạn <a href="{zalo}" target="_blank" rel="noopener">nhắn Zalo OA Xuân Thủy</a> để được thêm vào lớp xe máy. Lớp học 20h tối thứ Ba hằng tuần, giảng luật giao thông và mẹo làm bài. Ở xa vẫn học được. Bạn tự ôn thêm ở <a href="{hoconline}" target="_blank" rel="noopener">trang học online</a> và xem <a href="{r}meo-nho-250-cau-ly-thuyet-a1/">mẹo nhớ 250 câu</a>.
 Muốn học trực tiếp thì đến lớp lúc 12h30 Chủ nhật.
 ## Bước 3: chiều Chủ nhật đến trung tâm
 Có mặt lúc 16h00–16h30 tại số 99 Thiên Phú, KĐT Tiến Lộc. Mang căn cước hoặc điện thoại có VNeID.
 1. Khám sức khỏe.
 1. Chụp ảnh thẻ.
 1. Tập xe gắn chip tự chấm điểm. Xem trước <a href="{r}thi-thuc-hanh-a1/">bốn bài thi A1</a> để đỡ bỡ ngỡ.
 ## Bước 4: chờ lịch thi
 Khoảng 2 tuần sau có lịch. Ngày thi do Phòng CSGT xếp nên có thể sớm hoặc muộn hơn. Số báo danh, giờ và sân thi được nhắn trong nhóm Zalo của lớp, bạn nhớ bật thông báo. Xem <a href="{r}lich-thi-xe-may-ninh-binh/">lịch thi xe máy ở Ninh Bình</a>.
 ## Bước 5: ngày thi
 Xe của trung tâm đưa đón ra sân thi, miễn phí. Bạn mang thẻ căn cước gắn chip. Thi lý thuyết trước, đỗ thì thi thực hành. Xem <a href="{r}ngay-di-thi-bang-lai/">từng việc trong ngày thi</a>.
 ## Tùy chọn: đi theo nhóm có xe đón đi làm hồ sơ
 Phần này không bắt buộc. Nhóm từ 3 người thì xe đón tận nơi, đưa đến trung tâm rồi chở về, chọn được mọi ngày trong tuần. Đi ít hơn thì được ghép nhóm. Khi điền phiếu, bạn tích ô <b>Đi theo nhóm, cần xe đón</b>. Xem <a href="{r}dua-don/">giờ đón và khu vực đón</a>.'''),
 noi='Điền phiếu trước Chủ nhật để văn phòng kịp làm hồ sơ cho bạn. Chưa rõ chỗ nào thì nhắn Zalo hỏi.',nguon=[TRA,LICH,TT108]),
dict(url='dang-ky-hoc-lai-xe-o-to',muc='Thủ tục',k='oto',ngay='2026-12-30',anh=('xe-tap-lai','Học viên và giáo viên bên xe tập lái'),ten='Đăng ký học lái xe ô tô hạng B, C1: quy trình từ làm hồ sơ đến ngày thi',
 tom='Nộp hồ sơ online, học lý thuyết tối thứ Tư, khai giảng sau khoảng 7 ngày, thi sau khoảng 3 tháng.',
 lead='Bạn điền phiếu online, văn phòng làm trước hồ sơ. Khóa khai giảng sau khoảng 7 ngày, học lý thuyết, tập xe rồi chạy đường trường. Khoảng 3 tháng thì thi, ngày thi giáo viên đưa đón.',
 than=viet(bang(['Bước','Việc của bạn','Khi nào'],['1','<a href="{formoto}" target="_blank" rel="noopener">Điền phiếu đăng ký online</a>','Lúc nào cũng được'],['2','Hoàn thiện hồ sơ, đóng trước 50%','Ngày nào trong tuần cũng được'],['3','Khai giảng, học lý thuyết','Sau khoảng 7 ngày'],['4','Cabin, tập sân, chạy đường trường','Cuối tuần hoặc ngoài giờ'],['5','Thi thử rồi đi thi','Sau khoảng 3 tháng']),
 '''## Bước 1: nộp hồ sơ online
 Bạn điền <a href="{formoto}" target="_blank" rel="noopener">phiếu đăng ký ô tô</a>. Văn phòng gọi lại, hỏi bạn định lái xe gì để chọn hạng cho đúng rồi làm trước hồ sơ.''',bang(['Hạng','Học phí','Đường trường'],['B số tự động','{B}','710 km'],['B số sàn','{B}','810 km'],['C1 xe tải','{C1}','825 km']),
 '''Phân vân thì xem bài <a href="{r}b-so-tu-dong-hay-so-san/">nên học số tự động, số sàn hay C1</a>.
 ## Bước 2: đến trung tâm hoàn thiện hồ sơ
 - Mang căn cước hoặc điện thoại có VNeID. Giấy tờ còn lại văn phòng làm giúp.
 - Khám sức khỏe và chụp ảnh thẻ.
 - Đóng trước 50% học phí. Phần còn lại đóng khi có lịch chạy đường trường.
 ## Bước 3: học lý thuyết
 Bạn <a href="{zalo}" target="_blank" rel="noopener">nhắn Zalo OA Xuân Thủy</a> để được thêm vào lớp ô tô. Lớp online học 20h tối thứ Tư hằng tuần. Bạn cũng có thể học tại trung tâm hoặc ôn thêm ở <a href="{hoconline}" target="_blank" rel="noopener">trang học online</a>.
 ## Bước 4: học thực hành
 1. <b>Cabin tập lái</b> 120 phút, chỉ tính giờ học, không chấm điểm.
 1. <b>Tập xe trong sân,</b> học 1 kèm 1 hoặc nhóm 2–4 người.
 1. <b>Chạy đường trường</b> có thiết bị ghi số km. Tiền chạy đã nằm trong học phí. Xem <a href="{r}chay-dat-la-gi/">chạy DAT là gì</a>.
 Lịch xếp cuối tuần hoặc ngoài giờ làm. Nhà ở xa, giáo viên có thể đến gần chỗ bạn ở.
 ## Bước 5: thi thử rồi thi thật
 Bạn ôn trên máy và tập xe chip trước ngày thi. Ngày thi do Phòng CSGT xếp, giáo viên đưa đón, không thu thêm tiền. Xem <a href="{r}thi-bang-lai-o-to/">các phần thi ô tô</a> và <a href="{r}lich-thi-o-to-ninh-binh/">lịch thi ô tô ở Ninh Bình</a>.
 ## Tùy chọn: đi theo nhóm
 - Nhóm từ 2 người đăng ký cùng nhau được giảm 500.000đ mỗi người.
 - Nhóm từ 3 người muốn xe đón đi làm hồ sơ thì tích ô <b>Đi theo nhóm, cần xe đón</b> khi điền phiếu. Đi ít hơn thì được ghép. Xem <a href="{r}dua-don/">xe đưa đón</a>.'''),
 noi='Điền phiếu hoặc nhắn Zalo để hỏi ngày khai giảng gần nhất.',nguon=[('Phiếu đăng ký học lái ô tô của trung tâm','https://forms.gle/RFe4dc29gJBNsjcF9'),TT108]),
dict(url='di-thi-bang-lai-bi-run',muc='Trải nghiệm thi',k='xm',ngay=N,anh=('3d-so8','Vòng số 8, chỗ nhiều người run nhất'+MH),ten='Đi thi bằng lái bị run: làm sao để bình tĩnh?',
 tom='Vì sao tập thì được mà vào thi lại run, và những việc nên làm tối hôm trước, lúc ngồi chờ, lúc lên xe.',
 lead='Run khi đi thi là chuyện rất thường, kể cả với người đi xe chục năm. Cách đỡ nhất là tập cho quen tay từ trước, vào thi chỉ nghĩ từng động tác một, và nhớ rằng xe máy được sai 4 lỗi nhỏ vẫn đỗ.',
 than=viet('''## Vì sao tập thì ngon mà vào thi lại run?
 - Nhiều người đứng nhìn, lại có loa đọc tên.
 - Xe thi không phải xe mình tập, ga và phanh hơi khác.
 - Trong đầu chỉ nghĩ "phải đỗ" nên tay cứng lại.
 Thạc sĩ tâm lý Trần Văn Toản nói trên báo Lào Cai: nên đổi từ nghĩ "mình phải đậu" sang làm đúng từng thao tác. Hồi hộp thì cứ nhận là mình đang hồi hộp, không cần ép mình hết run.
 ## Tối hôm trước nên làm gì?
 - Xếp sẵn giấy tờ, quần áo. Sáng ra không phải tìm là bớt cuống.
 - Làm một đề lý thuyết rồi nghỉ. Thức khuya học thêm chỉ làm sáng hôm sau mệt.
 - Ngủ đủ. Đặt hai báo thức cho yên tâm.
 - Không uống rượu bia hay uống thuốc cho đỡ run. Có cồn là không được thi, thuốc an thần thì dễ buồn ngủ và phản ứng chậm.
 ## Lúc ngồi chờ đến lượt
 1. <b>Xem vài người thi trước.</b> Nhìn đường vào, chỗ rẽ, chỗ dừng. Đừng đếm người trượt.
 1. <b>Thở chậm.</b> Hít vào đếm 4, thở ra đếm 6, làm mười lần.
 1. <b>Đi trong đầu một lượt.</b> Xuất phát, vòng số 8, đường thẳng, vạch cản, gồ ghề, về đích.
 1. <b>Nói chuyện với người đi cùng.</b> Ngồi một mình dễ nghĩ linh tinh.
 ## Lúc lên xe
 1. Đội mũ, cài quai, chỉnh gương, để chân cho thoải mái. Mấy việc này giúp tay bận mà đầu bình tĩnh lại.
 1. Thử ga và phanh nhẹ để biết xe nhạy hay ì.
 1. Đợi hiệu lệnh rồi mới đi. Không ai trừ điểm vì bạn hít thêm một hơi.
 1. Đi chậm và đều. Mắt nhìn chỗ sắp đến, đừng nhìn bánh trước.
 ## Lỡ đè vạch thì làm gì?
 Đi tiếp. Một lần đè vạch mất 5 điểm, bạn có 100 điểm và chỉ cần 80. Nhiều người lỗi đầu tiên không trượt, mà trượt vì giật mình phanh gấp rồi chống chân, chết máy liền sau đó.
 ## Thi ô tô run chân côn thì sao?
 Dừng hẳn, đạp hết côn và phanh, thở ra rồi làm lại từ đầu bước đó. Bài dốc cho 30 giây, đủ để làm chậm. Chọn học số tự động cũng là cách bớt lo, vì không phải canh côn.
 ## Đã trượt một lần, giờ càng sợ?
 Hỏi giáo viên xem mình sai vì tay lái, vì quên thứ tự hay vì cuống, rồi tập đúng chỗ đó. Tập lại hết từ đầu vừa tốn tiền vừa không trúng chỗ yếu. Đỗ lý thuyết rồi thì trong 1 năm chỉ phải <a href="{r}thi-truot-thi-lai/">thi lại thực hành</a>.
 ## Khi nào nên nói với bác sĩ?
 Nếu bạn hay hoảng sợ đến mức khó thở, choáng váng cả khi không đi thi, thì nên đi khám trước khi học lái. Chuyện đó khác với run vì hồi hộp.'''),
 noi='Cách bớt run chắc nhất là tập trước trên xe gắn chip, có máy báo lỗi giống lúc thi. Bạn hẹn giờ tập tại sân của trung tâm.',nguon=[TAM,TT108]),
dict(url='di-thi-bang-lai-mang-gi-mac-gi',muc='Trải nghiệm thi',k='xm',ngay=N,anh=('3d-mang-theo','Những thứ nên có khi đi thi'+MH),ten='Đi thi bằng lái mang gì, mặc gì, có cần mũ bảo hiểm không?',
 tom='Danh sách đồ mang theo, quần áo giày dép nên mặc, và những thứ nên để ở nhà.',
 lead='Quan trọng nhất là thẻ căn cước gắn chip. Mặc quần dài, đi giày đế mềm, mang theo mũ bảo hiểm vừa đầu. Điện thoại vẫn mang đi được nhưng phải gửi ngoài phòng thi.',
 than=viet(bang(['Món','Có cần không?'],['Thẻ căn cước gắn chip','<b>Bắt buộc.</b> Thẻ còn nguyên, chip đọc được'],['Số báo danh, giờ và nơi thi','<b>Cần.</b> Chép ra giấy, vì vào phòng thi không cầm điện thoại'],['Mũ bảo hiểm','<b>Nên mang</b> mũ của mình khi thi xe máy'],['Kính cận','<b>Cần</b> nếu bạn vẫn đeo khi lái xe'],['Bút, chai nước, áo mưa','Nên có'],['Ảnh thẻ','Không cần mang nếu đã chụp lúc làm hồ sơ'],['Tiền mặt một ít','Nên có để gửi xe, ăn uống']),
 '''## Có dùng VNeID thay thẻ căn cước được không?
 Đừng chỉ trông vào VNeID. Từ 1/1/2027 phải <a href="{r}xac-thuc-dien-tu-khi-thi/">xác thực bằng thiết bị</a>, Phòng CSGT nhắc người thi mang thẻ căn cước gắn chip.
 ## Thi xe máy nên mặc gì?
 - Quần dài, gọn ống. Quần rộng dễ vướng vào cần số.
 - Giày đế mềm hoặc giày thể thao, để cảm được phanh và số.
 - Áo thoải mái ở vai. Áo khoác dày quá thì khó bẻ lái.
 ## Thi ô tô nên mặc gì?
 Giày đế mỏng, bằng, không trơn. Đừng đi giày cao gót, dép lê hay ủng, vì dễ trượt chân côn, chân phanh. Trời lạnh thì cởi bớt áo phao trước khi lên xe cho dễ xoay người nhìn sau.
 ## Có bắt buộc đội mũ bảo hiểm khi thi không?
 Cứ đội và cài quai. Từ 1/3/2027, không đội mũ hoặc không cài quai đúng là một lỗi trong bài thi xe máy. Mũ của mình vừa đầu, không bị sụp che mắt như mũ mượn.
 ## Những thứ nên để ở nhà
 - Tài liệu quay cóp, tai nghe, đồng hồ thông minh. Bị phát hiện là mất lượt thi.
 - Trang sức rườm rà, túi to khó gửi.
 - Rượu bia từ tối hôm trước.
 ## Ăn uống thế nào?
 Ăn nhẹ trước khi đi. Đông người thì phải chờ, đói bụng là tay run thêm. Đừng uống nhiều nước ngay trước lượt mình.
 ## Đi thi có nên rủ người đi cùng không?
 Nên. Có người chở đi, giữ đồ, cầm điện thoại giúp. Bạn chưa có bằng thì cũng không được tự lái xe đến sân.'''),
 noi='Trước ngày thi, trung tâm nhắn cho bạn giờ, địa điểm và nhắc lại những thứ cần mang.',nguon=[LICH,TT108]),
dict(url='meo-nho-250-cau-ly-thuyet-a1',muc='Trải nghiệm học',k='xm',ngay='2026-12-30',anh=('giao-trinh','Lớp học lý thuyết xe máy tại trung tâm'),ten='Mẹo nhớ 250 câu lý thuyết A1 mà không phải học vẹt',
 tom='Các con số hay hỏi, cách nhớ thứ tự đi trước, nhận biển báo theo hình và mẹo làm bài trên máy.',
 lead='Mẹo nhanh nhất là gom câu hỏi theo nhóm: nhóm con số, nhóm "ai đi trước", nhóm biển báo theo hình dạng. Học xong từng nhóm rồi mới làm đề. Ba nhóm này chiếm phần lớn 250 câu.',
 than=viet('<p><a href="{r}thi-thu-a1/">Ôn thi và mở đề thi thử A1</a></p>','## Nhóm 1: các con số hay hỏi',bang(['Nội dung','Con số cần nhớ'],['Đi xe gắn máy đến 50 cm³','Đủ 16 tuổi'],['Học bằng A1, A, B1, B, C1','Đủ 18 tuổi'],['Tốc độ xe máy trong khu đông dân cư','50 km/h. Đường đôi hoặc đường một chiều nhiều làn: 60 km/h'],['Tốc độ xe máy ngoài khu đông dân cư','60 km/h. Đường đôi hoặc đường một chiều nhiều làn: 70 km/h'],['Tốc độ xe gắn máy','Không quá 40 km/h'],['Nồng độ cồn khi lái xe','Bằng 0'],['Điểm trên giấy phép lái xe','12 điểm']),
 '''Dễ nhớ: trong khu dân cư 50 và 60, ra ngoài cộng thêm 10.
 ## Nhóm 2: ai được đi trước ở ngã tư?
 Hỏi lần lượt năm câu, gặp câu nào trả lời được thì dừng:
 1. Xe nào đã vào hẳn ngã tư? Xe đó đi trước.
 1. Có xe chữa cháy, công an, cứu thương đang làm nhiệm vụ không? Nhường xe đó.
 1. Ai ở đường ưu tiên?
 1. Bên phải ai trống? Người đó đi trước.
 1. Còn lại: rẽ phải, đi thẳng, rồi mới đến rẽ trái.
 ## Nhóm 3: biển báo, nhìn hình là đoán được
 - <b>Tròn viền đỏ:</b> cấm.
 - <b>Tam giác vàng:</b> báo nguy hiểm, đi chậm lại.
 - <b>Tròn xanh:</b> phải làm theo.
 - <b>Vuông, chữ nhật xanh:</b> chỉ dẫn, cho biết.
 Hai biển hay nhầm: một gạch chéo là cấm đỗ, hai gạch chéo là cấm cả dừng lẫn đỗ.
 ## Nhóm 4: người điều khiển giao thông, đèn, biển nói khác nhau thì nghe ai?
 Nghe theo thứ tự: người điều khiển, đèn, biển báo, vạch kẻ đường.
 ## Mẹo loại đáp án
 - Đáp án có ý "tùy ý", "nếu vắng thì được đi" thường sai.
 - Đáp án khuyên giảm tốc độ, quan sát, nhường đường thường đúng.
 Mẹo này chỉ để dùng khi bí. Dựa hẳn vào mẹo thì gặp câu hỏi ngược là sai.
 ## Câu điểm liệt học thế nào?
 Có 20 câu, học thuộc trước tiên. Sai câu này là trượt, dù 24 câu kia đúng hết. Phần lớn nói về rượu bia, ma túy, đua xe, chạy quá tốc độ, nên cứ chọn đáp án cấm tuyệt đối.
 ## Làm bài trên máy có gì cần nhớ?
 1. Đọc hết câu hỏi, để ý chữ "không" và "được phép".
 1. Câu nào chắc thì chọn luôn, câu phân vân để sau.
 1. Còn thời gian thì xem lại câu sa hình.
 1. Đừng sửa đáp án nếu không có lý do rõ ràng.
 ## Học mãi không vào thì sao?
 Chia nhỏ ra. Mỗi lần 15 phút, 10 câu, một ngày ba lần. Sai câu nào chụp lại câu đó, tối xem lại đúng những câu sai. Xem thêm <a href="{r}on-ly-thuyet-a1/">lịch ôn 7 ngày</a>.
 ## Từ 1/3/2027 còn dùng được các mẹo này không?
 Nhóm con số, ngã tư và biển báo vẫn dùng được. Nhưng đề tăng lên 40 câu và phải đúng 36 câu, nên học hiểu sẽ chắc hơn học mẹo.'''),
 noi='Lớp lý thuyết online của trung tâm giảng theo từng nhóm câu hỏi. Thích có người giảng trực tiếp thì đến lớp 12h30 Chủ nhật.',
 nguon=[('Thế giới và Việt Nam: tốc độ tối đa của các loại xe','https://baoquocte.vn/toc-do-toi-da-cua-cac-loai-xe-tu-nam-2025-296022.html'),('LuatVietnam: thi bằng A1 gồm những gì','https://luatvietnam.vn/giao-thong/thi-bang-lai-xe-a1-863-104039-article.html')]),
dict(url='thi-bang-lai-xe-may-co-kho-khong',muc='Trải nghiệm thi',k='xm',ngay=N,anh=('3d-tong','Bốn phần của bài sa hình xe máy, vẽ theo kích thước quy chuẩn'+MH),ten='Thi bằng lái xe máy có khó không? Vì sao vẫn có người trượt',
 tom='Phần nào dễ, phần nào khó, các kiểu trượt hay gặp và cách tránh từng kiểu.',
 lead='Không khó nếu bạn ôn lý thuyết khoảng một tuần và tập vòng số 8 một buổi. Người trượt thường vì chủ quan: nghĩ mình đi xe quen rồi nên không ôn, không tập.',
 than=viet(bang(['Phần thi','Mức khó','Vì sao'],['Lý thuyết','Vừa','25 câu, đúng 21 là đỗ, nhưng có 1 câu điểm liệt'],['Vòng số 8','<b>Khó nhất</b>','Đi chậm, đường rộng chỉ khoảng 70 cm'],['Vạch đường thẳng','Dễ','Rộng 60 cm, dài 18 m'],['Đường có vạch cản','Vừa','Phải lách trái phải mấy lần liền'],['Đường gồ ghề','Dễ','Giữ chắc tay lái là qua']),
 '''Kích thước lấy theo quy chuẩn sân thi hạng A1.
 ## Kiểu trượt 1: không ôn lý thuyết
 Đi xe mười năm vẫn có thể trượt, vì đề hỏi luật chứ không hỏi tay lái. Trượt lý thuyết thì hôm đó không được thi thực hành, mất công đi cả buổi.
 ## Kiểu trượt 2: đi quen kiểu ngoài đường
 Ngoài đường bạn đi nhanh nên xe tự đứng. Trong vòng số 8 phải đi rất chậm, xe dễ đổ, bạn sẽ chống chân theo phản xạ. Mỗi lần chống chân mất 5 điểm.
 ## Kiểu trượt 3: lạ xe
 Ở nhà đi xe ga, vào thi gặp xe số. Không quen sang số, xe giật hoặc chết máy. Nên tập trước đúng loại xe sẽ thi.
 ## Kiểu trượt 4: cuống sau lỗi đầu
 Đè vạch một cái, giật mình, thế là chống chân rồi chết máy. Ba lỗi trong năm giây. Cách tránh ở bài <a href="{r}di-thi-bang-lai-bi-run/">đi thi bị run</a>.
 ## Kiểu trượt 5: vào nhầm đường
 Đi sai thứ tự bài là trượt ngay. Trước khi thi, đi bộ dọc sân hoặc xem vài người thi trước cho nhớ đường.
 ## Người mới biết đi xe có thi được không?
 Được, nhưng nên tập cho vững trước đã. Đi thẳng, dừng, rẽ mà chưa chắc thì vòng số 8 rất khó. Tập ở sân có người chỉ, đừng tự tập ngoài đường khi chưa có bằng.
 ## Bao lâu thì đủ tự tin?
 - Lý thuyết: làm 5 đề liền đều đúng từ 23 câu trở lên.
 - Thực hành: đi 5 vòng số 8 liền không chống chân.
 Đạt cả hai thì đi thi được rồi.
 ## Nên thi trước hay sau 1/3/2027?
 Trước thì nhẹ hơn. Từ 1/3/2027 đề lên 40 câu, vòng số 8 bị giới hạn 3 phút và tính thêm lỗi như quên xi nhan, quên chỉnh gương. Xem <a href="{r}thi-bang-lai-2027/">các thay đổi</a>.'''),
 noi='Một buổi tập trên xe gắn chip là bạn biết ngay mình yếu chỗ nào, vì máy báo từng lỗi.',nguon=[QC,TT108]),
dict(url='thi-xe-may-duoc-chon-xe-khong',muc='Trải nghiệm thi',k='xm',ngay=N,ten='Thi bằng lái xe máy có được chọn xe, đi xe ga không?',
 tom='Trả lời nhanh: chọn xe, xe ga, xi nhan, thi Chủ nhật, được thi mấy lần.',
 lead='Tùy sân thi. Luật không cấm thi bằng xe ga, nhưng sân có xe nào thì thi xe đó. Tại trung tâm Xuân Thủy, hạng A1 tập và thi bằng xe số, hạng A bằng xe côn hoặc xe ga.',
 than=viet('''## Tôi chỉ biết đi xe ga, thi A1 thế nào?
 Bạn cần tập xe số. Không khó như nhiều người nghĩ: vào thi chỉ dùng số thấp từ đầu đến cuối, gần như không phải sang số. Tập một buổi là quen.
 ## Vào số mấy thì dễ đi nhất?
 Số 2 thường êm nhất. Số 1 xe hay giật, số 3 đi chậm dễ chết máy. Mỗi xe mỗi khác nên cứ thử lúc tập.
 ## Thi xong bằng xe số có được đi xe ga không?
 Được. Bằng A1 tính theo dung tích xe, không phân biệt xe số hay xe ga.
 ## Có được mang xe của mình đi thi không?
 Không. Xe thi phải gắn thiết bị chấm điểm của sân.
 ## Thi xe máy có phải bật xi nhan không?
 Đến 28/2/2027, các lỗi trừ điểm của bài thi không tính xi nhan, nhưng tập thói quen thì vẫn tốt. Từ 1/3/2027, quên bật hoặc tắt xi nhan đúng chỗ là bị trừ điểm.
 ## Có thi vào Chủ nhật không?
 Có. Tháng 1/2027, ở phường Hà Nam có kỳ thi xe máy vào Chủ nhật 17/1. Xem <a href="{r}lich-thi-xe-may-ninh-binh/">lịch thi xe máy cả tỉnh</a>.
 ## Trong ngày thi được đi mấy lượt?
 Mỗi kỳ một lượt chính thức. Được tập thử trước hay không là tùy sân, bạn nên hỏi trước.
 ## Trượt thì bao lâu thi lại được?
 Đăng ký vào kỳ sau. Đỗ lý thuyết rồi thì giữ kết quả 1 năm, chỉ <a href="{r}thi-truot-thi-lai/">thi lại thực hành</a>.'''),
 noi='Chưa quen xe số? Bạn hẹn một buổi tập, có người chỉ cách đi số thấp và giữ ga đều.',nguon=[('Thư viện Pháp luật: hai bài thi thực hành xe máy theo Thông tư 108','https://thuvienphapluat.vn/phap-luat-doanh-nghiep/bai-viet/chinh-thuc-2-bai-thi-thuc-hanh-lai-xe-may-2026-hang-a-a1-theo-thong-tu-108-2026-tt-bca-tu-01-7-2026-22054.html'),LICH]),
dict(url='bang-a1-di-duoc-xe-gi',muc='Các hạng',k='xm',ngay=N,ten='Bằng A1 đi được xe gì, bao nhiêu cc?',
 tom='Bằng A1 mới đến 125 cm³, bằng A1 cũ dưới 175 cm³. Danh sách xe quen thuộc và cách xem trên cà vẹt.',
 lead='Bằng A1 cấp từ 1/1/2025 đi được xe máy đến 125 cm³ và xe điện đến 11 kW. Bằng A1 cấp trước ngày đó đi được xe dưới 175 cm³. Xem ngày cấp trên bằng là biết bạn thuộc loại nào.',
 than=viet(bang(['Xe','A1 cũ (trước 2025)','A1 mới (từ 2025)'],['Wave, Dream, Future 125','Được','Được'],['Vision, Lead 125, Air Blade 125, SH 125','Được','Được'],['Air Blade 160, Vario 160, SH 150/160','Được','<b>Không, cần hạng A</b>'],['Exciter 150/155, Winner X','Được','<b>Không, cần hạng A</b>'],['Xe từ 175 cm³ trở lên','Không','Không'],['Xe điện đến 11 kW','Được','Được']),
 '''## Xem xe mình bao nhiêu cc ở đâu?
 Trên giấy đăng ký xe, dòng "Dung tích". Xe quảng cáo 125 thường ghi khoảng 124, vẫn trong mức A1. Xe 150, 160 thì vượt.
 ## Bằng A1 cũ có phải đổi không?
 Không phải đổi. Bằng không có thời hạn, cứ dùng tiếp. Khi bị mất hoặc muốn đổi sang thẻ mới thì được <a href="{r}doi-bang-cu-sang-hang-moi/">chuyển sang hạng mới</a>, kèm giới hạn xe như cũ.
 ## Bằng A1 có đi được xe 50 cc và xe đạp điện không?
 Được. Các xe đó vốn không cần bằng.
 ## Có bằng ô tô rồi có đi xe máy được không?
 Không. Bằng ô tô không thay được bằng xe máy. Nhưng bằng ô tô còn hạn thì thi A1, A được miễn lý thuyết, và học phí cũng thấp hơn: A1 là 600.290đ.
 ## Đi xe quá mức của bằng thì sao?
 Bị tính như không có bằng đúng loại. Xe trên 125 cm³ phạt 6–8 triệu đồng. Xem <a href="{r}khong-co-bang-lai-phat-bao-nhieu/">bảng mức phạt</a>.
 ## Nên học A1 hay A?
 Đang đi xe đến 125 cm³ và không định đổi xe thì A1. Thích Exciter, SH 150, hoặc chưa chắc sau này mua xe gì thì <a href="{r}hoc-bang-lai-hang-a/">học thẳng hạng A</a>.'''),
 noi='Không chắc xe mình cần bằng nào, bạn chụp dòng dung tích trên cà vẹt gửi Zalo, nhớ che biển số và tên.',nguon=[('LuatVietnam: thi bằng A1 và loại xe được lái','https://luatvietnam.vn/giao-thong/thi-bang-lai-xe-a1-863-104039-article.html'),TT108]),
dict(url='hoc-bang-lai-xe-may-ninh-binh',muc='Trải nghiệm học',k='xm',ngay=N,anh=('lop-ly-thuyet','Một buổi học lý thuyết tại trung tâm'),ten='Học bằng lái xe máy ở Ninh Bình: từ lúc đăng ký đến khi cầm bằng',
 tom='Đi học bằng xe máy thật ra diễn ra thế nào, từng buổi làm gì, mất bao nhiêu tiền và thời gian.',
 lead='Bạn chỉ cần đi đúng hai lần: một buổi làm hồ sơ, tập xe và một buổi đi thi. Ở giữa là tự ôn lý thuyết online. Học phí A1 tại trung tâm Xuân Thủy là {A1}, hạng A là {A}, chưa gồm khám sức khỏe.',
 than=viet('''## Chặng 1: đăng ký
 Nhắn Zalo hoặc <a href="{nophoso}" target="_blank" rel="noopener">nộp hồ sơ online</a>. Bạn nói mình ở đâu, muốn học hạng gì, rảnh ngày nào. Văn phòng làm trước giấy tờ cho bạn.
 ## Chặng 2: buổi làm hồ sơ
 1. Đến trung tâm lúc 16h00–16h30 Chủ nhật. Đi theo nhóm từ 3 người thì có thể chọn xe đón ngày khác.
 1. Khám sức khỏe: đo mắt, huyết áp, xét nghiệm theo quy định.
 1. Chụp ảnh hồ sơ tại chỗ.
 1. Tập xe gắn chip. Lần đầu đi vòng số 8 ai cũng chống chân, không sao cả.
 Nhớ mang thẻ căn cước gắn chip. Xem kỹ hơn ở trang <a href="{r}dua-don/">xe đưa đón</a>.
 ## Chặng 3: tự học ở nhà
 Vào <a href="{hoconline}" target="_blank" rel="noopener">lớp lý thuyết online</a>, mỗi ngày 30–45 phút. Tuần đầu thấy nhiều, sang tuần hai làm đề là quen. Xem <a href="{r}meo-nho-250-cau-ly-thuyet-a1/">mẹo nhớ 250 câu</a>.
 ## Chặng 4: chờ lịch thi
 Phòng CSGT duyệt danh sách rồi báo ngày. Đây là lúc nên tập thêm một buổi nếu vòng số 8 chưa chắc.
 ## Chặng 5: ngày thi
 Thi lý thuyết trên máy, đỗ thì ra sân thi thực hành. Khoảng 2 giờ sau khi có kết quả là có bằng điện tử. Xem <a href="{r}ngay-di-thi-bang-lai/">từng bước trong ngày thi</a>.
 ## Hết bao nhiêu tiền?''',bang(['Khoản','Mức'],['Học phí A1','<b>{A1}</b>'],['Học phí A','<b>{A}</b>'],['Đã có bằng lái, học A1','600.290đ'],['Đã có bằng lái, học A','1.930.000đ'],['Khám sức khỏe','Đóng riêng tại nơi khám']),
 '''## Ở Hoa Lư, Tam Điệp, Nam Định cũ có học ở Phủ Lý được không?
 Được, nhưng nên tính đường đi. Xe đón trong khoảng 30–40 km quanh Phủ Lý. Xa hơn thì bạn tự đến, hoặc chọn nơi gần nhà cho tiện.
 ## Có cần hộ khẩu Ninh Bình không?
 Người tỉnh khác đang làm việc ở đây vẫn học được. Bạn nhắn trước để hỏi giấy tờ.
 ## Chọn chỗ học nên để ý gì?
 - Có báo rõ học phí gồm những gì không?
 - Có xe gắn chip để tập không?
 - Có địa chỉ và số điện thoại thật không?
 - Có ai hứa "bao đỗ" không? Có thì nên tránh.'''),
 noi='Bạn nhắn Zalo khu vực và ngày rảnh, trung tâm báo chuyến xe gần nhất và kỳ thi còn kịp nộp hồ sơ.',nguon=[LICH,TT108]),
dict(url='hoc-lai-o-to-co-kho-khong',muc='Trải nghiệm học',k='oto',ngay=N,anh=('xe-tap-lai','Xe tập lái và học viên tại sân sát hạch'),ten='Học lái ô tô có khó không? Người nhát, chưa đi xe bao giờ có học được không?',
 tom='Buổi đầu ngồi sau vô lăng ra sao, cái gì khó trước, dễ sau, và cách học cho người hay sợ.',
 lead='Học được, kể cả khi bạn chưa từng ngồi ghế lái. Khó nhất là 3–5 buổi đầu vì chân tay chưa phối hợp. Qua đoạn đó thì tiến nhanh. Người nhát nên học 1 kèm 1 và chọn số tự động.',
 than=viet('''## Buổi đầu tiên có gì?
 Chưa phải ra đường ngay. Bạn làm quen với xe đứng yên trước:
 1. Chỉnh ghế, gương, thắt dây an toàn.
 1. Nhận biết chân ga, chân phanh, chân côn nếu học số sàn.
 1. Cho xe bò chậm trong sân, dừng, rồi lại đi.
 1. Tập giữ xe thẳng và rẽ.
 Xe tập lái có phanh phụ bên ghế giáo viên. Bạn lỡ tay thì đã có người đỡ.
 ## Cái gì khó trước, dễ sau?''',bang(['Giai đoạn','Thường thấy khó','Khi nào đỡ'],['Buổi 1–3','Giữ xe đi thẳng, đạp phanh êm','Khi biết nhìn xa, không nhìn mũi xe'],['Buổi 3–6','Côn và ga với số sàn, căn đường','Khi chân quen điểm côn bắt'],['Giữa khóa','Ra đường đông, chuyển làn','Sau vài buổi chạy đường trường'],['Cuối khóa','Dốc, ghép xe, nhớ thứ tự bài','Khi đi đủ vòng sa hình nhiều lần']),
 '''Số buổi mỗi người mỗi khác, bảng chỉ để bạn dễ hình dung.
 ## Tôi rất nhát, có nên học không?
 Nên thử. Người nhát thường lái cẩn thận, ít phóng ẩu. Có vài cách giúp:
 - Học <b>1 kèm 1</b>, không bị ai nhìn.
 - Xin tập ở sân vắng thêm vài buổi trước khi ra đường.
 - Nói thẳng với giáo viên là mình hay sợ để thầy đi chậm.
 - Không hợp giáo viên thì xin đổi, đừng cố chịu.
 ## Phụ nữ, người thấp bé học có bất tiện không?
 Không. Ghế chỉnh được cao thấp, xa gần. Quan trọng là đạp hết phanh mà đầu gối vẫn hơi cong. Cần thì kê thêm đệm.
 ## Bị thầy mắng thì sao?
 Bạn trả tiền để học, được quyền hỏi lại đến khi hiểu. Nếu bị quát tháo, bạn báo văn phòng để đổi giáo viên.
 ## Học số sàn hay số tự động cho dễ?
 Số tự động dễ hơn nhiều, không lo chết máy, dốc cũng nhẹ. Đổi lại bằng này không lái được xe số sàn. Xem <a href="{r}b-so-tu-dong-hay-so-san/">so sánh hai loại</a>.
 ## Say xe có học lái được không?
 Nhiều người say khi ngồi sau nhưng tự lái thì đỡ, vì biết trước xe sắp làm gì. Nên thử một buổi ngắn trước. Đừng uống thuốc say xe rồi lái, vì dễ buồn ngủ.
 ## Ba tháng có kịp không?
 Kịp nếu bạn đi đều. Xem <a href="{r}di-lam-hoc-lai-o-to/">lịch học cho người đi làm</a>.'''),
 noi='Trung tâm có lớp 1 kèm 1. Bạn cứ nói mình nhát hay chưa biết gì, thầy sẽ dạy từ đầu.',nguon=[]),
dict(url='kinh-nghiem-hoc-thi-bang-lai-o-to',muc='Trải nghiệm học',k='oto',ngay=N,anh=('3d-doc','Bài dừng và khởi hành ngang dốc'+MH),ten='Kinh nghiệm học và thi bằng lái ô tô hạng B từ đầu đến cuối',
 tom='Làm gì ở từng giai đoạn, lỗi người mới hay mắc, cách chia thời gian và chuẩn bị cho ba phần thi.',
 lead='Ba điều đáng nhớ nhất: ôn lý thuyết ngay từ tuần đầu, đi học đều mỗi tuần, và tập sa hình đúng sân sẽ thi nếu có thể. Bỏ một trong ba là dễ phải thi lại.',
 than=viet('''## Trước khi đăng ký
 - Hỏi rõ học phí đã gồm tiền xăng, chạy DAT, sân tập và lệ phí thi chưa.
 - Chọn số tự động hay số sàn theo xe bạn sẽ lái, đừng chọn theo bạn bè.
 - Khám mắt trước nếu bạn cận nặng.
 ## Tuần 1–2: học luật sớm
 Lý thuyết hạng B lấy từ bộ 600 câu, để dồn cuối khóa là quá tải. Bạn có thể theo <a href="{r}meo-on-600-cau-ly-thuyet-o-to/">lịch ôn 20 câu mỗi ngày</a> để học hết một lượt trong 30 ngày.
 ## Tháng đầu: tập cho chân tay quen
 - Ngồi đúng tư thế rồi mới nổ máy.
 - Nhìn xa 30–50 m, đừng nhìn mũi xe.
 - Đạp phanh từ từ, tập dừng đúng một điểm đã chọn.
 - Sau mỗi buổi ghi lại một lỗi thầy nhắc nhiều nhất.
 ## Tháng hai: chạy đường trường
 Đây là lúc học lái thật. Xin chạy cả đường đông, đường làng, buổi tối. Đủ <a href="{r}chay-dat-la-gi/">số km DAT</a> mới được thi, nên hỏi thầy số km còn thiếu mỗi tuần.
 ## Tháng ba: luyện sa hình
 1. Đi chậm cả vòng để nhớ thứ tự 11 bài.
 1. Tập riêng <a href="{r}bai-doc-va-ghep-xe-o-to/">bài dốc và ghép xe</a>.
 1. Đi trọn vòng có bấm giờ. Giới hạn là 18 phút.
 1. Tập trên xe gắn thiết bị chấm điểm ít nhất một lần.
 ## Ngày thi
 Thi lần lượt lý thuyết, sa hình, đường trường. Đỗ phần trước mới thi phần sau. Đến sớm, xem xe số mấy, chỉnh ghế gương xong mới báo sẵn sàng. Xem thêm <a href="{r}di-thi-bang-lai-mang-gi-mac-gi/">nên mang gì, mặc gì</a>.
 ## Lỗi người mới hay mắc''',bang(['Lỗi','Cách sửa'],['Quên xi nhan','Đọc thành tiếng: "xi nhan, gương, rẽ"'],['Dừng non hoặc quá vạch','Chọn một mốc trên kính lái rồi canh theo mốc đó'],['Chết máy trên dốc','Nhả côn chậm, chờ xe rung nhẹ rồi mới nhả phanh'],['Đè vạch khi ghép xe','Lùi chậm, thấy sắp chạm thì dừng và tiến lên sửa']),
 '''## Có nên thuê thêm giờ tập trước khi thi không?
 Nên, nếu bạn vẫn mất điểm ở cùng một bài. Thuê đúng sân và đúng loại xe sẽ thi thì đáng tiền. Đã đi trọn vòng ổn định thì không cần.
 ## Lấy bằng rồi có dám lái ngay không?
 Khi đã có bằng phù hợp, bạn có thể bắt đầu từ đường quen, giờ vắng. Xem <a href="{r}tuan-dau-tu-lai-o-to/">lịch gợi ý cho tuần đầu tự lái ô tô</a>.'''),
 noi='Học phí hạng B là {B}, đã gồm chạy DAT, nộp trước 50%. Bạn nhắn Zalo giờ rảnh để xếp thử lịch học.',nguon=[('Thư viện Pháp luật: điểm đỗ thực hành hạng B','https://thuvienphapluat.vn/hoi-dap-phap-luat/tu-132027-thi-bang-lai-b-bao-nhieu-diem-dau-thuc-hanh-138098174.html'),TT108]),
dict(url='nguoi-lon-tuoi-hoc-lai-xe',muc='Trải nghiệm học',k='chung',ngay=N,ten='Trên 50 tuổi, lâu không đi học có thi bằng lái được không?',
 tom='Tuổi tối đa, mắt kém, ngại máy tính, học chậm: từng nỗi lo và cách xử lý.',
 lead='Được. Xe máy A1, A và ô tô hạng B, C1 không giới hạn tuổi tối đa, chỉ cần đủ sức khỏe khi khám. Khó hơn người trẻ ở phần lý thuyết và thao tác máy tính, nhưng ôn dài ngày hơn là theo được.',
 than=viet('''## Mắt kém, đọc chữ nhỏ khó thì sao?
 Đi khám mắt và làm kính trước. Đeo kính đạt mức quy định là được, xem <a href="{r}can-thi-mu-mau-co-hoc-lai-xe-duoc-khong/">mức mắt cho từng hạng</a>. Khi ôn, mở trên máy tính hoặc máy tính bảng cho chữ to.
 ## Không biết dùng máy tính có thi được không?
 Bài thi chỉ cần chọn đáp án. Nhờ con cháu cho làm thử vài đề trên máy là quen. Trung tâm cũng cho thi thử trước.
 ## Học trước quên sau thì ôn thế nào?
 - Kéo dài ra 3–4 tuần, mỗi ngày 10–15 câu.
 - Học bằng hình: biển báo, sa hình nhớ lâu hơn chữ.
 - Nhờ người nhà đọc câu hỏi, mình trả lời miệng.
 - 20 câu điểm liệt ôn đi ôn lại mỗi ngày.
 ## Đọc chữ chậm thì sao?
 Cứ làm câu ngắn, câu có hình trước. Nếu gần như không đọc được thì hãy nói với trung tâm ngay từ đầu để được chỉ cách, đừng nghe ai hứa thi hộ.
 ## Đi xe máy mấy chục năm rồi, có cần tập không?
 Cần, ít nhất một buổi. Vòng số 8 không giống đi ngoài đường. Nhiều bác lái rất chắc vẫn chống chân vì đi chậm không quen.
 ## Đang uống thuốc huyết áp, tiểu đường có học được không?
 Nhiều người vẫn học được, nhưng nơi khám sức khỏe mới là nơi kết luận. Bạn mang theo đơn thuốc và nói thật với bác sĩ. Hỏi luôn thuốc đang uống có gây buồn ngủ, chóng mặt không.
 ## Nên học A1 hay hạng B?
 Cần đi lại gần nhà thì A1 đủ. Muốn chở cháu, đi đường xa, tránh mưa nắng thì hạng B số tự động dễ học hơn.
 ## Con cháu đăng ký giúp được không?
 Được. Con cháu nhắn Zalo hỏi giúp, hẹn xe đón. Riêng khám sức khỏe, chụp ảnh và thi thì người học phải có mặt.'''),
 noi='Con cháu nhắn Zalo giúp cũng được. Xe đón tận nhà đi làm hồ sơ, các bác không phải tự đi xa.',nguon=[('LuatVietnam: Thông tư 36/2024/TT-BYT về sức khỏe người lái xe','https://luatvietnam.vn/y-te/thong-tu-36-2024-tt-byt-tieu-chuan-suc-khoe-doi-voi-nguoi-lai-xe-nguoi-dieu-khien-xe-may-chuyen-dung-373779-d1.html')]),
dict(url='bai-doc-va-ghep-xe-o-to',muc='Ôn thi',k='oto',ngay=N,anh=('3d-doc','Dừng trước vạch trên dốc 10%'+MH),ten='Bài dốc và ghép xe ô tô: cách làm từng bước để không trượt',
 tom='Ba bài dễ mất điểm nhất trong sa hình: dừng trên dốc, ghép dọc, ghép ngang.',
 lead='Bài dốc trượt vì tụt xe hoặc dừng quá vạch. Ghép xe mất điểm vì vội. Cả ba bài đều có chung một bí quyết là đi thật chậm, sai thì còn kịp sửa.',
 than=viet('''## Bài dốc: sân thật như thế nào?
 Theo quy chuẩn, dốc lên dài 15 m, nghiêng 10%. Vạch dừng cách chân dốc ít nhất 6 m. Nhìn thì cao nhưng xe số 1 lên nhẹ nhàng.
 ## Bài dốc với số sàn
 1. Lên dốc bằng số 1, đi chậm, mắt tìm vạch.
 1. Mốc trên xe chạm vạch thì đạp côn và phanh, dừng hẳn.
 1. Giữ phanh. Nhả côn từ từ đến khi đầu xe rung nhẹ, tiếng máy trầm xuống.
 1. Giữ yên chân côn ở đó, nhả phanh. Xe đứng yên hoặc nhích lên.
 1. Thêm chút ga rồi mới nhả nốt côn.
 Bạn có 30 giây, đừng vội. Tụt quá 50 cm là trượt.
 ## Bài dốc với số tự động
 Dừng đúng vạch, giữ phanh, chuyển nhanh sang ga. Lo tụt thì dùng phanh tay hỗ trợ theo cách thầy dạy trên xe đó.''',anh('3d-ghep-doc','Ghép dọc: lùi xe vào ô'+MH),'''## Ghép xe dọc (lùi vào chuồng)
 Ô đỗ dài hơn xe 1 m, rộng hơn xe 60 cm. Nghĩa là mỗi bên còn khoảng 30 cm.
 1. Tiến song song với cửa chuồng, cách khoảng 1 m, dừng đúng mốc thầy chỉ.
 1. Đánh hết lái, tiến chéo ra cho đuôi xe hướng vào chuồng.
 1. Trả thẳng lái, lùi thật chậm, nhìn cả hai gương.
 1. Đuôi vào chuồng thì chỉnh cho hai bên cách đều.
 1. Lùi đến khi có tín hiệu báo đã vào hết, dừng rồi mới đi ra.''',anh('3d-ghep-ngang','Ghép ngang: lùi vào chỗ đỗ dọc lề'+MH),'''## Ghép xe ngang (đỗ dọc lề)
 Chỗ đỗ dài gấp rưỡi xe. Hạng C1 không có bài này.
 1. Tiến qua chỗ đỗ, song song với lề, cách khoảng nửa mét đến một mét.
 1. Đánh hết lái về phía lề, lùi chậm.
 1. Khi xe chéo khoảng 45 độ thì trả thẳng lái, lùi tiếp.
 1. Góc trước vừa qua mép thì đánh hết lái ngược lại, lùi vào.
 1. Có tín hiệu thì tiến ra.
 ## Sắp đè vạch thì làm gì?
 Dừng ngay, tiến lên một đoạn, chỉnh lại rồi lùi. Mỗi bài có 2 phút, tiến lùi thêm một lần vẫn kịp. Cố lùi tiếp mới mất điểm.
 ## Mốc trên xe lấy thế nào?
 Mỗi loại xe và mỗi người ngồi cao thấp sẽ có mốc khác nhau. Đừng học mốc trên mạng. Nhờ thầy chỉ trên đúng xe bạn tập, rồi dán nhớ trong đầu.
 ## Tập bao nhiêu là đủ?
 Làm đúng 5 lần liền mỗi bài là vững. Xem cả <a href="{r}sa-hinh-o-to-hang-b/">11 bài sa hình hạng B</a>.'''),
 noi='Giáo viên kèm riêng bài dốc và ghép xe đến khi bạn làm được đều tay.',nguon=[QC,TT108]),
dict(url='sa-hinh-hang-c1',muc='Ôn thi',k='oto',ngay=N,anh=('3d-ghep-doc','Hạng C1 chỉ thi ghép dọc'+MH),ten='Sa hình hạng C1 gồm những bài nào, khác hạng B ở đâu?',
 tom='10 bài trong sân, 20 phút, 12 bài trên đường và những điểm khó khi lái xe tải.',
 lead='Từ 1/3/2027, hạng C1 thi 10 bài trong sân trong 20 phút, từ 80 điểm là đỗ. Ít hơn hạng B một bài vì không phải ghép ngang. Bù lại xe to hơn nên khó căn hơn.',
 than=viet('''## 10 bài trong sân
 1. Xuất phát.
 1. Dừng nhường đường cho người đi bộ.
 1. Dừng và đi tiếp trên dốc.
 1. Qua vệt bánh xe và đường vuông góc.
 1. Qua ngã tư có đèn.
 1. Qua đường vòng quanh co.
 1. Ghép xe dọc vào nơi đỗ.
 1. Tạm dừng chỗ có đường sắt.
 1. Thay đổi số trên đường bằng.
 1. Kết thúc.
 ## So với hạng B''',bang(['','Hạng B','Hạng C1'],['Số bài trong sân','11','<b>10</b>'],['Ghép ngang','Có','Không'],['Thời gian','18 phút','<b>20 phút</b>'],['Điểm đỗ','80/100','80/100'],['Lý thuyết từ 1/3/2027','45/50 câu','<b>54/60 câu</b>'],['Chạy đường trường khi học','710 hoặc 810 km','825 km']),
 '''## Lái xe tải khó hơn ở đâu?
 - <b>Dài hơn:</b> bánh sau cắt cua nhiều, vào đường vuông góc phải đi rộng ra.
 - <b>Cao hơn:</b> nhìn thoáng phía trước nhưng khó thấy sát xe. Phải dùng gương nhiều.
 - <b>Chân côn nặng hơn:</b> bài dốc cần tập kỹ.
 ## Sau sa hình còn thi gì?
 Thi trên đường, 12 bài, đoạn đường ít nhất 5 km. Có vượt xe, chuyển làn, rẽ, quay đầu, nhường người đi bộ, dừng khi gặp nguy hiểm.
 ## Chưa có bằng B có học thẳng C1 được không?
 Được, đủ 18 tuổi là học được. C1 lái được cả xe của hạng B. Muốn chạy xe tải nhẹ thì học thẳng C1 đỡ phải nâng hạng sau này. Xem <a href="{r}b-so-tu-dong-hay-so-san/">B hay C1</a>.'''),
 noi='Học phí hạng C1 là {C1}, đã gồm chạy DAT. Bạn nhắn Zalo hỏi ngày khai giảng.',nguon=[('Thư viện Pháp luật: thi thực hành hạng C1 từ 1/3/2027','https://thuvienphapluat.vn/hoi-dap-phap-luat/tu-132027-thi-bang-lai-c1-bao-nhieu-diem-dau-thuc-hanh-138099482.html'),QC]),
dict(url='chuyen-noi-thi-bang-lai-ve-ha-nam',muc='Thủ tục',k='oto',ngay=N,ten='Học lái xe xong ở nơi khác, chuyển về Hà Nam, Ninh Bình thi được không?',
 tom='Được. Đã tốt nghiệp khóa học mà chưa thi thì chuyển về đây thi được, trung tâm nhận làm hồ sơ.',
 lead='Được. Bạn đã học xong, có giấy xác nhận hoàn thành khóa học thì chuyển về Hà Nam cũ, nay thuộc Ninh Bình, để thi được. Trung tâm Xuân Thủy nhận làm hồ sơ chuyển nơi thi và đã làm cho nhiều người. Bạn <a href="{zalo}" target="_blank" rel="noopener">nhắn Zalo Xuân Thủy</a> để được xem giấy tờ trước.',
 than=viet('''## "Tốt nghiệp" và "thi sát hạch" khác nhau thế nào?
 - <b>Tốt nghiệp:</b> bài kiểm tra cuối khóa do nơi dạy tổ chức. Đỗ thì được cấp giấy xác nhận hoàn thành khóa học.
 - <b>Sát hạch:</b> kỳ thi do công an tổ chức. Đỗ mới có bằng.
 Người muốn chuyển nơi thi là người đã qua bước một và chưa thi bước hai, hoặc thi trượt.
 ## Quy định nói gì?
 Báo Pháp luật TP.HCM viết hồi tháng 5/2025 rằng người đã tốt nghiệp khóa đào tạo được đăng ký thi ở bất cứ địa phương nào. Thông tư 108/2026/TT-BCA, có từ 1/7/2026, cho cá nhân nộp hồ sơ đề nghị thi đến Phòng CSGT. Phòng CSGT duyệt hồ sơ rồi báo ngày và sân thi.
 ## Hồ sơ gồm những gì?
 - Giấy xác nhận hoàn thành khóa đào tạo hoặc chứng chỉ của nơi bạn học.
 - Giấy khám sức khỏe lái xe còn hạn.
 - Kết quả kỳ thi trước, nếu bạn thi lại.
 - Căn cước gắn chip khi đi thi.
 ## Làm lần lượt thế nào?
 1. <b>Nhắn Zalo cho trung tâm,</b> nói bạn học ở đâu, hạng gì, đã thi lần nào chưa.
 1. <b>Hỏi nơi bạn học</b> đã gửi danh sách thi cho bạn chưa. Nếu rồi thì phải rút tên trước, tránh bị xếp hai nơi.
 1. <b>Xin giấy xác nhận hoàn thành khóa học</b> và hỏi dữ liệu của bạn đã được cập nhật lên hệ thống chưa.
 1. <b>Gửi giấy tờ cho trung tâm làm hồ sơ.</b> Hồ sơ phải nộp trước kỳ thi ít nhất 7 ngày làm việc. Nên sớm hơn nhiều vì còn phải bổ sung giấy tờ.
 1. <b>Chờ thông báo</b> ngày giờ và sân thi.
 ## Phí làm hồ sơ chuyển nơi thi bao nhiêu?
 Liên hệ. Mỗi trường hợp thiếu giấy tờ khác nhau, bạn nhắn Zalo để trung tâm xem rồi báo phí.
 ## Chưa học xong mà muốn chuyển về đây học tiếp thì sao?
 Khác hẳn. Chuyển nơi học giữa chừng rất khó, vì số giờ và số km đã học gắn với nơi đang dạy bạn. Hãy hỏi nơi cũ trước khi bỏ khóa.
 ## Chuyển về thi thì có được tập trước không?
 Nên tập. Mỗi sân có thứ tự bài và mặt đường khác nhau. Khu Phủ Lý cũ thi ô tô ở sân Việt Úc, phường Hà Nam. Xem <a href="{r}san-thi-phu-ly-ha-nam/">địa chỉ sân thi</a> và <a href="{r}lich-thi-o-to-ninh-binh/">lịch thi ô tô</a>.
 ## Đang chờ thi mà nơi học cũ bảo phải đóng thêm tiền?
 Yêu cầu họ ghi rõ khoản gì, có phiếu thu. Giấy xác nhận bạn đã hoàn thành khóa học là quyền lợi của bạn khi đã học đủ và kiểm tra đạt.'''),
 noi='Bạn nhắn Zalo cho biết học ở đâu, hạng gì, đã có giấy xác nhận chưa. Trung tâm làm hồ sơ chuyển về đây và báo kỳ thi gần nhất còn kịp.',
 nguon=[('Pháp luật TP.HCM: đăng ký thi sát hạch sau khi tốt nghiệp khóa học','https://plo.vn/truong-hop-nao-duoc-thi-sat-hach-ly-thuyet-lai-xe-theo-bo-de-cu-post852256.html'),TT108,TRA]),
]
