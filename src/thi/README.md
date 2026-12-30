# Thi thử tại GPLX Xuân Thủy

Ngày đối chiếu 31/12/2026. Trang hiện hành là /thi-thu-a1/ cho cả 15 hạng. Ảnh câu hỏi đánh số 1–600 chuyển từ tài nguyên hình của gói TuLuyen_600Cau_BCA.rar do chủ web cung cấp (SHA-256 CDA36A7BAD858B59417A8B9E441C1379D557CAB892A24C8EF1DFCB34B596944C). Không chạy ứng dụng. Các gói cau-*.zip chỉ chứa ảnh WebP, build.py kiểm tra và bung ra từng ảnh riêng. Không tải cả bộ khi vào trang.

[PDF gốc và phụ lục của Công văn 2262/CSGT-P5](https://pbgdpl.quangninh.gov.vn/wp-content/uploads/2025/06/cong-van-2262-csgt-p5-2025-cua-cuc-canh-sat-giao-thong-ve-su-dung-bo-600-cau-hoi-sat-hach-lai-xe.pdf). Trong cau-hoi.json, key, count, page đánh chỉ số theo mã gốc (bỏ vị trí 0). Đáp án đọc theo gạch chân, không suy luận. Đã so hai cách đọc và xem lại các trường hợp cột ghép như câu 301, 302, 352. a và b1 giữ số câu gốc, la, lb1 và l là danh sách điểm liệt riêng của từng bộ theo phụ lục I–III. Không lấy giao giữa bộ 600 và bộ 250 để suy ra điểm liệt.

Điểm và thời gian theo các phụ lục sát hạch của Thông tư 12/2025/TT-BCA. Cấu trúc đề theo mục II công văn. Đối chiếu lại toàn bộ trước 01/03/2027 theo Thông tư 108/2026/TT-BCA. Thông số dự kiến không tự dùng khi chưa có phân bổ mới.

## Nhận xét và lớp học

Chấm đạt và trượt độc lập với nhận xét tham khảo trong thi_thu.danh_gia của config.json. Tốc độ dựa trên thời gian đề chia cho số câu. Đếm thời gian xem khi ảnh tải xong và trang hiện, cộng dồn cả khi quay lại. Đồng hồ đề chạy theo hạn kết thúc kể cả khi ẩn trang. Không tính câu bỏ trống vào tỷ lệ nhận xét nhóm yếu. Lịch sử chỉ tính đề thi hoàn chỉnh đã nộp, giữ tối đa 10 đề mỗi hạng trên trình duyệt, có nút xóa. Không suy ra danh tính người làm trên thiết bị dùng chung.

Theo D-043 trong GPLX Online, giữ licenseCategory độc lập với lớp. Chưa có kết nối tài khoản hoặc gửi dữ liệu. Khi được duyệt, lấy khung chấm theo lớp ở bước chọn hạng để thay rubric tham khảo. Điểm chờ sau khi chấm là sự kiện xuanthuy:ketqua trên #phong-thi. detail.report gồm phiên bản, hạng, thời lượng, chế độ, kết quả và rows theo mã câu, nhóm, phương án, trạng thái và thời gian ms. detail.stats có thống kê theo nhóm, câu chậm và câu lặp lỗi. Không dùng dữ liệu tự khai từ trình duyệt làm điểm chính thức. Cần kiểm tra quyền lớp, chính sách dữ liệu, cập nhật trang quyền riêng tư và chống ghi trùng trước khi bật gửi.

Chạy python build.py rồi node cong-cu/test-thi.mjs và python test.py. Không đưa public/ lên git.
