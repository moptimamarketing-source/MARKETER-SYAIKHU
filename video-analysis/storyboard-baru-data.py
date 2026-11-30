# 35 storyboard baru. Shot: (t0,t1,seg,who,scene,loc,caps,vis,say)
# caps: list of (text, 'y'|'')  ; scenes: class card night road school street shop car end
CTA = "Slot terhad. Tekan butang di bawah untuk tanya slot."
def cta(t0, t1, who="Cikgu", vis="Cikgu tuding ke bawah, logo Minda Optima muncul", say=CTA):
    return (t0, t1, "cta", who, "end", "Kad akhir", [("SLOT TERHAD", "y"), ("TANYA SLOT", "")], vis, say)

SRC = {
 "v1": dict(kod="kfty-feb-h19-4-b4-fizikal", kw="DIRECT WHATSFORM", name="Jangan Paksa Anak Membaca", enrol=90, pola="Kontrarian positif: \"jangan paksa macam kita dulu\" + label kelas fizikal sejak 1995."),
 "v2": dict(kod="FEB-KFTY-H12V3-1", kw="FWR 13", name="Anak Dah 6 Tahun, Tak Lancar Baca", enrol=83, pola="Masalah umur spesifik (6 tahun / Tahun 1) + green screen + bukti anak membaca di rumah."),
 "v3": dict(kod="KFTY-DS-5-SEPT-FULL", kw="FWR 8", name="Perasan Tak? Masih Merangkak", enrol=54, pola="Satu take duduk, tenang, 30 s; terangkan kenapa merangkak membaca susahkan faham buku teks."),
 "v4": dict(kod="KFTY-DS-1-SEPT-FULL-1", kw="FWR 9", name="Anak 4 Tahun Dah Kenal Huruf?", enrol=40, pola="Gaya street interview + pattern interrupt (\"BETUL KE NI?!\"); sudut mula awal."),
 "v5": dict(kod="SKB1-V1", kw="FWR 12", name="Belum Pandai Baca? Umur 6 Tahun", enrol=25, pola="Grafik main-main: sticker, teks 3D, kesan amaran; tenaga tinggi."),
 "v6": dict(kod="KFTY-VH1-SEPT-FULL-1", kw="FWR 7", name="Parents Perasan Tak! (sinematik)", enrol=16, pola="Pembukaan sinematik, wide-angle lucu, koridor kelas kaca, bukti audio anak membaca ayat penuh."),
 "v7": dict(kod="nina-H2-2-Body2-fizikal", kw="FWR 10", name="Anak Selalu Merungut Susah Baca?", enrol=7, pola="Lakonan ekspresi + bukti sosial paling kuat (grid testimoni ibu bapa, baca menu/buku cerita)."),
}

N = []
def add(src, name, style, target, age, hook, headline, why, facts, shots, shoot):
    i = len(N) + 1
    N.append(dict(id=f"n{i:02d}", code=f"N{i:02d}", src=src, name=name, style=style, target=target, age=age,
                  hook=hook, headline=headline, why=why, facts=facts, shots=shots, dur=shots[-1][1], shoot=shoot))

# ---------- V1 · Jangan paksa (kontrarian positif) ----------
add("v1","Dulu Kita Belajar Macam Ni","Throwback / nostalgia","TOFU · WhatsForm","5–7 tahun",
 "[INGAT TAK❓] Dulu kita belajar eja A-B-C satu-satu. Anak kita boleh belajar dengan cara lain 📚",
 "Kelas Membaca Fizikal, Tanpa Mengeja",
 "V1 menang dengan kontrarian positif \"jangan paksa macam kita dulu\". Idea ni guna nostalgia ibu bapa sendiri supaya mereka setuju tanpa rasa dipersalahkan.",
 {"Bakat":"1 cikgu","Lokasi":"Meja di centre + kelas","Prop":"Buku eja lama / kad ABC lama, kad Pantas Baca","Bunyi":"Muzik retro lembut → muzik ceria"},
 [(0,3,"hook","Cikgu","card","Meja, buku lama",[("INGAT TAK❓",""),("DULU KITA EJA A-B-C","y")],"Cikgu angkat buku eja lama (warna pudar), filter vintaj","Ingat tak dulu kita belajar eja A-B-C satu-satu?"),
  (3,9,"body","Cikgu","card","Meja",[("SEKARANG ADA","") ,("CARA LAIN","y")],"Cikgu letak buku lama, ambil kad Pantas Baca; filter vintaj hilang, warna terang","Anak kita tak perlu lalui cara yang sama."),
  (9,17,"body","Cikgu (VO)","class","Kelas",[("TANPA MENGEJA","y"),("TANPA HAFAL","")],"Anak bunyikan kad dan terus baca, guru angguk","Di Pantas Baca, anak bunyikan dan terus baca. Tanpa mengeja, tanpa hafal."),
  (17,24,"body","Cikgu (VO)","class","Kelas, 3–4 murid",[("1-TO-1","y"),("SECARA BERGILIR","")],"Guru beri giliran seorang demi seorang","Setiap anak dapat giliran 1-to-1 secara bergilir, ikut kemampuan dia."),
  cta(24,28)],
 ["Buku eja lama / kad ABC lama sebagai prop","Grade warna vintaj untuk 0–9 s","Kad Pantas Baca close-up","Kelas sebenar, consent ibu bapa"])

add("v1","Rumah vs Kelas (bukan salah ibu ayah)","Split-screen lakonan ringan","TOFU · WhatsForm","5–7 tahun",
 "[BUKAN SALAH IBU AYAH ❤️] Kadang-kadang anak cuma perlukan cara yang berbeza 📚",
 "Cara Berbeza, Anak Lebih Seronok",
 "Ambil semangat \"jangan paksa\" dari V1 tapi elak menyalahkan ibu bapa. Split-screen buat beza cara nampak jelas dalam 3 saat.",
 {"Bakat":"1 ibu (pelakon), 1 anak (consent), 1 guru","Lokasi":"Ruang tamu + kelas","Prop":"Buku latihan, kad bacaan","Bunyi":"Muzik tenang"},
 [(0,3,"hook","Tiada","night","Split: rumah | kelas",[("BUKAN SALAH",""),("IBU AYAH ❤️","y")],"Kiri: ibu letih ajar anak eja. Kanan: anak senyum dalam kelas","(muzik)"),
  (3,9,"body","VO","night","Rumah",[("ANAK CUMA PERLUKAN","") ,("CARA BERBEZA","y")],"Ibu tarik nafas, peluk anak","Kadang-kadang anak cuma perlukan cara yang berbeza."),
  (9,17,"body","VO","class","Kelas",[("BUNYIKAN,",""),("TERUS BACA","y")],"Guru tunjuk kad, anak baca terus","Di kelas membaca fizikal Pantas Baca, anak bunyikan dan terus baca."),
  (17,23,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Giliran seorang demi seorang","Guru beri giliran 1-to-1 secara bergilir. Kelas kecil, maksimum 8 orang."),
  cta(23,27,"VO","Logo + papan tanda centre")],
 ["Rakam babak rumah dan kelas dengan sudut sama untuk split-screen","Ibu: ekspresi letih, bukan marah","Consent ibu bapa"])

add("v1","3 Benda Kami Tak Buat","Senarai jari (talking head)","TOFU · WhatsForm","5–8 tahun",
 "[3 BENDA KAMI TAK BUAT ✋] dalam kelas membaca Pantas Baca 📚",
 "3 Benda Kami Tak Buat Dalam Kelas",
 "Format senarai jelas dan mudah diingat. Ulang mesej V1 (tak paksa) dalam bentuk 3 janji proses (bukan janji hasil).",
 {"Bakat":"1 cikgu","Lokasi":"Depan logo Minda Optima","Prop":"Tiada","Bunyi":"Bunyi 'ding' setiap nombor"},
 [(0,3,"hook","Cikgu","street","Depan logo",[("3 BENDA","y"),("KAMI TAK BUAT",""),],"Cikgu angkat 3 jari, senyum","Ada 3 benda yang kami tak buat dalam kelas."),
  (3,8,"body","Cikgu","street","Depan logo",[("1. TAK PAKSA","y"),("MENGEJA","")],"Turun 1 jari","Satu, kami tak paksa anak mengeja."),
  (8,13,"body","Cikgu","street","Depan logo",[("2. TAK PAKSA","y"),("HAFAL","")],"Jari kedua","Dua, kami tak suruh anak hafal suku kata."),
  (13,19,"body","Cikgu","class","Kelas",[("3. TAK BIAR ANAK","y"),("TUNGGU LAMA","")],"B-roll guru beri giliran","Tiga, kami tak biar anak tunggu lama. Setiap anak dapat giliran 1-to-1 secara bergilir."),
  cta(19,24)],
 ["Satu take untuk setiap nombor","B-roll giliran 1-to-1","Kapsyen nombor besar"])

add("v1","Bunyi Kelas Pantas Baca","ASMR / tanpa wajah","TOFU · WhatsForm","5–7 tahun",
 "[DENGAR NI 🎧] Bunyi anak membaca dalam kelas Pantas Baca",
 "Dengar Sendiri Anak Membaca",
 "Bukti paling kuat dalam V1–V6 ialah klip anak membaca. Format tanpa wajah ini fokus pada bunyi bacaan sebenar, sesuai untuk tontonan tanpa skrin penuh.",
 {"Bakat":"Tangan guru & anak sahaja","Lokasi":"Meja kelas","Prop":"Kad bacaan, buku cerita, pensel penunjuk","Bunyi":"Audio asli kelas, tiada muzik"},
 [(0,3,"hook","Tiada","card","Close-up kad",[("DENGAR NI 🎧","y")],"Jari kecil atas kad, bunyi anak mula membaca","(suara anak membaca)"),
  (3,10,"body","Anak","card","Close-up buku",[("BUNYIKAN,",""),("TERUS BACA","y")],"Pensel guru ikut perkataan, anak baca","(suara anak membaca ayat pendek)"),
  (10,16,"body","Guru","card","Close-up meja",[("1-TO-1","y"),("SECARA BERGILIR","")],"Tangan guru pindah ke buku anak seterusnya","Okay, giliran kamu pula. (VO: Setiap anak dapat giliran 1-to-1 secara bergilir.)"),
  (16,22,"body","Anak","card","Close-up buku",[("TANPA","y"),("MENGEJA","")],"Anak kedua baca","(suara anak membaca)"),
  cta(22,26,"VO","Teks atas latar meja kelas","Kelas membaca fizikal Pantas Baca. Slot terhad.")],
 ["Mikrofon dekat meja (lavalier)","Hanya tangan, tiada muka kanak-kanak","Rakam 3–4 anak membaca"])

add("v1","Cikgu Jawab Komen","Reply komen (talking head)","TOFU · WhatsForm","5–8 tahun",
 "[CIKGU JAWAB 💬] \"Anak saya tak suka baca buku, macam mana?\"",
 "Cikgu Jawab: Anak Tak Suka Baca",
 "Format jawab komen terasa organik dan bina kepercayaan. Soalan dipilih dari keluhan biasa ibu bapa (rujuk hook V1 & V7).",
 {"Bakat":"1 cikgu","Lokasi":"Kelas kosong","Prop":"Sticker komen di skrin","Bunyi":"Tiada muzik / sangat perlahan"},
 [(0,3,"hook","Cikgu","class","Kelas",[("\"ANAK SAYA TAK SUKA",""),("BACA BUKU\"","y")],"Sticker komen muncul sebelah cikgu","Ada ibu tanya: anak saya tak suka baca buku, macam mana?"),
  (3,10,"body","Cikgu","class","Kelas",[("SELALUNYA BUKAN","") ,("SEBAB MALAS","y")],"Cikgu senyum faham","Selalunya bukan sebab malas. Bila membaca masih susah, anak memang akan elak."),
  (10,17,"body","Cikgu (VO)","class","Kelas",[("KAEDAH","y"),("SANTAI","")],"B-roll anak gelak, baca kad","Sebab tu kami guna kaedah santai, tanpa mengeja."),
  (17,22,"body","Cikgu","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu tunjuk ruang kelas","Setiap anak dapat giliran 1-to-1 secara bergilir."),
  cta(22,26)],
 ["Template sticker komen","Komen sebenar (izin) atau soalan umum","B-roll anak gembira"])

# ---------- V2 · 6 tahun / Tahun 1 ----------
add("v2","Kalendar Tahun 1","Countdown visual","TOFU · WhatsForm","5–6 tahun",
 "[TAHUN 1 DAH DEKAT 📅] Satu persediaan yang ramai ibu ayah fikirkan",
 "Persediaan Membaca Sebelum Tahun 1",
 "V2 menang dengan umur spesifik (6 tahun) dan Tahun 1. Kalendar beri rasa persediaan, bukan rasa takut.",
 {"Bakat":"1 ibu, 1 anak 6 tahun, guru","Lokasi":"Rumah + kelas","Prop":"Kalendar dinding, beg sekolah","Bunyi":"Bunyi kertas kalendar diselak"},
 [(0,3,"hook","Tiada","school","Rumah",[("TAHUN 1",""),("DAH DEKAT 📅","y")],"Tangan selak kalendar ke Januari","(bunyi kalendar)"),
  (3,9,"body","VO","school","Rumah",[("BAJU ✓  BEG ✓","") ,("MEMBACA?","y")],"Ibu tanda checklist: baju, beg, kasut","Baju sekolah dah ada, beg pun dah beli. Membaca?"),
  (9,17,"body","VO","class","Kelas",[("UNTUK UMUR","y"),("5–7 TAHUN","")],"Anak 6 tahun dapat giliran guru","Pantas Baca untuk kanak-kanak seawal 4 tahun 6 bulan. 1-to-1 secara bergilir, tanpa mengeja."),
  (17,23,"body","VO","school","Rumah",[("LEBIH SELESA","y"),("MASUK TAHUN 1","")],"Anak baca buku cerita pada ibu","Lagi awal mula, lagi selesa anak masuk Tahun 1."),
  cta(23,27,"VO","Logo")],
 ["Kalendar dinding sebenar","Barang sekolah baru (tiada logo sekolah)","Consent ibu bapa"])

add("v2","Beg Sekolah Pertama","Mini cerita emosi","TOFU · WhatsForm","5–6 tahun",
 "[BEG SEKOLAH PERTAMA 🎒] Momen yang setiap ibu ayah ingat",
 "Bersedia Membaca Sebelum Tahun 1",
 "Emosi positif menggantikan nada takut V2. Masih guna sudut umur 6 tahun dan Tahun 1.",
 {"Bakat":"Ibu + anak 6 tahun (consent)","Lokasi":"Ruang tamu + kelas","Prop":"Beg sekolah baru","Bunyi":"Muzik piano lembut"},
 [(0,3,"hook","Anak","school","Ruang tamu",[("BEG SEKOLAH","") ,("PERTAMA 🎒","y")],"Anak cuba beg baru, pusing depan ibu","(ketawa anak)"),
  (3,9,"body","Ibu (VO)","school","Ruang tamu",[("SATU LAGI","") ,("PERSEDIAAN","y")],"Ibu senyum, betulkan tali beg","Beg dah ada. Satu lagi persediaan yang saya nak: dia selesa membaca."),
  (9,17,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Anak dalam kelas, giliran guru","Pantas Baca: kelas membaca fizikal, 1-to-1 secara bergilir, ikut kemampuan anak."),
  (17,23,"body","Anak","school","Ruang tamu",[("YAKIN","y"),("MEMBACA","")],"Anak baca label buku teks dengan beg di bahu","(anak membaca)"),
  cta(23,27,"VO","Logo")],
 ["Beg sekolah baru","Cahaya tingkap pagi","Consent ibu bapa"])

add("v2","Green Screen: Kelas Tahun 1","Green screen POV","TOFU · WhatsForm","5–7 tahun",
 "[MASUK KELAS TAHUN 1 🏫] Ini antara yang anak akan jumpa pada minggu pertama",
 "Kenal Buku Teks Tahun 1",
 "V2 guna green screen 3D dengan berkesan. Idea ini guna latar kelas Tahun 1 untuk tunjuk apa yang anak akan baca, dan cara bersedia.",
 {"Bakat":"1 cikgu","Lokasi":"Green screen → latar kelas 3D","Prop":"Contoh muka surat buku teks (umum)","Bunyi":"Bunyi loceng sekolah"},
 [(0,3,"hook","Cikgu","school","Green screen kelas 3D",[("MINGGU PERTAMA",""),("TAHUN 1 🏫","y")],"Cikgu cutout depan kelas 3D, loceng berbunyi","Minggu pertama Tahun 1, anak akan jumpa ni."),
  (3,9,"body","Cikgu","school","Green screen buku teks",[("AYAT","y"),("PENDEK","")],"Muka surat buku teks muncul sebelah cikgu","Ayat-ayat pendek dalam buku teks."),
  (9,17,"body","Cikgu (VO)","class","Kelas sebenar",[("BUNYIKAN,",""),("TERUS BACA","y")],"B-roll anak membaca ayat pendek","Di Pantas Baca, anak belajar bunyikan dan terus baca, tanpa mengeja."),
  (17,23,"body","Cikgu","class","Kelas sebenar",[("1-TO-1","y"),("BERGILIR","")],"Guru beri giliran","Setiap anak dapat giliran 1-to-1 secara bergilir."),
  cta(23,27)],
 ["Green screen + latar kelas 3D","Contoh muka surat umum (bukan scan buku berhak cipta)","B-roll kelas sebenar"])

add("v2","Checklist 30 Saat","Teks atas kertas","TOFU · WhatsForm","5–6 tahun",
 "[CHECKLIST 30 SAAT ✅] Untuk ibu ayah yang anaknya nak masuk Tahun 1",
 "Checklist Membaca Sebelum Tahun 1",
 "Format checklist beri nilai segera (orang save & share). Ikut sudut persediaan V2 tanpa menakutkan.",
 {"Bakat":"Tangan cikgu menulis","Lokasi":"Meja","Prop":"Kertas A4, marker","Bunyi":"Bunyi marker menulis"},
 [(0,3,"hook","Tiada","card","Kertas A4",[("CHECKLIST","y"),("30 SAAT ✅","")],"Tangan tulis tajuk atas kertas","(bunyi marker)"),
  (3,12,"body","VO","card","Kertas A4",[("☐ KENAL HURUF","") ,("☐ BUNYI SUKU KATA","y")],"Tangan tulis 3 item satu demi satu","Kenal huruf? Boleh bunyikan suku kata? Boleh baca ayat pendek?"),
  (12,17,"body","VO","card","Kertas A4",[("BELUM SEMUA?",""),("TAK APA ❤️","y")],"Tangan lukis hati kecil","Kalau belum semua, tak apa. Setiap anak ikut rentak sendiri."),
  (17,23,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas","Di Pantas Baca, guru bimbing 1-to-1 secara bergilir, langkah demi langkah."),
  cta(23,27,"VO","Kertas dengan tulisan 'Tanya slot ⬇️'")],
 ["Kertas A4 putih, marker hitam tebal","Rakam dari atas (top-down)","Tulisan besar, jelas"])

add("v2","Ayah Hantar, Ayah Cerita","Testimoni bapa","TOFU · WhatsForm","5–7 tahun",
 "[AYAH CERITA 👨‍👧] \"Saya yang hantar dia setiap minggu\"",
 "Cerita Ayah di Pantas Baca",
 "Hampir semua testimoni ialah ibu. Suara ayah ialah sudut baru. Bukti sebenar (anak membaca) ikut corak V2.",
 {"Bakat":"1 ayah sebenar (izin bertulis) + anak","Lokasi":"Luar centre + dalam kereta","Prop":"Tiada","Bunyi":"Mikrofon klip"},
 [(0,3,"hook","Ayah","car","Dalam kereta",[("\"SAYA YANG HANTAR",""),("DIA SETIAP MINGGU\"","y")],"Ayah di tempat duduk pemandu, anak di belakang","Saya yang hantar dia setiap minggu."),
  (3,12,"body","Ayah","street","Luar centre",[("DULU…","y")],"Ayah cerita dengan ayat sendiri","Arahan: ayah cerita keadaan sebelum ni dengan ayat sendiri. Tiada tempoh/janji hasil."),
  (12,18,"body","Anak","car","Dalam kereta",[("BACA PAPAN","") ,("TANDA JALAN","y")],"Anak baca papan tanda dari tingkap kereta","(anak membaca papan tanda)"),
  (18,23,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas","Kelas membaca fizikal Pantas Baca. 1-to-1 secara bergilir."),
  cta(23,27,"VO","Logo")],
 ["Izin bertulis ayah","Kereta diparkir (selamat)","Papan tanda jalan umum"])

# ---------- V3 · Merangkak membaca, satu take ----------
add("v3","Satu Take, Satu Meja","Single take duduk","TOFU · WhatsForm","7–9 tahun",
 "[PARENTS PERASAN TAK❓] Bila bacaan masih merangkak, faham pun jadi susah 📚",
 "Bila Bacaan Lancar, Faham Jadi Mudah",
 "V3 (FWR 8) ada retention tertinggi dengan satu take duduk 10 s pertama. Idea ini kekalkan format tenang itu, tukar mesej ke punca + jalan keluar.",
 {"Bakat":"1 cikgu","Lokasi":"Meja kayu di centre","Prop":"Satu kad bacaan","Bunyi":"Tiada muzik 10 s pertama"},
 [(0,10,"hook","Cikgu","night","Meja kayu, duduk",[("BACAAN MERANGKAK",""),("= FAHAM SUSAH","y")],"Satu take medium, cikgu duduk, tangan atas meja","Parents perasan tak? Bila bacaan masih merangkak, tenaga anak habis untuk membaca. Faham pun jadi susah."),
  (10,15,"body","Cikgu","card","Meja",[("BUNYIKAN,",""),("TERUS BACA","y")],"Cikgu angkat satu kad","Sebab tu kami ajar anak bunyikan dan terus baca."),
  (15,21,"body","Cikgu (VO)","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll giliran","Setiap anak dapat giliran 1-to-1 secara bergilir, ikut kemampuan dia."),
  (21,25,"body","Anak","night","Rumah",[("LANCAR,",""),("FAHAM","y")],"Anak baca buku cerita di rumah","(anak membaca)"),
  cta(25,29)],
 ["Satu take 10 s tanpa potong","Cahaya lembut dari tepi","Klip anak membaca di rumah (izin)"])

add("v3","Eja vs Bunyi (Papan Putih)","Demo papan putih","TOFU · WhatsForm","5–8 tahun",
 "[EJA vs BUNYI ✍️] Cuba tengok beza ni dalam 20 saat",
 "Beza Mengeja dan Membunyikan",
 "Tunjuk kaedah secara konkrit (bukan dakwaan). Ikut gaya V3 yang terangkan sebab, tambah visual papan putih.",
 {"Bakat":"1 cikgu","Lokasi":"Papan putih kelas","Prop":"Marker biru & merah","Bunyi":"Bunyi marker"},
 [(0,3,"hook","Cikgu","class","Papan putih",[("EJA vs","") ,("BUNYI ✍️","y")],"Cikgu tulis 'EJA' dan 'BUNYI' dua lajur","Cuba tengok beza ni."),
  (3,10,"body","Cikgu","class","Papan putih",[("B…U… BU","") ,("K…U… KU","")],"Lajur kiri: cikgu eja huruf satu-satu, lambat","Kalau mengeja: B, U, BU. K, U, KU. Panjang kan?"),
  (10,16,"body","Cikgu","class","Papan putih",[("BU · KU","y"),("BUKU!","")],"Lajur kanan: cikgu bunyikan terus, bulatkan","Kalau bunyikan: bu, ku. Buku!"),
  (16,22,"body","Cikgu (VO)","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll anak bunyikan kad","Itu cara anak belajar di Pantas Baca, 1-to-1 secara bergilir."),
  cta(22,26)],
 ["Papan putih bersih","Tulisan besar 2 warna","Kamera statik, tripod"])

add("v3","Baca Ayat Ni Dengan Anak","Interaktif (penonton cuba)","TOFU · WhatsForm","5–7 tahun",
 "[CUBA BACA DENGAN ANAK 👀] Satu ayat, 10 saat",
 "Cuba Satu Ayat Bersama Anak",
 "Penonton diajak buat sesuatu: tontonan lebih lama. Masih tunjuk cara Pantas Baca (bunyikan, bukan eja).",
 {"Bakat":"1 cikgu","Lokasi":"Meja","Prop":"Kad ayat besar 'SAYA SUKA BACA'","Bunyi":"Bunyi jam detik"},
 [(0,3,"hook","Cikgu","card","Meja",[("CUBA BACA",""),("DENGAN ANAK 👀","y")],"Cikgu pegang kad ayat besar","Cuba baca ayat ni dengan anak sekarang."),
  (3,10,"body","Tiada","card","Close-up kad",[("SA·YA SU·KA","y"),("BA·CA","")],"Kad penuh skrin, jam 10 s","(bunyi jam detik)"),
  (10,16,"body","Cikgu","card","Meja",[("BUNYIKAN,",""),("JANGAN EJA","y")],"Cikgu tunjuk suku kata dengan jari","Bunyikan suku kata, jangan eja huruf. Sa-ya su-ka ba-ca."),
  (16,22,"body","Cikgu (VO)","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas","Inilah cara kami bimbing di kelas, 1-to-1 secara bergilir."),
  cta(22,26)],
 ["Kad ayat A3, huruf besar","Timer di skrin (edit)","Kelas sebenar"])

add("v3","Satu Muka Surat Buku Teks","Tanpa wajah, close-up buku","TOFU · WhatsForm","7–9 tahun",
 "[SATU MUKA SURAT 📖] Macam ni rupa bacaan bila anak dah selesa",
 "Selesa Membaca Buku Teks",
 "Klip anak membaca di rumah muncul dalam 5/7 winning. Idea ini jadikan bukti itu bintang utama, tanpa wajah kanak-kanak.",
 {"Bakat":"Tangan anak (consent)","Lokasi":"Meja belajar rumah","Prop":"Buku teks / buku cerita","Bunyi":"Suara anak membaca + VO perlahan"},
 [(0,3,"hook","Tiada","card","Close-up buku",[("SATU",""),("MUKA SURAT 📖","y")],"Jari anak di baris pertama","(anak mula membaca)"),
  (3,12,"body","Anak","card","Close-up buku",[],"Jari ikut ayat, bacaan berterusan","(anak membaca satu perenggan)"),
  (12,18,"body","VO","card","Close-up buku",[("TANPA","y"),("MENGEJA","")],"Jari berhenti di hujung muka surat","Tanpa mengeja, langkah demi langkah."),
  (18,23,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas","Kelas membaca fizikal Pantas Baca, 1-to-1 secara bergilir."),
  cta(23,27,"VO","Logo")],
 ["Mikrofon dekat buku","Hanya tangan anak","Pilih buku yang sesuai umur"])

add("v3","Dari Merangkak ke Berjalan","Metafora visual","TOFU · WhatsForm","5–8 tahun",
 "[DARI MERANGKAK KE BERJALAN 👣] Membaca pun macam tu, langkah demi langkah",
 "Langkah Demi Langkah, Ikut Kemampuan Anak",
 "Ambil perkataan V3 \"merangkak\" dan tukar jadi metafora positif (bayi belajar berjalan). Selari dengan \"ikut kemampuan anak\".",
 {"Bakat":"Klip bayi (keluarga staf, izin), anak, guru","Lokasi":"Rumah + kelas","Prop":"Tiada","Bunyi":"Muzik hangat"},
 [(0,3,"hook","Tiada","night","Rumah",[("DARI MERANGKAK",""),("KE BERJALAN 👣","y")],"Bayi merangkak, kemudian berdiri berpegang","(muzik)"),
  (3,9,"body","VO","night","Rumah",[("TAK ADA YANG","") ,("TERUS LARI","y")],"Bayi ambil langkah pertama","Tak ada anak yang terus berlari. Semua bermula dengan langkah kecil."),
  (9,16,"body","VO","class","Kelas",[("MEMBACA","y"),("PUN SAMA","")],"Anak bunyikan suku kata dengan guru","Membaca pun sama. Pantas Baca bimbing anak langkah demi langkah, ikut kemampuan dia."),
  (16,22,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Giliran guru","Dengan giliran 1-to-1 secara bergilir, tanpa mengeja."),
  cta(22,26,"VO","Logo")],
 ["Klip bayi dengan izin keluarga","Kelas sebenar","Muzik bebas royalti"])

# ---------- V4 · Street interview / mula awal ----------
add("v4","Vox-pop Depan Centre","Street interview ibu bapa","TOFU · WhatsForm","4.5–6 tahun",
 "[KAMI TANYA IBU AYAH 🎤] \"Anak mula belajar membaca umur berapa?\"",
 "Ibu Ayah Jawab: Bila Mula Membaca?",
 "V4 guna gaya street interview dengan mic. Idea ini tanya ibu bapa sebenar: jawapan mereka jadi bukti sosial semula jadi.",
 {"Bakat":"Cikgu dengan mic + 3–4 ibu bapa (izin)","Lokasi":"Depan centre","Prop":"Mic wireless berlogo","Bunyi":"Audio jalanan asli"},
 [(0,3,"hook","Cikgu","street","Depan centre",[("ANAK MULA MEMBACA",""),("UMUR BERAPA? 🎤","y")],"Cikgu hulur mic kepada ibu","Anak puan mula belajar membaca umur berapa?"),
  (3,12,"body","Ibu bapa","street","Depan centre",[("JAWAPAN","y"),("IBU AYAH","")],"3 klip jawapan pendek","Arahan: ibu bapa jawab dengan ayat sendiri (umur mula, kenapa pilih kelas fizikal)."),
  (12,18,"body","Cikgu","street","Depan centre",[("SEAWAL","y"),("4 TAHUN 6 BULAN","")],"Cikgu ke kamera","Di Pantas Baca, anak boleh mula seawal 4 tahun 6 bulan."),
  (18,23,"body","Cikgu (VO)","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas","Ikut kemampuan anak, 1-to-1 secara bergilir."),
  cta(23,27)],
 ["Mic berlogo Minda Optima","Borang izin setiap ibu bapa","Rakam pada petang (cahaya lembut)"])

add("v4","Huruf Ni Bunyi Apa?","Kuiz pantas kanak-kanak","TOFU · WhatsForm","4.5–6 tahun",
 "[HURUF NI BUNYI APA? 🔤] Kuiz 15 saat dengan adik-adik Pantas Baca",
 "Kuiz Bunyi Huruf Bersama Adik-adik",
 "Sudut V4 (kenal huruf & bunyi) dijadikan permainan comel yang mudah ditonton dan dikongsi.",
 {"Bakat":"Guru + 3 kanak-kanak (izin)","Lokasi":"Kelas","Prop":"Kad huruf besar","Bunyi":"Bunyi 'ding' jawapan betul"},
 [(0,3,"hook","Guru","card","Kelas",[("HURUF NI",""),("BUNYI APA? 🔤","y")],"Guru angkat kad huruf 'M'","Huruf ni bunyi apa?"),
  (3,10,"body","Anak","card","Kelas",[("MMM…","y")],"Anak jawab satu demi satu (giliran)","(anak sebut bunyi)"),
  (10,16,"body","Guru","class","Kelas",[("SATU","") ,("GILIRAN SEORANG","y")],"Guru bagi giliran anak seterusnya","Bagus! Sekarang giliran kamu."),
  (16,22,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Wide shot kelas","Begitulah kelas Pantas Baca: 1-to-1 secara bergilir, tanpa mengeja."),
  cta(22,26,"VO","Logo")],
 ["Kad huruf A4","Izin ibu bapa","Kesan 'ding' dalam edit"])

add("v4","Reaksi: Betul Ke Ni?!","Pattern interrupt / reaksi","TOFU · WhatsForm","5–6 tahun",
 "[BETUL KE NI?! 😲] Cikgu tengok semula rakaman kelas minggu ni",
 "Rakaman Kelas Minggu Ni",
 "V4 menang dengan flash \"BETUL KE NI?!\". Format reaksi guna tenaga sama, dengan bukti rakaman kelas sebenar.",
 {"Bakat":"1 cikgu","Lokasi":"Sofa / meja centre","Prop":"Tablet/telefon tunjuk klip","Bunyi":"SFX reaksi"},
 [(0,3,"hook","Cikgu","street","Meja centre",[("BETUL",""),("KE NI?! 😲","y")],"Zoom pantas ke muka cikgu terkejut gembira","Betul ke ni?!"),
  (3,10,"body","Anak","card","Klip dalam skrin",[("RAKAMAN","y"),("KELAS MINGGU NI","")],"Picture-in-picture: anak membaca ayat dalam kelas","(anak membaca)"),
  (10,16,"body","Cikgu","street","Meja centre",[("LANGKAH","y"),("DEMI LANGKAH","")],"Cikgu senyum bangga","Setiap anak ikut rentak sendiri, langkah demi langkah."),
  (16,22,"body","Cikgu (VO)","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas","Kelas membaca fizikal, 1-to-1 secara bergilir."),
  cta(22,26)],
 ["Klip kelas sebenar (izin)","Zoom + flash dalam edit","Tiada dakwaan tempoh"])

add("v4","Petang Anak 5 Tahun","Day-in-life","TOFU · WhatsForm","4.5–6 tahun",
 "[PETANG ANAK 5 TAHUN ☀️] Main, makan, dan… kelas membaca",
 "Kelas Membaca Petang Yang Santai",
 "Tunjuk kelas membaca sebagai bahagian santai hari anak (sudut mula awal V4), bukan beban.",
 {"Bakat":"Anak 5 tahun + ibu (izin) + guru","Lokasi":"Rumah, kereta, kelas","Prop":"Snek, beg kecil","Bunyi":"Muzik ceria"},
 [(0,3,"hook","Tiada","night","Rumah",[("PETANG",""),("ANAK 5 TAHUN ☀️","y")],"Anak main blok","(muzik)"),
  (3,8,"body","VO","car","Kereta",[("JOM","y"),("KE KELAS","")],"Anak naik kereta dengan beg kecil","Petang ni ada kelas membaca."),
  (8,16,"body","VO","class","Kelas",[("SANTAI","y"),("TANPA MENGEJA","")],"Anak baca kad, guru senyum","Kaedah santai, tanpa mengeja, untuk kanak-kanak seawal 4 tahun 6 bulan."),
  (16,22,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Giliran guru","1-to-1 secara bergilir, maksimum 8 orang sekelas."),
  cta(22,26,"VO","Anak lambai di pintu kelas")],
 ["Izin keluarga","Rakam 4 lokasi ringkas","Elak nampak nama sekolah/tadika"])

add("v4","Mitos atau Fakta?","Kad mitos vs fakta","TOFU · WhatsForm","4.5–7 tahun",
 "[MITOS ATAU FAKTA❓] \"Anak kena hafal ABC dulu baru boleh baca\"",
 "Mitos dan Fakta Belajar Membaca",
 "Format edukasi yang mencabar kepercayaan biasa (macam kontrarian V1/V4) dan jelaskan kaedah.",
 {"Bakat":"1 cikgu","Lokasi":"Depan logo","Prop":"Kad 'MITOS' merah, 'FAKTA' hijau","Bunyi":"Bunyi buzzer / ding"},
 [(0,3,"hook","Cikgu","street","Depan logo",[("MITOS ATAU",""),("FAKTA❓","y")],"Cikgu pegang dua kad","Anak kena hafal ABC dulu baru boleh baca. Mitos atau fakta?"),
  (3,9,"body","Cikgu","street","Depan logo",[("MITOS ❌","y")],"Angkat kad merah, bunyi buzzer","Mitos."),
  (9,16,"body","Cikgu (VO)","card","Close-up kad",[("BUNYIKAN SUKU KATA,",""),("TERUS BACA","y")],"B-roll anak bunyikan kad","Di Pantas Baca, anak belajar bunyikan dan terus baca, tanpa hafal dan tanpa mengeja."),
  (16,22,"body","Cikgu","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu di kelas","Dengan giliran 1-to-1 secara bergilir, ikut kemampuan anak."),
  cta(22,26)],
 ["Kad merah/hijau besar","SFX buzzer/ding","Boleh jadi siri (mitos 2, 3…)"])

# ---------- V5 · Grafik main-main ----------
add("v5","Sticker Story","Motion graphic tanpa wajah","TOFU · WhatsForm","5–7 tahun",
 "[CERITA DALAM 20 SAAT 🎨] Bila membaca jadi seronok",
 "Bila Membaca Jadi Seronok",
 "V5 menang dengan sticker & teks 3D bertenaga. Idea ini sepenuhnya animasi sticker, murah dihasilkan dan mudah diuji.",
 {"Bakat":"Tiada (animasi)","Lokasi":"Latar warna","Prop":"Sticker kartun budak membaca, buku, bintang","Bunyi":"Muzik ceria + pop"},
 [(0,3,"hook","Tiada","school","Latar kuning",[("BILA MEMBACA",""),("JADI SERONOK 🎨","y")],"Sticker budak tutup buku, muka bosan","(pop)"),
  (3,9,"body","VO","school","Latar kuning",[("EJA… EJA…","") ,("PENAT 😮‍💨","y")],"Huruf berterbangan keliling budak","Kalau terpaksa eja satu-satu, memang cepat penat."),
  (9,15,"body","VO","school","Latar hijau",[("BUNYIKAN,",""),("TERUS BACA ✨","y")],"Huruf bergabung jadi perkataan, budak senyum","Di Pantas Baca, anak bunyikan dan terus baca."),
  (15,21,"body","VO","class","Kelas (B-roll)",[("1-TO-1","y"),("SECARA BERGILIR","")],"Peralihan ke klip kelas sebenar","Kelas membaca fizikal, 1-to-1 secara bergilir."),
  cta(21,25,"VO","Sticker tuding ke butang")],
 ["Pek sticker berlesen / dihasilkan sendiri","Satu klip kelas sebenar","Edit 9:16"])

add("v5","Lampu Isyarat Bacaan","Semakan kendiri (grafik)","TOFU · WhatsForm","5–8 tahun",
 "[LAMPU ISYARAT BACAAN 🚦] Anak di warna mana?",
 "Semak Tahap Bacaan Anak",
 "Grafik amaran V5 ditukar jadi alat semak yang positif. Semua warna diberi jalan ke depan.",
 {"Bakat":"1 cikgu","Lokasi":"Green screen / depan logo","Prop":"Grafik lampu isyarat","Bunyi":"Bunyi 'klik' setiap lampu"},
 [(0,3,"hook","Cikgu","street","Depan logo",[("LAMPU ISYARAT",""),("BACAAN 🚦","y")],"Grafik lampu isyarat sebelah cikgu","Anak di warna mana?"),
  (3,8,"body","Cikgu","street","Depan logo",[("🔴 KENAL HURUF","y")],"Lampu merah menyala","Merah: dah kenal huruf, belum boleh sambung."),
  (8,13,"body","Cikgu","street","Depan logo",[("🟡 SUKU KATA","y")],"Lampu kuning","Kuning: boleh suku kata, tapi masih tersekat."),
  (13,19,"body","Cikgu","street","Depan logo",[("🟢 AYAT PENDEK","y")],"Lampu hijau","Hijau: dah boleh baca ayat pendek. Semua warna boleh terus maju."),
  (19,24,"body","Cikgu (VO)","class","Kelas",[("1-TO-1","y"),("IKUT KEMAMPUAN","")],"B-roll kelas","Di Pantas Baca, guru bimbing ikut tahap anak, 1-to-1 secara bergilir."),
  cta(24,28)],
 ["Grafik lampu isyarat","Nada positif untuk setiap warna","Tiada label 'lemah'"])

add("v5","Meme Ibu Ayah","Meme relatable","TOFU · WhatsForm","5–8 tahun",
 "[RELATE TAK? 😅] Bila anak tanya \"Mama, ni baca apa?\" untuk kali ke-10",
 "Relate Tak, Ibu Ayah?",
 "Tenaga main-main V5 dalam format meme. Ringan, mudah dikongsi, terus ke kaedah.",
 {"Bakat":"Ibu (pelakon) + anak","Lokasi":"Dapur / ruang tamu","Prop":"Kotak susu, buku","Bunyi":"Bunyi meme ringan"},
 [(0,3,"hook","Ibu","night","Dapur",[("RELATE TAK? 😅","y")],"Anak tunjuk kotak susu, ibu senyum letih","Mama, ni baca apa?"),
  (3,8,"body","Ibu","night","Dapur",[("KALI KE-10","") ,("HARI NI","y")],"Ibu pandang kamera, angguk lucu","(muzik meme)"),
  (8,15,"body","VO","class","Kelas",[("JOM BAGI DIA","") ,("BACA SENDIRI","y")],"Anak di kelas bunyikan kad","Jom bantu dia baca sendiri. Pantas Baca, tanpa mengeja."),
  (15,21,"body","Anak","night","Dapur",[("\"SU-SU!\"","y")],"Anak baca label kotak susu sendiri, ibu teruja","(anak membaca)"),
  cta(21,25,"VO","Logo","Kelas membaca fizikal, 1-to-1 secara bergilir. Slot terhad.")],
 ["Lakonan ringan, bukan memalukan anak","Izin ibu bapa","Teks meme besar"])

add("v5","Buka Kotak Pantas Baca","Unboxing","TOFU · WhatsForm","5–7 tahun",
 "[BUKA KOTAK 📦] Apa yang anak guna dalam kelas Pantas Baca?",
 "Apa Dalam Kelas Pantas Baca?",
 "V2/V3 tunjuk kotak Pantas Baca di rak. Unboxing tunjuk alat sebenar (telus, meyakinkan), gaya grafik V5.",
 {"Bakat":"Tangan cikgu","Lokasi":"Meja putih","Prop":"Kotak & buku Pantas Baca","Bunyi":"ASMR buka kotak"},
 [(0,3,"hook","Tiada","card","Meja",[("BUKA KOTAK 📦","y")],"Tangan buka kotak Pantas Baca","(bunyi kotak)"),
  (3,10,"body","VO","card","Meja",[("BUKU","y"),("IKUT TAHAP","")],"Tangan susun buku ikut tahap","Buku disusun ikut tahap, langkah demi langkah."),
  (10,16,"body","VO","card","Close-up buku",[("BUNYIKAN,",""),("TERUS BACA","y")],"Close-up muka surat suku kata","Anak belajar bunyikan dan terus baca, tanpa mengeja."),
  (16,22,"body","VO","class","Kelas",[("GURU BIMBING","") ,("1-TO-1 BERGILIR","y")],"Buku yang sama digunakan dalam kelas","Dalam kelas fizikal, guru bimbing setiap anak 1-to-1 secara bergilir."),
  cta(22,26,"VO","Kotak tertutup + logo")],
 ["Kotak/buku Pantas Baca","Top-down, latar putih","Tiada harga dalam video"])

add("v5","Satu Minit Dengan Cikgu","Timer sesi mini","TOFU · WhatsForm","5–7 tahun",
 "[1 MINIT ⏱️] Tengok macam mana satu giliran berjalan dalam kelas",
 "Satu Giliran 1-to-1, Satu Minit",
 "Tunjuk mekanisme \"1-to-1 secara bergilir\" (wajib) dengan timer di skrin. Gaya tenaga V5.",
 {"Bakat":"Guru + 1 anak (izin)","Lokasi":"Kelas","Prop":"Timer di skrin","Bunyi":"Bunyi detik + suara asli"},
 [(0,3,"hook","Guru","class","Kelas",[("1 MINIT ⏱️","y"),("SATU GILIRAN","")],"Timer mula 01:00","Okay, giliran kamu."),
  (3,12,"body","Anak","card","Meja",[("BUNYIKAN","y")],"Anak bunyikan suku kata, guru tunjuk","(anak membaca suku kata)"),
  (12,18,"body","Guru","card","Meja",[("GURU DENGAR","") ,("& BETULKAN","y")],"Guru betulkan satu bunyi dengan lembut","Cuba sekali lagi… bagus!"),
  (18,24,"body","Guru","class","Kelas",[("GILIRAN","y"),("SETERUSNYA","")],"Guru pindah ke anak lain","Sekarang giliran kawan sebelah."),
  cta(24,28,"VO","Timer 00:00 + logo","Itulah 1-to-1 secara bergilir. Slot terhad, tekan butang untuk tanya slot.")],
 ["Timer dalam edit","Izin ibu bapa","Satu take giliran sebenar"])

# ---------- V6 · Sinematik ----------
add("v6","Kerusi Kosong","Sinematik perlahan","TOFU · WhatsForm","5–7 tahun",
 "[SATU KERUSI 🪑] Menunggu seorang anak yang bersedia untuk membaca",
 "Ada Kerusi Untuk Anak Anda",
 "V6 buka dengan kerusi kosong & bilik malap (sinematik). Idea ini kembangkan visual itu jadi cerita penuh.",
 {"Bakat":"1 anak (izin), guru","Lokasi":"Kelas malap → terang","Prop":"Kerusi kecil, buku","Bunyi":"Muzik sinematik lembut"},
 [(0,3,"hook","Tiada","class","Kelas malap",[("SATU KERUSI 🪑","y")],"Kerusi kecil kosong, cahaya tingkap","(muzik)"),
  (3,9,"body","Tiada","class","Kelas",[("MENUNGGU","") ,("SEORANG ANAK","y")],"Anak masuk, duduk, buka buku; lampu jadi terang","(muzik)"),
  (9,16,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Guru duduk sebelah, giliran","Di Pantas Baca, setiap anak dapat giliran 1-to-1 secara bergilir."),
  (16,22,"body","Anak","card","Close-up buku",[("TANPA","y"),("MENGEJA","")],"Anak baca, senyum","(anak membaca)"),
  cta(22,26,"VO","Kerusi kini berisi, logo","Kelas membaca fizikal. Slot terhad.")],
 ["Slider/gimbal untuk gerakan perlahan","Grade sinematik","Izin ibu bapa"])

add("v6","Malam Sebelum Sekolah","Mini drama sinematik","TOFU · WhatsForm","6–8 tahun",
 "[MALAM SEBELUM SEKOLAH 🌙] Satu buku, satu lampu, satu anak yang makin yakin",
 "Makin Yakin Membaca",
 "Gaya sinematik V6 dengan bukti V6 yang paling kuat (anak baca ayat penuh di rumah). Nada tenang, bukan takut.",
 {"Bakat":"Ibu + anak (izin)","Lokasi":"Bilik tidur malam","Prop":"Lampu tidur, buku cerita","Bunyi":"Bunyi malam + piano"},
 [(0,3,"hook","Tiada","night","Bilik tidur",[("MALAM SEBELUM",""),("SEKOLAH 🌙","y")],"Lampu tidur menyala, buku di atas katil","(muzik)"),
  (3,12,"body","Anak","night","Bilik tidur",[],"Anak baca buku cerita kepada ibu, close-up","(anak membaca ayat penuh)"),
  (12,18,"body","Ibu (VO)","night","Bilik tidur",[("MAKIN","y"),("YAKIN","")],"Ibu senyum, usap kepala anak","Dia makin yakin sekarang."),
  (18,23,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas","Kelas membaca fizikal Pantas Baca, 1-to-1 secara bergilir."),
  cta(23,27,"VO","Logo")],
 ["Cahaya hangat lampu tidur","Mikrofon dekat buku","Izin ibu bapa"])

add("v6","Wide-angle Lucu","Komedi lensa lebar","TOFU · WhatsForm","5–8 tahun",
 "[PARENTS, DEKAT SIKIT 🔍] Satu rahsia kelas membaca kami",
 "Satu Rahsia Kelas Membaca Kami",
 "Shot wide-angle lucu dalam V6 tarik perhatian. Idea ini jadikan gaya itu keseluruhan video.",
 {"Bakat":"1 cikgu bertenaga","Lokasi":"Kelas bermural","Prop":"Lensa wide/0.5x telefon","Bunyi":"SFX whoosh"},
 [(0,3,"hook","Cikgu","class","Kelas bermural",[("DEKAT SIKIT 🔍","y")],"Cikgu dekat lensa 0.5x, berbisik","Parents, dekat sikit…"),
  (3,8,"body","Cikgu","class","Kelas",[("SATU","") ,("RAHSIA","y")],"Cikgu undur, pusing","Rahsia kelas kami…"),
  (8,15,"body","Cikgu","class","Kelas",[("ANAK TAK","") ,("MENGEJA","y")],"Wide shot cikgu tunjuk kad","Anak tak perlu mengeja. Bunyikan, terus baca."),
  (15,21,"body","Cikgu","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu tunjuk giliran (B-roll)","Dan setiap anak dapat giliran 1-to-1 secara bergilir."),
  cta(21,25,"Cikgu","Cikgu dekat lensa lagi, tuding ke bawah","Shh… slot terhad. Tekan butang di bawah.")],
 ["Lensa 0.5x","Ekspresi besar","Teks kartun 'pop'"])

add("v6","Jalan & Cakap di Koridor","Walk-and-talk","TOFU · WhatsForm","5–8 tahun",
 "[JOM TENGOK KELAS 🚶‍♀️] 20 saat jalan di koridor Pantas Baca",
 "Jom Tengok Kelas Kami",
 "V6 guna koridor bilik kelas kaca. Walk-and-talk beri rasa lawatan sebenar ke centre (telus).",
 {"Bakat":"1 cikgu","Lokasi":"Koridor kelas kaca","Prop":"Gimbal","Bunyi":"Audio asli + muzik perlahan"},
 [(0,3,"hook","Cikgu","class","Koridor",[("JOM TENGOK",""),("KELAS 🚶‍♀️","y")],"Cikgu berjalan ke kamera (tracking)","Jom tengok kelas kami."),
  (3,9,"body","Cikgu","class","Koridor",[("KELAS KECIL","y"),("MAKS 8 ORANG","")],"Lalu depan bilik kaca, murid dalam kelas","Kelas kecil, maksimum 8 orang."),
  (9,15,"body","Cikgu","class","Koridor",[("1-TO-1","y"),("SECARA BERGILIR","")],"Berhenti di depan satu kelas","Guru beri giliran 1-to-1 secara bergilir."),
  (15,21,"body","Cikgu","class","Koridor",[("TANPA","y"),("MENGEJA","")],"Tunjuk anak membaca melalui kaca","Anak belajar membaca tanpa mengeja."),
  cta(21,25)],
 ["Gimbal","Izin ibu bapa untuk murid yang nampak","Jalan perlahan"])

add("v6","\"Hari Ini Hari Jadi Saya\"","Bukti audio (UGC)","TOFU · WhatsForm","5–7 tahun",
 "[DENGAR DIA BACA 🎂] \"Hari ini hari jadi saya. Saya suka hati.\"",
 "Dengar Sendiri Dia Membaca",
 "Klip penutup V6 (anak baca ayat penuh dengan audio jelas) ialah bukti terkuat. Idea ini mulakan video dengan bukti itu.",
 {"Bakat":"Anak (izin) + VO cikgu","Lokasi":"Rumah","Prop":"Buku bergambar","Bunyi":"Audio anak sangat jelas"},
 [(0,6,"hook","Anak","night","Rumah",[("\"HARI INI HARI JADI SAYA…\"","y")],"Close-up anak baca dengan pensel penunjuk","(anak membaca ayat penuh)"),
  (6,12,"body","Ibu (VO)","night","Rumah",[("\"SAYA",""),("TERHARU\"","y")],"Ibu rakam dengan telefon, suara tersentuh","Arahan: reaksi ibu sebenar, ayat sendiri."),
  (12,18,"body","VO","class","Kelas",[("TANPA","y"),("MENGEJA","")],"B-roll kelas","Di Pantas Baca, anak belajar bunyikan dan terus baca."),
  (18,23,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Giliran guru","1-to-1 secara bergilir, ikut kemampuan anak."),
  cta(23,27,"VO","Logo")],
 ["Klip UGC ibu bapa (izin bertulis)","Kapsyen ayat yang dibaca","Tiada tempoh/janji"])

# ---------- V7 · Testimoni / merungut ----------
add("v7","Grid 4 Ibu Bapa","Grid testimoni 2×2","TOFU/MOFU · WhatsForm","5–8 tahun",
 "[4 IBU BAPA, 1 SOALAN 🗣️] \"Apa yang berubah?\"",
 "Ibu Bapa Kongsi Pengalaman",
 "V7 ada bukti sosial paling kuat (grid 4 testimoni). Idea ini jadikan grid itu keseluruhan video dengan satu soalan.",
 {"Bakat":"4 ibu bapa sebenar (izin bertulis)","Lokasi":"Luar centre, petang","Prop":"Mic","Bunyi":"Audio asli"},
 [(0,3,"hook","Ibu bapa","street","Grid 2×2",[("4 IBU BAPA,",""),("1 SOALAN 🗣️","y")],"Grid 4 muka ibu bapa","Apa yang berubah?"),
  (3,15,"body","Ibu bapa","street","Grid → penuh skrin bergilir",[("\"…\"","y")],"Setiap ibu bapa jawab 3 s","Arahan: jawapan sebenar, ayat sendiri. Potong sebutan tempoh/janji."),
  (15,20,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas","Kelas membaca fizikal Pantas Baca, 1-to-1 secara bergilir."),
  (20,24,"body","VO","street","Grid",[("TERIMA KASIH",""),("IBU AYAH ❤️","y")],"Grid semula, semua senyum","(muzik)"),
  cta(24,28,"VO","Logo")],
 ["4 borang izin","Satu soalan sama untuk semua","Rakam 9:16, edit grid"])

add("v7","Menu, Papan Tanda, Buku Cerita","Montaj momen harian","Retargeting/MOFU · WhatsForm","5–8 tahun",
 "[3 MOMEN KECIL 📖] Yang buat ibu ayah tersenyum",
 "Momen Kecil Yang Bermakna",
 "Testimoni V7 sebut hasil konkrit (baca menu, surat khabar, buku cerita). Idea ini tunjuk momen itu secara visual, tanpa dakwaan tempoh.",
 {"Bakat":"3 keluarga sebenar (izin)","Lokasi":"Kedai makan, jalan, rumah","Prop":"Menu, papan tanda, buku","Bunyi":"Audio asli"},
 [(0,3,"hook","Anak","shop","Kedai makan",[("3 MOMEN KECIL 📖","y")],"Anak tunjuk & baca menu","(anak membaca menu)"),
  (3,9,"body","Anak","street","Jalan",[("PAPAN TANDA","y")],"Anak baca papan tanda jalan","(anak membaca)"),
  (9,15,"body","Anak","night","Rumah",[("BUKU CERITA","y"),("UNTUK ADIK","")],"Anak bacakan buku untuk adik","(anak membaca)"),
  (15,21,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas","Langkah demi langkah di kelas membaca fizikal Pantas Baca."),
  cta(21,25,"VO","Logo")],
 ["3 keluarga, izin bertulis","Lokasi awam yang sesuai","Klip pendek 3–6 s"])

add("v7","Lakonan: Anak Merungut","Lakonan presenter","TOFU · WhatsForm","5–8 tahun",
 "[\"SUSAHNYA NAK BACA…\" 😩] Pernah dengar ayat ni?",
 "Bila Anak Kata Membaca Susah",
 "Hook V7 (presenter lakon anak merungut) ialah tarikan. Idea ini panjangkan lakonan jadi babak lucu sebelum solusi.",
 {"Bakat":"1 presenter (lakon anak + diri sendiri)","Lokasi":"Meja centre","Prop":"Topi/cermin mata untuk tukar watak","Bunyi":"SFX komedi"},
 [(0,3,"hook","Presenter (watak anak)","class","Meja",[("\"SUSAHNYA",""),("NAK BACA…\" 😩","y")],"Presenter pakai topi, merungut dramatik","Susahnya nak baca…"),
  (3,8,"body","Presenter (watak cikgu)","class","Meja",[("PERNAH DENGAR?","y")],"Buka topi, jadi cikgu, senyum","Pernah dengar anak cakap macam ni?"),
  (8,15,"body","Presenter","class","Meja",[("CUBA CARA","") ,("LAIN","y")],"Tunjuk kad suku kata","Cuba cara lain: bunyikan dan terus baca, tanpa mengeja."),
  (15,21,"body","Presenter (VO)","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas, anak gembira","Di kelas fizikal Pantas Baca, setiap anak dapat giliran 1-to-1 secara bergilir."),
  cta(21,25,"Presenter (watak anak)","Watak anak senyum, tuding ke bawah","\"Senangnya!\" Slot terhad, tekan butang di bawah.")],
 ["Prop tukar watak","Ekspresi besar tapi tidak mengejek","Satu lokasi"])

add("v7","Ibu Cerita, Anak Membaca","Split-screen atas/bawah","MOFU · WhatsForm","5–8 tahun",
 "[IBU CERITA, ANAK MEMBACA 👩‍👦] Satu skrin, dua cerita",
 "Cerita Ibu, Bacaan Anak",
 "V7 guna split-screen testimoni + presenter. Idea ini letak ibu bercerita di atas dan bukti anak membaca di bawah serentak.",
 {"Bakat":"1 ibu + anaknya (izin)","Lokasi":"Rumah","Prop":"Buku","Bunyi":"Suara ibu + bacaan anak (dicampur perlahan)"},
 [(0,3,"hook","Ibu + anak","night","Split atas/bawah",[("IBU CERITA,",""),("ANAK MEMBACA","y")],"Atas: ibu bercakap. Bawah: anak buka buku","(muzik)"),
  (3,14,"body","Ibu","night","Split",[("\"…\"","y")],"Ibu cerita dengan ayat sendiri; anak baca di bawah","Arahan: cerita sebenar ibu. Tiada tempoh/janji hasil."),
  (14,19,"body","VO","class","Kelas",[("TANPA","y"),("MENGEJA","")],"B-roll kelas","Di Pantas Baca, anak bunyikan dan terus baca."),
  (19,24,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Giliran guru","1-to-1 secara bergilir, kelas kecil."),
  cta(24,28,"VO","Logo")],
 ["Rakam ibu dan anak serentak (2 telefon)","Izin bertulis","Audio ibu utama"])

add("v7","Mesej Ibu Bapa Kepada Cikgu","Skrin chat (dibaca cikgu)","MOFU · WhatsForm","5–8 tahun",
 "[MESEJ YANG CIKGU SIMPAN 💌] Dari ibu bapa Pantas Baca",
 "Mesej Ibu Bapa Kepada Cikgu",
 "Bukti sosial gaya V7 dalam format baru: mesej sebenar ibu bapa (dengan izin, nama & nombor disorok) dibaca oleh cikgu.",
 {"Bakat":"1 cikgu","Lokasi":"Meja guru","Prop":"Tangkapan skrin mesej (izin, data peribadi disorok)","Bunyi":"Bunyi notifikasi"},
 [(0,3,"hook","Cikgu","card","Meja guru",[("MESEJ YANG",""),("CIKGU SIMPAN 💌","y")],"Telefon di meja, notifikasi masuk","Ada mesej yang saya simpan."),
  (3,12,"body","Cikgu","card","Skrin mesej",[("\"[MESEJ SEBENAR]\"","y")],"Mesej muncul atas skrin (nama & nombor kabur), cikgu baca","Arahan: baca mesej sebenar dengan izin. Potong apa-apa tempoh/janji."),
  (12,17,"body","Cikgu","card","Meja",[("SEBAB INILAH",""),("KAMI MENGAJAR","y")],"Cikgu senyum","Mesej macam ni sebab kami mengajar."),
  (17,22,"body","Cikgu (VO)","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll kelas","Kelas membaca fizikal Pantas Baca, 1-to-1 secara bergilir."),
  cta(22,26)],
 ["Izin bertulis ibu bapa untuk guna mesej","Kaburkan nama, gambar profil, nombor","Jangan ubah maksud mesej"])
