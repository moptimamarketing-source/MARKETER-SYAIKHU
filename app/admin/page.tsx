import Link from "next/link";
import { prisma } from "@/lib/prisma";
import { getSession } from "@/lib/session";
import { logoutAction } from "@/app/actions/auth";
import { createLinkAction, updateLinkAction, deleteLinkAction } from "@/app/actions/links";

export const dynamic = "force-dynamic";

export default async function AdminPage() {
  const session = await getSession();
  const links = await prisma.link.findMany({ orderBy: { order: "asc" } });

  return (
    <main className="dash">
      <div className="dash-header">
        <div>
          <h1>Urus Link — Minda Optima</h1>
          <p className="sub">
            Log masuk sebagai <strong>{session?.email}</strong> (ADMIN)
          </p>
        </div>
        <div className="dash-header-actions">
          <Link href="/dashboard">Analitik →</Link>
          <form action={logoutAction}>
            <button type="submit" className="btn-ghost">
              Log keluar
            </button>
          </form>
        </div>
      </div>

      <section className="admin-card">
        <h2>Tambah link baharu</h2>
        <form action={createLinkAction} className="admin-form">
          <label>
            Tajuk
            <input type="text" name="title" required placeholder="Contoh: Pendaftaran" />
          </label>
          <label>
            URL destinasi
            <input type="url" name="url" required placeholder="https://..." />
          </label>
          <label>
            Ikon (emoji)
            <input type="text" name="icon" placeholder="🔗" maxLength={4} />
          </label>
          <label>
            Slug (opsyenal, auto dari tajuk)
            <input type="text" name="slug" placeholder="pendaftaran" />
          </label>
          <label>
            Susunan
            <input type="number" name="order" defaultValue={links.length + 1} />
          </label>
          <button type="submit">Tambah link</button>
        </form>
      </section>

      <section className="admin-card">
        <h2>Link sedia ada</h2>
        {links.length === 0 && <p className="empty">Tiada link lagi.</p>}
        <div className="admin-list">
          {links.map((link) => (
            <form key={link.id} action={updateLinkAction} className="admin-row">
              <input type="hidden" name="id" value={link.id} />
              <input type="text" name="icon" defaultValue={link.icon ?? "🔗"} className="icon-input" maxLength={4} />
              <input type="text" name="title" defaultValue={link.title} className="title-input" required />
              <input type="url" name="url" defaultValue={link.url} className="url-input" required />
              <input type="number" name="order" defaultValue={link.order} className="order-input" />
              <label className="active-toggle">
                <input type="checkbox" name="active" defaultChecked={link.active} />
                Aktif
              </label>
              <span className="slug-pill">/r/{link.slug}</span>
              <button type="submit" className="btn-ghost">
                Simpan
              </button>
              <button type="submit" formAction={deleteLinkAction} className="btn-danger">
                Padam
              </button>
            </form>
          ))}
        </div>
      </section>
    </main>
  );
}
