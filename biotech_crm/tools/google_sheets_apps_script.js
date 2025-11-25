const API_BASE = "https://your-ngrok-url.ngrok.io"; // replace with your public API URL

function createBiospecimenFromRow() {
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  const row = sheet.getActiveRange().getRow();
  const values = sheet.getRange(row, 1, 1, 6).getValues()[0];

  const payload = {
    lot_number: values[0],
    product_type: values[1],
    disease_state: values[2],
    volume_ml: Number(values[3]),
    status: values[4] || "available",
    account_id: values[5] || null,
  };

  const options = {
    method: "post",
    contentType: "application/json",
    payload: JSON.stringify(payload),
  };

  const url = API_BASE + "/biospecimens/";
  const response = UrlFetchApp.fetch(url, options);
  const result = JSON.parse(response.getContentText());
  sheet.getRange(row, 7).setValue(result.id);
}

function fetchBiospecimensToSheet() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  const sheet =
    ss.getSheetByName("Inventory") || ss.insertSheet("Inventory");
  const url = API_BASE + "/biospecimens/";
  const response = UrlFetchApp.fetch(url);
  const data = JSON.parse(response.getContentText());

  sheet.clear();
  sheet.appendRow([
    "id",
    "lot_number",
    "product_type",
    "disease_state",
    "volume_ml",
    "status",
    "account_id",
  ]);

  data.forEach(function (b) {
    sheet.appendRow([
      b.id,
      b.lot_number,
      b.product_type,
      b.disease_state,
      b.volume_ml,
      b.status,
      b.account_id || "",
    ]);
  });
}

function onOpen() {
  const ui = SpreadsheetApp.getUi();
  ui.createMenu("Biotech CRM")
    .addItem("Create biospecimen from row", "createBiospecimenFromRow")
    .addItem("Fetch biospecimen inventory", "fetchBiospecimensToSheet")
    .addToUi();
}
