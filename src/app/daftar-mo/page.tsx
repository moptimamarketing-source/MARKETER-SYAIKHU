"use client";

import { useState, type FormEvent } from "react";
import { BRANCHES } from "@/lib/branches";
import { CLASS_LANGUAGES } from "@/lib/registration-schema-mo";
import { buildWhatsappLink } from "@/lib/whatsapp";

// Testimonial videos from the reference lead form (whatsform.com/fmo11)
const TESTIMONIAL_VIDEO_IDS = ["g2EV4_4sNT0", "Y5BXWtewBB0", "HMdVfIsjZEc"];

type Status = "idle" | "submitting" | "success" | "error";

export default function DaftarMoPage() {
  const [status, setStatus] = useState<Status>("idle");
  const [errorMessage, setErrorMessage] = useState("");
  const [whatsappLink, setWhatsappLink] = useState<string | null>(null);

  async function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setStatus("submitting");
    setErrorMessage("");

    const form = e.currentTarget;
    const formData = new FormData(form);

    const branch = String(formData.get("branch") || "");
    const childAge = String(formData.get("childAge") || "");
    const childDob = String(formData.get("childDob") || "");
    const readingLevel = String(formData.get("readingLevel") || "");
    const healthIssues = String(formData.get("healthIssues") || "");
    const classLanguage = String(formData.get("classLanguage") || "");
    const startMonth = String(formData.get("startMonth") || "");
    const phone = String(formData.get("phone") || "");

    const payload = {
      branch,
      childAge,
      childDob,
      readingLevel,
      healthIssues,
      classLanguage: classLanguage || undefined,
      startMonth,
      phone,
      honeypot: formData.get("company"),
    };

    try {
      const res = await fetch("/api/daftar-mo", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!res.ok) {
        const body = await res.json().catch(() => ({}));
        throw new Error(body.error || "Pendaftaran gagal, sila cuba lagi.");
      }

      const lines = [
        "Hi Minda Optima, saya nak daftar kelas membaca:",
        `Cawangan: ${branch}`,
        `Umur anak: ${childAge}`,
        `Tarikh lahir anak: ${childDob}`,
        `Tahap bacaan anak: ${readingLevel}`,
        `Masalah kesihatan/pembelajaran: ${healthIssues}`,
        classLanguage ? `Kelas bahasa: ${classLanguage}` : null,
        `Bila nak mula: ${startMonth}`,
        `No. telefon: ${phone}`,
      ].filter(Boolean);

      const link = buildWhatsappLink(lines.join("\n"));
      setWhatsappLink(link);
      setStatus("success");
      form.reset();

      if (link) {
        window.open(link, "_blank");
      }
    } catch (err) {
      setStatus("error");
      setErrorMessage(err instanceof Error ? err.message : "Ralat tidak diketahui");
    }
  }

  if (status === "success") {
    return (
      <main className="flex-1 flex items-center justify-center p-6">
        <div className="max-w-md text-center space-y-4">
          <h1 className="text-2xl font-semibold text-emerald-700">
            Pendaftaran berjaya dihantar!
          </h1>
          <p className="text-gray-600">
            WhatsApp sudah terbuka untuk teruskan perbualan dengan team kami.
          </p>
          {whatsappLink && (
            <a
              href={whatsappLink}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center gap-2 rounded-lg bg-[#25D366] text-white font-medium px-5 py-2.5 hover:brightness-95 transition"
            >
              Submit on WhatsApp sekali lagi
            </a>
          )}
        </div>
      </main>
    );
  }

  return (
    <main className="flex-1 flex justify-center p-6">
      <form
        onSubmit={handleSubmit}
        className="w-full max-w-lg space-y-5 bg-white p-6 rounded-xl shadow-sm border border-gray-100"
      >
        <div className="space-y-1">
          <h1 className="text-xl font-bold text-gray-900">
            Daftar Kelas Membaca Minda Optima Sekarang!
          </h1>
          <p className="text-sm text-gray-500">
            Sejak 1995, kami mengamalkan <strong>Teknik Artikulasi</strong>{" "}
            untuk membantu anak anda mula membaca <strong>seawal 22 hari</strong>.
          </p>
        </div>

        <div className="space-y-3">
          {TESTIMONIAL_VIDEO_IDS.map((id) => (
            <div key={id} className="aspect-video w-full overflow-hidden rounded-lg">
              <iframe
                src={`https://www.youtube.com/embed/${id}`}
                title="Testimoni Minda Optima"
                className="h-full w-full"
                allow="encrypted-media; fullscreen"
                referrerPolicy="strict-origin-when-cross-origin"
              />
            </div>
          ))}
        </div>

        {/* honeypot field, hidden from real users */}
        <input
          type="text"
          name="company"
          tabIndex={-1}
          autoComplete="off"
          className="hidden"
        />

        <div className="space-y-2">
          <span className="field-label">
            Cawangan<span className="text-red-500"> *</span>
          </span>
          <div className="flex flex-col gap-1.5">
            {BRANCHES.map((b) => (
              <label key={b} className="flex items-center gap-2 text-sm text-gray-700">
                <input type="radio" name="branch" value={b} required />
                {b}
              </label>
            ))}
          </div>
        </div>

        <Field label="Umur Anak" required>
          <input name="childAge" type="number" min={1} max={18} required className="input" />
        </Field>

        <Field label="Tarikh Lahir Anak" required hint="Contoh: 1/1/2020">
          <input name="childDob" type="text" placeholder="1/1/2020" required className="input" />
        </Field>

        <Field
          label="Tahap Bacaan Anak"
          required
          hint="Contoh: Gagap, Tak Lancar, Tak Kenal Huruf, Masalah Mengeja dll"
        >
          <input name="readingLevel" type="text" required className="input" />
        </Field>

        <Field
          label="Masalah Kesihatan / Pembelajaran"
          required
          hint="Contoh: Speech Delay, Slow Learner, Dyslexia, Autism, ADHD dll"
        >
          <input name="healthIssues" type="text" required className="input" />
        </Field>

        <div className="space-y-2">
          <span className="field-label">Pilih Kelas Membaca</span>
          <div className="flex flex-col gap-1.5">
            {CLASS_LANGUAGES.map((lang) => (
              <label key={lang} className="flex items-center gap-2 text-sm text-gray-700">
                <input type="radio" name="classLanguage" value={lang} />
                {lang}
              </label>
            ))}
          </div>
        </div>

        <Field label="Bila Nak Mula Kelas Anak?" required hint="Contoh: Mei 2026">
          <input name="startMonth" type="text" required className="input" />
        </Field>

        <Field label="No. Telefon" required>
          <input name="phone" type="tel" placeholder="01X-XXXXXXX" required className="input" />
        </Field>

        {status === "error" && <p className="text-sm text-red-600">{errorMessage}</p>}

        <button
          type="submit"
          disabled={status === "submitting"}
          className="w-full rounded-lg bg-[#25D366] text-white font-medium py-2.5 hover:brightness-95 disabled:opacity-60 transition"
        >
          {status === "submitting" ? "Menghantar..." : "Submit on WhatsApp"}
        </button>
      </form>
    </main>
  );
}

function Field({
  label,
  required,
  hint,
  children,
}: {
  label: string;
  required?: boolean;
  hint?: string;
  children: React.ReactNode;
}) {
  return (
    <label className="block space-y-1">
      <span className="field-label">
        {label}
        {required && <span className="text-red-500"> *</span>}
      </span>
      {hint && <span className="block text-xs text-gray-400">{hint}</span>}
      {children}
    </label>
  );
}
