// Not secret: a spreadsheet ID by itself does not grant access - Google
// Sheets permissions still apply. Used here only to build the "open sheet"
// links at the bottom of the page.
const SPREADSHEET_ID = "109r5fgoYJkpaE_tPGugGUEIKFOOjvWqgaYv98cM4mGI";
const DASHBOARD_GID = "1711152989";

const el = (id) => document.getElementById(id);

function setLinks() {
  el("link-sheet").href = `https://docs.google.com/spreadsheets/d/${SPREADSHEET_ID}/edit`;
  el("link-sheet-dashboard").href =
    `https://docs.google.com/spreadsheets/d/${SPREADSHEET_ID}/edit#gid=${DASHBOARD_GID}`;
}

function fillTable(tableId, rows, columns) {
  const tbody = document.querySelector(`#${tableId} tbody`);
  tbody.innerHTML = "";
  if (!rows.length) {
    const tr = document.createElement("tr");
    const td = document.createElement("td");
    td.colSpan = columns.length;
    td.textContent = "Tiada data.";
    tr.appendChild(td);
    tbody.appendChild(tr);
    return;
  }
  for (const row of rows) {
    const tr = document.createElement("tr");
    for (const col of columns) {
      const td = document.createElement("td");
      td.textContent = row[col] ?? "";
      tr.appendChild(td);
    }
    tbody.appendChild(tr);
  }
}

function barChart(canvasId, labels, data, color) {
  return new Chart(document.getElementById(canvasId), {
    type: "bar",
    data: {
      labels,
      datasets: [{ label: "Jumlah", data, backgroundColor: color }],
    },
    options: {
      responsive: true,
      plugins: { legend: { display: false } },
      scales: { y: { beginAtZero: true } },
    },
  });
}

function trendChart(canvasId, labels, leadBorang, bocor) {
  return new Chart(document.getElementById(canvasId), {
    type: "line",
    data: {
      labels,
      datasets: [
        { label: "Lead Borang", data: leadBorang, borderColor: "#1f3864", backgroundColor: "#1f3864", tension: 0.2 },
        { label: "Bocor (Borang→Sales)", data: bocor, borderColor: "#cc0000", backgroundColor: "#cc0000", tension: 0.2 },
      ],
    },
    options: { responsive: true, scales: { y: { beginAtZero: true } } },
  });
}

async function main() {
  setLinks();
  try {
    const resp = await fetch("/api/dashboard");
    const data = await resp.json();
    if (!resp.ok) throw new Error(data.error || "Ralat tidak diketahui");

    el("bulan").textContent = data.bulan || "-";
    el("kpi-lead-borang").textContent = data.kpi.leadBorang;
    el("kpi-bocor").textContent = data.kpi.bocor;
    el("kpi-pct-bocor").textContent = data.kpi.pctBocor;
    el("kpi-keyword-baru").textContent = data.kpi.keywordBaru;

    barChart(
      "chart-cawangan",
      data.cawangan.map((r) => r.name),
      data.cawangan.map((r) => r.count),
      "#1f3864"
    );
    barChart(
      "chart-keyword",
      data.keyword.map((r) => r.name),
      data.keyword.map((r) => r.count),
      "#e69138"
    );
    trendChart(
      "chart-trend",
      data.trend.map((r) => r.bulan),
      data.trend.map((r) => r.leadBorang),
      data.trend.map((r) => r.bocor)
    );

    fillTable("table-s1", data.senarai1, ["tarikh", "keyword", "phone", "umur", "cawangan"]);
    fillTable("table-s2", data.senarai2, ["tarikh", "keyword", "phone", "cawangan", "status"]);

    const updated = new Date(data.generatedAt);
    el("status").textContent = `Data dikemaskini: ${updated.toLocaleString("ms-MY")}`;
  } catch (err) {
    el("status").textContent = `Gagal muat data: ${err.message}`;
    el("status").style.color = "#cc0000";
  }
}

main();
