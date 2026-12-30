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

### A4. Làm phần thi thử lý thuyết, hạng A1 trước
Chủ web đã đồng ý làm và chọn nguồn câu hỏi là trang của Cục CSGT: https://csgt.bocongan.gov.vn/index.php/trac-nghiem-gplx/de-thi-a1
Claude chưa đọc được trang này (máy chủ ở nước ngoài bị quá giờ), nên chưa biết trang có đủ hình và đáp án không. Mở từ máy ở Việt Nam để xem.

- [ ] **Lấy câu hỏi:** đủ câu hỏi, hình, các lựa chọn, đáp án đúng, câu điểm liệt. Lưu thành một file dữ liệu riêng, ghi rõ nguồn và ngày lấy. Trang nguồn chặn thì dừng lại báo chủ web, không tìm cách vượt. Không lấy từ app hay web ôn thi khác.
- [ ] **Dò lại:** đếm đủ số câu, câu nào cũng có đáp án, câu có hình thì hình phải hiện. Thiếu đáp án thì hỏi chủ web, không tự đoán. Nhờ giáo viên trung tâm xem lại trước khi đăng.
- [ ] **Tạo đề:** bấm một nút ra đề ngẫu nhiên, có đồng hồ. Đề A1 đến hết 28/2/2027: 25 câu, 19 phút, đúng từ 21 câu, có 1 câu điểm liệt, sai câu đó là trượt.
- [ ] **Để sẵn cho đề mới:** từ 1/3/2027 đề A1, A là 40 câu, 27 phút, đúng từ 36 câu, bỏ câu điểm liệt. Số câu, thời gian, điểm đỗ đặt trong `config.json` để đổi dễ. Trước ngày đó kiểm tra lại bộ câu hỏi có thay đổi không.
- [ ] **Chấm bài:** hiện số câu đúng, đỗ hay chưa, câu sai kèm đáp án đúng. Có nút làm lại câu sai và làm đề khác.
- [ ] **Ôn riêng:** biển báo, sa hình, câu điểm liệt, câu hay sai.
- [ ] Không bắt đăng nhập, không hỏi tên hay số điện thoại. Kết quả chỉ lưu trên máy khách. Cuối bài có nút Đăng ký xe máy và Vào nhóm Zalo.
- [x] Đặt ở trang mới `/thi-thu-a1/`, thêm vào menu và dẫn từ bài `on-ly-thuyet-a1`, `meo-nho-250-cau-ly-thuyet-a1`. Ghi rõ "Đề luyện tập, không phải đề thi chính thức".
  - Menu Ôn thi dẫn tới tài liệu và đường dẫn thi thử của Cục CSGT. Chưa có bộ đề tự chấm trên web trung tâm.
- [ ] Bấm dễ trên điện thoại 360. `test.py` đang báo lỗi với trang có ô nhập nằm ngoài phiếu đăng ký, nên dùng nút bấm hoặc sửa phần kiểm tra đó cho trang này.
- [ ] A1 chạy ổn rồi mới làm hạng A, sau đó tới ô tô.

### A5. Thi thử cá nhân hóa: chỉ ra chỗ yếu, gợi ý phần cần học (làm sau A4)
Chủ web yêu cầu ngày 31/12/2026. Mỗi lần làm xong một đề, học viên thấy mình yếu phần nào, nên học gì tiếp, rồi được mời vào lớp online. Làm tiếp trên bộ câu hỏi và trang `/thi-thu-a1/` của A4, không làm trang hay bộ câu hỏi thứ hai.

**Đã có (xem lúc 0h20 ngày 31/12/2026):**
- Nhánh `kiem-tra/phan-a-3012` đã dò đáp án gạch chân trong tệp PDF 600 câu của Cục CSGT: đọc được 595 câu. Còn 5 câu chưa ra đáp án: 93, 174, 263, 283, 509. Trong đó câu 93 và 509 nằm trong 250 câu xe máy, phải mở PDF xem bằng mắt.
- Chưa thấy tệp câu hỏi, hình hay đề tự chấm nào trên GitHub. Đang làm trên máy riêng thì đẩy lên nhánh riêng trước khi làm A5.

**Cách chạy đã chọn:** chấm bài và phân tích ngay trên máy học viên, nên có kết quả liền, mất mạng vẫn xem được. Sau đó mới gửi một bản về bảng tính của trung tâm, nơi chấm lại bằng đáp án gốc rồi mới ghi. Gửi lỗi thì học viên vẫn xem kết quả bình thường.

- [ ] **1. Gắn phần cho từng câu.** Mỗi câu trong tệp dữ liệu có: số câu gốc, phần, câu điểm liệt hay không, nội dung, hình, các lựa chọn, đáp án. Chia 250 câu xe máy theo [Phụ lục I, công văn 2262/CSGT-P5](https://cdn.thuvienphapluat.vn/phap-luat/2022-2/LVPD/nam-2025/cong-van-2262.pdf): quy tắc giao thông 100, văn hóa và đạo đức 10, kỹ thuật lái 15, biển báo 90, sa hình 35. 20 câu điểm liệt nằm trong 100 câu quy tắc.
- [ ] **2. Ra đề đúng tỉ lệ.** Đề A1, A đến hết 28/2/2027 có 25 câu: 8 quy tắc, 1 điểm liệt, 1 văn hóa, 1 kỹ thuật, 8 biển báo, 6 sa hình. Tỉ lệ này đặt trong `config.json`. Đề 40 câu từ 1/3/2027 chưa thấy công bố tỉ lệ từng phần, có văn bản rồi mới điền, không đoán.
- [ ] **3. Ghi lại cách làm bài.** Với từng câu: số giây xem câu đó (cộng dồn khi quay lại, dừng tính khi chuyển sang ứng dụng khác), đáp án chọn đầu tiên, đáp án cuối, số lần đổi, đúng hay sai. Từ đó biết đổi đúng thành sai, sai thành đúng, hay sai thành sai khác. Bỏ trống tính là sai nhưng ghi riêng.
- [ ] **4. Trang kết quả**, xếp theo thứ tự:
  1. Số câu đúng, đỗ hay chưa, có sai câu điểm liệt không, tổng thời gian.
  2. Từng phần đúng mấy trên mấy câu, làm trung bình bao nhiêu giây.
  3. Một đến hai phần nên học trước, kèm lý do và nút Luyện phần này.
  4. Các câu đã đổi đáp án, đổi xong đúng hay sai.
  5. Các câu sai kèm đáp án đúng.
  6. Lời mời vào lớp online.
- [ ] **5. Cách nhận xét.** Các mốc dưới đây là mức bắt đầu, đặt trong `config.json`, chạy thật rồi chỉnh.

| Dấu hiệu | Nói với học viên |
|---|---|
| Đã làm từ 5 câu của một phần trong 5 đề gần nhất, sai từ 1/4 trở lên | Phần này đang yếu, nên học trước |
| Đúng nhưng lâu gấp đôi mức trung bình của chính mình | Biết nhưng chưa chắc, nên luyện thêm |
| Sai mà làm rất nhanh (dưới 8 giây) | Có thể đọc vội hoặc nhớ nhầm, đọc lại câu hỏi |
| Đổi đúng thành sai từ 2 câu trong một đề | Hay phân vân, chỉ đổi khi thấy rõ mình đọc nhầm |
| Sai câu điểm liệt, dù một câu | Luôn nhắc đầu tiên, vì đi thi sai câu này là trượt (đến hết 28/2/2027) |

  - Chưa đủ 5 câu thì nói "chưa đủ bài để nhận xét", không kết luận. Phần văn hóa và kỹ thuật mỗi đề chỉ có 1 câu nên cần làm vài đề.
  - Câu chữ nhẹ nhàng, không chê, không đoán tỉ lệ đỗ, không hứa đỗ.
- [ ] **6. Hai kiểu đề.** "Thi thử" luôn ngẫu nhiên đúng tỉ lệ đề thật để điểm có ý nghĩa. "Luyện phần yếu" lấy khoảng một nửa từ phần yếu, còn lại là câu từng sai và câu chưa gặp.
- [ ] **7. Mời vào lớp online.** Đặt ngay dưới nhận xét và nói đúng phần đang yếu, ví dụ: "Bạn hay nhầm sa hình. Lớp lý thuyết online của Xuân Thủy học 20h tối thứ Ba, mời bạn vào học cùng." Nút chính mở `hoconline`, nút phụ vào `nhomxemay` trong `config.json`. Không hiện đè lên kết quả, không bắt bấm mới được xem điểm.
- [ ] **8. Nơi nhận kết quả.** Bảng tính Google riêng và Apps Script riêng, tách khỏi phiếu đăng ký để bên này lỗi không làm hỏng bên kia. Link đặt trong `config.json`, tên `nhan_ket_qua`. Chủ web tạo bảng và bấm Triển khai, máy không tự làm.
  - Mỗi bài một dòng: lúc nộp, mã bài, mã máy ngẫu nhiên, hạng, kiểu đề, phiên bản bộ câu hỏi, điểm, đỗ hay chưa, tổng thời gian, kết quả từng phần, chi tiết từng câu.
  - Nơi nhận tự chấm lại từ các đáp án đã chọn, không tin điểm máy khách gửi lên. Trùng mã bài thì chỉ ghi một lần. Giới hạn số bài mỗi phút.
  - Thêm một trang tổng hợp cho giáo viên: phần nào và câu nào nhiều người sai, câu nào làm lâu nhất, để chọn nội dung dạy buổi tới.
  - Xóa chi tiết từng câu sau 6 tháng, giữ số tổng hợp.
- [ ] **9. Quyền riêng tư (CHỜ CHỦ WEB CHỐT, chưa chốt thì chưa làm việc 8).** Dòng "Kết quả chỉ lưu trên máy khách" ở A4 không còn khớp khi có việc 8. Đề xuất: không hỏi tên, số điện thoại, không đăng nhập; lần đầu hỏi "Gửi kết quả ẩn danh để trung tâm soạn bài sát hơn?" với hai nút Đồng ý và Chỉ lưu trên máy tôi. Chọn nút nào cũng làm bài và xem nhận xét như nhau. Sửa trang Quyền riêng tư cùng lần đăng, nhất là câu "Trung tâm không theo dõi từng người".
- [ ] **10. Thử trước khi đăng.** Thử điện thoại rộng 360, nền sáng và tối, mất mạng giữa bài, tắt trang mở lại, đổi đáp án nhiều lần. Soạn sẵn vài bài mẫu biết trước kết quả để dò phần nhận xét. Bài gửi thử ghi rõ là thử nghiệm rồi nhắc chủ web xóa. Nhờ giáo viên đọc lại nhận xét và lời mời.

Thứ tự: xong A4, rồi việc 1 đến 7 (chạy hẳn trên máy khách, đăng được ngay), sau đó mới tới 8 và 9. Xe máy chạy ổn rồi mới làm ô tô.

---

## B. Codex làm khi chủ web trả lời hoặc gửi thông tin
- [ ] **Thêm 2 số điện thoại** 0948 916 897 và 0967 235 066 vào trang Liên hệ. Hỏi chủ web trước. Khi Zalo chưa duyệt xong thì chỉ thêm ở trang Liên hệ, chưa đụng chân trang.
- [ ] **Đếm lượt xem:** chủ web vào Cloudflare Web Analytics thêm `xuanthuygplx.vn` rồi gửi đoạn mã. Thay `cloudflare_token` trong `config.json`. Mã đang dùng là của địa chỉ cũ.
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
