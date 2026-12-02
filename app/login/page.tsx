import { loginAction } from "@/app/actions/auth";

export default async function LoginPage({
  searchParams,
}: {
  searchParams: Promise<{ error?: string; next?: string }>;
}) {
  const { error, next } = await searchParams;

  return (
    <main className="page">
      <div className="avatar">MO</div>
      <div className="brand-name">Minda Optima</div>
      <div className="brand-tagline">Log masuk staf — akses analitik &amp; admin link</div>

      <form action={loginAction} className="login-form">
        <input type="hidden" name="next" value={next ?? "/dashboard"} />
        <label>
          Emel
          <input type="email" name="email" required autoFocus />
        </label>
        <label>
          Kata laluan
          <input type="password" name="password" required />
        </label>
        {error && <p className="form-error">Emel atau kata laluan salah.</p>}
        <button type="submit">Log masuk</button>
      </form>
    </main>
  );
}
