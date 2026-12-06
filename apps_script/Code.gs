// Bound to a Google Sheet. Script Properties required:
//   FORM_PASSCODE — passcode kids type in the form
//   SHEET_TOKEN   — shared secret the weekly GitHub Action uses to read the CSV
// Deploy: Deploy > New deployment > Web app, Execute as: Me, Who has access: Anyone.

const HEADER = ["timestamp", "username", "plw"];

function sheet_() {
  const sh = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
  if (sh.getLastRow() === 0) sh.appendRow(HEADER);
  return sh;
}

function doPost(e) {
  const props = PropertiesService.getScriptProperties();
  const p = (e && e.parameter) || {};
  const user = String(p.username || "").trim().replace(/[\r\n,"]/g, "").slice(0, 24);
  const plw = parseInt(p.plw, 10);
  if (p.passcode !== props.getProperty("FORM_PASSCODE")) return out_("bad passcode");
  if (!user || !(plw >= 1 && plw <= 100000)) return out_("bad input");
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    sheet_().appendRow([new Date().toISOString(), user, plw]);
  } finally {
    lock.releaseLock();
  }
  return out_("ok");
}

function doGet(e) {
  const token = PropertiesService.getScriptProperties().getProperty("SHEET_TOKEN");
  if (!token || !e || e.parameter.token !== token) return out_("forbidden");
  const rows = sheet_().getDataRange().getValues();
  const csv = rows.map((r) => r.map((v) => (v instanceof Date ? v.toISOString() : String(v))).join(",")).join("\n");
  return ContentService.createTextOutput(csv).setMimeType(ContentService.MimeType.CSV);
}

function out_(s) {
  return ContentService.createTextOutput(s);
}
