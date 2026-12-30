# Thi thử tại GPLX Xuân Thủy

Ngày đối chiếu 31/12/2026. Trang hiện hành là /thi-thu-a1/ cho cả 15 hạng. Ảnh câu hỏi đánh số 1–600 chuyển từ tài nguyên hình của gói TuLuyen_600Cau_BCA.rar do chủ web cung cấp (SHA-256 CDA36A7BAD858B59417A8B9E441C1379D557CAB892A24C8EF1DFCB34B596944C). Không chạy ứng dụng. Các gói cau-*.zip chỉ chứa ảnh WebP, build.py kiểm tra và bung ra từng ảnh riêng. Không tải cả bộ khi vào trang.

[PDF gốc và phụ lục của Công văn 2262/CSGT-P5](https://pbgdpl.quangninh.gov.vn/wp-content/uploads/2025/06/cong-van-2262-csgt-p5-2025-cua-cuc-canh-sat-giao-thong-ve-su-dung-bo-600-cau-hoi-sat-hach-lai-xe.pdf). Trong cau-hoi.json, key, count, page đánh chỉ số theo mã gốc (bỏ vị trí 0). Đáp án đọc theo gạch chân, không suy luận. Đã so hai cách đọc và xem lại các trường hợp cột ghép như câu 301, 302, 352. a và b1 giữ số câu gốc, la, lb1 và l là danh sách điểm liệt riêng của từng bộ theo phụ lục I–III. Không lấy giao giữa bộ 600 và bộ 250 để suy ra điểm liệt.

Điểm và thời gian theo các phụ lục sát hạch của Thông tư 12/2025/TT-BCA. Cấu trúc đề theo mục II công văn. Đối chiếu lại toàn bộ trước 01/03/2027 theo Thông tư 108/2026/TT-BCA. Thông số dự kiến không tự dùng khi chưa có phân bổ mới.

Năm vị trí đã đọc lại trực tiếp nét gạch dưới trong PDF (đếm từ trang đầu của tệp). Câu 93 trang 27 chọn 1, câu 174 trang 45 chọn 4, câu 263 trang 65 chọn 4, câu 283 trang 69 chọn 3, câu 509 trang 146 chọn 3.

## Nhận xét và lớp học

Tên gọi là tùy chọn và chỉ dùng khi hiện kết quả. Bài làm chỉ nằm trong bộ nhớ của trang. Không đọc hay ghi lịch sử, không gửi dữ liệu. Bắt đầu đề mới thì thay toàn bộ kết quả cũ. Chỉ giữ các mã đề gần nhất theo hạng khi trang còn mở để tránh bốc trùng toàn bộ.

Chấm đạt độc lập với nhận xét trong thi_thu.danh_gia của config.json. Đồng hồ đề chạy theo hạn kết thúc kể cả khi ẩn trang. Thời gian xem câu chỉ tính khi đã tải ảnh và hiện trang, cộng dồn khi quay lại. Mốc chậm là thời lượng đề chia cho số câu nhân he_so_cham. Không tính câu bỏ trống vào tỷ lệ đúng khi nhận xét. Từ 5 câu đã chọn mới xét nhóm yếu. Chỉ tính đổi đáp án nếu lựa chọn thay đổi. Nhắc phân vân khi ít nhất 2 câu từ đúng thành sai. Luôn giới thiệu cùng một lớp dưới nhận xét.

Điểm nối với khung theo lớp là hàm feedback(rows, budget, rubric). Hạng thi độc lập với lớp. Từng dòng có mã, số câu trong đề, nhóm, trạng thái, thời gian xem, đáp án đầu và cuối, số lần đổi và loại thay đổi. Không kèm tên. Chưa kết nối tài khoản hay hệ thống nhận bài.

Chạy python build.py rồi node cong-cu/test-thi.mjs và python test.py. Không đưa public/ lên git.
