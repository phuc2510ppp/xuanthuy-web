# Hướng dẫn cho Codex, Claude và người sửa web GPLX Xuân Thủy

Đọc hết file này trước khi sửa. Trả lời chủ web bằng tiếng Việt, ngắn, dễ hiểu, không dùng từ kỹ thuật.

## Web này là gì
Web thông tin và tuyển sinh của trung tâm GPLX Xuân Thủy (Phủ Lý, Ninh Bình). Mục đích: khách tìm trên Google hoặc hỏi AI thì ra trung tâm, rồi nhắn Zalo hoặc điền phiếu đăng ký.

- Web tĩnh, dựng bằng Python, không có máy chủ riêng, không có cơ sở dữ liệu.
- Đẩy lên nhánh `main` thì GitHub tự dựng và đưa lên Firebase, khoảng một phút.

| Địa chỉ | Là gì |
|---|---|
| https://xuanthuygplx.vn | Tên miền chính, chạy từ 30/12/2026 |
| https://xuanthuygplx.web.app | Cùng nội dung, dùng để kiểm tra |
| https://xuanthuy-gplx.web.app | Địa chỉ cũ, tự chuyển (301) sang tên miền chính. Giữ chuyển hướng này lâu dài, không xóa |

## Cách sửa, thử và đẩy
```
git pull
# sửa file
python3 build.py        # cần: pip install pillow
python3 test.py         # cần: pip install playwright && playwright install chromium
git add -A && git commit -m "Nói rõ đã sửa gì" && git push
```
- `test.py` phải in `LỖI: []`. Còn lỗi thì không đẩy. Dòng báo không gọi được `cloudflareinsights` thì bỏ qua.
- Đẩy xong: xem tab Actions trên GitHub đã xanh chưa, rồi mở trang thật xem lại cả máy tính và điện thoại.
- Không sửa trong `public/`. Thư mục này do `build.py` tạo ra và bị xóa mỗi lần dựng.
- Chỉ một nơi sửa một lúc. Có thể Claude và Codex cùng làm, nên luôn `git pull` trước. Không `push --force`.

## Sửa gì ở đâu
| Muốn sửa | File |
|---|---|
| Học phí, Zalo, điện thoại, địa chỉ, đơn vị chủ quản, các link | `config.json` |
| Trang chủ, đăng ký, đưa đón, học phí, giới thiệu, liên hệ, đổi bằng, quyền riêng tư, hỏi đáp | `noidung.py` |
| Bài tin tức | `noidung.py` (BAI), `bai_moi.py` (MOI), `bai_trai_nghiem.py` (TN), `bai_tra_cuu.py` (TC), `bai_ha_nam.py` (HN), `bai_2027.py` (S7), `bai_nguoi_moi.py` (NM) |
| Thứ tự bài | `THU_TU` ở cuối `bai_moi.py` |
| Đầu trang, chân trang, menu, tiêu đề Google, sitemap | `build.py` |
| Màu, cỡ chữ, bố cục | `src/base.css` |
| Phiếu đăng ký chạy thế nào, hỏi nhanh, ô soạn tin Zalo | `src/app.js` |
| Ảnh | `src/anh` |
| Chuyển hướng, hai chỗ chứa web | `firebase.json` |
| **Việc đang dở, cần làm tiếp** | `VIEC-CAN-LAM.md` |
| Thi thử cá nhân hóa, gợi ý phần cần học | `VIEC-CAN-LAM.md` mục A5 |
| Bài còn phải viết, việc hằng tháng | `DANH-SACH-BAI.md` |

Trong nội dung có các chỗ thay tự động, giữ nguyên dấu ngoặc: `{r}` là đường về thư mục gốc, `{A1} {A} {B} {C1}` là học phí, `{zalo} {tel}` là liên hệ, `{nophoso} {formoto} {tapxe} {hoconline} {nhaphoc} {webcu}` là link trong `config.json`. Học phí luôn lấy từ `config.json`, không gõ tay vào bài.

## Thêm bài mới
1. Chép một mục `dict(...)` trong `bai_trai_nghiem.py`, đổi `url` (không dấu, không trùng), `muc`, `ngay`, `ten`, `tom`, `lead`, `than`, `noi`, `nguon`.
2. Thêm `url` vào `THU_TU`, đánh dấu bài đã đăng trong `DANH-SACH-BAI.md`.
3. Đổi `cap_nhat` trong `config.json` khi sửa các trang chính.

Cách viết:
- Trả lời thẳng ngay câu đầu. Câu ngắn, chữ đời thường, người ít học cũng hiểu.
- Quy định, mức phạt, lịch thi phải tra nguồn chính thức mới nhất và ghi trong `nguon`. Không chắc thì không viết.
- Không chép bài, ảnh, câu chữ của trang khác. Không bịa đánh giá, số liệu, tỉ lệ đỗ. Không hứa đỗ.
- Lịch thi đăng đủ như thông báo gốc, không tự lọc bớt.
- Trang chính gọi nơi này là "Phủ Lý, Ninh Bình". Bài tin tức được dùng "Phủ Lý, Hà Nam" trong tên bài vì khách hay tìm như vậy (chủ web chốt 2/1/2027), trong bài nói rõ nay thuộc Ninh Bình.
- Tạm không viết bài ngoài chuyện học và thi bằng lái, như mức phạt, tin giao thông chung (chủ web chốt 2/1/2027).
- Chọn bài theo câu học viên hay gõ khi chuẩn bị đi thi: thi ở đâu, bao nhiêu tiền, lịch thi, trung tâm nào. Mỗi câu hỏi một bài, có bài gần giống thì bổ sung bài cũ.
- Được tự giới thiệu là "trung tâm uy tín tại Hà Nam", không dùng chữ "nhất", "số 1".

- Cuối mọi bài tự có phần "Bạn có ý định thi bằng lái xe?" (mỗi câu hỏi một dòng) rồi "Hãy đến với GPLX Xuân Thủy". Sửa ở `HOI_CUOI` và `MOI_DEN` trong `build.py`, không gõ lại trong từng bài.

## Bài tra cứu (phạt nguội, bằng lái, nộp phạt)
Chỉ hướng dẫn và gắn link sang trang chính thức đuôi `.gov.vn`. Không nhúng trang nhà nước, không làm ô nhập biển số hay số bằng trên web này.

## Phiếu đăng ký
- Hai trang: `/dang-ky-xe-may/` và `/dang-ky-o-to/`. Hai đường dẫn này đã gửi khách, không đổi.
- Khách bấm gửi thì `src/app.js` gửi tới link `nhan_dang_ky` trong `config.json`. Link đó là Apps Script gắn với bảng tính của trung tâm, ghi một dòng và gửi thư báo.
- Mã Apps Script để tham khảo ở `cong-cu/nhan-dang-ky.gs`. Sửa file này không làm bản đang chạy đổi theo: phải dán vào Apps Script rồi Triển khai > Quản lý các lần triển khai > sửa > Phiên bản mới, để link giữ nguyên.
- Thêm hoặc đổi hạng bằng thì sửa cả phiếu trong `noidung.py` lẫn `HANG` trong Apps Script, không khớp là bị từ chối.
- Gửi thử thì ghi tên "THỬ NGHIỆM - xóa dòng này", rồi nhắc chủ web xóa. Không gửi thử nhiều lần.
- Đổi thông tin thu của khách thì sửa luôn trang Quyền riêng tư.

## Quy trình đã chốt (thông báo của trung tâm, 30/12/2026)
- Mặc định: điền phiếu online, nhắn Zalo OA để được thêm vào nhóm lớp, học lý thuyết online (xe máy 20h thứ Ba, ô tô 20h thứ Tư), xe máy đến 16h00–16h30 Chủ nhật để khám, chụp ảnh, tập xe chip, khoảng 2 tuần sau có lịch thi.
- Ngày thi có xe đưa đón học viên ra sân thi miễn phí.
- Xe đón theo nhóm đi làm hồ sơ là **tùy chọn riêng**, không viết như bước bắt buộc.

- Học viên không phải bồi dưỡng thầy, không góp tiền xăng. Bận thì dời lịch được. Có dạy người chưa biết đi xe máy. Bổ túc tay lái tính theo buổi (chủ web trả lời 2/1/2027).
- Bảo lưu có quy trình riêng, chủ web chưa rõ: **chưa viết lên web**. Không viết bài riêng về học phí ô tô gồm những gì, khách cần thì nhắn Zalo.
- **Mọi** link Zalo trên web dẫn về Zalo OA (`{zalo}`), kể cả vào lớp lý thuyết: khách nhắn OA, trung tâm thêm vào nhóm lớp. Không đặt link Zalo cá nhân hay link nhóm lên web (chủ web chốt 2/1/2027).

## Giao diện đã chốt
- Màu theo logo: xanh da trời, tím than, xanh lá. Không dùng tông đỏ, vàng chói.
- Giữ vệt sáng thỉnh thoảng lướt qua nút và nền.
- Đầu trang: logo, điện thoại, địa chỉ; bên dưới là menu có hai nút Đăng ký xe máy, Đăng ký ô tô luôn nhìn thấy.
- Trang chủ: ảnh lớn, rồi tới phiếu đăng ký ngay bên dưới, rồi ba ô xe máy, ô tô, đổi bằng. Đăng ký phải dễ thấy, không giấu sâu.
- Nút Zalo, gọi, hỏi nhanh là nút tròn nhỏ ở góc phải, không làm thanh to che màn hình.
- Ảnh thật của trung tâm không chỉnh sửa, chỉ nén nhỏ. Ảnh dựng 3D phải ghi "hình minh họa".
- Ảnh `ten.webp` rộng khoảng 1200, `ten-nho.webp` rộng 640.
- Phải đẹp trên điện thoại rộng 360, cả nền sáng và nền tối.

## Kế hoạch phát triển kênh YouTube
Xây dựng kênh YouTube riêng của Trung tâm GPLX Xuân Thủy. Dùng video thực tế để giới thiệu trung tâm và hướng dẫn học viên trước khi đến sân tập.

Khi có kênh chính thức, thêm đường dẫn vào `config.json`, đặt liên kết ở chân trang và gắn video phù hợp với từng bài hướng dẫn. Phần mô tả video dẫn về đúng trang đăng ký trên web. Xem các việc cần làm trong `DANH-SACH-BAI.md`.

## Không được làm
1. **Không đưa lên web hay repo:** mã số thuế, mã hộ kinh doanh, số căn cước, giấy tờ, thông tin học viên, doanh thu, chuyện nội bộ. Repo này công khai, ai cũng đọc được.
2. **Không ghi key, mật khẩu, token vào file, nhật ký hay khung chat.** Key Firebase nằm trong GitHub Secrets tên `FIREBASE_KEY`, máy tự dùng, không cần xem hay xin. Không in nó ra trong workflow.
3. **Không đẩy vào dự án Firebase `gplx-xuanthuy`.** Đó là web riêng của trung tâm. Dự án của web này là `xuanthuy-gplx`, tên gần giống nhau, đọc kỹ. Không gỡ bước chặn trong workflow.
4. Không sửa web cũ, app hồ sơ hay lớp học online của trung tâm. Web này chỉ dẫn link sang.
5. Không hỏi số căn cước trong phiếu, không lưu thông tin khách ở chỗ khác ngoài bảng tính của trung tâm.
6. Không ghi số tiền đổi bằng và chuyển nơi thi: để "Liên hệ".
7. Không thêm đặt hàng, thu tiền online khi chủ web chưa quyết, vì có thể phải làm thủ tục với Bộ Công Thương.
8. Giữ câu "Đây không phải trang của cơ quan nhà nước" ở chân trang.
9. Không xóa dòng A và TXT của tên miền ở P.A Việt Nam.

Đổi học phí, ưu đãi, đường dẫn trang, tên miền hoặc xóa trang: hỏi chủ web trước.
