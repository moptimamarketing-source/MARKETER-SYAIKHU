import { prisma } from "@/lib/prisma";

export const dynamic = "force-dynamic";

export default async function LinkHubPage() {
  const links = await prisma.link.findMany({
    where: { active: true },
    orderBy: { order: "asc" },
  });

  return (
    <main className="page">
      <div className="avatar">MO</div>
      <div className="brand-name">Minda Optima</div>
      <div className="brand-tagline">Program membaca kanak-kanak &middot; 20+ cawangan</div>

      <div className="links">
        {links.length === 0 && (
          <div className="empty">
            Belum ada link disediakan. Jalankan <code>npm run db:seed</code> untuk tambah link contoh.
          </div>
        )}
        {links.map((link) => (
          <a key={link.id} className="link-card" href={`/r/${link.slug}`}>
            <span className="link-icon">{link.icon ?? "🔗"}</span>
            <span>{link.title}</span>
          </a>
        ))}
      </div>

      <div className="footer">
        <a href="/dashboard">Analitik klik →</a>
      </div>
    </main>
  );
}
