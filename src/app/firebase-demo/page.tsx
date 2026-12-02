"use client";

import { useState, type FormEvent } from "react";
import { BRANCHES } from "@/lib/branches";

export default function FirebaseDemoPage() {
  const [status, setStatus] = useState<"idle" | "submitting" | "success" | "error">(
    "idle"
  );
  const [errorMessage, setErrorMessage] = useState("");

  async function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setStatus("submitting");
    setErrorMessage("");

    const form = e.currentTarget;
    const formData = new FormData(form);

    const payload = {
      parentName: formData.get("parentName"),
      parentPhone: formData.get("parentPhone"),
      parentEmail: formData.get("parentEmail"),
      childName: formData.get("childName"),
      childAge: formData.get("childAge"),
      branch: formData.get("branch"),
      preferredProgram: formData.get("preferredProgram"),
      notes: formData.get("notes"),
      honeypot: formData.get("company"),
    };

    try {
      const res = await fetch("/api/register-firebase", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });

      if (!res.ok) {
        const body = await res.json().catch(() => ({}));
        throw new Error(body.error || "Pendaftaran gagal, sila cuba lagi.");
      }

      setStatus("success");
      form.reset();
    } catch (err) {
      setStatus("error");
      setErrorMessage(err instanceof Error ? err.message : "Ralat tidak diketahui");
    }
  }

  if (status === "success") {
    return (
      <main className="flex-1 flex items-center justify-center p-6">
        <div className="max-w-md text-center space-y-3">
          <h1 className="text-2xl font-semibold text-emerald-700">
            Pendaftaran berjaya dihantar ke Firestore!
          </h1>
          <p className="text-gray-600">
            Pergi ke Firebase Console &gt; Firestore Database &gt; koleksi{" "}
            <code className="bg-gray-100 px-1 rounded">leads</code> untuk tengok data ni.
          </p>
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
        <div className="space-y-1 text-center">
          <h1 className="text-2xl font-bold text-gray-900">
            [Belajar Firebase] Borang Pendaftaran
          </h1>
          <p className="text-sm text-gray-500">
            Borang ni sama macam halaman utama, tapi simpan data ke{" "}
            <strong>Firestore</strong> (bukan Supabase) — untuk tujuan belajar.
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

        <Field label="Nama Penuh Ibu/Bapa/Penjaga" required>
          <input
            name="parentName"
            required
            minLength={2}
            maxLength={120}
            className="input"
            placeholder="Contoh: Siti Aminah binti Ahmad"
          />
        </Field>

        <Field label="No. Telefon / WhatsApp" required>
          <input
            name="parentPhone"
            type="tel"
            required
            placeholder="01X-XXXXXXX"
            className="input"
          />
        </Field>

        <Field label="Email (pilihan)">
          <input name="parentEmail" type="email" className="input" />
        </Field>

        <Field label="Nama Anak" required>
          <input
            name="childName"
            required
            minLength={2}
            maxLength={120}
            className="input"
          />
        </Field>

        <Field label="Umur Anak">
          <input
            name="childAge"
            type="number"
            min={3}
            max={18}
            className="input"
          />
        </Field>

        <Field label="Cawangan Pilihan" required>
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

        <Field label="Program Diminati (pilihan)">
          <input
            name="preferredProgram"
            placeholder="Contoh: Pantas Baca"
            className="input"
          />
        </Field>

        <Field label="Nota Tambahan (pilihan)">
          <textarea name="notes" maxLength={1000} rows={3} className="input" />
        </Field>

        {status === "error" && (
          <p className="text-sm text-red-600">{errorMessage}</p>
        )}

        <button
          type="submit"
          disabled={status === "submitting"}
          className="w-full rounded-lg bg-orange-500 text-white font-medium py-2.5 hover:bg-orange-600 disabled:opacity-60 transition"
        >
          {status === "submitting" ? "Menghantar..." : "Hantar ke Firestore"}
        </button>
      </form>
    </main>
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
