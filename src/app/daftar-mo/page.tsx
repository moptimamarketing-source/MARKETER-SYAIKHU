"use client";

import { useState, type FormEvent } from "react";
import Image from "next/image";
import { Fredoka } from "next/font/google";
import { BRANCHES } from "@/lib/branches";
import { CLASS_LANGUAGES } from "@/lib/registration-schema-mo";
import { buildWhatsappLink } from "@/lib/whatsapp";
import "./daftar-mo.css";

const fredoka = Fredoka({ subsets: ["latin"], weight: ["500", "600", "700"] });

// Testimonial videos from the reference lead form (whatsform.com/fmo11)
const TESTIMONIAL_VIDEO_IDS = ["g2EV4_4sNT0", "Y5BXWtewBB0", "HMdVfIsjZEc"];

declare global {
  interface Window {
    fbq?: (...args: unknown[]) => void;
  }
}

type Status = "idle" | "submitting" | "success" | "error";

export default function DaftarMoPage() {
  const [status, setStatus] = useState<Status>("idle");
  const [errorMessage, setErrorMessage] = useState("");
  const [whatsappLink, setWhatsappLink] = useState<string | null>(null);
  const [branch, setBranch] = useState("");
  const [classLanguage, setClassLanguage] = useState("");

  async function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setStatus("submitting");
    setErrorMessage("");

    const form = e.currentTarget;
    const formData = new FormData(form);

    const childAge = String(formData.get("childAge") || "");
    const childDob = String(formData.get("childDob") || "");
    const readingLevel = String(formData.get("readingLevel") || "");
    const healthIssues = String(formData.get("healthIssues") || "");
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

      const { eventId } = await res.json();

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
      setBranch("");
      setClassLanguage("");

      // Lead counted here (form submitted) and again if the user explicitly
      // clicks the WhatsApp button on the success screen. Shares eventId with
      // the server-side Meta CAPI call so Meta can dedupe the two signals.
      window.fbq?.("track", "Lead", {}, { eventID: eventId });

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
      <main className={`flex-1 dmRoot ${fredoka.className}`}>
        <div className="dmSuccessWrap">
          <div className="dmSuccessCard">
            <div className="dmSuccessIcon">✓</div>
            <h2>Pendaftaran berjaya dihantar!</h2>
            <p style={{ fontFamily: "Arial, sans-serif", fontWeight: 400 }}>
              WhatsApp sudah terbuka untuk teruskan perbualan dengan team kami.
            </p>
            {whatsappLink && (
              <a
                className="dmWaBtn"
                href={whatsappLink}
                target="_blank"
                rel="noopener noreferrer"
                onClick={() => window.fbq?.("track", "Lead")}
              >
                WhatsApp team kami sekali lagi
              </a>
            )}
          </div>
        </div>
      </main>
    );
  }

  return (
    <main className={`flex-1 dmRoot`}>
      <div className={`dmHero dmSidePad`}>
        <div className="dmHeroInner">
          <div className="dmBrand">
            <Image
              src="/minda-optima-logo.webp"
              alt="Minda Optima"
              width={96}
              height={96}
              className="dmBrandLogo"
              priority
            />
            <div>
              <div className={`dmBrandName ${fredoka.className}`}>Minda Optima</div>
              <div className="dmBrandSub">Kelas Bacaan Kanak-Kanak</div>
            </div>
          </div>

          <span className="dmEyebrow">Pendaftaran kini dibuka</span>
          <h1 className={`dmHeadline ${fredoka.className}`}>
            Daftar Kelas Membaca Minda Optima Sekarang!
          </h1>
          <p className="dmHeroCopy">
            Sejak 1995, Minda Optima mengamalkan <strong>Teknik Artikulasi</strong> yang
            terbukti membantu beribu-ribu anak celik membaca dengan penuh keyakinan.
          </p>

          <div className="dmStats">
            <div>
              <div className="dmStatLabel">Sejak</div>
              <div className="dmStatValue">1995</div>
            </div>
            <div>
              <div className="dmStatLabel">Kaedah</div>
              <div className="dmStatValue">Teknik Artikulasi</div>
            </div>
            <div>
              <div className="dmStatLabel">Cawangan</div>
              <div className="dmStatValue">17 lokasi</div>
            </div>
          </div>

          <a className={`dmCta ${fredoka.className}`} href="#borang">
            Daftar sekarang
          </a>
        </div>
      </div>

      <div className={`dmCardWrap dmSidePad`}>
        <div className="dmProgramCard dmProgramCardImg">
          <Image
            src="/minda-optima-banner.webp"
            alt="Selamat datang ke Minda Optima"
            width={1760}
            height={893}
            className="dmBannerImg"
            priority
          />
        </div>
      </div>

      <div id="borang" className={`dmFormSection dmSidePad`}>
        <span className="dmStepTag">01–03</span>
        <h2 className={`dmFormTitle ${fredoka.className}`}>Daftar tempat anak</h2>
        <p className="dmFormIntro">
          Isi maklumat ringkas di bawah. Selepas hantar, WhatsApp akan terbuka
          untuk Puan/Encik teruskan perbualan dengan team kami.
        </p>

        <div className="dmVideoList">
          {TESTIMONIAL_VIDEO_IDS.map((id) => (
            <div key={id} className="dmVideoBox">
              <iframe
                src={`https://www.youtube.com/embed/${id}`}
                title="Testimoni Minda Optima"
                allow="encrypted-media; fullscreen"
                referrerPolicy="strict-origin-when-cross-origin"
              />
            </div>
          ))}
        </div>

        <div className="dmBigCard">
          <form onSubmit={handleSubmit}>
            <input type="text" name="company" tabIndex={-1} autoComplete="off" className="hidden" />

            <div className="dmStep">
              <div className="dmStepHead">
                <span className={`dmStepNum ${fredoka.className}`}>1</span>
                <div>
                  <h2 className={fredoka.className}>Cawangan</h2>
                  <p>Pilih lokasi berdekatan anda.</p>
                </div>
              </div>

              <div>
                <span className="dmFieldLabel">
                  Cawangan<span className="dmReq"> *</span>
                </span>
                <div className="dmOptGrid">
                  {BRANCHES.map((b) => (
                    <button
                      key={b}
                      type="button"
                      className={`dmOpt ${branch === b ? "dmOptSelected" : ""}`}
                      onClick={() => setBranch(b)}
                    >
                      {b}
                    </button>
                  ))}
                </div>
              </div>
            </div>

            <div className="dmStep">
              <div className="dmStepHead">
                <span className={`dmStepNum ${fredoka.className}`}>2</span>
                <div>
                  <h2 className={fredoka.className}>Tentang anak</h2>
                  <p>Bantu tutor faham keperluan anak.</p>
                </div>
              </div>

              <label>
                <span className="dmFieldLabel">
                  Umur Anak<span className="dmReq"> *</span>
                </span>
                <input name="childAge" type="number" min={1} max={18} required className="dmInput" />
              </label>

              <label>
                <span className="dmFieldLabel">
                  Tarikh Lahir Anak<span className="dmReq"> *</span>
                </span>
                <span className="dmHint">Contoh: 1/1/2020</span>
                <input name="childDob" type="text" placeholder="1/1/2020" required className="dmInput" />
              </label>

              <label>
                <span className="dmFieldLabel">
                  Tahap Bacaan Anak<span className="dmReq"> *</span>
                </span>
                <span className="dmHint">
                  Contoh: Gagap, Tak Lancar, Tak Kenal Huruf, Masalah Mengeja dll
                </span>
                <input name="readingLevel" type="text" required className="dmInput" />
              </label>

              <label>
                <span className="dmFieldLabel">
                  Masalah Kesihatan / Pembelajaran<span className="dmReq"> *</span>
                </span>
                <span className="dmHint">
                  Contoh: Speech Delay, Slow Learner, Dyslexia, Autism, ADHD dll
                </span>
                <input name="healthIssues" type="text" required className="dmInput" />
              </label>

              <div>
                <span className="dmFieldLabel">Pilih Kelas Membaca</span>
                <span className="dmSubLabel">Pilihan</span>
                <div className="dmOptGrid">
                  {CLASS_LANGUAGES.map((lang) => (
                    <button
                      key={lang}
                      type="button"
                      className={`dmOpt ${classLanguage === lang ? "dmOptSelected" : ""}`}
                      onClick={() => setClassLanguage(classLanguage === lang ? "" : lang)}
                    >
                      {lang}
                    </button>
                  ))}
                </div>
              </div>
            </div>

            <div className="dmStep">
              <div className="dmStepHead">
                <span className={`dmStepNum ${fredoka.className}`}>3</span>
                <div>
                  <h2 className={fredoka.className}>Bila &amp; Hubungi</h2>
                  <p>Untuk team hubungi selepas pendaftaran.</p>
                </div>
              </div>

              <label>
                <span className="dmFieldLabel">
                  Bila Nak Mula Kelas Anak?<span className="dmReq"> *</span>
                </span>
                <span className="dmHint">Contoh: Mei 2026</span>
                <input name="startMonth" type="text" required className="dmInput" />
              </label>

              <label>
                <span className="dmFieldLabel">
                  No. WhatsApp<span className="dmReq"> *</span>
                </span>
                <input name="phone" type="tel" placeholder="01X-XXXXXXX" required className="dmInput" />
              </label>
              <p className="dmHint">Team kami akan WhatsApp nombor ini untuk teruskan perbualan.</p>
            </div>

            {status === "error" && <p className="dmErrorText">{errorMessage}</p>}

            <div className="dmProgressBar">
              {branch ? "Cawangan dipilih" : "Pilih cawangan untuk teruskan"}
            </div>
            <div className="dmSubmitWrap">
              <button
                type="submit"
                disabled={status === "submitting" || !branch}
                className={`dmSubmitBtn ${fredoka.className}`}
              >
                {status === "submitting" ? "Menghantar..." : "Hantar pendaftaran"}
              </button>
            </div>
          </form>
        </div>
      </div>

      <div className={`dmFooterBar dmSidePad`}>
        <span>Minda Optima</span>
        <span>Kelas Bacaan Kanak-Kanak</span>
      </div>
    </main>
  );
}
