// Nhận đăng ký từ web xuanthuygplx.vn, ghi vào bảng tính này và báo qua Gmail.
// Cách dùng: dán toàn bộ vào Tiện ích mở rộng > Apps Script, rồi Triển khai > Ứng dụng web.
var TEN_TRANG = 'Đăng ký web';
var COT = ['Lúc gửi', 'Loại', 'Họ tên', 'Số điện thoại', 'Hạng muốn học', 'Khu vực', 'Số người', 'Ngày muốn đi', 'Ghi chú', 'Đã gọi'];
var HANG = ['A1', 'A', 'B số tự động', 'B số sàn', 'C1', 'Chưa rõ, cần tư vấn'];

function doPost(e) {
  var khoa = LockService.getScriptLock();
  try {
    var d = JSON.parse(e.postData.contents);
    if (d.web) return tra(true);                         // ô bẫy: chỉ máy tự động mới điền
    var ten = chu(d.ten, 60), sdt = String(d.sdt || '').replace(/[\s.\-]/g, '').replace(/^\+?84/, '0');
    if (ten.length < 2) return tra(false, 'Bạn ghi giúp họ tên.');
    if (!/^0\d{9}$/.test(sdt)) return tra(false, 'Số điện thoại cần đủ 10 số.');
    if (HANG.indexOf(d.hang) < 0) return tra(false, 'Bạn chọn giúp hạng muốn học.');
    if (d.dongy !== true) return tra(false, 'Bạn tích giúp ô đồng ý để trung tâm gọi lại.');
    var nho = CacheService.getScriptCache();
    if (nho.get(sdt + d.hang)) return tra(true);         // bấm gửi hai lần thì chỉ ghi một dòng
    khoa.waitLock(10000);
    var dem = Number(nho.get('dem') || 0);
    if (dem >= 60) return tra(false, 'Đang có nhiều người gửi, bạn nhắn Zalo giúp.');
    var loai = /^A/.test(d.hang) ? 'Xe máy' : /^[BC]/.test(d.hang) && d.hang.indexOf('Chưa') < 0 ? 'Ô tô' : 'Tư vấn';
    var dong = [new Date(), loai, ten, "'" + sdt, d.hang, chu(d.khuvuc, 60), chu(d.songuoi, 20), chu(d.ngay, 40), chu(d.ghichu, 300), ''];
    trang().appendRow(dong);
    nho.put('dem', String(dem + 1), 600);
    nho.put(sdt + d.hang, '1', 600);
    try {
      MailApp.sendEmail(Session.getEffectiveUser().getEmail(), 'Đăng ký mới từ web: ' + loai,
        ten + '\n' + sdt + '\nHạng: ' + d.hang + '\nKhu vực: ' + chu(d.khuvuc, 60) + '\nSố người: ' + chu(d.songuoi, 20) + '\nNgày muốn đi: ' + chu(d.ngay, 40) + '\nGhi chú: ' + chu(d.ghichu, 300));
    } catch (loi) {}                                     // hết lượt thư thì bảng vẫn có dữ liệu
    return tra(true);
  } catch (loi) {
    return tra(false, 'Chưa gửi được, bạn nhắn Zalo giúp.');
  } finally {
    try { khoa.releaseLock(); } catch (loi) {}
  }
}

function doGet() { return tra(true, 'Đang chạy'); }

function trang() {
  var b = SpreadsheetApp.getActiveSpreadsheet(), t = b.getSheetByName(TEN_TRANG);
  if (!t) { t = b.insertSheet(TEN_TRANG); t.appendRow(COT); t.setFrozenRows(1); }
  return t;
}
// Cắt ngắn, bỏ xuống dòng, chặn ô bị hiểu thành công thức
function chu(x, dai) {
  var s = String(x == null ? '' : x).replace(/\s+/g, ' ').trim().slice(0, dai);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}
function tra(ok, loi) {
  return ContentService.createTextOutput(JSON.stringify({ ok: ok, loi: loi || '' })).setMimeType(ContentService.MimeType.JSON);
}
// Bấm Chạy hàm này một lần để cấp quyền
function chayThu() { trang(); Logger.log('Còn gửi được ' + MailApp.getRemainingDailyQuota() + ' thư hôm nay'); }
