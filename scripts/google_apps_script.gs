/**
 * Google Apps Script — Server lưu tiến độ & bài học trễ hạn cho TDN Math App
 * Cách cài đặt:
 * 1. Tạo 1 Google Sheet mới (ví dụ: "TDN Math - Tien Do Be").
 * 2. Vào menu Tiện ích mở rộng (Extensions) -> Apps Script.
 * 3. Xóa code mặc định, dán toàn bộ code này vào và bấm Lưu (Ctrl+S / Cmd+S).
 * 4. Bấm Triển khai (Deploy) -> Tùy chọn triển khai mới (New deployment).
 *    - Loại: Ứng dụng web (Web app)
 *    - Thực thi với tư cách: Tôi (Me)
 *    - Ai có quyền truy cập: Bất kỳ ai (Anyone)
 * 5. Copy đường link Web app (https://script.google.com/macros/s/.../exec) dán vào App!
 */

function getOrCreateSheet(ss, name, headers) {
  let sheet = ss.getSheetByName(name);
  if (!sheet) {
    sheet = ss.insertSheet(name);
    sheet.appendRow(headers);
    sheet.getRange(1, 1, 1, headers.length).setFontWeight('bold').setBackground('#e0f2fe');
  }
  return sheet;
}

function doGet(e) {
  const studentId = (e && e.parameter && e.parameter.studentId) ? e.parameter.studentId : 'puchi-g4';
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sheet = getOrCreateSheet(ss, 'Progress', [
    'StudentID', 'UpdatedAt', 'CompletedSessions', 'ExpectedSessions',
    'OverdueLessons', 'AccuracyPct', 'StateJSON'
  ]);

  const data = sheet.getDataRange().getValues();
  for (let i = 1; i < data.length; i++) {
    if (String(data[i][0]) === String(studentId)) {
      return ContentService.createTextOutput(JSON.stringify({
        ok: true,
        found: true,
        studentId: studentId,
        updatedAt: data[i][1],
        state: JSON.parse(data[i][6] || '{}')
      })).setMimeType(ContentService.MimeType.JSON);
    }
  }

  return ContentService.createTextOutput(JSON.stringify({
    ok: true,
    found: false,
    studentId: studentId
  })).setMimeType(ContentService.MimeType.JSON);
}

function doPost(e) {
  try {
    const payload = JSON.parse(e.postData.contents);
    const studentId = payload.studentId || 'puchi-g4';
    const state = payload.state || {};
    const stats = payload.stats || {};
    const now = new Date().toLocaleString('vi-VN', { timeZone: 'Asia/Ho_Chi_Minh' });

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const progSheet = getOrCreateSheet(ss, 'Progress', [
      'StudentID', 'UpdatedAt', 'CompletedSessions', 'ExpectedSessions',
      'OverdueLessons', 'AccuracyPct', 'StateJSON'
    ]);

    const rows = progSheet.getDataRange().getValues();
    let rowIdx = -1;
    for (let i = 1; i < rows.length; i++) {
      if (String(rows[i][0]) === String(studentId)) {
        rowIdx = i + 1;
        break;
      }
    }

    const rowValues = [
      studentId,
      now,
      stats.completedSessions || 0,
      stats.expectedSessions || 0,
      stats.overdueCount || 0,
      (stats.accuracyPct || 0) + '%',
      JSON.stringify(state)
    ];

    if (rowIdx > 0) {
      progSheet.getRange(rowIdx, 1, 1, rowValues.length).setValues([rowValues]);
    } else {
      progSheet.appendRow(rowValues);
    }

    // Nếu có buổi học mới hoàn thành, ghi thêm 1 dòng vào tab History
    if (payload.newSession) {
      const histSheet = getOrCreateSheet(ss, 'History', [
        'StudentID', 'Date', 'Score', 'AccuracyPct', 'OverdueAtTime', 'Adjustments'
      ]);
      const s = payload.newSession;
      histSheet.appendRow([
        studentId,
        s.date || now,
        s.score || '',
        (s.pct || 0) + '%',
        stats.overdueCount || 0,
        (s.adjustments || []).join(' | ')
      ]);
    }

    return ContentService.createTextOutput(JSON.stringify({
      ok: true,
      savedAt: now,
      overdueCount: stats.overdueCount || 0
    })).setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({
      ok: false,
      error: String(err)
    })).setMimeType(ContentService.MimeType.JSON);
  }
}
