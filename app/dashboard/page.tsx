import { prisma } from "@/lib/prisma";

export const dynamic = "force-dynamic";

function startOfDaysAgo(days: number) {
  const d = new Date();
  d.setDate(d.getDate() - days);
  return d;
}

export default async function DashboardPage() {
  const links = await prisma.link.findMany({ orderBy: { order: "asc" } });

  const since7 = startOfDaysAgo(7);
  const since30 = startOfDaysAgo(30);

  const stats = await Promise.all(
    links.map(async (link) => {
      const [total, last7, last30] = await Promise.all([
        prisma.click.count({ where: { linkId: link.id } }),
        prisma.click.count({ where: { linkId: link.id, createdAt: { gte: since7 } } }),
        prisma.click.count({ where: { linkId: link.id, createdAt: { gte: since30 } } }),
      ]);
      return { link, total, last7, last30 };
    })
  );

  const maxTotal = Math.max(1, ...stats.map((s) => s.total));

  return (
    <main className="dash">
      <h1>Analitik Link Hub — Minda Optima</h1>
      <p className="sub">Jumlah klik setiap link. Data dikemas kini secara masa nyata.</p>

      {stats.length === 0 ? (
        <div className="empty">Tiada link lagi. Jalankan <code>npm run db:seed</code>.</div>
      ) : (
        <table className="dash-table">
          <thead>
            <tr>
              <th>Link</th>
              <th>Destinasi</th>
              <th>7 hari</th>
              <th>30 hari</th>
              <th>Jumlah</th>
              <th style={{ width: "30%" }}>Perbandingan</th>
            </tr>
          </thead>
          <tbody>
            {stats
              .sort((a, b) => b.total - a.total)
              .map(({ link, total, last7, last30 }) => (
                <tr key={link.id}>
                  <td>
                    {link.icon} {link.title}
                  </td>
                  <td>
                    <span style={{ opacity: 0.65, fontSize: 12 }}>{link.url}</span>
                  </td>
                  <td>{last7}</td>
                  <td>{last30}</td>
                  <td>{total}</td>
                  <td>
                    <div className="bar-wrap">
                      <div className="bar-track">
                        <div
                          className="bar"
                          style={{ width: `${(total / maxTotal) * 100}%` }}
                        />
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
