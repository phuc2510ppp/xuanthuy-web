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
- [x] 3. Thi trên đường trường hạng B: từng việc phải làm
- [x] 4. Sa hình hạng A, xe côn và xe ga
- [x] 5. Bằng lái sai tên, sai ngày sinh thì sửa ở đâu
- [x] 6. Bị trừ hết 12 điểm thì kiểm tra lại thế nào (đã có `tru-diem-giay-phep-lai-xe`, xem nên bổ sung hay viết riêng)
- [x] 7. Nâng hạng B lên C1, C (đã có `nang-hang-bang-lai`, nên bổ sung)
- [x] 8. Khám sức khỏe lái xe gồm những gì (đã có `kham-suc-khoe-lai-xe`, nên bổ sung)
- [x] 9. Sau khi có bằng: tuần đầu tự lái

Luật, điểm số, thời gian thi phải tra văn bản mới nhất và ghi `nguon`. Không chắc thì để trống và hỏi, không đoán. Không hứa đỗ, không ghi tỉ lệ đỗ.

### A3. Kiểm tra lại toàn web
- [x] Bấm thử mọi link ra ngoài, ghi lại link hỏng.
- [x] Xem các trang chính ở điện thoại 360 và 390, cả nền sáng lẫn nền tối: chữ không tràn, nút tròn không che nút Gửi đăng ký.
- [x] Không gửi thử phiếu thật nếu chủ web chưa bảo.

### A4. Làm phần thi thử lý thuyết, 15 hạng
Chủ web chốt 31/12/2026 dùng ảnh trong TuLuyen_600Cau_BCA.rar, đối chiếu PDF Cục CSGT và đăng khi đủ đáp án, không cần chờ giáo viên.
- [x] 600 câu, gồm 250 mã A1/A và 300 mã B1. Đề bốc lại theo nhóm, chấm ngay trong trang, có đồng hồ từng câu. A5 bỏ lưu lịch sử.
- [x] Đã chuẩn bị dữ liệu kết quả để tích hợp đánh giá theo lớp. Xem src/thi/README.md.
- [ ] Chờ khung chấm của trung tâm và nơi nhận được duyệt mới đồng bộ kết quả.

- [x] **Lấy câu hỏi:** đủ câu hỏi, hình, các lựa chọn, đáp án đúng, câu điểm liệt. Lưu thành một file dữ liệu riêng, ghi rõ nguồn và ngày lấy. Trang nguồn chặn thì dừng lại báo chủ web, không tìm cách vượt. Không lấy từ app hay web ôn thi khác.
- [x] **Dò lại:** đếm đủ số câu, câu nào cũng có đáp án, câu có hình thì hình phải hiện. Thiếu đáp án thì hỏi chủ web, không tự đoán. Đã đối chiếu nét gạch chân theo phê duyệt của chủ web.
- [x] **Tạo đề:** bấm một nút ra đề ngẫu nhiên, có đồng hồ. Đề A1 đến hết 28/2/2027: 25 câu, 19 phút, đúng từ 21 câu, có 1 câu điểm liệt, sai câu đó là trượt.
- [ ] **Kiểm tra lại trước khi bật cấu trúc mới, đã để sẵn thông số A1 và A:** từ 1/3/2027 đề A1, A là 40 câu, 27 phút, đúng từ 36 câu, bỏ câu điểm liệt. Số câu, thời gian, điểm đỗ đặt trong `config.json` để đổi dễ. Trước ngày đó kiểm tra lại bộ câu hỏi có thay đổi không.
- [x] **Chấm bài:** hiện số câu đúng, đỗ hay chưa, câu sai kèm đáp án đúng. Có nút làm lại câu sai và làm đề khác.
- [x] **Ôn riêng:** biển báo, sa hình, câu điểm liệt, câu sai trong bài vừa làm.
- [x] Không bắt đăng nhập, không hỏi số điện thoại. Tên gọi tùy chọn và kết quả chỉ dùng trong lượt thi. Cuối bài có nút Đăng ký xe máy và Vào nhóm Zalo.
- [x] Đặt ở trang mới `/thi-thu-a1/`, thêm vào menu và dẫn từ bài `on-ly-thuyet-a1`, `meo-nho-250-cau-ly-thuyet-a1`. Ghi rõ "Đề luyện tập, không phải đề thi chính thức".
  - Giữ đường dẫn cũ cho toàn bộ 15 hạng, không chuyển trang khi làm đề.
- [x] Bấm dễ trên điện thoại 360. `test.py` đang báo lỗi với trang có ô nhập nằm ngoài phiếu đăng ký, nên dùng nút bấm hoặc sửa phần kiểm tra đó cho trang này.
- [x] A1 chạy ổn rồi mới làm hạng A, sau đó tới ô tô.

### A5. Nhận xét sau mỗi bài thi thử
- [x] Thêm nền đường chân trời cho thanh menu, làm dịu màu nút đăng ký và giữ chỗ cho hàng đáp án.
- [x] Nhận xét trực tiếp từng câu ở nhóm ít câu, ưu tiên phần mất nhiều điểm, cho xem lại và luyện đúng câu sai trong từng phần.
- [x] Dùng Times New Roman, thêm hình minh họa xe 3D và đổi tên hai nút đăng ký học.
- [x] Ghim hàng chọn đáp án và chuyển câu. Trên máy tính, đặt bảng câu bên trái, mở rộng ảnh bên phải và hỗ trợ cả hai dãy phím số 1–4.
- [x] Chọn hạng, nhập tên gọi nếu muốn rồi bấm Bắt đầu làm bài mới tính giờ.
- [x] Ghi nhận trong lượt làm bài đáp án đầu, cuối và số lần đổi. Nhắc khi đổi đúng thành sai từ hai câu.
- [x] Nhắc câu điểm liệt trước, nhận xét theo nhóm từ 5 câu đã trả lời, chỉ ra câu chậm và chúc mừng khi đúng hết.
- [x] Đặt bài giới thiệu lớp GPLX online cố định dưới nhận xét, kèm lịch và hai nhóm Zalo.
- [x] Không lưu lịch sử hoặc gửi bài. Đã cập nhật Quyền riêng tư. Giữ chỗ cho khung đánh giá theo lớp.
- [x] Kiểm tra bộ đề, thời gian, đổi đáp án, tải lại và mất mạng giữa bài.
- [ ] Rà lại cấu trúc mới trước 01/03/2027 theo A4, chưa tự bật.

### A5. Thi thử cá nhân hóa: phần còn thiếu, làm nối vào A4
Chủ web yêu cầu ngày 31/12/2026: mỗi lần làm xong một đề, học viên thấy mình yếu phần nào, nên học gì tiếp, rồi được mời vào lớp online. Làm trên bộ câu hỏi và trang của A4, không làm bản thứ hai.

**Codex báo đã làm trên máy riêng** (theo ảnh chủ web gửi 0h25 ngày 31/12/2026, chưa có trên GitHub nên chưa ai dò lại). Không làm lại các phần này, đẩy lên nhánh riêng rồi đánh dấu ở A4:
- Đối chiếu đủ 600 đáp án với tài liệu Cục CSGT. Khi đẩy lên, ghi rõ cách đã dò 5 câu mà bản kiểm tra trên GitHub chưa đọc ra: 93, 174, 263, 283, 509.
- Ra đề đúng số câu từng nhóm cho 15 hạng, không trùng câu, sai câu điểm liệt là trượt.
- Làm bài, quay lại câu cũ, hết giờ, xem đáp án, làm lại câu sai, trên màn hình 320 đến 1.280.
- Nhận xét tách khỏi điểm đỗ, trượt: nhóm hay sai, câu làm chậm, gợi ý ôn lại, dựa trên bài vừa làm và lịch sử trên máy. Câu bỏ trống không tính là yếu. Mốc nhanh chậm là mốc tham khảo, chỉnh được.
- Để sẵn chỗ nối với khung đánh giá của lớp, chưa gửi dữ liệu đi đâu.

**Còn phải làm:**
- [ ] **1. Đổi đáp án.** Với từng câu, ghi đáp án chọn đầu tiên, đáp án cuối và số lần đổi. Trang kết quả nói rõ câu nào đổi đúng thành sai, sai thành đúng, sai thành sai khác. Đổi đúng thành sai từ 2 câu trong một đề thì nhắc: "Bạn hay phân vân, chỉ đổi khi thấy rõ mình đọc nhầm."
- [ ] **2. Rà lại nhận xét đang có.** Cần đủ bài mới kết luận: chưa làm đủ 5 câu của một phần thì nói "chưa đủ bài để nhận xét", vì phần văn hóa và kỹ thuật của đề A1 mỗi đề chỉ có 1 câu. Sai câu điểm liệt luôn nhắc đầu tiên. Câu chữ nhẹ nhàng, không đoán tỉ lệ đỗ, không hứa đỗ.
- [ ] **3. Mời vào lớp online.** Đặt ngay dưới nhận xét và nói đúng phần đang yếu, ví dụ: "Bạn hay nhầm sa hình. Lớp lý thuyết online của Xuân Thủy học 20h tối thứ Ba, mời bạn vào học cùng." Hạng ô tô thì là 20h tối thứ Tư. Nút chính mở `hoconline`, nút phụ vào `nhomxemay` hoặc `nhomoto` trong `config.json`. Không che kết quả, không bắt bấm mới được xem điểm.
- [ ] **4. Cách lưu và quyền riêng tư (CHỜ CHỦ WEB CHỐT, chưa chốt thì chưa làm việc 5).** Dòng "Kết quả chỉ lưu trên máy khách" ở A4 không khớp với việc 5. Đề xuất: không hỏi tên, số điện thoại, không đăng nhập; lần đầu hỏi "Gửi kết quả ẩn danh để trung tâm soạn bài sát hơn?" với hai nút Đồng ý và Chỉ lưu trên máy tôi. Chọn nút nào cũng làm bài và xem nhận xét như nhau. Sửa trang Quyền riêng tư cùng lần đăng, nhất là câu "Trung tâm không theo dõi từng người".
- [ ] **5. Gửi kết quả về kho và chấm lại.** Chấm trên máy học viên trước để có kết quả liền, rồi mới gửi. Gửi lỗi thì học viên vẫn xem bình thường.
  - Kho là bảng tính Google riêng và Apps Script riêng, tách khỏi phiếu đăng ký để bên này lỗi không làm hỏng bên kia. Link đặt trong `config.json`, tên `nhan_ket_qua`. Chủ web tạo bảng và bấm Triển khai, máy không tự làm.
  - Mỗi bài một dòng: lúc nộp, mã bài, mã máy ngẫu nhiên, hạng, phiên bản bộ câu hỏi, điểm, đỗ hay chưa, tổng thời gian, kết quả từng phần, chi tiết từng câu (số giây, đáp án đầu, đáp án cuối, số lần đổi).
  - Kho tự chấm lại từ đáp án gốc, không tin điểm máy khách gửi lên. Trùng mã bài thì chỉ ghi một lần. Giới hạn số bài mỗi phút.
  - Thêm một trang tổng hợp cho giáo viên: phần nào, câu nào nhiều người sai hoặc làm lâu, để chọn nội dung dạy buổi tới.
  - Xóa chi tiết từng câu sau 6 tháng, giữ số tổng hợp.
- [ ] **6. Đề mới từ 1/3/2027.** Số câu, thời gian, điểm đỗ và tỉ lệ từng phần đặt trong `config.json`. Chưa thấy công bố tỉ lệ từng phần của đề 40 câu, có văn bản rồi mới điền, không đoán.
- [ ] **7. Thử trước khi đăng.** Mất mạng giữa bài, tắt trang mở lại, đổi đáp án nhiều lần, từ chối gửi dữ liệu. Soạn vài bài mẫu biết trước kết quả để dò phần nhận xét. Bài gửi thử ghi rõ là thử nghiệm rồi nhắc chủ web xóa. Nhờ giáo viên đọc lại nhận xét và lời mời.

Việc 1 đến 3 chạy hẳn trên máy khách nên đăng được trước. Việc 4 và 5 làm sau.

---

## B. Codex làm khi chủ web trả lời hoặc gửi thông tin
- [ ] **Thêm 2 số điện thoại** 0948 916 897 và 0967 235 066 vào trang Liên hệ. Hỏi chủ web trước. Khi Zalo chưa duyệt xong thì chỉ thêm ở trang Liên hệ, chưa đụng chân trang.
- [x] **Đếm lượt xem:** 31/12/2026 đã thay `cloudflare_token` trong `config.json` bằng mã của `xuanthuygplx.vn`. Mã này chỉ đếm cho tên miền .vn.
- [ ] **Địa chỉ có www:** Firebase > dự án `xuanthuy-gplx` > Hosting > trang `xuanthuygplx` > thêm `www.xuanthuygplx.vn`, chọn chuyển sang `xuanthuygplx.vn`. Thêm dòng Firebase đưa ra vào DNS ở P.A Việt Nam. Không xóa dòng A và TXT đang có.
- [ ] **Zalo OA:** duyệt xong thì hỏi chủ web có đưa link OA lên web không. Zalo tư vấn vẫn là 0986 106 999 cho đến khi chủ web đổi.
- [ ] **Quảng cáo xe đưa đón:** dẫn về trang `/dua-don/` đang có. Hỏi chủ web chuyến xe đón đi làm hồ sơ có miễn phí không, trả lời rồi mới ghi lên trang. Hiện web chỉ ghi miễn phí cho xe đưa đón ngày thi.
- [ ] **Chatbot, khung chat Zalo:** đợi OA duyệt xong. Nên đổi nút tròn Zalo sang mở thẳng OA khi đã có người trực OA. Chatbot cài trong OA, xem phí gói trước.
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
