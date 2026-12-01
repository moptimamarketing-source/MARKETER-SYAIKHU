import { getValuesBatch } from "../_lib/google.js";
import { maskPhone } from "../_lib/mask.js";

function findTitleRow(rows, title) {
  return rows.findIndex((r) => (r[0] || "").toString().trim() === title);
}

// A "section" in the DASHBOARD tab is: title row, header row, then data
// rows until the first row with an empty first cell.
function parseSection(rows, titleRow) {
  const out = [];
  if (titleRow < 0) return out;
  let i = titleRow + 2;
  while (i < rows.length) {
    const row = rows[i] || [];
    if (!row[0]) break;
    out.push(row);
    i++;
  }
  return out;
}

export async function onRequestGet(context) {
  const { env } = context;
  try {
    const [dash, senarai1, senarai2] = await getValuesBatch(env, [
      "'DASHBOARD'!A1:E100",
      "'SEMAKAN LEAD'!A16:K250",
      "'SEMAKAN LEAD'!M17:R400",
    ]);

    const bulanRow = dash.find((r) => (r[0] || "").includes("Bulan dipaparkan"));
    const bulan = bulanRow ? bulanRow[1] : "";

    const kpiHeaderIdx = dash.findIndex((r) => r[0] === "Lead Borang");
    const kpiRow = kpiHeaderIdx >= 0 ? dash[kpiHeaderIdx + 1] || [] : [];
    const kpi = {
      leadBorang: Number(kpiRow[0]) || 0,
      bocor: Number(kpiRow[1]) || 0,
      pctBocor: kpiRow[2] || "0%",
      keywordBaru: Number(kpiRow[3]) || 0,
    };

    const cawangan = parseSection(
      dash,
      findTitleRow(dash, "LEAD IKUT CAWANGAN (bulan dipilih)")
    ).map((r) => ({ name: r[0], count: Number(r[1]) || 0 }));

    const keyword = parseSection(
      dash,
      findTitleRow(dash, "LEAD IKUT KEYWORD (bulan dipilih)")
    ).map((r) => ({ name: r[0], count: Number(r[1]) || 0 }));

    const trend = parseSection(
      dash,
      findTitleRow(dash, "TREND BULANAN (tambah baris bila ada bulan baru)")
    ).map((r) => ({
      bulan: r[0],
      leadBorang: Number(r[2]) || 0,
      bocor: Number(r[3]) || 0,
      keywordBaru: Number(r[4]) || 0,
    }));

    // Senarai 1 range starts at the title row (A16), header at A17, data A18+
    const s1 = senarai1
      .slice(2)
      .filter((r) => r[0] && r[0] !== "Tiada")
      .map((r) => ({
        tarikh: r[0],
        keyword: r[1],
        phone: maskPhone(r[2]),
        umur: r[3],
        cawangan: r[5],
      }));

    // Senarai 2 range starts at M17 (title), header M18, data M19+
    const s2 = senarai2
      .slice(2)
      .filter((r) => r[0] && r[0] !== "Tiada")
      .map((r) => ({
        tarikh: r[0],
        keyword: r[1],
        phone: maskPhone(r[2]),
        cawangan: r[3],
        status: r[4],
      }));

    return new Response(
      JSON.stringify({
        bulan,
        kpi,
        cawangan,
        keyword,
        trend,
        senarai1: s1,
        senarai2: s2,
        generatedAt: new Date().toISOString(),
      }),
      {
        headers: {
          "Content-Type": "application/json; charset=utf-8",
          "Cache-Control": "no-store",
        },
      }
    );
  } catch (err) {
    return new Response(
      JSON.stringify({ error: String((err && err.message) || err) }),
      { status: 500, headers: { "Content-Type": "application/json" } }
    );
  }
}
