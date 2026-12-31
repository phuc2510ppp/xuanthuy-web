"""Bài hướng dẫn tra cứu. Chỉ hướng dẫn và dẫn sang trang chính thức, không nhúng, không thu biển số hay số bằng của khách."""
from noidung_chung import bang
from bai_moi import viet
D='2026-12-31'
def nut(u,t): return f'<p class="row"><a class="btn" href="{u}" target="_blank" rel="noopener">{t}</a></p>'
CSGT='https://csgt.bocongan.gov.vn/';GPLX='https://gplx.csgt.bocongan.gov.vn/';DVC='https://dichvucong.gov.vn/'
S_CSGT=('Cục Cảnh sát giao thông, Bộ Công an',CSGT)
S_GPLX=('Cục Cảnh sát giao thông: tra cứu giấy phép lái xe',GPLX)
S_DVC=('Cổng Dịch vụ công quốc gia',DVC)
S_LS=('Tạp chí Luật sư Việt Nam: cảnh báo của Cục CSGT và cách tra trên VNeTraffic','https://lsvn.vn/cuc-csgt-canh-bao-ve-thong-bao-vi-pham-giao-thong-a175095.html')
S_CF=('CafeF: không nộp phạt nguội bị xử lý thế nào','https://cafef.vn/khong-chap-hanh-nop-phat-nguoi-bi-xu-ly-the-nao-188260831075441351.chn')
TC=[
dict(url='cach-tra-phat-nguoi',muc='Tra cứu',k='chung',ngay=D,ten='Cách tra phạt nguội xe máy, ô tô mới nhất',
 tom='Hai nơi tra chính thức, từng bước bấm và cách nhận ra tin nhắn phạt nguội giả.',
 lead='Bạn tra miễn phí ở hai nơi chính thức: trang của Cục Cảnh sát giao thông và ứng dụng VNeTraffic. Chỉ cần biển số và loại xe.',
 than=viet(nut(CSGT,'Mở trang của Cục CSGT'),'''## Cách 1: tra trên trang của Cục CSGT
 1. Mở <a href="'''+CSGT+'''" target="_blank" rel="noopener">csgt.bocongan.gov.vn</a>, tìm mục tra cứu phương tiện vi phạm.
 1. Nhập biển số viết liền, không dấu chấm, không gạch ngang. Ví dụ 90B112345.
 1. Chọn đúng loại xe: ô tô, xe máy hoặc xe máy điện.
 1. Nhập mã bảo mật hiện trên trang rồi bấm <b>Tra cứu</b>.
 Trang đông người vào có thể chậm hoặc không mở được. Bạn thử lại sau, hoặc dùng cách 2.
 ## Cách 2: tra trên ứng dụng VNeTraffic
 1. Tải VNeTraffic từ App Store hoặc Google Play, đăng nhập bằng tài khoản VNeID.
 1. Vào <b>Tra cứu phạt nguội</b>.
 1. Chọn loại xe, nhập biển số, bấm <b>Kiểm tra</b>.
 Xe đứng tên bạn thì vào <b>Vi phạm và xử phạt</b>, chọn <b>Thông báo vi phạm giao thông</b> để xem thông báo. Tên mục có thể đổi khi ứng dụng cập nhật.
 ## Vi phạm bao lâu thì tra thấy?
 Công an có 10 ngày kể từ ngày phát hiện vi phạm để xác minh, gửi thông báo và đưa lên hệ thống. Riêng VNeTraffic, Cục CSGT cho biết thông báo gửi tới chủ xe sau khoảng 2 giờ, nếu tài khoản VNeID mức 2 đứng tên đăng ký xe.
 Vì vậy hôm nay tra không thấy chưa chắc là không có lỗi. Bạn tra lại sau vài tuần cho yên tâm.
 ## Tra thấy có lỗi thì làm gì?
 1. Xem kỹ ngày giờ, địa điểm, lỗi và đơn vị xử lý. Chụp lại màn hình.
 1. Gọi hoặc đến đơn vị công an ghi trong kết quả để xác nhận vi phạm.
 1. Có quyết định xử phạt rồi thì nộp phạt. Xem <a href="{r}cach-nop-phat-giao-thong-online/">cách nộp phạt online</a>.
 ## Tin nhắn báo phạt nguội có thật không?
 Hãy coi là giả nếu tin nhắn kèm đường link bắt nộp tiền ngay. Cục CSGT đã cảnh báo có trang giả giống Cổng Dịch vụ công, báo lỗi "Đỗ xe gây cản trở" phạt 50.000đ để lừa lấy thông tin.
 - Không bấm link lạ, không đọc mã OTP, mật khẩu hay số thẻ cho ai.
 - Tự mở trang chính thức để tra, không đi theo link trong tin nhắn.
 - Lỡ bấm hoặc lỡ chuyển tiền thì báo ngân hàng và công an ngay.
 ## Mua xe cũ có cần tra không?
 Có. Tra biển số trước khi trả tiền. Lỗi chưa giải quyết có thể làm xe bị cảnh báo khi đi đăng kiểm.'''),
 noi='Chưa có bằng mà đang đi xe thì nên học sớm. Trung tâm nhận đăng ký online, học lý thuyết buổi tối tại nhà.',
 nguon=[S_CSGT,S_LS,S_CF]),
dict(url='cach-tra-giay-phep-lai-xe',muc='Tra cứu',k='chung',ngay=D,ten='Cách tra giấy phép lái xe mới nhất: xem bằng thật hay giả',
 tom='Tra số bằng trên trang của Cục CSGT hoặc xem trên VNeID. Cách nhập ngày sinh cho đúng.',
 lead='Bạn vào gplx.csgt.bocongan.gov.vn, nhập số bằng lái, ngày sinh và mã bảo vệ là xem được. Bằng của chính mình thì xem nhanh hơn trên VNeID.',
 than=viet(nut(GPLX,'Mở trang tra bằng lái'),'''## Cách tra trên trang của Cục CSGT
 1. Mở <a href="'''+GPLX+'''" target="_blank" rel="noopener" style="overflow-wrap:anywhere">gplx.csgt.bocongan.gov.vn</a>.
 1. Chọn loại bằng theo bảng bên dưới.
 1. Nhập số giấy phép lái xe in ở mặt trước thẻ.
 1. Nhập ngày sinh đúng kiểu trang yêu cầu.
 1. Nhập mã bảo vệ rồi bấm <b>Tra cứu</b>.''',
 bang(['Bằng của bạn','Chọn loại','Nhập ngày sinh'],['Thẻ nhựa, xe máy','PET không thời hạn','Năm, tháng, ngày viết liền<br>19/02/1993 nhập 19930219'],['Thẻ nhựa, ô tô','PET có thời hạn','Năm, tháng, ngày viết liền'],['Bằng giấy bìa cũ','GPLX cũ','Chỉ nhập năm sinh, ví dụ 1981']),
 '''## Cách xem bằng của mình trên VNeID
 Mở VNeID, vào <b>Ví giấy tờ</b>, chọn <b>Giấy phép lái xe</b>. Chưa thấy bằng thì phải thêm vào trước. Xem <a href="{r}bang-lai-tren-vneid/">cách đưa bằng lái vào VNeID</a>.
 ## Tra không thấy có phải bằng giả không?
 Chưa chắc. Bạn kiểm tra lại mấy chỗ hay sai:
 - Nhập thiếu số, hoặc chọn nhầm loại bằng.
 - Nhập ngày sinh ngược. Thẻ nhựa phải viết năm trước, ngày sau.
 - Bằng giấy cũ chưa được đưa lên hệ thống.
 - Bằng vừa cấp, dữ liệu chưa kịp hiện.
 Đã nhập đúng mà vẫn không thấy thì hỏi Phòng Cảnh sát giao thông nơi cấp bằng.
 ## Làm sao biết bằng là thật?
 So thông tin trên trang với tấm thẻ: họ tên, ngày sinh, hạng, ngày cấp phải giống nhau. Chỉ tra trên trang của cơ quan nhà nước, đừng tin link do người bán bằng gửi.
 Ai nhận "bao đỗ", "lấy bằng không cần thi" đều đáng ngờ. Bằng thật chỉ có khi thi sát hạch đạt.
 ## Thông tin trên hệ thống bị sai thì sao?
 Sai tên hoặc ngày sinh thì cần làm thủ tục sửa. Xem <a href="{r}bang-lai-sai-ten-ngay-sinh/">bằng lái sai tên, sai ngày sinh</a>.
 Vừa thi xong muốn biết đỗ hay trượt thì xem <a href="{r}tra-ket-qua-thi-bang-lai/">cách tra kết quả thi</a>.'''),
 noi='Bằng cũ, bằng hỏng hoặc sắp hết hạn, bạn nhắn Zalo để được tư vấn đổi bằng.',
 nguon=[S_GPLX,('Pháp luật TP.HCM: trang tra cứu giấy phép lái xe của Cục CSGT','https://plo.vn/cach-trinh-giay-phep-lai-xe-khong-qua-vneid-de-khong-bi-csgt-xu-phat-post869899.html'),('Tạp chí Luật sư Việt Nam: cách nhập ngày sinh khi tra bằng lái','https://lsvn.vn/tra-cuu-thong-tin-giay-phep-lai-xe-truc-tuyen-the-nao-1692355637.html')]),
dict(url='cach-nop-phat-giao-thong-online',muc='Tra cứu',k='chung',ngay=D,ten='Cách nộp phạt giao thông online trên Cổng Dịch vụ công',
 tom='Cần có gì trước khi nộp, từng bước làm, hạn nộp và tiền chậm nộp.',
 lead='Có quyết định xử phạt rồi thì bạn nộp online tại dichvucong.gov.vn, đăng nhập bằng VNeID. Hạn nộp là 10 ngày kể từ ngày nhận quyết định, trừ khi quyết định ghi hạn dài hơn.',
 than=viet(nut(DVC,'Mở Cổng Dịch vụ công quốc gia'),'''## Cần có gì trước khi nộp?
 - Số quyết định xử phạt.
 - Tài khoản VNeID mức 2.
 - Tài khoản ngân hàng hoặc ví điện tử.
 Bị phạt nguội thì phải làm việc với công an để xác nhận vi phạm trước, có quyết định rồi mới nộp tiền. Chưa biết có lỗi hay không thì xem <a href="{r}cach-tra-phat-nguoi/">cách tra phạt nguội</a>.
 ## Các bước nộp
 1. Mở <a href="'''+DVC+'''" target="_blank" rel="noopener">dichvucong.gov.vn</a>, đăng nhập bằng VNeID.
 1. Vào phần thanh toán trực tuyến, chọn nộp phạt vi phạm giao thông.
 1. Nhập số quyết định, chọn cơ quan ra quyết định rồi tra cứu.
 1. Đọc lại họ tên, lỗi và số tiền. Sai thì dừng, hỏi đơn vị ra quyết định.
 1. Chọn ngân hàng, xác nhận thanh toán.
 1. Tải biên lai về máy và giữ lại.
 Tên mục trên trang có thể thay đổi. Không quen làm online thì nộp tại Kho bạc hoặc theo tài khoản Kho bạc ghi trong quyết định.
 ## Nộp trễ thì sao?
 Mỗi ngày trễ phải trả thêm 0,05% trên số tiền phạt chưa nộp, và có thể bị cưỡng chế. Ví dụ phạt 1.000.000đ thì mỗi ngày trễ thêm 500đ.
 ## Nộp rồi bao lâu hết cảnh báo khi đăng kiểm?
 Giải quyết xong, công an cập nhật lại và báo cho cơ quan đăng kiểm gỡ cảnh báo. Sắp đến hạn đăng kiểm thì bạn nên nộp sớm và mang theo biên lai.
 ## Tránh bị lừa khi nộp phạt
 - Chỉ nộp trên trang có đuôi <b>.gov.vn</b> do bạn tự mở.
 - Không chuyển tiền vào tài khoản cá nhân.
 - Không nhờ dịch vụ "nộp hộ giảm giá" trên mạng.'''),
 noi='Trung tâm không nhận nộp phạt hộ. Cần học bằng, đổi bằng thì bạn nhắn Zalo.',
 nguon=[S_DVC,S_CF,('Hoàng Hà Mobile: các bước nộp phạt giao thông online','https://hoanghamobile.com/tin-tuc/?p=622598')]),
dict(url='cach-xem-diem-bang-lai-xe',muc='Tra cứu',k='chung',ngay=D,ten='Cách xem bằng lái còn bao nhiêu điểm trên VNeID',
 tom='Xem điểm trong ví giấy tờ của VNeID chỉ mất một phút.',
 lead='Mở VNeID, vào Ví giấy tờ, chọn Giấy phép lái xe là thấy số điểm còn lại. Mỗi bằng có tối đa 12 điểm.',
 than=viet('''## Các bước xem điểm
 1. Đăng nhập VNeID, tài khoản mức 2.
 1. Bấm <b>Ví giấy tờ</b>.
 1. Chọn <b>Giấy phép lái xe</b>, nhập mã hoặc quét khuôn mặt, vân tay.
 1. Xem số điểm hiện ở từng hạng bằng.
 Chưa thấy bằng lái trong ví thì phải thêm vào trước. Xem <a href="{r}bang-lai-tren-vneid/">cách đưa bằng lái vào VNeID</a>.
 ## Bị trừ điểm thì có tự đầy lại không?
 Có, nếu còn điểm. Sau 12 tháng tính từ lần trừ gần nhất mà không bị trừ thêm thì tự đủ lại 12 điểm.
 ## Hết điểm thì sao?
 Hết 12 điểm thì không được lái loại xe theo bằng đó. Phải chờ ít nhất 6 tháng rồi làm bài kiểm tra luật để lấy lại điểm. Xem <a href="{r}tru-diem-giay-phep-lai-xe/">cách phục hồi điểm bằng lái</a>.
 ## Thấy bị trừ mà không biết lỗi gì?
 Bạn tra lại biển số xe theo bài <a href="{r}cach-tra-phat-nguoi/">cách tra phạt nguội</a>, hoặc hỏi đơn vị công an đã xử lý.'''),
 noi='Cần ôn lại luật giao thông, bạn vào mục Ôn thi trên web hoặc nhắn Zalo hỏi lớp lý thuyết.',
 nguon=[('Báo Lào Cai: kiểm tra điểm giấy phép lái xe trên VNeID','https://baolaocai.vn/lam-the-nao-de-kiem-tra-diem-cua-giay-phep-lai-xe-post397280.html'),('Luật Trật tự, an toàn giao thông đường bộ','https://xaydungchinhsach.chinhphu.vn/toan-van-luat-trat-tu-an-toan-giao-thong-duong-bo-119240909105718285.htm')]),
]
