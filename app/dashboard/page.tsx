import Link from "next/link";
import { prisma } from "@/lib/prisma";
import { getSession } from "@/lib/session";
import { logoutAction } from "@/app/actions/auth";
import { resolveRange, RANGE_PRESETS, recentMonths } from "@/lib/date-range";

export const dynamic = "force-dynamic";

type SearchParams = {
  range?: string;
  from?: string;
  to?: string;
  month?: string;
};

function buildHref(base: SearchParams) {
  const qs = new URLSearchParams();
  if (base.range) qs.set("range", base.range);
  if (base.from) qs.set("from", base.from);
  if (base.to) qs.set("to", base.to);
  if (base.month) qs.set("month", base.month);
  const s = qs.toString();
  return s ? `/dashboard?${s}` : "/dashboard";
}

export default async function DashboardPage({
  searchParams,
}: {
  searchParams: Promise<SearchParams>;
}) {
  const session = await getSession();
  const sp = await searchParams;
  const { start, end, label } = resolveRange(sp);
  const activePreset = !sp.month && !sp.from && !sp.to ? sp.range || "7d" : null;

  const links = await prisma.link.findMany({ orderBy: { order: "asc" } });

  const dateFilter = start ? { gte: start, lt: end } : { lt: end };

  const stats = await Promise.all(
    links.map(async (link) => {
      const total = await prisma.click.count({
        where: { linkId: link.id, createdAt: dateFilter },
      });
      return { link, total };
    })
  );

  const maxTotal = Math.max(1, ...stats.map((s) => s.total));
  const grandTotal = stats.reduce((sum, s) => sum + s.total, 0);

  return (
    <main className="dash">
      <div className="dash-header">
        <div>
          <h1>Analitik Link Hub — Minda Optima</h1>
          <p className="sub">
            Log masuk sebagai <strong>{session?.email}</strong> ({session?.role})
          </p>
        </div>
        <div className="dash-header-actions">
          {session?.role === "ADMIN" && <Link href="/admin">Urus link →</Link>}
          <form action={logoutAction}>
            <button type="submit" className="btn-ghost">
              Log keluar
            </button>
          </form>
        </div>
      </div>

      <div className="filter-bar">
        {RANGE_PRESETS.map((p) => (
          <Link
            key={p.key}
            href={buildHref({ range: p.key })}
            className={`pill ${activePreset === p.key ? "pill-active" : ""}`}
          >
            {p.label}
          </Link>
        ))}
      </div>

      <div className="filter-row">
        <form method="get" className="filter-form">
          <label className="filter-label">
            Pilih bulan
            <select name="month" defaultValue={sp.month ?? ""}>
              <option value="">— pilih —</option>
              {recentMonths(12).map((m) => (
                <option key={m.key} value={m.key}>
                  {m.label}
                </option>
              ))}
            </select>
          </label>
          <button type="submit" className="btn-ghost">
            Tapis
          </button>
        </form>

        <form method="get" className="filter-form">
          <label className="filter-label">
            Dari
            <input type="date" name="from" defaultValue={sp.from ?? ""} />
          </label>
          <label className="filter-label">
            Hingga
            <input type="date" name="to" defaultValue={sp.to ?? ""} />
          </label>
          <button type="submit" className="btn-ghost">
            Tapis custom
          </button>
        </form>
      </div>

      <p className="sub range-label">
        Memaparkan: <strong>{label}</strong> &middot; jumlah klik: <strong>{grandTotal}</strong>
      </p>

      {stats.length === 0 ? (
        <div className="empty">
          Tiada link lagi.{" "}
          {session?.role === "ADMIN" && <Link href="/admin">Tambah link di sini.</Link>}
        </div>
      ) : (
        <table className="dash-table">
          <thead>
            <tr>
              <th>Link</th>
              <th>Destinasi</th>
              <th>Klik</th>
              <th style={{ width: "30%" }}>Perbandingan</th>
            </tr>
          </thead>
          <tbody>
            {stats
              .sort((a, b) => b.total - a.total)
              .map(({ link, total }) => (
                <tr key={link.id}>
                  <td>
                    {link.icon} {link.title}
                  </td>
                  <td>
                    <span style={{ opacity: 0.65, fontSize: 12 }}>{link.url}</span>
                  </td>
                  <td>{total}</td>
                  <td>
                    <div className="bar-wrap">
                      <div className="bar-track">
                        <div className="bar" style={{ width: `${(total / maxTotal) * 100}%` }} />
                      </div>
                    </div>
                  </td>
                </tr>
              ))}
          </tbody>
        </table>
      )}
    </main>
  );
}
