"""Bài cho người sắp đi học lái: nỗi lo, chọn nơi học, buổi đầu, học xong làm gì.
Câu trả lời về trung tâm do chủ web cung cấp ngày 2/1/2027. Chưa viết bài bảo lưu vì chưa rõ quy trình."""
from noidung_chung import bang
from bai_moi import viet,TT108
D='2027-01-02'
TT14=('Bộ Xây dựng: Thông tư 14/2025/TT-BXD về đào tạo lái xe, bản hợp nhất có sửa đổi của Thông tư 17/2026','https://www.moc.gov.vn/Images/FileVanBan/BXD_27-VBHN-BXD_12062026.pdf')
CANH=('Việt Báo dẫn Công an tỉnh Ninh Bình: cảnh báo nhận làm, thi hộ giấy phép lái xe, 15/6/2026','https://vietbao.vn/canh-bao-thu-doan-lua-dao-bang-hinh-thuc-nhan-lam-thi-ho-giay-phep-lai-xe-595468.html')
OA='<a href="{zalo}" target="_blank" rel="noopener">nhắn Zalo Xuân Thủy</a>'
NM=[
dict(url='cach-nhan-ra-lua-dao-hoc-lai-xe',muc='Chọn nơi học',k='chung',ngay=D,anh=('van-phong','Văn phòng nhận hồ sơ tại số 99 Thiên Phú'),ten='Cách nhận ra lừa đảo khi đăng ký học lái xe, "bao đỗ", thi hộ',
 tom='Bảy dấu hiệu nên tránh, những thứ cần hỏi trước khi nộp tiền và việc phải làm nếu lỡ chuyển khoản.',
 lead='Ai hứa "bao đỗ", "không cần thi vẫn có bằng" hoặc bắt chuyển tiền giữ chỗ khi bạn chưa gặp mặt thì nên dừng lại. Hãy đến tận nơi, đọc hợp đồng và lấy phiếu thu rồi mới nộp tiền.',
 than=viet('''## Công an Ninh Bình đã cảnh báo điều gì?
 Tháng 6/2026, Công an tỉnh Ninh Bình cảnh báo chuyện rao bán bằng lái trên Facebook, Zalo, TikTok. Kẻ xấu nhận là người của trung tâm, đòi tiền cọc rồi mất hút. Có người còn nhận phải bằng giả.
 ## Bảy dấu hiệu nên tránh
 - Hứa chắc chắn đỗ, thi hộ hoặc có người làm bài giúp.
 - Nói có bằng sau vài ngày, không cần học.
 - Học phí rẻ hơn hẳn nơi khác mà không nói rõ gồm những gì.
 - Chỉ nói chuyện qua mạng, hỏi địa chỉ thì lảng đi.
 - Giục chuyển tiền ngay vào tài khoản của một người lạ.
 - Không đưa hợp đồng, không có phiếu thu.
 - Đòi ảnh căn cước, số tài khoản khi bạn mới chỉ hỏi thăm.
 ## Trước khi nộp tiền nên hỏi gì?
 1. Văn phòng ở đâu, tôi đến xem lớp và sân tập được không?
 1. Nơi nào đứng tên đào tạo và làm hồ sơ thi cho tôi?
 1. Học phí gồm những gì, khoản nào đóng riêng?
 1. Đóng làm mấy lần, mỗi lần có phiếu thu không?
 1. Nếu tôi không học nữa thì tiền tính thế nào?
 Theo quy định, hợp đồng học lái phải ghi hạng học, nơi học, thời gian, mức học phí, cách đóng và việc chấm dứt hợp đồng. Chỗ nào chưa hiểu thì hỏi trước khi ký.
 ## Lỡ chuyển tiền rồi thì làm sao?
 1. Dừng chuyển thêm, kể cả khi họ nói đóng nốt để lấy lại tiền.
 1. Giữ nguyên tin nhắn, số tài khoản, biên lai chuyển khoản.
 1. Gọi ngân hàng báo ngay.
 1. Đến công an nơi gần nhất trình báo.
 ## Thi hộ thì có sao không?
 Đừng thử. Khi đi thi bạn phải <a href="{r}xac-thuc-dien-tu-khi-thi/">xác thực bằng thẻ căn cước gắn chip</a>. Muốn biết bằng có thật không thì xem <a href="{r}cach-tra-giay-phep-lai-xe/">cách tra giấy phép lái xe</a>.
 ## Xuân Thủy có bao đỗ không?
 Không. Trung tâm dạy, cho tập và thi thử. Kết quả do hội đồng thi chấm. Bạn cứ đến số 99 Thiên Phú, KĐT Tiến Lộc, Phủ Lý xem tận nơi rồi hãy quyết định.'''),
 noi='Bạn chưa yên tâm thì cứ đến văn phòng xem lớp, xem sân và hỏi thẳng. Chưa đăng ký cũng không sao.',nguon=[CANH,TT14]),

dict(url='buoi-dau-hoc-lai-o-to',muc='Trải nghiệm học',k='oto',ngay=D,anh=('xe-tap-lai','Xe tập lái và học viên tại sân sát hạch'),ten='Buổi đầu học lái ô tô làm gì? Có phải đưa phong bì, tiền xăng cho thầy không?',
 tom='Trước, trong và sau buổi học đầu tiên. Nên mặc gì, mang gì và hỏi thầy điều gì.',
 lead='Buổi đầu bạn làm quen với xe đứng yên, rồi cho xe đi chậm trong sân. Ở Xuân Thủy, học viên không phải bồi dưỡng thầy và không phải góp tiền xăng.',
 than=viet('''## Có phải đưa phong bì cho thầy không?
 Không. Học ở Xuân Thủy, bạn không phải bồi dưỡng thầy, cũng không phải đưa thêm tiền xăng. Có ai hỏi khoản này, bạn báo văn phòng.
 ## Nên mặc gì, mang gì?
 - Giày đế bằng, ôm chân. Đừng đi dép lê, giày cao gót hay đế quá dày.
 - Quần áo dễ cử động, áo khoác không vướng tay.
 - Nước uống, kính nếu bạn cận.
 - Tối hôm trước ngủ đủ. Đã uống rượu bia thì báo nghỉ.
 ## Một buổi đầu thường diễn ra thế nào?
 1. <b>Nhận xe.</b> Thầy chỉ vô lăng, chân ga, chân phanh, cần số. Học số sàn thì có thêm chân côn.
 1. <b>Chỉnh chỗ ngồi.</b> Đạp hết phanh mà đầu gối vẫn hơi cong là vừa. Chỉnh gương rồi cài dây.
 1. <b>Tập dừng trước.</b> Cho xe đi thật chậm rồi đạp phanh. Biết dừng thì sẽ bớt sợ.
 1. <b>Đi thẳng, rẽ.</b> Mắt nhìn xa, đừng nhìn mũi xe.
 1. <b>Nghe thầy nhận xét.</b> Nhớ một lỗi để buổi sau sửa.
 Mỗi thầy có cách dạy riêng nên thứ tự có thể khác đôi chút.
 ## Buổi đầu có phải ra đường đông không?
 Người chưa từng lái nên tập trong sân hoặc bãi vắng trước. Bạn nói thật là mình chưa biết gì để thầy dạy từ đầu.
 ## Lỡ đạp nhầm ga thì sao?
 Xe tập lái có phanh phụ bên ghế thầy. Muốn tránh nhầm, hãy để gót chân gần bàn phanh, chưa cần ga thì đặt chân sang phanh.
 ## Nên hỏi thầy điều gì?
 - Buổi sau học gì để tôi xem trước?
 - Tôi đang sai nhiều nhất ở đâu?
 - Bận đột xuất thì báo ai để dời lịch?
 ## Xem thêm
 - <a href="{r}hoc-lai-o-to-co-kho-khong/">Học lái ô tô có khó không</a>
 - <a href="{r}hoc-may-buoi-thi-lai-duoc-o-to/">Học mấy buổi thì lái được</a>'''),
 noi='Bạn cứ nói mình chưa biết gì. Thầy sẽ dạy từ cách ngồi và cách đạp phanh.',nguon=[]),

dict(url='hoc-may-buoi-thi-lai-duoc-o-to',muc='Học ô tô',k='oto',ngay=D,anh=('3d-tong','Một sa hình tập lái (hình minh họa)'),ten='Học mấy buổi thì lái được ô tô?',
 tom='Số giờ, số km bắt buộc của hạng B, C1 và cách tự biết mình đã lái vững hay chưa.',
 lead='Không có con số chung cho mọi người. Quy định có mức tối thiểu: hạng B số tự động 60 giờ thực hành, B số sàn 76 giờ, C1 85 giờ. Học đủ giờ mà còn lúng túng thì nên tập thêm.',
 than=viet('## Phải học ít nhất bao nhiêu giờ?',bang(['Hạng','Trong sân','Trên đường','Cabin','Tổng'],['B số tự động','34 giờ','24 giờ','2 giờ','<b>60 giờ</b>'],['B số sàn','34 giờ','40 giờ','2 giờ','<b>76 giờ</b>'],['C1','35 giờ','48 giờ','2 giờ','<b>85 giờ</b>']),
 '''Giờ tập trong sân tính cho cả nhóm đi chung xe. Vì vậy học 1 kèm 1 thì bạn được cầm lái nhiều hơn trong cùng một buổi.
 ## Còn số km thì sao?
 Chạy trên đường phải đủ 710 km với B số tự động, 810 km với B số sàn và 825 km với C1. Máy trên xe ghi lại, không ai chạy hộ được. Xem <a href="{r}chay-dat-la-gi/">chạy DAT là gì</a>.
 ## Tính ra là mấy buổi?
 Tùy mỗi buổi dài bao lâu. Ví dụ buổi 2 giờ thì 60 giờ là khoảng 30 buổi. Lịch thật do thầy xếp theo giờ rảnh của bạn.
 ## Sao người học nhanh, người học chậm?
 - Đi đều mỗi tuần thì nhớ lâu. Nghỉ cả tháng là phải tập lại.
 - Học số sàn mất thêm thời gian cho chân côn.
 - Người quen đi xe máy thường đoán tình huống trên đường nhanh hơn.
 ## Làm sao biết mình đã lái được?
 Bạn thử tự hỏi:
 - Thầy không nhắc mà tôi vẫn nhìn gương, bật xi nhan?
 - Tôi dừng được đúng chỗ mình định dừng?
 - Tôi lùi, ghép xe mà không cuống?
 - Gặp đường đông, tôi vẫn giữ được khoảng cách?
 Còn câu nào chưa chắc thì xin thầy tập thêm đúng phần đó.
 ## Có bằng rồi mà vẫn sợ thì sao?
 Chuyện thường gặp. Bạn có thể học <a href="{r}bo-tuc-tay-lai-o-to/">bổ túc tay lái theo buổi</a>.'''),
 noi='Bạn nhắn giờ rảnh trong tuần, trung tâm xếp thử lịch và cho biết khoảng bao lâu thì đủ giờ, đủ km.',nguon=[TT14]),

dict(url='phu-nu-hoc-lai-o-to-so-san-hay-tu-dong',muc='Học ô tô',k='oto',ngay=D,anh=('dao-tao','Lớp lý thuyết, xe tập và đội ngũ của trung tâm'),ten='Phụ nữ học lái ô tô nên chọn số sàn hay số tự động?',
 tom='Chọn theo chiếc xe sẽ lái. Cách chỉnh ghế cho người thấp và cách học khi hay sợ.',
 lead='Nhà có xe số tự động, xe điện và bạn chỉ lái loại đó thì học số tự động cho nhẹ. Có lúc phải lái xe số sàn thì học số sàn. Chọn theo chiếc xe, không phải theo nam hay nữ.',
 than=viet(bang(['','B số tự động','B số sàn'],['Chân côn','Không có','Phải tập'],['Dễ chết máy','Ít gặp','Hay gặp lúc mới học'],['Lái được xe số tự động','Có','Có'],['Lái được xe số sàn','<b>Không</b>','<b>Có</b>'],['Phải chạy trên đường','710 km','810 km']),
 '''## Lỡ học số tự động, sau muốn lái số sàn?
 Được học thêm. Quy định cho người có bằng B số tự động học lên B số sàn. Nhưng mất thêm công và tiền, nên nghĩ trước thì hơn.
 ## Người thấp, chân ngắn có lái được không?
 Được nếu ngồi đúng. Kéo ghế lên đến khi đạp hết phanh mà gối vẫn hơi cong. Nâng ghế cho nhìn rõ đầu xe. Xe không nâng được ghế thì kê đệm cứng, đừng kê đệm trơn.
 ## Hay giật mình, sợ đường đông thì học sao?
 - Chọn học 1 kèm 1 để không thấy ngại.
 - Tập sân vắng cho quen chân trước.
 - Ra đường lúc ít xe, rồi mới đến giờ đông.
 - Mỗi buổi chỉ sửa một, hai lỗi.
 ## Bị thầy nói nặng thì sao?
 Bạn có quyền hỏi lại đến khi hiểu. Thấy không hợp thì báo văn phòng, đừng cố chịu rồi bỏ dở.
 ## Bận con nhỏ thì học lúc nào?
 Lý thuyết học online 20h thứ Tư. Giờ lái xếp theo lúc bạn rảnh, bận thì báo để dời lịch.
 ## Xem thêm
 - <a href="{r}b-so-tu-dong-hay-so-san/">So sánh B số tự động, B số sàn và C1</a>
 - <a href="{r}buoi-dau-hoc-lai-o-to/">Buổi đầu học lái làm gì</a>'''),
 noi='Bạn nhắn đang định lái xe gì và rảnh lúc nào. Trung tâm tư vấn hạng và xếp lớp 1 kèm 1 nếu bạn muốn.',nguon=[TT14]),

dict(url='chua-biet-di-xe-may-thi-a1',muc='Học xe máy',k='xm',ngay=D,anh=('san-tap-xe-chip','Sân tập xe máy gắn chip của trung tâm'),ten='Chưa biết đi xe máy có học và thi bằng A1 được không?',
 tom='Học từ số không: báo trước để có người dạy, tập theo thứ tự nào và khi nào nên đi thi.',
 lead='Được. Trung tâm Xuân Thủy có dạy cả người chưa biết đi xe máy. Bạn báo trước khi đến để được xếp buổi tập, đừng đợi sát ngày thi.',
 than=viet('''## Sao phải báo trước?
 Chương trình hạng A1 chỉ bắt buộc 3 giờ thực hành. Với người đã đi xe quen thì đủ, còn người chưa từng cầm lái thường cần tập nhiều hơn.
 ## Nên tập theo thứ tự nào?
 1. Dắt xe, dựng chân chống, tập bóp phanh khi chưa nổ máy.
 1. Nổ máy, đi thẳng thật chậm, hai chân sẵn sàng chống.
 1. Dừng đúng chỗ mình muốn.
 1. Rẽ vòng rộng, rồi vòng hẹp dần.
 1. Vững rồi mới tập <a href="{r}thi-thuc-hanh-a1/">các bài thi thực hành</a>.
 Chưa đi được xe đạp thì nên tập xe đạp trước, vì cái khó nhất là giữ thăng bằng.
 ## Tự tập ở nhà được không?
 Chỉ tập ở sân, bãi riêng không có người qua lại và có người biết lái đi cùng. Chưa có bằng thì không được lái ra đường.
 ## Chỉ quen xe ga, chưa đi xe số bao giờ?
 Hãy hỏi trước kỳ của bạn thi bằng xe nào rồi tập đúng xe đó. Xem <a href="{r}thi-xe-may-duoc-chon-xe-khong/">có được chọn xe thi không</a>.
 ## Khi nào thì nên đi thi?
 Khi bạn đi hết vòng số 8 vài lần liền mà không chống chân, không đè vạch. Chưa được thì nói với trung tâm để chọn kỳ sau.
 ## Có phải học lý thuyết không?
 Có. Lớp online 20h thứ Ba, bạn học tại nhà. Nên học luôn trong lúc tập xe.'''),
 noi='Bạn nhắn “chưa biết đi xe máy” để trung tâm hẹn buổi tập phù hợp.',nguon=[TT14]),

dict(url='sinh-vien-nguoi-tinh-khac-thi-bang-lai-ha-nam',muc='Thủ tục',k='chung',ngay=D,anh=('lop-ly-thuyet','Lớp lý thuyết tại trung tâm Xuân Thủy'),ten='Sinh viên, người tỉnh khác thi bằng lái xe ở Hà Nam được không, cần gì?',
 tom='Không cần hộ khẩu ở đây. Giấy tờ mang theo, cách tránh trùng lịch học và chuyện về quê giữa chừng.',
 lead='Được. Bạn đủ 18 tuổi và đủ sức khỏe thì học và thi ở Phủ Lý, Hà Nam, nay thuộc Ninh Bình, dù thường trú ở tỉnh khác. Bằng dùng được trên cả nước.',
 than=viet('''## Cần mang giấy tờ gì?
 - Thẻ căn cước gắn chip còn nguyên. Ngày thi phải có thẻ này.
 - Điện thoại có VNeID nếu đã cài.
 Khám sức khỏe và chụp ảnh làm khi đến trung tâm.
 ## Có phải xin giấy tạm trú không?
 Quy định về hồ sơ học lái chỉ đòi giấy tờ cư trú với người nước ngoài. Người Việt Nam dùng căn cước.
 ## Chưa đủ 18 tuổi, đăng ký trước được không?
 Bạn nhắn ngày sinh để trung tâm xem kỳ thi nào thì đủ tuổi. Đừng khai sai tuổi.
 ## Đi học cả ngày thì học lái lúc nào?
 - Xe máy: lý thuyết online 20h thứ Ba, tập xe chiều Chủ nhật.
 - Ô tô: lý thuyết online 20h thứ Tư, giờ lái xếp theo lúc bạn rảnh.
 - Sắp thi học kỳ thì báo trước để dời lịch.
 ## Nghỉ hè, về quê thì sao?
 Xe máy thường đợi khoảng 2 tuần là có lịch thi. Ô tô mất khoảng 3 tháng, nên đăng ký sớm trong học kỳ. Đã học xong khóa mà về quê, bạn có thể hỏi <a href="{r}chuyen-noi-thi-bang-lai-ve-ha-nam/">cách chuyển nơi thi</a>.
 ## Mấy bạn cùng phòng đi chung có lợi gì?
 Nhóm từ 3 người có thể chọn <a href="{r}dua-don/">xe đón theo nhóm</a>. Đi lẻ vẫn đăng ký bình thường.
 ## Nên học A1 hay A?
 Đi xe đến 125 cm³ thì A1 đủ. Xe lớn hơn thì cần A. Xem <a href="{r}bang-a1-di-duoc-xe-gi/">bằng A1 đi được xe gì</a>.'''),
 noi='Bạn nhắn đang ở đâu, rảnh ngày nào và muốn thi hạng gì. Trung tâm báo kỳ thi gần nhất còn kịp.',nguon=[TT14,TT108]),

dict(url='hoc-lai-o-to-dong-hoc-phi-may-dot',muc='Học ô tô',k='oto',ngay=D,anh=('van-phong','Văn phòng nhận hồ sơ tại số 99 Thiên Phú'),ten='Học lái ô tô có được đóng học phí nhiều đợt không?',
 tom='Ở Xuân Thủy học viên đóng hai đợt. Lưu ý khi đóng tiền và những gì hợp đồng cần ghi.',
 lead='Được. Ở Xuân Thủy, bạn nộp trước 50% khi đăng ký, phần còn lại nộp khi có lịch chạy đường trường. Muốn chia nhỏ hơn thì nhắn Zalo hỏi trước.',
 than=viet('''## Đóng hai đợt vào lúc nào?
 1. <b>Đợt 1:</b> nộp 50% khi làm hồ sơ vào lớp.
 1. <b>Đợt 2:</b> nộp phần còn lại khi có lịch chạy đường trường.
 ## Đóng tiền thì nhớ điều gì?
 - Đọc phần học phí trong hợp đồng, xem gồm những gì.
 - Mỗi lần đóng đều lấy phiếu thu và giữ đến khi có bằng.
 - Chuyển khoản thì ghi họ tên, hạng học. Hỏi lại số tài khoản với văn phòng trước khi chuyển.
 - Hỏi rõ lệ phí thi và khám sức khỏe đóng riêng hay chưa.
 Quy định buộc hợp đồng phải ghi mức học phí và cách đóng. Nơi học cũng phải công khai học phí.
 ## Có phải đưa thêm cho thầy không?
 Không. Ở Xuân Thủy, học viên không phải bồi dưỡng thầy và không phải góp tiền xăng.
 ## Có cách nào đỡ tốn hơn không?
 Trung tâm có ưu đãi cho nhóm từ 2 người, người thân của học viên cũ và người từng học xe máy tại đây. Xem ở bài <a href="{r}di-lam-hoc-lai-o-to/">người đi làm học lái ô tô</a>.
 ## Học phí hiện nay bao nhiêu?
 Xem <a href="{r}hoc-phi/">bảng học phí</a>. Cần hỏi kỹ trường hợp của mình thì '''+OA+'''.'''),
 noi='Bạn nhắn hạng muốn học, trung tâm báo học phí và cách đóng cho trường hợp của bạn.',nguon=[TT14]),

dict(url='co-bang-xe-may-hoc-o-to-duoc-mien-gi',muc='Học ô tô',k='oto',ngay=D,anh=('dao-tao','Lớp lý thuyết, xe tập và đội ngũ của trung tâm'),ten='Có bằng xe máy rồi, học ô tô có được miễn lý thuyết không?',
 tom='Có A1 học lên B thì không được miễn. Có bằng ô tô đi thi xe máy thì được miễn lý thuyết.',
 lead='Không. Có bằng xe máy mà học ô tô thì vẫn học và thi đủ các phần. Chiều ngược lại mới được miễn: có bằng ô tô còn hạn, đi thi A1 hoặc A thì không phải thi lý thuyết.',
 than=viet(bang(['Bạn đang có','Muốn thi','Thi lý thuyết','Thi thực hành'],['Bằng xe máy','Ô tô B, C1','<b>Có</b>','Có'],['Bằng ô tô còn hạn','Xe máy A1, A','<b>Được miễn</b>','Có'],['Bằng ô tô hết hạn','Xe máy A1, A','Có','Có']),
 '''Việc miễn lý thuyết nằm ở Điều 4 Thông tư 108/2026/TT-BCA.
 ## Vậy nên thi xe máy trước hay ô tô trước?
 Cần cái nào trước thì học cái đó. Nhiều người đi xe máy hằng ngày nên lấy bằng xe máy trước để đi lại cho đúng luật. Nếu chưa vội xe máy, lấy bằng ô tô trước sẽ đỡ một phần thi.
 ## Đã biết luật từ hồi thi xe máy, học ô tô có nhẹ hơn không?
 Nhẹ hơn phần nào, vì nhiều biển báo và quy tắc đã quen. Nhưng đề ô tô nhiều câu hơn, có thêm phần lái và chăm sóc xe. Xem <a href="{r}thi-bang-lai-o-to/">thi hạng B gồm những phần nào</a>.
 ## Học cả hai cùng lúc được không?
 Hai khóa có hồ sơ và ngày thi khác nhau. Bạn nhắn trước để trung tâm xếp lịch cho khỏi trùng.
 ## Từng học xe máy ở Xuân Thủy có được giảm không?
 Có. Người từng học A1, A tại trung tâm được giảm 950.000đ khi học ô tô. Khi đăng ký, bạn nói để văn phòng kiểm tra lại.
 ## Có bằng ô tô rồi, thi xe máy hết bao nhiêu?
 Có mức học phí riêng vì được miễn lý thuyết. Xem <a href="{r}gia-thi-a1/">giá thi bằng xe máy</a>.'''),
 noi='Bạn mang bằng đang có đến văn phòng, trung tâm xem bạn phải thi phần nào.',nguon=[TT108,('Thư viện Pháp luật: có bằng ô tô thi A1 được miễn lý thuyết','https://thuvienphapluat.vn/hoi-dap-phap-luat/thi-thuc-hanh-lai-xe-a1-moi-nhat-tu-132027-gom-cac-noi-dung-gi-138099819.html')]),

dict(url='bo-tuc-tay-lai-o-to',muc='Học ô tô',k='oto',ngay=D,anh=('xe-tap-lai','Xe tập lái và học viên tại sân sát hạch'),ten='Có bằng mà chưa dám lái: học bổ túc tay lái ô tô ở Phủ Lý, Hà Nam',
 tom='Tính theo buổi, tập đúng phần mình sợ. Gợi ý bốn buổi và cách biết khi nào nên dừng.',
 lead='Có bằng mà lâu không lái hoặc còn sợ thì học bổ túc vài buổi. Xuân Thủy tính tiền theo buổi, bạn học đến khi thấy vững thì dừng.',
 than=viet('''## Ai nên học bổ túc?
 - Có bằng đã lâu nhưng chưa lái ra đường.
 - Mới mua xe, chưa quen cỡ xe.
 - Học xe này, nay lái xe khác hẳn.
 - Sợ đúng một việc như lùi, ghép xe, lên dốc hay đường đông.
 ## Phải có bằng chưa?
 Phải có bằng còn hạn, đúng loại xe. Bằng B số tự động thì không lái được xe số sàn. Chưa có bằng thì đăng ký <a href="{r}hoc-lai-xe-o-to/">khóa học lái ô tô</a>.
 ## Nên tập những gì?''',bang(['Buổi','Tập gì','Xong thì làm được'],['1','Chỗ ngồi, gương, đi chậm, dừng đúng chỗ','Hết cuống chân ga, chân phanh'],['2','Lùi, ghép xe, quay đầu chỗ hẹp','Tự đỗ xe ở nhà, ở chợ'],['3','Đường đông, chuyển làn, ngã tư','Đi được đường mình hay đi'],['4','Buổi tối, đường dài hoặc phần còn sợ','Tự lái mà không cần nhắc']),
 '''Bảng này là gợi ý. Bạn sợ phần nào thì tập phần đó trước.
 ## Học mấy buổi thì đủ?
 Khi thầy ngồi im mà bạn vẫn đi trọn tuyến đường quen. Chưa được thì học thêm một buổi, chưa cần đặt cả gói.
 ## Một buổi bao nhiêu tiền?
 Tính theo buổi. Bạn '''+OA+''' để hỏi giá, thời lượng mỗi buổi và tập xe của mình hay xe trung tâm.
 ## Học xong nên làm gì?
 Lái lại ngay trong tuần, để lâu là quên. Xem <a href="{r}tuan-dau-tu-lai-o-to/">lịch bảy ngày đầu tự lái</a> và <a href="{r}bai-doc-va-ghep-xe-o-to/">cách lên dốc, ghép xe</a>.'''),
 noi='Bạn nhắn đã có bằng hạng gì, bao lâu chưa lái và sợ nhất điều gì để được xếp buổi phù hợp.',nguon=[]),

dict(url='hoc-bang-c1-lai-xe-tai',muc='Học ô tô',k='oto',ngay=D,anh=('3d-tong','Một sa hình tập lái (hình minh họa)'),ten='Học bằng C1 lái xe tải: cần gì, học bao lâu, lái được xe nào?',
 tom='C1 dành cho xe tải đến 7,5 tấn, đủ 18 tuổi là học được. Số giờ học và việc cần thêm khi đi làm lái xe.',
 lead='Bằng C1 lái được xe tải trên 3,5 tấn đến 7,5 tấn, tính cả xe lẫn hàng, và các xe của hạng B. Đủ 18 tuổi, đủ sức khỏe là học thẳng C1 được, không cần có bằng B trước.',
 than=viet('''## 7,5 tấn là tính thế nào?
 Là khối lượng toàn bộ: xe, hàng và người trên xe cộng lại. Trước khi nhận lái, xem số này trên giấy tờ xe. Đừng chỉ nghe "xe 5 tấn", vì nhiều khi người ta nói số hàng chở được.
 ## Phải học bao nhiêu?''',bang(['Nội dung','Hạng C1'],['Lý thuyết','152 giờ'],['Tập trong sân','35 giờ, 225 km'],['Chạy trên đường','48 giờ, 825 km'],['Cabin tập lái','2 giờ'],['Tổng khóa học','<b>237 giờ, không quá 90 ngày</b>']),
 '''## Học phí bao nhiêu?
 Hạng C1 tại Xuân Thủy là {C1}. Bạn nộp trước 50%.
 ## Nên học B hay C1?
 Chỉ chạy xe nhà, xe tải nhỏ đến 3,5 tấn thì B là đủ. Tính làm nghề lái xe tải hoặc nhà có xe lớn hơn thì học C1. Xem <a href="{r}b-so-tu-dong-hay-so-san/">so sánh từng hạng</a>.
 ## Có bằng B rồi thì sao?
 Đủ 2 năm lái xe an toàn thì học nâng lên C1, chỉ 29 giờ. Chưa đủ 2 năm thì hỏi trung tâm cách học phù hợp.
 ## Có bằng C1 là đi làm lái xe được chưa?
 Lái xe cho đơn vị vận tải thì còn phải qua lớp tập huấn nghiệp vụ vận tải. Khi xin việc, bạn hỏi công ty đã có lớp này cho lái xe mới chưa.
 ## Muốn lái xe tải lớn hơn nữa?
 Xe trên 7,5 tấn cần hạng C. Sau này bạn học nâng hạng khi đủ tuổi và đủ thời gian lái xe an toàn. Xem <a href="{r}nang-hang-bang-lai/">cách nâng hạng bằng lái</a>.
 ## Thi có khó hơn hạng B không?
 Xe to hơn nên phải căn đường và nhìn gương nhiều hơn. Xem trước <a href="{r}sa-hinh-hang-c1/">các bài sa hình hạng C1</a>.'''),
 noi='Bạn nhắn định lái xe gì, xe bao nhiêu tấn để được tư vấn học B hay C1.',nguon=[TT14,('Tạp chí Luật sư Việt Nam: tập huấn nghiệp vụ cho lái xe kinh doanh vận tải, 30/6/2026','https://lsvn.vn/sua-doi-hinh-thuc-kiem-tra-tap-trung-trong-to-chuc-tap-huan-nghiep-vu-cho-lai-xe-kinh-doanh-van-tai-a175109.html')]),
]
