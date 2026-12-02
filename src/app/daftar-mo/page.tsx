"use client";

import { useState, type FormEvent } from "react";
import { BRANCHES } from "@/lib/branches";
import {
  CLASS_SLOTS,
  READING_LEVELS,
  LANGUAGES,
} from "@/lib/registration-schema-mo";
import { buildWhatsappLink } from "@/lib/whatsapp";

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

    const childNickname = String(formData.get("childNickname") || "");
    const branch = String(formData.get("branch") || "");
    const slot = String(formData.get("slot") || "");
    const guardianName = String(formData.get("guardianName") || "");
    const guardianWhatsapp = String(formData.get("guardianWhatsapp") || "");

    const payload = {
      branch,
      slot,
      childNickname,
      childAge: formData.get("childAge"),
      readingLevels: formData.getAll("readingLevels"),
      languages: formData.getAll("languages"),
      specialNeeds: formData.get("specialNeeds"),
      guardianName,
      guardianWhatsapp,
      consentRequired: formData.get("consentRequired") === "on",
      consentPhotos: formData.get("consentPhotos") === "on",
      consentMarketing: formData.get("consentMarketing") === "on",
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

      const message = `Hi Minda Optima, saya ${guardianName} baru daftarkan ${childNickname} untuk cawangan ${branch} (${slot}). Sila bantu confirm tempat. Terima kasih!`;
      const link = buildWhatsappLink(message);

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
            Pihak kami akan hubungi anda melalui WhatsApp dalam masa 24 jam
            untuk sahkan tempat.
          </p>
          {whatsappLink && (
            <a
              href={whatsappLink}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-block rounded-lg bg-emerald-600 text-white font-medium px-5 py-2.5 hover:bg-emerald-700 transition"
            >
              WhatsApp team kami sekali lagi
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
        className="w-full max-w-lg space-y-6 bg-white p-6 rounded-xl shadow-sm border border-gray-100"
      >
        <div className="space-y-1 text-center">
          <p className="inline-block text-xs font-medium text-emerald-700 bg-emerald-50 px-3 py-1 rounded-full">
            Pendaftaran kini dibuka
          </p>
          <h1 className="text-2xl font-bold text-gray-900">
            Daftar Tempat Anak - Minda Optima
          </h1>
          <p className="text-sm text-gray-500">
            Kelas Bacaan Intensif, bersemuka di cawangan berhampiran.
          </p>
        </div>

        {/* honeypot field, hidden from real users */}
        <input
          type="text"
          name="company"
          tabIndex={-1}
          autoComplete="off"
          className="hidden"
        />

        <Section title="Cawangan & Masa">
          <Field label="Cawangan" required>
            <select name="branch" required defaultValue="" className="input">
              <option value="" disabled>
                Pilih cawangan
              </option>
              {BRANCHES.map((b) => (
                <option key={b} value={b}>
                  {b}
                </option>
              ))}
            </select>
          </Field>

          <Field label="Slot Kelas" required>
            <select name="slot" required defaultValue="" className="input">
              <option value="" disabled>
                Pilih slot
              </option>
              {CLASS_SLOTS.map((s) => (
                <option key={s} value={s}>
                  {s}
                </option>
              ))}
            </select>
          </Field>
        </Section>

        <Section title="Tentang Anak">
          <Field label="Nama Panggilan Anak" required>
            <input
              name="childNickname"
              required
              minLength={2}
              maxLength={60}
              className="input"
              placeholder="Contoh: Danial"
            />
          </Field>

          <Field label="Umur Anak" required>
            <input
              name="childAge"
              type="number"
              min={3}
              max={18}
              required
              className="input"
            />
          </Field>

          <CheckboxGroup
            label="Tahap Bacaan Anak"
            name="readingLevels"
            options={READING_LEVELS}
            required
          />

          <CheckboxGroup
            label="Bahasa Pilihan"
            name="languages"
            options={LANGUAGES}
            required
          />

          <Field label="Masalah Kesihatan / Keperluan Khas (pilihan)">
            <textarea
              name="specialNeeds"
              maxLength={500}
              rows={3}
              className="input"
              placeholder="Nyatakan secara ringkas supaya kami boleh semak kesesuaian"
            />
          </Field>
        </Section>

        <Section title="Ibu, Bapa atau Penjaga">
          <Field label="Nama Penjaga" required>
            <input
              name="guardianName"
              required
              minLength={2}
              maxLength={120}
              className="input"
            />
          </Field>

          <Field label="No. WhatsApp" required>
            <input
              name="guardianWhatsapp"
              type="tel"
              required
              placeholder="01X-XXXXXXX"
              className="input"
            />
          </Field>
        </Section>

        <Section title="Persetujuan">
          <label className="flex items-start gap-2 text-sm text-gray-700">
            <input type="checkbox" name="consentRequired" required className="mt-1" />
            <span>
              <strong>Wajib.</strong> Saya bersetuju Minda Optima menyimpan dan
              menggunakan maklumat ini untuk menjalankan pendaftaran dan
              menghubungi saya.
            </span>
          </label>

          <label className="flex items-start gap-2 text-sm text-gray-700">
            <input type="checkbox" name="consentPhotos" className="mt-1" />
            <span>
              <strong>Pilihan.</strong> Gambar semasa kelas untuk laporan
              kemajuan anak.
            </span>
          </label>

          <label className="flex items-start gap-2 text-sm text-gray-700">
            <input type="checkbox" name="consentMarketing" className="mt-1" />
            <span>
              <strong>Pilihan.</strong> Gambar/video digunakan untuk media
              sosial dan iklan.
            </span>
          </label>
        </Section>

        {status === "error" && (
          <p className="text-sm text-red-600">{errorMessage}</p>
        )}

        <button
          type="submit"
          disabled={status === "submitting"}
          className="w-full rounded-lg bg-emerald-600 text-white font-medium py-2.5 hover:bg-emerald-700 disabled:opacity-60 transition"
        >
          {status === "submitting" ? "Menghantar..." : "Hantar Pendaftaran"}
        </button>
      </form>
    </main>
  );
}

function Section({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <fieldset className="space-y-4">
      <legend className="text-sm font-semibold text-gray-900 border-b border-gray-100 pb-1 w-full">
        {title}
      </legend>
      {children}
    </fieldset>
  );
}

function Field({
  label,
  required,
  children,
}: {
  label: string;
  required?: boolean;
  children: React.ReactNode;
}) {
  return (
    <label className="block space-y-1">
      <span className="text-sm font-medium text-gray-700">
        {label}
        {required && <span className="text-red-500"> *</span>}
      </span>
      {children}
    </label>
  );
}

function CheckboxGroup({
  label,
  name,
  options,
  required,
}: {
  label: string;
  name: string;
  options: readonly string[];
  required?: boolean;
}) {
  return (
    <div className="space-y-1">
      <span className="text-sm font-medium text-gray-700">
        {label}
        {required && <span className="text-red-500"> *</span>}
      </span>
      <div className="grid grid-cols-1 gap-1">
        {options.map((option) => (
          <label key={option} className="flex items-center gap-2 text-sm text-gray-700">
            <input type="checkbox" name={name} value={option} />
            {option}
          </label>
        ))}
      </div>
    </div>
  );
}
