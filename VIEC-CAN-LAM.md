# Việc cần làm tiếp (ghi ngày 30/12/2026)

Ai làm tiếp (Codex, Claude hay người khác) đọc `AGENTS.md` trước, rồi làm theo danh sách này. Xong việc nào thì đổi `[ ]` thành `[x]`. Repo công khai: không ghi mật khẩu, mã số thuế, căn cước, thông tin học viên vào đây.

## Chủ web tự làm
### Google Search Console
- [x] Bấm **Xác minh** cho `https://xuanthuygplx.vn/`. Tệp `googlea475a8e7fbf15ab2.html` đã có trên web, không được xóa.
- [ ] Đã gửi `sitemap.xml` ngày 30/12/2026, Google báo "Không thể tìm nạp". Xem lại sau 1–2 ngày; vẫn lỗi thì gửi thêm `so-do-trang.xml`. Không bấm "Hủy quá trình di chuyển".
- [x] Trong trang cũ `xuanthuy-gplx.web.app`: Cài đặt > Thay đổi địa chỉ > chọn `xuanthuygplx.vn` > Xác thực và di chuyển.

### Zalo OA (đang chờ duyệt)
- [ ] Tên OA: `Xuân Thủy GPLX - xuanthuygplxvn`. Tên này phải giống dòng "Tên giao dịch" ở chân trang (`ten_giao_dich` trong `config.json`), không đổi một bên.
- [x] Đã tạo OA và nộp xác thực ngày 30/12/2026, dùng ảnh chụp chân trang web.
- [ ] Chờ Zalo duyệt, khoảng 3 ngày làm việc. Trong lúc chờ không sửa tên, trụ sở ở chân trang web và không đổi tên OA.
- [ ] Nếu bị trả lại vì địa chỉ: giấy đăng ký không có "Số 99", nên sửa địa chỉ trên OA cho giống giấy (chân trang web đã đúng). Gửi lại trong 14 ngày.
- [ ] Duyệt xong: đưa link OA lên web nếu chủ web muốn.

### Kiểm tra
- [ ] Bấm thử hai link nhóm Zalo (xe máy, ô tô) xem đúng nhóm chưa. Sai thì sửa `nhomxemay`, `nhomoto` trong `config.json`.
- [ ] Mở bảng tính "Đăng ký web" xem dòng "THỬ NGHIỆM - xóa dòng này" đã vào chưa, thư báo có đến không, rồi xóa dòng đó.

### Đổi link sang xuanthuygplx.vn
- [ ] Google Maps (hồ sơ doanh nghiệp), Zalo, Facebook, biển hiệu, tờ rơi.
- [ ] Máy tính: dùng bản `TheoDoiXuanThuy.exe` mới đã gửi trong khung chat. Bản này chưa chạy thử trên Windows.

## Cần chủ web gửi thông tin, rồi mới sửa được
- [ ] **Đếm lượt xem:** vào Cloudflare Web Analytics, thêm trang `xuanthuygplx.vn`, gửi đoạn mã. Người sửa thay `cloudflare_token` trong `config.json`. Mã đang dùng là của địa chỉ cũ.
- [ ] **Địa chỉ có www:** `www.xuanthuygplx.vn` chưa chạy. Vào Firebase > dự án `xuanthuy-gplx` > Hosting > trang `xuanthuygplx` > thêm tên miền `www.xuanthuygplx.vn`, chọn chuyển sang `xuanthuygplx.vn`, rồi thêm dòng Firebase đưa ra vào phần DNS ở P.A Việt Nam. Không xóa dòng A và TXT đang có.
- [ ] **YouTube:** có kênh thì gửi link để gắn vào chân trang và các bài.

## Việc viết bài
- [ ] Viết các bài còn lại trong `DANH-SACH-BAI.md`.
- [ ] Mỗi tháng: cập nhật lịch thi theo thông báo chính thức, đăng đủ, không lọc bớt.

## Để sau, chủ web chưa quyết
- Facebook, chạy quảng cáo.
- Cuối tháng 11/2027: kiểm tra hạn và gia hạn tên miền.

## Đã xong ngày 30/12/2026
- [x] Tên miền `xuanthuygplx.vn` chạy an toàn, địa chỉ cũ tự chuyển sang.
- [x] Phiếu đăng ký theo quy trình mới, có hai nhóm Zalo, xe đón theo nhóm là tùy chọn riêng.
- [x] Hai bài quy trình xe máy và ô tô, từ làm hồ sơ đến ngày thi.
- [x] Ngày thi xe máy: đã sửa thành có xe đưa đón miễn phí.
