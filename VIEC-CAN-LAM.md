# Việc cần làm cho web xuanthuygplx.vn (cập nhật 30/12/2026)

Đọc hết `AGENTS.md` trước. Làm **phần A theo thứ tự từ trên xuống**, mỗi việc một lần đẩy riêng. Xong thì đổi `[ ]` thành `[x]` và báo chủ web một câu ngắn bằng tiếng Việt. Repo công khai: không ghi mật khẩu, mã số thuế, căn cước, thông tin học viên vào đây.

**Mỗi lần sửa:** `git pull` > sửa > `python3 build.py` > `python3 test.py` phải ra `LỖI: []` > đẩy > chờ Actions xanh > mở trang thật xem trên máy tính và điện thoại rộng 360.

**Đang khóa, không sửa đến khi Zalo OA duyệt xong:** trong `config.json` phần `chu_quan` (tên hộ kinh doanh, `ten_giao_dich`, `tru_so`), tên miền, và khối "Đơn vị chủ quản" ở chân trang. Zalo đang đối chiếu các chỗ này với hồ sơ đã nộp.

---

## A. Codex làm được ngay

### A1. Sửa câu chữ còn coi xe đón là mặc định
Quy trình mới: học viên tự đến 16h00–16h30 Chủ nhật, xe đón theo nhóm là **tùy chọn**. Các bài cũ còn viết như ai cũng đi xe đón.
- [x] `noidung.py`: hai dòng `noi='Nhóm từ 3 người có xe đón...'` và `noi='Học viên xe máy đi nhóm từ 3 người có xe đón...'`.
- [x] `bai_moi.py`: các dòng `noi=` có chữ "có xe đón", và "Kịp thì xếp xe đón đi làm hồ sơ luôn".
- [x] `src/app.js`, phần Hỏi nhanh: thêm câu "Đăng ký thế nào?" dẫn tới phiếu, "Vào nhóm Zalo lớp" dẫn tới `nhomxemay`, `nhomoto`. Giữ câu hỏi về xe đón nhưng để sau.

Xong khi: đọc bất kỳ trang nào cũng không hiểu nhầm là phải đủ nhóm mới đăng ký được. Trang `/dua-don/` giữ nguyên vì đó là trang riêng về xe đón.

### A2. Viết bài mới, mỗi lần một bài
Trước khi viết, tìm trong `noidung.py`, `bai_moi.py`, `bai_trai_nghiem.py` xem đã có bài gần giống chưa. Có rồi thì bổ sung bài cũ, không viết trùng.
- [x] 1. Bài thi mô phỏng tình huống ô tô từ 1/3/2027 (gấp, vì sắp áp dụng)
- [x] 2. Mẹo 600 câu lý thuyết ô tô
- [ ] 3. Thi trên đường trường hạng B: từng việc phải làm
- [ ] 4. Sa hình hạng A, xe côn và xe ga
- [ ] 5. Bằng lái sai tên, sai ngày sinh thì sửa ở đâu
- [ ] 6. Bị trừ hết 12 điểm thì kiểm tra lại thế nào (đã có `tru-diem-giay-phep-lai-xe`, xem nên bổ sung hay viết riêng)
- [ ] 7. Nâng hạng B lên C1, C (đã có `nang-hang-bang-lai`, nên bổ sung)
- [ ] 8. Khám sức khỏe lái xe gồm những gì (đã có `kham-suc-khoe-lai-xe`, nên bổ sung)
- [ ] 9. Sau khi có bằng: tuần đầu tự lái

Luật, điểm số, thời gian thi phải tra văn bản mới nhất và ghi `nguon`. Không chắc thì để trống và hỏi, không đoán. Không hứa đỗ, không ghi tỉ lệ đỗ.

### A3. Kiểm tra lại toàn web
- [ ] Bấm thử mọi link ra ngoài, ghi lại link hỏng.
- [ ] Xem các trang chính ở điện thoại 360 và 390, cả nền sáng lẫn nền tối: chữ không tràn, nút tròn không che nút Gửi đăng ký.
- [ ] Không gửi thử phiếu thật nếu chủ web chưa bảo.

---

## B. Codex làm khi chủ web trả lời hoặc gửi thông tin
- [ ] **Thêm 2 số điện thoại** 0948 916 897 và 0967 235 066 vào trang Liên hệ. Hỏi chủ web trước. Khi Zalo chưa duyệt xong thì chỉ thêm ở trang Liên hệ, chưa đụng chân trang.
- [ ] **Đếm lượt xem:** chủ web vào Cloudflare Web Analytics thêm `xuanthuygplx.vn` rồi gửi đoạn mã. Thay `cloudflare_token` trong `config.json`. Mã đang dùng là của địa chỉ cũ.
- [ ] **Địa chỉ có www:** Firebase > dự án `xuanthuy-gplx` > Hosting > trang `xuanthuygplx` > thêm `www.xuanthuygplx.vn`, chọn chuyển sang `xuanthuygplx.vn`. Thêm dòng Firebase đưa ra vào DNS ở P.A Việt Nam. Không xóa dòng A và TXT đang có.
- [ ] **Zalo OA:** duyệt xong thì hỏi chủ web có đưa link OA lên web không. Zalo tư vấn vẫn là 0986 106 999 cho đến khi chủ web đổi.
- [ ] **YouTube:** có link kênh thì thêm vào `config.json`, chân trang và các bài hướng dẫn hợp nội dung.
- [ ] **Chuyện thật của học viên:** chỉ đăng khi có nội dung thật và học viên đồng ý.

---

## C. Chủ web tự làm
- [ ] Bấm thử hai link nhóm Zalo (xe máy, ô tô) xem đúng nhóm chưa. Sai thì gửi link đúng để sửa `nhomxemay`, `nhomoto`.
- [ ] Mở bảng tính "Đăng ký web": xem dòng "THỬ NGHIỆM - xóa dòng này" đã vào chưa, thư báo có đến không, rồi xóa dòng đó.
- [ ] Đổi link sang `https://xuanthuygplx.vn` trên Google Maps trước, rồi Zalo, Facebook, biển hiệu, tờ rơi.
- [ ] Chờ Zalo duyệt OA `Xuân Thủy GPLX - xuanthuygplxvn`, khoảng 3 ngày làm việc từ 30/12/2026. Bị trả lại vì địa chỉ thì sửa địa chỉ trên OA giống giấy đăng ký (giấy không có "Số 99"), gửi lại trong 14 ngày.
- [ ] Vài ngày nữa xem lại Google Search Console: Sơ đồ trang web phải là "Thành công". Vẫn đỏ thì gửi thêm `so-do-trang.xml`. Không bấm "Hủy quá trình di chuyển".
- [ ] Dùng bản `TheoDoiXuanThuy.exe` mới trên máy tính. Bản này chưa chạy thử trên Windows.

---

## D. Việc định kỳ
- [ ] Cuối mỗi tháng: cập nhật lịch thi tháng sau theo thông báo chính thức, đăng đủ, không lọc bớt.
- [ ] Trước 1/3/2027: rà các bài có ghi "từ 1/3/2027" và sửa lại cho đúng lúc đó.
- [ ] Cuối tháng 11/2027: kiểm tra hạn và gia hạn tên miền.

## Để sau, chủ web chưa quyết
Facebook, chạy quảng cáo.

## Đã xong ngày 30/12/2026
- [x] Tên miền `xuanthuygplx.vn` chạy an toàn, địa chỉ cũ tự chuyển sang.
- [x] Google: đã xác minh, đã gửi `sitemap.xml`, đã báo chuyển địa chỉ. Tệp `googlea475a8e7fbf15ab2.html` không được xóa.
- [x] Phiếu đăng ký theo quy trình mới, có hai nhóm Zalo, xe đón theo nhóm là tùy chọn riêng.
- [x] Hai bài quy trình xe máy và ô tô. Ngày thi xe máy có xe đưa đón miễn phí.
- [x] Đã nộp xác thực Zalo OA.
