# Analisis Winning Ads MO2 — Ikut ENROL (Meta + CC2)

**Versi 2 · 30 Nov 2026** · Gantikan versi 1. Versi 1 cuma ada ad WhatsApp (RM55k), jadi tak lengkap.

**Sumber data:**
- **Meta:** akaun Minda Optima 2 sahaja, 1 Jan – 30 Nov 2026. Semua ad yang belanja lebih RM78 dimasukkan (379 ad, RM272k).
- **CC2:** salinan fail yang kau upload, tab Jan 26 – Nov 26. Fail asal tak disentuh. Yang diambil cuma lead dengan platform **Facebook Ads** dan **Fb Ads Whatsform** (15,305 lead).
- **Data peribadi:** nama dan nombor telefon tidak dibaca ke dalam analisis.

**Cara padanan:**
- Keyword diambil dari nama ad dulu. Contoh: "FWR 6 ep" jadi **FWR 6**, "(AMP) EP1" jadi **AMP**.
- Kalau tiada, ambil dari nama adset.
- Kalau masih tiada, ambil dari hujung link WhatsForm. Contoh: `whatsform.com/pmt` jadi **PMT**.
- Keyword tu kemudian dipadankan dengan kolum Keyword dalam CC2.

**Takrif:**
- **Result Meta:** Messaging conversation started, WhatsForm Submit, atau Website Leads.
- **Convert:** status **ENROL**.
- **Metrik kedua:** BOOKING (termasuk BOOKING TCE).

---

## 1. Ringkasan penting

| | Nilai |
|---|---|
| Belanja yang dapat dipadankan dengan CC2 | **RM269,602** (99%) |
| Lead CC2 untuk keyword tu | 13,990 |
| **ENROL** | **880** |
| BOOKING (termasuk BOOKING TCE) | 228 |
| **Kos satu enrol (purata)** | **RM306** |
| Kadar lead → enrol | 6.3% |
| Status kosong dalam CC2 | Dikira **tak convert** |

**5 perkara paling penting:**

1. **WhatsForm jauh lebih berkualiti daripada WhatsApp.**
   - Lead WhatsApp murah (RM3–10 satu chat), tapi cuma **2–5%** yang enrol.
   - WhatsForm lebih mahal (RM15–25 satu submit), tapi **9–15%** enrol.
   - Jadi kos murah dalam dashboard Meta **tak sama** dengan enrol murah.
2. **Hook lokasi menang paling besar ikut kos enrol.** Seksyen 7 Shah Alam (RM90/enrol), Putrajaya WPJ (RM103), Kajang (RM128), Selayang (RM154), Setapak STP (RM167).
3. **Volume enrol datang dari Testing 2 WhatsForm.**
   - DIRECT WHATSFORM (kfty h19-4-b4): 90 enrol.
   - FWR 13: 83 enrol.
   - FWR 8: 54 enrol.
   - FWR 9: 40 enrol.
   - Empat ni sahaja dah 32% daripada semua enrol.
4. **Testimoni retargeting murah dan masih convert.** MOI5 (RM145/enrol), MOT8 (RM149), AMT10 (RM98). Tapi kadar enrol rendah (2–5%) sebab semua lead datang melalui WhatsApp.
5. **Sudut "bandingkan dengan kawan" gagal teruk.** WFM 36 ("Bila Anak Melihat Kawan-Kawan Dah Lancar Membaca…"): RM3,532 untuk **1 enrol**. Ini bukti data yang sokong red flag brand.

---

## 2. Analisis KESELURUHAN (MO2, semua mod)

### 2.1 Ikut kumpulan campaign

Enrol dibahagikan ikut bahagian belanja setiap keyword.

| Kumpulan | Belanja | Lead CC2 | ENROL | BOOKING | RM/enrol | Lead→Enrol |
|---|---|---|---|---|---|---|
| Testing 2 WhatsForm (TOFU broad) | 139,193 | 5,422 | 416 | 102 | 335 | 7.7% |
| Lokasi / Cawangan | 81,779 | 4,011 | 301 | 71 | **272** | 7.5% |
| Retargeting / Testimoni (MOFU) | 15,665 | 1,838 | 80 | 30 | **196** | 4.4% |
| PCS 26 | 6,573 | 331 | 19 | 9 | 346 | 5.7% |
| Kelas Petang | 1,653 | 50 | 5 | 2 | 331 | 10.0% |
| Online | 5,886 | 507 | 6 | 4 | 1,001 | 1.2% |
| WhatsApp TOFU (WIN = keyword **W**, FIZIKAL WA, TESTING) | 21,316 | 1,830 | 53 | 10 | 402 | 2.9% |

Keyword WIN 5 / 3 / 17 ialah **W**. Ni disahkan melalui mesej auto WhatsApp: "(W) Boleh saya tahu detail tentang program Pantas Baca?". TEST 17 / 33 / 6 tiada mesej auto dan tiada dalam CC2, jadi dikira **bottom keyword**.

### 2.2 Top winning keyword ikut KOS / ENROL (minimum 5 enrol)

| # | Keyword | Jenis | Belanja | Lead | ENROL | BOOKING | RM/enrol | Lead→Enrol | Ad utama |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **SEKSYEN7** | WhatsForm | 1,895 | 176 | 21 | 3 | **90** | 11.9% | 130826 / SEKSYEN7 – shahalam 6 (poster) |
| 2 | **AMT10** | WhatsApp | 585 | 109 | 6 | 2 | 98 | 5.5% | (AMT10) TESTIMONI – fdb lama recommend |
| 3 | **WPJ** | WhatsForm | 2,979 | 194 | 29 | 2 | 103 | **14.9%** | (WPJ) V2 / LOCATION putrajaya 3 (video) |
| 4 | **KAJANG** | WhatsForm | 1,283 | 66 | 10 | 1 | 128 | 15.2% | poster ads kajang 3 |
| 5 | FWR 5 | WhatsForm | 684 | 45 | 5 | 1 | 137 | 11.1% | FEB NINA H7v2 (video) |
| 6 | MOI5 | WhatsApp | 1,883 | 405 | 13 | 6 | 145 | 3.2% | (MOI5) testimoni baca menu |
| 7 | MOT8 | WhatsApp | 1,641 | 483 | 11 | 6 | 149 | 2.3% | (MOT8) TESTIMONI ada perubahan |
| 8 | SELAYANG | WhatsForm | 925 | 55 | 6 | 0 | 154 | 10.9% | poster selayang 5 |
| 9 | STP | WhatsApp | 4,012 | 332 | 24 | 4 | 167 | 7.2% | (STP) poster Setapak |
| 10 | WSTP | WhatsForm | 1,428 | 89 | 8 | 2 | 179 | 9.0% | WSTP testimoni 3 |
| 11 | MSP | WhatsApp | 3,423 | 403 | 19 | 7 | 180 | 4.7% | (MSP) poster Maxim Sentul |
| 12 | WGT | WhatsForm | 1,461 | 71 | 8 | 4 | 183 | 11.3% | WGT testimoni 4 (Gombak) |
| 13 | SMV | WhatsApp | 1,149 | 139 | 6 | 4 | 191 | 4.3% | (SMV) Semenyih video |
| 14 | WAT | WhatsForm | 1,447 | 79 | 7 | 3 | 207 | 8.9% | (WAT) anak suka datang kelas |
| 15 | WSP | WhatsForm | 6,418 | 203 | 30 | 6 | 214 | 14.8% | (WSP) LOCATION KLTS/Setapak |
| 16 | **FWR 13** | WhatsForm | 18,700 | 737 | **83** | 12 | 225 | 11.3% | FEB KFTY H12V3 |
| 17 | **FWR 8** | WhatsForm | 12,562 | 423 | **54** | 8 | 233 | 12.8% | KFTY DS 5 SEPT FULL |
| 18 | FWR 10 | WhatsForm | 1,678 | 73 | 7 | 1 | 240 | 9.6% | nina H2-2-Body2 |
| 19 | FWR 7 | WhatsForm | 4,090 | 145 | 16 | 2 | 256 | 11.0% | KFTY VH1 SEPT FULL |
| 20 | WSG | WhatsForm | 5,662 | 241 | 22 | 6 | 257 | 9.1% | (WSG) 1 minit V2 Sri Gombak |
| 21 | FWR 12 | WhatsForm | 6,702 | 267 | 25 | **11** | 268 | 9.4% | SKB1 V1 |
| 22 | **DIRECT WHATSFORM** | WhatsForm | 26,145 | 1,220 | **90** | **29** | 291 | 7.4% | kfty feb h19-4-b4 |

**Kreatif winning untuk keyword yang dipakai banyak kreatif.** Dipilih ikut result Meta paling banyak:

| Keyword | Bil kreatif | Kreatif winning |
|---|---|---|
| SSV | 16 | 120826 / SSV – UP-tim SHAH ALAM |
| WKG | 16 | 280826 – (WKJ) – UP-Tim 11 kajang |
| WSP | 15 | 110626 (WSP) – LOCATION KLTS 8 LATEST setapak |
| WSG | 14 | 240626 (WSG) V9 EP / SA- 1 minit V2 latest Sri Gombak |
| WMO | 5 | 050626 / testimoni 5 / WMO (TESTIMONI – improvement feedback) |
| FWR 12 | 4 | 080426 / FWR 12 / SKB1 V1 fizikal |
| FWR 8 / FWR 7 | 3 | KFTY DS 5 SEPT FULL / KFTY VH1 SEPT FULL |

### 2.3 Juara VOLUME (paling banyak enrol)

| Keyword | ENROL | BOOKING | RM/enrol |
|---|---|---|---|
| DIRECT WHATSFORM | 90 | 29 | 291 |
| **W** (WIN 5 / 3 / 17, WhatsApp) | 44 | 8 | 328 |
| FWR 13 | 83 | 12 | 225 |
| FWR 8 | 54 | 8 | 233 |
| FWR 9 | 40 | 8 | 358 |
| SSV (Shah Alam) | 31 | 7 | 478 |
| WSP | 30 | 6 | 214 |
| WPJ | 29 | 2 | 103 |

### 2.4 BOTTOM KEYWORD

**(a) Ad belanja tapi keyword tiada dalam CC2:** TEST 17 (RM1,438), TEST 33 (RM210), TEST 6 (RM126), FMO11, FMO12, FWR 94, WFM89, VPMT.

**(b) Ad belanja tapi 0 enrol.** Ada 104 keyword. Yang belanja paling besar:

| Keyword | Belanja | Lead | Ad |
|---|---|---|---|
| WFM 86 | 1,005 | 19 | H15-2-Body 2 Latest |
| FWR 57 | 756 | 24 | W1 H6+B1C-kur |
| MSV | 666 | 54 | (MSV) EP2 Maxim Sentul |
| FWR 27 | 597 | 7 | AD+ W1 H3+B3A-kur |
| WFM 91 | 562 | 15 | AOS-ads 11 repost |
| WA 15 | 560 | 30 | H18-1-B1 latest |
| WFM 95 | 537 | 11 | KFTY DS 3 SEPT FULL |
| OLW / OLD / OEW / OEG (online) | 1,672 | 48 | Feedback online / kita pindah |
| WFL4 | 494 | 16 | SA- Marketing core 3 |
| VPPJ | 411 | 8 | Angle 3 Fomo Putrajaya |
| **Siri WA 1–29 (Jun 2026, 23 keyword)** | 4,676 | 274 | Cuma **8 enrol** keseluruhan (WA 29: 3, WA 7: 2, WA 16/17/19: 1 setiap satu). Yang lain 0 enrol. RM585/enrol |

⚠️ **Pembetulan laporan versi 1:** WA 23 ("Ibu bapa dah surrender?") nampak murah ikut kos chat (RM5.90), tapi **0 enrol** daripada 30 lead. Cadangan scale WA 23 dalam versi 1 **ditarik balik**.

### 2.5 Boros: belanja tinggi, enrol rendah (patut stop atau baiki)

| Keyword | Belanja | Lead | ENROL | RM/enrol | Catatan |
|---|---|---|---|---|---|
| **WFM 36** | 3,532 | 111 | **1** | 3,532 | Hook "kawan-kawan dah lancar membaca" |
| FWR 3 | 1,573 | 70 | 1 | 1,573 | UP-Tim 2 |
| ONL (online) | 4,140 | 450 | 5 | 828 | Lead banyak, enrol sangat sedikit |
| WSK (Seri Kembangan) | 2,681 | 103 | 3 | 894 | |
| FWR 60 / FWR 45 / FWR 63 | 1,746–1,779 setiap satu | 54–60 | 2–3 | 590–890 | |
| FWR 43 | 2,167 | 88 | 4 | 542 | Marketing core 3 |
| FWR 4 | 8,655 | 362 | 18 | 481 | Hook "lancar bercakap tapi bila baca tersekat" |
| SSV | 14,804 | 565 | 31 | 478 | Volume ok, tapi mahal. Hook homework |

---

## 3. Analisis FIZIKAL SAHAJA

Campaign online dibuang (ONLINE / KELAS ONLINE / ONL). Fizikal = **98% belanja MO2**.

| | Fizikal |
|---|---|
| Keyword dipadankan | 188 |
| Belanja | RM263,616 |
| Lead CC2 | 13,472 |
| **ENROL** | **874** |
| BOOKING (+TCE) | 224 |
| **RM/enrol** | **RM302** |
| Lead→Enrol | 6.5% |

Ranking fizikal **sama** dengan jadual 2.2 dan 2.3, sebab semua winning keyword ialah kelas fizikal.

**Online sebagai perbandingan:** RM5,886 untuk 6 enrol (RM1,001/enrol, 1.2%). Ikut arahan kau, fokus Pantas Baca fizikal dulu.

### 3.1 Testing 2 Fizikal (090326 / TESTING 2 / WHATSFORM / TOFU)

- RM139k, 126 ad, **416 enrol**, RM335/enrol.
- **Bawa naik / kekalkan:**
  - DIRECT WHATSFORM: 90 enrol
  - FWR 13: 83 enrol, RM225
  - FWR 8: 54 enrol, RM233
  - FWR 5: RM137
  - FWR 10: RM240
  - FWR 7: RM256
- **Stop / baiki:**
  - WFM 36: 1 enrol
  - FWR 3: 1 enrol
  - FWR 60, 45, 63, 43: RM540–890 setiap enrol
  - FWR 4: RM481

### 3.2 Corak yang menang dalam fizikal

| Corak | Bukti | Kenapa menang |
|---|---|---|
| **Hook lokasi spesifik** "📍[KAWASAN]❗" | SEKSYEN7 RM90, WPJ RM103, KAJANG RM128, SELAYANG RM154, STP RM167 | Parent nampak "dekat rumah aku". Lead jadi lebih serius (kadar enrol 11–15%) |
| **Hook "INI SEBAB KENAPA"** (terangkan punca) | FWR 13 (83 enrol), FWR 8 (54 enrol) | Bagi parent sebab, bukan cuma menakutkan |
| **Hook "belajar seronok"** | DIRECT WHATSFORM (90 enrol, 29 booking) | Positif, kurangkan rasa takut parent |
| **Testimoni + lokasi** | WSTP, WGT, MOI5, MOT8, AMT10 | Bukti sosial dari parent kawasan sama |
| **Poster untuk lokasi** | SEKSYEN7, KAJANG, SELAYANG, STP, MSP | Poster cukup untuk "cawangan dibuka". Murah untuk dihasilkan |

### 3.3 Analisis mendalam: WINNING lawan KALAH

**(a) Nada hook ialah faktor paling besar**

| Jenis hook | Contoh ad | ENROL | RM/enrol |
|---|---|---|---|
| 🟢 Terangkan punca: "INI SEBAB KENAPA / MASALAH SEBENAR / INI TANDA AWAL" | FWR 13, FWR 8, FWR 12, FWR 10 | 83 / 54 / 25 / 7 | 225–268 |
| 🟢 Positif: "BELAJAR SERONOK", "Tak perlu risau lagi" | DIRECT WHATSFORM, WSTP, WAT | 90 / 8 / 7 | 179–291 |
| 🟢 Lokasi: "📍[KAWASAN]❗" | SEKSYEN7, WPJ, KAJANG, SELAYANG, WSP | 21 / 29 / 10 / 6 / 30 | **90–214** |
| 🔴 Desak / takut: "PARENTS WAJIB RISAU", "SANGGUP KE", "TUNGGU APA LAGI" | FWR 63, FWR 60, FWR 45 | 3 / 2 / 2 | 590–890 |
| 🔴 Bandingkan dengan kawan | WFM 36 | 1 | 3,532 |
| 🔴 Dakwaan nombor besar: "Lebih 50,000 pelajar" | FWR 45 | 2 | 873 |
| 🔴 Hook terlalu umum / "macam lagu" | FWR 4 ("lancar bercakap & ikut lagu") | 18 | 481 |

**(b) CTR tinggi ≠ enrol**
- FWR 3: CTR **17.6%**, purata tonton **19s**, ThruPlay 47%. Tapi cuma **1 enrol** (RM1,573).
- Engagement tinggi tak bermakna parent yang serius. Jadi **jangan pilih winner ikut CTR atau ThruPlay**.

**(c) Panjang video**
- Juara volume yang retention paling tinggi semuanya 30–43s:
  - FWR 8: 30s, ThruPlay 15.8%
  - FWR 12: 36s, ThruPlay 13.7%
  - DIRECT WHATSFORM: 43s, ThruPlay 13.7%
- Video 50–65s purata tonton cuma 3–4s.
- Tapi video pendek dengan hook salah (WFM 36, 23s) tetap kalah. **Hook dulu, baru panjang video.**

**(d) Destinasi lead**
- Testimoni yang guna WhatsApp (MOT8, MOI5, AMT10) murah per chat, tapi kadar enrol 2–6%.
- Testimoni yang guna WhatsForm (WSTP, WGT, WAT) kadar enrol **9–11%**.

**(e) Format**
- Poster lokasi (SEKSYEN7, KAJANG, SELAYANG, STP, MSP) setanding, malah lebih murah daripada video lokasi.
- Untuk cawangan, poster yang bagus pun cukup.

**(f) Umur sasaran ikut hook**
- Hook "dah sekolah" (FWR 13, FWR 8, SEKSYEN7) sesuai untuk 7–9 tahun.
- Hook "persediaan Tahun 1" (FWR 12) sesuai untuk 5–7 tahun.
- Kedua-dua menang. Teruskan **dua sudut ni secara berasingan**.

### 3.4 Ringkasan error keyword

Senarai penuh ada dalam `senarai-error-keyword-MO2-2026.csv`.

| Jenis error | Bil | Paling besar |
|---|---|---|
| A. Keyword dalam CC2 tak padan dengan mana-mana ad MO2 | 137 | "No keyword" (267 lead, **60 enrol**) · "W" (1,510 lead, 44 enrol) · mesej "Hello! can I get more info on this?" (110 lead, 11 enrol) · DM IG / DM FB |
| B. Ad belanja tapi keyword tiada dalam CC2 | 12 | WIN 5 (RM7,471) · WIN 3 (RM4,696) · WIN 17 (RM2,268) · TEST 17 (RM1,438) |
| C. Keyword dalam nama ad ≠ link WhatsForm | 16 | (WKJ) Kajang guna link /wkg · WFM88 guna /wfm86 · WFM89 guna /wfm88 · FWR 1–7 guna ID rawak |
| D. Ejaan keyword tak seragam dalam CC2 | 22 | "FWR 13" vs "FWR13" vs "FWR1 3" · "FWR 9" vs "FWR  9" |
| E. Satu keyword dipakai banyak kreatif | 14 | SSV (16 kreatif) · WKG (16) · WSP (15) · WSG (14) · PCS 26 (13) |
| F. Status kosong dalam CC2 | 11 bulan | **10,041 lead FB tiada status** (April paling banyak: 2,209) |

**Kesan kepada analisis:**
- Ada **60 enrol "No keyword"** dan **44 enrol "W"** yang tak dapat dikreditkan kepada mana-mana ad.
- Error jenis E pula buat kita tak tahu kreatif mana yang sebenarnya menang. Contoh: dalam SSV, kreatif mana yang bawa 31 enrol tu?

---

## 4. Struktur Skrip Winning Fizikal (Pantas Baca)

Struktur ni diambil daripada ad yang paling banyak ENROL (FWR 13, FWR 8, DIRECT WHATSFORM, WPJ, SEKSYEN7). Bahagian yang langgar peraturan brand dah dibuang.

### 4.1 Struktur COPY (primary text)

```
1. HOOK BRACKET (baris 1, ≤ 12 perkataan)
   [📍 KAWASAN❗] / [INI SEBAB KENAPA 💥] / [BELAJAR SERONOK❗]
   + satu situasi yang parent kenal

2. EMPATI (2–3 baris)
   "Kami faham perasaan ibu ayah. Ramai ibu bapa berkongsi dengan kami…"
   "Baru beberapa minit ajak membaca, anak dah mula meragam atau mengelak."
   "Jangan risau, ibu ayah bukan seorang saja yang lalui situasi ni ❤️"

3. PENYELESAIAN (2 baris)
   Program "Pantas Baca" Minda Optima, sejak 1995.
   Untuk kanak-kanak seawal 4 tahun 6 bulan.
   Langkah demi langkah, ikut kemampuan setiap anak.

4. TESTIMONI (1 petikan sebenar, dengan izin)
   "…" – Puan [nama]

5. ✅ SENARAI KELEBIHAN (5–6 tick)
   ✅ Pembelajaran 1-to-1 secara bergilir   ← WAJIB
   ✅ Lancar membaca tanpa mengeja
   ✅ Kaedah santai dan menarik
   ✅ Tak kenal huruf pun boleh mula
   ✅ Kelas kecil, maksimum 8 orang
   ✅ Berpengalaman sejak 1995

6. LOKASI
   📍 KELAS MEMBACA FIZIKAL [KAWASAN]
   [alamat penuh]

7. CTA (satu sahaja)
   "Slot terhad. Tekan butang di bawah untuk tanya slot."
```

### 4.2 Headline cadangan (ganti "22 Sesi")

| ❌ Buang | ✅ Guna |
|---|---|
| Best Result Anak Lancar Baca Dalam 22 Sesi! 🚀 | **[KAWASAN]! Kelas Membaca 1-to-1 Secara Bergilir Kini Dibuka** |
| | **Lancar Membaca Tanpa Mengeja, Ikut Kemampuan Anak** |
| | **Sejak 1995: Kelas Membaca Fizikal 1-to-1 Bergilir** |
| | **Slot Terhad: Kelas Membaca Fizikal [KAWASAN]** |

### 4.3 Ayat ganti "janji hasil" (ikut kemampuan anak)

| ❌ Elak | ✅ Ganti dengan |
|---|---|
| "Lancar baca dalam 22 sesi" | "Setiap anak belajar ikut rentak dan kemampuan sendiri" |
| "Dijamin mudah & terbukti berkesan" | "Kaedah yang dah digunakan sejak 1995" |
| "Membantu ribuan / 50,000 kanak-kanak" | "Membantu ramai kanak-kanak sejak 1995" (atau guna nombor sebenar kalau ada data) |
| "Anak anda dah betul-betul lancar ke?" | "Ramai ibu ayah perasan bacaan anak masih tersekat-sekat" |
| "Jangan tunggu sampai ketinggalan" | "Lagi awal mula, lagi selesa anak bina asas membaca" |
| "Tak kenal huruf pun boleh baca" | "Tak kenal huruf pun boleh mula" |
| "Pusat tuisyen" | "Kelas membaca fizikal" |

### 4.4 Sasaran umur ikut sudut

| Sudut | Umur sasaran | Contoh hook |
|---|---|---|
| Persediaan Tahun 1 | **5, 6, 7 tahun** | "[📍 KAJANG❗] Nak anak lebih yakin membaca sebelum masuk Tahun 1?" |
| Dah sekolah (homework, kelas) | **7, 8, 9 tahun** | "[INI SEBAB KENAPA 💥] homework jadi lambat bila bacaan masih tersekat-sekat" |
| Umur minimum dalam copy | **4 tahun 6 bulan** | "Untuk kanak-kanak seawal 4 tahun 6 bulan" |

### 4.5 Struktur VIDEO (ikut data retention)

Purata tonton 3–6 saat sahaja. Jadi:

| Masa | Isi |
|---|---|
| 0–3s | Teks hook atas skrin + visual paling kuat (anak membaca / ibu lega / papan tanda centre) |
| 3–10s | Situasi parent (empati) |
| 10–20s | Kelas 1-to-1 secara bergilir. Tunjuk guru bagi giliran |
| 20–25s | Testimoni pendek ATAU lokasi centre |
| 25–30s | CTA: "Slot terhad, tekan butang untuk tanya slot" |

Panjang ideal: **20–30 saat**.

---

## 5. Green Flag & Red Flag

### 🟢 GREEN FLAG (ikut data ENROL + peraturan brand)

| # | Green flag | Bukti |
|---|---|---|
| 1 | Nama kawasan di baris pertama "📍[KAWASAN]❗" | SEKSYEN7, WPJ, KAJANG, SELAYANG, STP: RM90–167/enrol |
| 2 | Terangkan punca: "INI SEBAB KENAPA…" | FWR 13 (83 enrol), FWR 8 (54) |
| 3 | Nada positif: "Belajar seronok", "anak suka datang kelas" | DIRECT WHATSFORM (90 enrol, 29 booking), WAT |
| 4 | Testimoni parent kawasan sama | WSTP, WGT, AMT10, MOI5, MOT8 |
| 5 | "1-to-1 secara bergilir" | Wajib, ada dalam semua winning ad |
| 6 | "Tanpa mengeja", "sejak 1995", "maksimum 8 orang" | Fakta brand yang sah |
| 7 | Empati: "Ibu ayah bukan seorang" | WA 23, kelas petang Melawati/Bangi |
| 8 | "Kelas membaca fizikal" | Ganti "pusat tuisyen" |
| 9 | "Slot terhad" (dibenarkan) | — |
| 10 | Lead WhatsForm untuk TOFU | Kadar enrol 9–15% berbanding WhatsApp 2–5% |

### 🔴 RED FLAG

| # | Red flag | Bukti / sebab |
|---|---|---|
| 1 | **"22 sesi"** atau apa-apa tempoh / bilangan hari | Peraturan brand: tak janji hasil. Masih ada dalam headline banyak ad, termasuk ad kelas petang Okt 2026, Shah Alam dan lokasi |
| 2 | **Bandingkan dengan kawan** ("kawan-kawan dah lancar…") | WFM 36: RM3,532 untuk 1 enrol |
| 3 | Statistik tanpa sumber ("27% murid Tahun 1", "1 daripada 4", "50,000 kanak-kanak") | Risiko polisi + tak dapat disahkan |
| 4 | "Dijamin", "terbukti berkesan", "ribuan" | Dakwaan berlebihan |
| 5 | "Anak anda + masalah" ("anak anda dah betul-betul lancar ke?") | Risiko polisi Meta (personal attributes) |
| 6 | Harga, tawaran, sesi penilaian percuma | Peraturan brand |
| 7 | "Pusat tuisyen" sebagai label utama | Tak digalakkan |
| 8 | Nada takut berlebihan ("ketinggalan", "jangan tunggu") | Tak menang dalam data. Yang positif lebih baik |
| 9 | Ukur kejayaan guna kos/chat WhatsApp sahaja | WhatsApp murah tapi enrol 2–5%. Ukur ikut ENROL |
| 10 | Video 45–60 saat dengan bukti di hujung | Orang tonton 3–6 saat sahaja |

---

## 6. Cadangan tindakan

1. **Scale:** FWR 13, FWR 8, DIRECT WHATSFORM, WPJ, SEKSYEN7 (Shah Alam poster), KAJANG, SELAYANG.
2. **Gandakan format lokasi:** buat versi "📍[KAWASAN]❗" untuk setiap centre, guna poster dan video lokasi. Format ni paling murah ikut enrol.
3. **Stop:** WFM 36, FWR 3, FWR 60, FWR 45, FWR 63, WSK. Semak semula ONL (online).
4. **Buang "22 sesi"** dari semua headline ad aktif. Ganti dengan headline di 4.2.
5. **Testimoni retargeting:** uji guna WhatsForm (bukan WhatsApp), sebab kualiti lead WhatsForm lebih tinggi.
6. **Laporan mingguan:** ukur **RM/enrol**, bukan RM/result Meta.

---

## 7. Keputusan yang dah disahkan & yang masih tinggal

**Dah disahkan:**
- **BOOKING TCE = BOOKING.** TCE ialah Booking Trial Kelas Eksklusif, hasil follow-up dan promo team sales. Dalam laporan ni ia dikira sama macam booking biasa.
- **MO4 / MO5 tidak dimasukkan.** Akaun tu baru 1–2 bulan.
- **Keyword:** ambil dari nama ad. Kalau tiada, dari adset. Kalau tiada lagi, dari hujung link WhatsForm.

- **WIN 5 / 3 / 17 = W.** Disahkan melalui mesej auto WhatsApp.
- **TEST 17 / 33 / 6:** tiada mesej auto dan tiada dalam CC2, jadi dikira **bottom**.
- **Ejaan berbeza** (FWR 13 / FWR13 / FWR1 3) dikira keyword sama.
- **Status kosong** dikira tak convert.
- **"No keyword"** diabaikan.
- **Satu keyword banyak kreatif:** kreatif yang result Meta paling banyak dikira winning.

**Masih tinggal:**
1. **Tab Sept 26:** header kolum H tertulis "COLUMN 8". Aku anggap kolum tu masih status.

Fail lain:
- `storyboard-winning-MO2.md`: 13 storyboard untuk winning ads.
- `senarai-error-keyword-MO2-2026.csv`: senarai penuh error keyword.

Fail sokongan: `keyword-meta-MO2-2026.csv`. Ada 212 keyword dengan belanja, result Meta, lead CC2, ENROL, BOOKING, RM/enrol dan kadar enrol.
