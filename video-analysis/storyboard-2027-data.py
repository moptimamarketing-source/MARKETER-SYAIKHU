# Storyboard Baru 2027 · KEMASUKAN JANUARI 2027 / DARJAH 1
# SATU talent sahaja (cikgu perempuan) · 4 indoor + 4 outdoor · gaya direct
# Shot: (t0,t1,seg,who,scene,loc,caps,vis,say)
CTA = "Kemasukan Januari 2027, slot terhad. Tekan butang di bawah untuk tanya slot."
def cta(t0, t1, scene="end", loc="Kad akhir", vis="Cikgu tuding ke bawah, logo Minda Optima muncul"):
    return (t0, t1, "cta", "Cikgu", scene, loc, [("KEMASUKAN JANUARI 2027", ""), ("SLOT TERHAD", "y")], vis, CTA)

TALENT = "1 cikgu perempuan sahaja"
Y = []
def add(place, fasa, rakam, name, style, target, age, hook, alt, headline, why, trend, data, avoid, test, facts, shots, shoot):
    i = len(Y) + 1
    f = {"Bakat": TALENT}; f.update(facts)
    Y.append(dict(id=f"y{i:02d}", code=f"Y{i:02d}", kw=f"PB27{i:02d}", src="y27", place=place, fasa=fasa, rakam=rakam, name=name, style=style,
                  target=target, age=age, hook=hook, alt=alt, headline=headline, why=why, trend=trend, data=data, avoid=avoid,
                  test=test, facts=f, shots=shots, dur=shots[-1][1], shoot=shoot))

F1 = "Fasa 1 · Dis 2026 (cuti sekolah, sebelum Darjah 1)"
F2 = "Fasa 2 · Jan 2027 (sesi baru bermula)"
F3 = "Fasa 3 · Feb–Mac 2027 (dah masuk Darjah 1)"

# =================== INDOOR (dalam centre) ===================
add("Indoor", F1, "± 30 minit", "Balas Komen: \"Masuk Darjah 1 Januari Ni, Perlu Ke Kelas Membaca?\"", "Direct · balas komen", "TOFU · WhatsForm", "6 tahun (Darjah 1 2027)",
 "[DARJAH 1 2027 🎒] Ramai ibu ayah tanya: anak masuk Darjah 1 Januari ni, perlu ke kelas membaca sekarang?",
 ["Soalan paling kerap bulan Disember: \"Sempat ke sebelum Darjah 1?\" 👇", "[JAWAPAN CIKGU] Persediaan membaca sebelum Darjah 1 🎒"],
 "Persediaan Membaca Untuk Darjah 1 2027",
 "Soalan sebenar yang ibu bapa tanya setiap Disember. Cikgu jawab dengan tenang: bukan soal sempat atau tak, tapi mula dengan cara yang betul, ikut kemampuan anak.",
 "Video \"balas komen\" dengan pelekat komen atas skrin: format organik yang kini banyak dipakai untuk iklan.",
 "Umur 6 tahun = kumpulan enrol terbesar dalam CC2 2026 (lead FB: 398 enrol, 11.5%). FWR 13 (83 enrol) juga guna soalan umur 6 tahun.",
 "Janji \"boleh baca sebelum sekolah\" / tempoh. Nada takut \"nanti ketinggalan\".",
 "Adakah hook Darjah 1 di bulan Disember tarik lead umur 6 yang enrol, dengan RM/enrol ≤ RM268?",
 {"Lokasi":"Depan logo Minda Optima","Prop":"Beg sekolah kecil, kad B-U-K-U, grafik pelekat komen (dalam edit)","Bunyi":"Suara cikgu jelas, tiada muzik kuat"},
 [(0,3,"hook","Cikgu","class","Depan logo",[("💬 \"MASUK DARJAH 1 JANUARI NI,",""),("PERLU KE?\"","y")],"Pelekat komen muncul, cikgu baca dan senyum","Ramai ibu ayah tanya soalan ni bulan Disember."),
  (3,10,"body","Cikgu","class","Depan logo",[("BUKAN SOAL",""),("SEMPAT ATAU TAK","y")],"Cikgu angkat beg sekolah kecil, letak atas meja","Bukan soal sempat atau tak. Yang penting anak mula dengan cara yang betul."),
  (10,16,"body","Cikgu","card","Close-up kad (tangan cikgu)",[("BUNYIKAN,",""),("TERUS BACA","y")],"Tangan cikgu tutup separuh kad: BU… KU… buku","Di Pantas Baca, anak belajar bunyikan dan terus baca. Tanpa mengeja."),
  (16,23,"body","Cikgu","class","Meja giliran",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu duduk di meja giliran, isyarat 'seorang demi seorang'","Dalam kelas membaca fizikal, setiap anak dapat giliran 1-to-1 secara bergilir, ikut kemampuan dia."),
  (23,27,"body","Cikgu","class","Depan logo",[("ANAK MASUK DARJAH 1",""),("DENGAN LEBIH YAKIN 🎒","y")],"Cikgu senyum ke kamera","Supaya anak masuk Darjah 1 dengan lebih yakin."),
  cta(27,32)],
 ["Rakam 3 take talking head, pilih terbaik","Beg sekolah kecil sebagai prop Darjah 1","Close-up tangan cikgu dengan kad","Pilihan: tindih B-roll stok kelas sebenar (izin ibu bapa)"])

add("Indoor", F1, "± 25 minit", "Senarai Semak Darjah 1 (Versi Cikgu Membaca)", "Direct · senarai semak back-to-school", "TOFU · WhatsForm", "5–6 tahun",
 "[SENARAI SEMAK DARJAH 1 ✅] Beg, kasut, alat tulis… dan satu benda yang ramai terlepas pandang 📚",
 ["Ibu ayah dah siap beli barang Darjah 1? Tambah satu lagi dalam senarai ✅", "3 persediaan Darjah 1 versi cikgu membaca ✅"],
 "Senarai Semak Darjah 1: Jangan Lupa Membaca",
 "Ibu bapa memang sedang membeli barang sekolah bulan Disember. Senarai semak mesra (beg ✅ kasut ✅) lalu masuk ke persediaan membaca. Tak menakutkan, terus relevan.",
 "Senarai semak \"back to school\" dengan tanda ✅: format musim persekolahan yang naik setiap Disember–Januari.",
 "DIRECT WHATSFORM (90 enrol): nada positif. Umur 5–6: lead FB umur 5 = 243 enrol (8.5%), umur 6 = 398 enrol (11.5%).",
 "Senarai yang buat ibu bapa rasa bersalah (\"dah lambat\"). Sebut harga barang/yuran.",
 "Adakah konten musim (barang sekolah) naikkan CTR tanpa turunkan kadar enrol?",
 {"Lokasi":"Meja dalam centre","Prop":"Beg sekolah, kasut sekolah, kotak pensel, buku cerita, kad Pantas Baca","Bunyi":"Bunyi 'ding' setiap tanda ✅"},
 [(0,3,"hook","Cikgu","class","Meja, barang sekolah",[("SENARAI SEMAK",""),("DARJAH 1 ✅","y")],"Cikgu susun beg, kasut, kotak pensel atas meja","Senarai semak Darjah 1, versi cikgu membaca."),
  (3,8,"body","Cikgu","card","Close-up meja",[("BEG ✅ KASUT ✅",""),("ALAT TULIS ✅","y")],"Tangan cikgu tanda setiap barang, bunyi 'ding'","Beg, kasut, alat tulis, semua dah siap."),
  (8,14,"body","Cikgu","class","Meja",[("TAPI SATU LAGI…",""),("MEMBACA 📚","y")],"Cikgu angkat kad Pantas Baca, angkat kening","Tapi ada satu lagi yang ramai terlepas pandang: persediaan membaca."),
  (14,22,"body","Cikgu","class","Meja giliran",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu di meja giliran, tepuk kerusi sebelah","Di kelas membaca fizikal Pantas Baca, anak belajar bunyikan dan terus baca, dengan giliran 1-to-1 secara bergilir."),
  (22,26,"body","Cikgu","class","Meja",[("IKUT KEMAMPUAN",""),("SETIAP ANAK ✅","y")],"Cikgu letak kad dalam beg sekolah, zip beg, senyum","Langkah demi langkah, ikut kemampuan setiap anak."),
  cta(26,31)],
 ["Barang sekolah sebenar (tanpa jenama jelas)","Tanda ✅ dan bunyi 'ding' ditambah semasa edit","Close-up tangan cikgu","Jangan tunjuk harga"])

add("Indoor", F3, "± 35 minit", "Sembang Cikgu: Minggu Pertama Darjah 1", "Direct · klip podcast solo", "TOFU · WhatsForm", "7 tahun (Darjah 1)",
 "[INI TANDA AWAL 🎙️] Minggu pertama Darjah 1: 3 perkara yang cikgu minta ibu ayah perhatikan masa anak membaca",
 ["Anak dah masuk Darjah 1? Perhatikan 3 perkara ni masa dia baca 🎙️", "\"Bukan anak malas…\" Cikgu kongsi tanda awal masa membaca 🎙️"],
 "Darjah 1: 3 Perkara Cikgu Minta Perhatikan",
 "Selepas sekolah bermula, ibu bapa mula nampak homework dan buku teks. Cikgu beri 3 tanda untuk diperhatikan (bukan untuk menakutkan) dan terangkan cara membantu.",
 "Klip podcast pendek (mikrofon dalam frame, kapsyen besar): format \"authority\" yang naik mendadak 2025–2026.",
 "Hook \"INI TANDA AWAL / INI SEBAB KENAPA\": FWR 13, FWR 8, FWR 12, FWR 10, RM225–268/enrol. FWR 8: satu take duduk tenang, retention terbaik.",
 "\"Anak anda\" + masalah. Senarai yang buat ibu bapa panik. Video 45–60 s.",
 "Adakah konten selepas sekolah bermula (Feb–Mac) tarik lead umur 7 dengan RM/enrol setanding Disember?",
 {"Lokasi":"Sudut centre, latar logo","Prop":"Mikrofon, buku teks/latihan Darjah 1","Bunyi":"Suara jelas, tiada muzik"},
 [(0,3,"hook","Cikgu","class","Set podcast",[("MINGGU PERTAMA",""),("DARJAH 1 🎙️","y")],"Close-up cikgu bercakap ke mikrofon","Minggu pertama Darjah 1, ada 3 perkara yang saya minta ibu ayah perhatikan."),
  (3,9,"body","Cikgu","class","Set podcast",[("1. MASIH EJA","y"),("SATU-SATU","")],"Cikgu angkat 1 jari","Satu, masih eja satu-satu sebelum sebut perkataan."),
  (9,14,"body","Cikgu","card","Close-up buku latihan",[("2. HOMEWORK","y"),("JADI LAMBAT","")],"Tangan cikgu selak buku latihan, jari ikut ayat","Dua, homework jadi lambat sebab ambil masa nak baca arahan."),
  (14,19,"body","Cikgu","class","Set podcast",[("3. MENGELAK","y"),("BILA DISURUH BACA","")],"Cikgu angkat 3 jari, senyum lembut","Tiga, mengelak bila disuruh membaca. Itu biasa, bukan anak malas."),
  (19,26,"body","Cikgu","class","Set podcast",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu angguk perlahan","Di kelas membaca fizikal Pantas Baca, saya dengar setiap anak membaca 1-to-1 secara bergilir, langkah demi langkah ikut kemampuan dia."),
  cta(26,31)],
 ["Rakam sembang 5 minit, potong 30 s terbaik","2 sudut: close-up + lebar","Kapsyen nombor 1-2-3 besar","Buku latihan Darjah 1 (tanpa nama murid)"])

add("Indoor", F2, "± 30 minit", "Intip Kelas: Kemasukan Januari 2027", "Direct · tour kelas (POV kamera)", "TOFU / MOFU · WhatsForm", "5–7 tahun",
 "[KEMASUKAN JANUARI 2027 👀] Jom saya tunjuk kelas membaca fizikal Pantas Baca sebelum sesi baru bermula",
 ["[BELAJAR SERONOK❗] Kelas baru Januari 2027, jom intip dulu 👀", "Ibu ayah selalu tanya: dalam kelas buat apa? Jom tengok 👀"],
 "Kemasukan Januari 2027: Intip Kelas Dulu",
 "Januari ialah bulan keputusan. Ibu bapa nak tengok kelas sebelum mendaftar. Cikgu bawa kamera dalam kelas yang sudah siap untuk sesi baru.",
 "Tour / behind the scenes gaya vlog dengan kamera bergerak: format jujur yang naik untuk perkhidmatan tempatan.",
 "Januari 2026 = bulan enrol tertinggi dalam CC2 (semua platform: 285 enrol, 12.7%). DIRECT WHATSFORM: \"anak suka datang kelas\". Green flag: 1-to-1 bergilir, maksimum 8 orang.",
 "Janji tempoh (\"22 sesi\") dan hasil. Sebut harga atau diskaun kemasukan.",
 "TOFU di Januari, kemudian MOFU retargeting (penonton Y01–Y03) dengan WhatsForm.",
 {"Lokasi":"Kelas kosong yang dah dihias untuk sesi baru","Prop":"Meja giliran, kad Pantas Baca, buku cerita, hiasan 'Selamat Datang 2027'","Bunyi":"Muzik vlog ringan + suara cikgu"},
 [(0,3,"hook","Cikgu","class","Pintu kelas",[("KEMASUKAN",""),("JANUARI 2027 👀","y")],"Cikgu buka pintu kelas (hiasan 2027), ajak masuk","Jom intip kelas untuk sesi Januari 2027."),
  (3,8,"body","Cikgu","class","Kelas kosong",[("KUMPULAN KECIL,",""),("MAKSIMUM 8 ORANG","y")],"Kamera pusing perlahan tunjuk kerusi kecil","Kelas kecil, maksimum 8 orang."),
  (8,15,"body","Cikgu","class","Meja giliran",[("GILIRAN",""),("1-TO-1 SECARA BERGILIR","y")],"Cikgu duduk di meja giliran, tepuk kerusi sebelah","Kat meja ni, setiap anak dapat giliran 1-to-1 secara bergilir dengan saya."),
  (15,21,"body","Cikgu","card","Close-up kad (tangan cikgu)",[("BUNYIKAN,",""),("TERUS BACA","y")],"Tangan cikgu susun kad Pantas Baca atas meja","Anak bunyikan dan terus baca. Tanpa mengeja, ikut kemampuan dia."),
  (21,25,"body","Cikgu","class","Rak buku",[("SEAWAL",""),("4 TAHUN 6 BULAN","y")],"Cikgu ambil buku cerita dari rak, senyum","Untuk kanak-kanak seawal 4 tahun 6 bulan."),
  cta(25,30)],
 ["Hias kelas ringkas 'Selamat Datang 2027'","Rakam sebelum murid sampai","Kamera bergerak perlahan (gimbal / tangan stabil)","Close-up kad atas meja giliran"])

# =================== OUTDOOR (luar centre) ===================
add("Outdoor", F1, "± 30 minit", "Jalan Sambil Jawab: 3 Soalan Ibu Ayah Darjah 1", "Direct · walk & talk", "TOFU · WhatsForm", "5–7 tahun",
 "[3 SOALAN 🙋‍♀️] yang ibu ayah anak Darjah 1 selalu tanya saya bulan Disember",
 ["Nak daftar kelas membaca untuk Januari? Ini 3 soalan biasa 👇", "Dalam perjalanan ke kelas, saya jawab soalan ibu ayah Darjah 1 🚶‍♀️"],
 "3 Soalan Ibu Ayah Darjah 1, Cikgu Jawab",
 "FAQ yang terus jawab halangan mendaftar: umur, perlu eja ke, dan bila kelas (selepas sekolah). Umur minimum disebut jelas untuk kurangkan lead bawah umur.",
 "Walk & talk: pencipta berjalan sambil bercakap ke kamera. Format organik paling mudah untuk satu talent.",
 "Lead FB 2026: 1,087 lead berstatus BAWAH UMUR. Umur 3–4 hanya 1–2% enrol. Sebut umur jelas dalam video = lead lebih tepat.",
 "Janji hasil atau tempoh. Sebut jadual/harga khusus (minta mereka tanya slot).",
 "Adakah sebut umur dengan jelas kurangkan status BAWAH UMUR dalam CC2?",
 {"Lokasi":"Laluan parking → pintu centre","Prop":"Fail kelas","Bunyi":"Mikrofon klip, 'ding' setiap nombor"},
 [(0,3,"hook","Cikgu","road","Laluan parking",[("3 SOALAN 🙋‍♀️",""),("IBU AYAH DARJAH 1","y")],"Cikgu berjalan ke arah kamera, angkat 3 jari","Ada 3 soalan yang ibu ayah Darjah 1 selalu tanya saya."),
  (3,9,"body","Cikgu","road","Laluan",[("1. UMUR BERAPA","y"),("BOLEH MULA?","")],"Cikgu terus berjalan, turun 1 jari","Satu, umur berapa boleh mula? Seawal 4 tahun 6 bulan. Paling ramai umur 5 hingga 7."),
  (9,15,"body","Cikgu","road","Laluan",[("2. KENA PANDAI","y"),("EJA DULU?","")],"Jari kedua, cikgu geleng sambil senyum","Dua, kena pandai eja dulu? Tak perlu. Anak belajar bunyikan dan terus baca."),
  (15,22,"body","Cikgu","street","Depan pintu centre",[("3. LEPAS SEKOLAH","y"),("BOLEH KE?","")],"Cikgu berhenti depan pintu centre, tunjuk papan tanda","Tiga, lepas sekolah boleh ke? Boleh, tanya slot yang sesuai. Dalam kelas, setiap anak dapat giliran 1-to-1 secara bergilir."),
  (22,26,"body","Cikgu","street","Depan pintu centre",[("JUMPA JANUARI",""),("2027 😊","y")],"Cikgu buka pintu, toleh ke kamera","Jumpa Januari nanti."),
  cta(26,31)],
 ["Mikrofon klip wajib","Rakam pagi atau lewat petang (cahaya lembut)","Kamera bergerak ke belakang sambil cikgu berjalan","Semak dengan centre: sesi petang memang ada sebelum sebut 'lepas sekolah'"])

add("Outdoor", F1, "± 30 minit", "Hari Pertama Sekolah: Baca Papan Tanda Ni", "Direct · demo di papan tanda", "TOFU · WhatsForm", "5–7 tahun",
 "[CUBA NI 🎒] Hari pertama ke sekolah nanti, ajak anak baca papan tanda ni. Cikgu tunjuk caranya",
 ["Dalam perjalanan ke sekolah pun boleh latih membaca 🎒", "Cara cikgu Pantas Baca ajar baca papan tanda 📍"],
 "Bunyikan, Terus Baca: Cikgu Tunjuk",
 "Tip yang ibu bapa boleh cuba terus dalam perjalanan ke sekolah Januari nanti. Bagi nilai dulu, baru ajak ke kelas. Positif dan mudah dikongsi.",
 "Demo \"cuba ni\" / edu-tip ialah format yang paling banyak disimpan dan dikongsi. Pesaing Bijak Cilik guna bahasa \"bertahap\" yang tenang.",
 "FWR 10: bukti membaca papan tanda/menu di luar. FWR 12 (25 enrol): sudut persediaan Tahun 1, 5–7 tahun.",
 "Rakam murid, pagar atau logo sekolah sebenar. Ayat \"anak anda belum boleh baca\".",
 "Adakah video tip menghasilkan RM/enrol lebih rendah daripada hook masalah?",
 {"Lokasi":"Papan tanda umum (SEKOLAH / KEDAI / TAMAN) di kawasan awam","Prop":"Beg sekolah kecil","Bunyi":"Suara cikgu + bunyi 'pop' setiap suku kata"},
 [(0,3,"hook","Cikgu","school","Papan tanda SEKOLAH (umum)",[("CUBA NI 🎒",""),("HARI PERTAMA SEKOLAH","y")],"Cikgu galas beg sekolah kecil, tunjuk papan tanda","Hari pertama ke sekolah nanti, cuba ajak anak baca papan tanda ni."),
  (3,10,"body","Cikgu","school","Papan tanda",[("SE… KO… LAH…",""),("SEKOLAH!","y")],"Jari cikgu ikut suku kata, teks pop satu-satu","Bunyikan: SE… KO… LAH… terus baca: sekolah!"),
  (10,15,"body","Cikgu","road","Tepi jalan",[("TANPA","y"),("MENGEJA","")],"Cikgu berjalan ke papan tanda kedua (KEDAI)","Tak perlu eja S-E-K-O-L-A-H. Bunyikan, terus baca."),
  (15,22,"body","Cikgu","street","Depan centre",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu sampai depan centre, tunjuk papan tanda Minda Optima","Inilah cara kami dalam kelas membaca fizikal Pantas Baca. Setiap anak dapat giliran 1-to-1 secara bergilir."),
  (22,26,"body","Cikgu","street","Depan centre",[("IKUT KEMAMPUAN",""),("SETIAP ANAK","y")],"Cikgu senyum ke kamera","Langkah demi langkah, ikut kemampuan setiap anak."),
  cta(26,31)],
 ["Papan tanda umum sahaja, tiada murid/logo sekolah dalam frame","Teks suku kata pop-up semasa edit","Mikrofon klip","Pakaian sama dengan sesi indoor"])

add("Outdoor", F2, "± 20 minit", "Selfie Cikgu: Setiap Januari Saya Nampak Ni", "Direct · selfie lo-fi", "TOFU / MOFU · WhatsForm", "5–7 tahun",
 "[CERITA CIKGU 🚗] Setiap Januari, ada satu perkara yang saya selalu nampak bila anak baru masuk kelas 🥰",
 ["Cikgu rakam terus dari kereta selepas kelas pertama Januari 🚗", "\"Cikgu, nak baca lagi!\" Cerita kelas pertama tahun baru 🥰"],
 "Cerita Cikgu Pantas Baca",
 "Selfie dalam kereta nampak jujur dan peribadi. Cikgu cerita pengalaman sebenar kelas pertama tahun baru: anak yang malu di hari pertama, kemudian minta giliran.",
 "UGC selfie dalam kereta: format lo-fi paling biasa dalam iklan Reels 2026. Cerita orang pertama dengan emoji emosi.",
 "DIRECT WHATSFORM: \"tiada lagi menangis, anak suka hadir kelas\". Green flag #7: \"ibu ayah bukan seorang\".",
 "Nama/gambar murid sebenar. Janji perubahan dalam tempoh tertentu. Cerita rekaan.",
 "Adakah cerita cikgu cukup kuat sebagai bukti sosial di MOFU Januari?",
 {"Lokasi":"Dalam kereta, parkir depan centre","Prop":"Telefon (kamera depan)","Bunyi":"Suara asli, tiada muzik"},
 [(0,3,"hook","Cikgu","car","Dalam kereta",[("SETIAP JANUARI…",""),("🥰","y")],"Cikgu selfie, senyum","Setiap Januari, ada satu perkara yang saya selalu nampak."),
  (3,10,"body","Cikgu","car","Dalam kereta",[("HARI PERTAMA,",""),("MALU-MALU","y")],"Cikgu bercerita, pandang kamera","Arahan: cikgu cerita dengan ayat sendiri tentang anak baru (tanpa nama) yang malu atau takut buku di hari pertama. Pengalaman sebenar sahaja."),
  (10,16,"body","Cikgu","car","Dalam kereta",[("LEPAS TU DIA",""),("MINTA GILIRAN","y")],"Cikgu ketawa kecil","Arahan: kongsi saat anak mula berani minta giliran membaca. Tiada janji tempoh."),
  (16,23,"body","Cikgu","car","Dalam kereta",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu serius sedikit, terangkan","Sebab setiap anak dapat giliran 1-to-1 secara bergilir. Tak tergesa-gesa, ikut kemampuan dia."),
  (23,27,"body","Cikgu","car","Dalam kereta",[("IBU AYAH",""),("BUKAN SEORANG ❤️","y")],"Cikgu senyum","Ibu ayah tak perlu risau seorang diri."),
  cta(27,32,"car","Dalam kereta","Cikgu tuding ke bawah skrin, logo muncul")],
 ["Rakam menegak, kamera depan telefon, enjin mati","Cahaya dari cermin depan","Cerita sebenar cikgu, tanpa nama murid","Boleh rakam selepas kelas pertama Januari untuk versi paling jujur"])

add("Outdoor", F2, "± 25 minit", "Kemasukan Januari 2027 Dibuka", "Direct · pengumuman depan centre", "TOFU · WhatsForm", "5–7 tahun",
 "[📍 KEMASUKAN JANUARI 2027] Kelas membaca fizikal Pantas Baca untuk anak 5–7 tahun. Slot terhad",
 ["[📍 KAWASAN❗] Kelas membaca fizikal untuk anak Darjah 1, kemasukan Januari 2027", "Sesi baru Januari 2027: kelas membaca 1-to-1 secara bergilir 📍"],
 "Kemasukan Januari 2027: Kelas Membaca Fizikal",
 "Iklan pengumuman yang jelas: apa (kelas membaca fizikal), untuk siapa (5–7 tahun), cara (1-to-1 bergilir), bila (Januari 2027). Cikgu depan centre sebenar beri rasa \"dekat rumah\".",
 "Talking head luar dengan papan tanda centre. Pesaing guna nama kawasan dalam headline (Alfa Genius \"Kini Di Seksyen 16!\"), sama dengan corak 📍 yang menang dalam MO2.",
 "Hook lokasi 📍 RM90–214/enrol (SEKSYEN7, WPJ, KAJANG). Januari = bulan enrol tertinggi. Lead FB Jan 2026 hanya 4.2% enrol (WhatsApp): guna WhatsForm.",
 "Sebut harga, diskaun atau \"percuma\". Nada desak \"cepat sebelum penuh\" berlebihan.",
 "Satu video, dua primary text: biasa lawan 📍[KAWASAN] (kod PB2708A / PB2708B).",
 {"Lokasi":"Depan centre (papan tanda nampak)","Prop":"Beg sekolah kecil, buku cerita","Bunyi":"Mikrofon klip, muzik ceria lembut"},
 [(0,3,"hook","Cikgu","street","Depan centre",[("KEMASUKAN",""),("JANUARI 2027 📍","y")],"Cikgu berdiri depan papan tanda centre, lambai","Kemasukan Januari 2027 dah dibuka."),
  (3,9,"body","Cikgu","street","Depan centre",[("KELAS MEMBACA","y"),("FIZIKAL","")],"Cikgu tunjuk papan tanda di belakang","Kelas membaca fizikal Pantas Baca, sejak 1995."),
  (9,15,"body","Cikgu","card","Close-up buku cerita (tangan cikgu)",[("BUNYIKAN,",""),("TERUS BACA","y")],"Tangan cikgu buka buku cerita, jari ikut perkataan","Anak belajar bunyikan dan terus baca. Tanpa mengeja."),
  (15,22,"body","Cikgu","street","Depan centre",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu tunjuk ke arah pintu centre","Kumpulan kecil, setiap anak dapat giliran 1-to-1 secara bergilir."),
  (22,26,"body","Cikgu","street","Depan centre",[("UNTUK ANAK",""),("5–7 TAHUN 🎒","y")],"Cikgu angkat beg sekolah kecil","Untuk anak 5 hingga 7 tahun, ikut kemampuan setiap anak."),
  cta(26,31,"street","Depan centre","Cikgu tuding ke bawah, papan tanda centre di belakang")],
 ["Papan tanda centre mesti nampak jelas","Rakam versi tanpa sebut kawasan (guna untuk semua centre)","Close-up buku cerita","Satu take, 2 sudut"])

# Data musim (CC2 2026)
SEASON = [  # bulan, semua lead, semua enrol, lead FB, enrol FB
 ("Jan",2247,285,1174,49),("Feb",1646,166,952,44),("Mac",1228,113,849,35),("Apr",3853,345,2708,197),("Mei",2902,229,1625,129),
 ("Jun",2795,292,1871,161),("Jul",2513,261,1797,142),("Ogo",1424,158,924,74),("Sep",1648,143,1212,75),("Okt",2184,132,1583,77),("Nov",1073,52,610,18)]
AGE = [(3,163,2),(4,812,19),(5,2861,243),(6,3448,398),(7,1841,152),(8,766,57),(9,415,31)]  # lead FB ikut umur
JAN_PLAT = [("Others (walk-in, rujukan)",404,133),("Google Ads",310,75),("Facebook Ads",1174,49),("TikTok Ads",359,28)]

# Konsep 2027 awal yang disimpan (perlu talent tambahan)
PARKED = [
 ("POV anak \"Hari aku tak takut buku\"", "Perlu murid (izin ibu bapa)"),
 ("Vox pop ibu ayah \"Dulu belajar baca macam mana?\"", "Perlu 3–4 ibu bapa + presenter"),
 ("Drama mini \"Ayah pun dulu macam ni\"", "Perlu pelakon ayah + anak"),
 ("Selfie ibu dalam kereta (testimoni)", "Perlu ibu bapa sebenar (stok testimoni)"),
]

# Pelan rakam 1 hari (1 cikgu, 1 jurukamera)
PLAN = [
 ("Pagi · Indoor", "Depan logo", "Y01 + semua CTA indoor", "30 min"),
 ("", "Dinding putih", "Y02", "25 min"),
 ("", "Sudut mikrofon", "Y03", "35 min"),
 ("", "Kelas kosong + meja giliran", "Y04 + semua close-up kad/tangan untuk Y01–Y04", "30 min"),
 ("Petang · Outdoor", "Laluan parking → pintu centre", "Y05", "30 min"),
 ("", "Papan tanda umum (SEKOLAH / KEDAI)", "Y06", "30 min"),
 ("", "Depan centre", "Y08 (pengumuman) + close-up buku cerita", "25 min"),
 ("", "Dalam kereta", "Y07 (paling akhir; boleh rakam semula selepas kelas pertama Januari)", "20 min"),
]

# ---------- Rujukan luar (Meta Ad Library, MY, aktif Dis 2026) ----------
EXT = [
 dict(pg="Edukid", t="Anak Belum Kuasai Asas 3M?", id="3339004266285113", ambil="Soalan terus dalam headline", elak="Soalan \"anak anda + masalah\" (risiko polisi)", y="Y02"),
 dict(pg="The Reading Room", t="ANAK BELUM LANCAR?!", id="3570138206479224", ambil="Hook pendek 2–3 perkataan", elak="Nada cemas dengan tanda seru berganda", y="Y02"),
 dict(pg="sifututor.my", t="Lambat Membaca Ganggu Pembelajaran Anak!", id="1003688355755123", ambil="Kaitkan bacaan dengan homework / pembelajaran", elak="Nada amaran", y="Y03"),
 dict(pg="sifututor.my", t="Dipercayai Lebih 20,000 Ibubapa & Pelajar Seluruh Malaysia", id="1903225071031819", ambil="Bukti sosial", elak="Nombor besar tanpa sumber (FWR 45: RM873/enrol)", y="—"),
 dict(pg="Bijak Cilik", t="Bantu Anak Membaca Secara Bertahap", id="1868895051100819", ambil="Bahasa \"bertahap\" yang tenang", elak="—", y="Y06"),
 dict(pg="ICYM Global", t="Bengkel Asas Membaca Untuk Anak 3 Tahun", id="2234156510503410", ambil="Sudut mula awal", elak="Umur bawah 4 tahun 6 bulan (bukan sasaran kita)", y="Y02, Y05"),
 dict(pg="Alfa Genius Learning Centre", t="Kelas Cepat Baca Kini Di Seksyen 16!", id="1182064824344385", ambil="Nama kawasan dalam headline (sama corak 📍 kita)", elak="\"Cepat\" = janji tempoh", y="Y08"),
 dict(pg="hazirahmaulana", t="Mama sedih ke saya tak pandai", id="1811816443379111", ambil="Suara orang pertama menarik perhatian dalam 1 saat", elak="Nada sedih & anak rasa tak pandai", y="Y07"),
 dict(pg="Sihat Bahagia (bukan pendidikan)", t="Cerita Seorang Bapa 🥹", id="1640799731417199", ambil="Cerita orang pertama, emoji emosi", elak="—", y="Y07"),
 dict(pg="Little Caliphs Bandar Putra", t="Klik sini ummi sebelum penuh >>", id="1651198686234648", ambil="Kelangkaan lembut (sama \"slot terhad\")", elak="—", y="CTA"),
 dict(pg="Minda Optima (akaun lain)", t="Sejak1995 :Teknik Yg Plg Mudah & Proven 🏆", id="953647624368986", ambil="\"Sejak 1995\" sah", elak="⚠️ \"Proven\" = red flag #4 (\"terbukti\"). Semak iklan ni", y="—"),
]

TREND = [
 ("Kreatif = sasaran", "Sistem iklan Meta 2026 pilih penonton ikut kreatif. Jadi 8 format yang betul-betul berbeza lebih baik daripada 8 versi hook yang sama, walaupun talent sama.", "Setiap Y = format berbeza"),
 ("Nampak organik, bukan iklan", "Balas komen, walk & talk, selfie kereta. Penonton skrol laju bila nampak \"iklan\".", "Y01, Y05, Y07"),
 ("Authority / edu-tainment", "Klip podcast, mitos vs fakta, tip boleh cuba. Ibu bapa nak faham punca dulu.", "Y02, Y03, Y06"),
 ("Tunjuk proses sebenar", "Tour kelas / behind the scenes. Kurangkan ragu sebelum isi borang.", "Y04"),
 ("Satu muka yang konsisten", "Satu cikgu dalam semua iklan jadi \"muka\" jenama. Penonton kenal dan percaya.", "Semua"),
 ("Kapsyen besar + bunyi", "Ramai tonton tanpa suara. Teks 2–3 perkataan setiap shot, kuning untuk kata kunci.", "Semua"),
]
