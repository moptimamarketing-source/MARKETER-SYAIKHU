# Storyboard Baru 2027 · SATU talent sahaja (cikgu perempuan) · 4 indoor + 4 outdoor
# Shot: (t0,t1,seg,who,scene,loc,caps,vis,say)
CTA = "Slot terhad. Tekan butang di bawah untuk tanya slot."
def cta(t0, t1, scene="end", loc="Kad akhir", vis="Cikgu tuding ke bawah, logo Minda Optima muncul"):
    return (t0, t1, "cta", "Cikgu", scene, loc, [("SLOT TERHAD", "y"), ("TANYA SLOT", "")], vis, CTA)

TALENT = "1 cikgu perempuan sahaja"
Y = []
def add(place, rakam, name, style, target, age, hook, alt, headline, why, trend, data, avoid, test, facts, shots, shoot):
    i = len(Y) + 1
    f = {"Bakat": TALENT}; f.update(facts)
    Y.append(dict(id=f"y{i:02d}", code=f"Y{i:02d}", kw=f"PB27{i:02d}", src="y27", place=place, rakam=rakam, name=name, style=style,
                  target=target, age=age, hook=hook, alt=alt, headline=headline, why=why, trend=trend, data=data, avoid=avoid,
                  test=test, facts=f, shots=shots, dur=shots[-1][1], shoot=shoot))

# =================== INDOOR (dalam centre) ===================
add("Indoor", "± 30 minit", "Balas Komen: \"6 Tahun Masih Eja, Normal Ke?\"", "Direct · balas komen", "TOFU · WhatsForm", "6–7 tahun",
 "[INI SEBAB KENAPA 💡] Ramai ibu ayah tanya: anak 6 tahun masih eja satu-satu, normal ke?",
 ["Soalan yang paling kerap saya terima minggu ni 👇", "[JAWAPAN CIKGU] Kenapa sesetengah anak masih eja satu-satu"],
 "Cikgu Jawab: Kenapa Anak Masih Mengeja",
 "Cikgu bercakap terus ke kamera sambil jawab satu soalan sebenar. Nampak macam perbualan, bukan iklan. Gabung hook \"INI SEBAB KENAPA\" yang paling banyak enrol dengan soalan umur 6 tahun.",
 "Video \"balas komen\" dengan pelekat komen atas skrin: format organik TikTok/Reels yang kini banyak dipakai untuk iklan.",
 "FWR 13 (83 enrol, soalan umur 6 tahun) + FWR 8 (54 enrol, terangkan punca). Hook \"INI SEBAB KENAPA\" RM225–268/enrol.",
 "\"Anak anda\" + masalah (risiko polisi Meta), statistik tanpa sumber.",
 "Boleh format komen kekalkan kadar enrol WhatsForm 9–15% dengan CTR lebih tinggi?",
 {"Lokasi":"Depan logo Minda Optima","Prop":"Kad B-U-K-U besar, grafik pelekat komen (dalam edit)","Bunyi":"Suara cikgu jelas, tiada muzik kuat"},
 [(0,3,"hook","Cikgu","class","Depan logo",[("💬 \"6 TAHUN MASIH EJA,",""),("NORMAL KE?\"","y")],"Pelekat komen muncul atas kepala cikgu, cikgu baca dan angguk","Ramai ibu ayah tanya soalan ni."),
  (3,10,"body","Cikgu","class","Depan logo",[("INI SEBAB",""),("KENAPA 💡","y")],"Cikgu angkat kad bertulis B-U-K-U","Bila anak eja satu-satu, dia sibuk sebut huruf sampai lupa perkataan tu apa."),
  (10,16,"body","Cikgu","card","Close-up kad (tangan cikgu)",[("BUNYIKAN,",""),("TERUS BACA","y")],"Tangan cikgu tutup separuh kad: BU… KU… buku","Di Pantas Baca, anak belajar bunyikan dan terus baca. Tanpa mengeja."),
  (16,23,"body","Cikgu","class","Meja giliran",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu duduk di meja giliran, isyarat tangan 'seorang demi seorang'","Dalam kelas membaca fizikal, saya dengar setiap anak membaca 1-to-1 secara bergilir, ikut kemampuan dia."),
  (23,27,"body","Cikgu","class","Depan logo",[("IBU AYAH",""),("BUKAN SEORANG ❤️","y")],"Cikgu senyum ke kamera","Ibu ayah tak perlu risau seorang diri."),
  cta(27,31)],
 ["Satu take talking head (rakam 3 kali, pilih terbaik)","Close-up tangan cikgu dengan kad","Meja giliran kosong + isyarat tangan","Pilihan: tindih B-roll stok kelas sedia ada (izin ibu bapa)"])

add("Indoor", "± 25 minit", "Mitos atau Fakta: Kena Hafal A–Z Dulu?", "Direct · mitos vs fakta", "TOFU · WhatsForm", "4 tahun 6 bulan–6 tahun",
 "[MITOS ATAU FAKTA❓] Anak kena hafal semua huruf A–Z dulu baru boleh mula membaca?",
 ["[MITOS❌] \"Kena pandai eja dulu baru boleh baca\"", "3 mitos membaca yang ramai ibu ayah percaya ❓"],
 "Mitos Membaca: Cikgu Pantas Baca Jawab",
 "Soalan mitos buka rasa ingin tahu tanpa menakutkan. Cikgu seorang cukup: soalan, cop MITOS, dan terangkan cara tanpa mengeja.",
 "Format mitos/fakta dengan cop besar dan bunyi buzzer. Pesaing (Edukid \"Anak Belum Kuasai Asas 3M?\", The Reading Room \"ANAK BELUM LANCAR?!\") guna soalan masalah; kita guna soalan mitos yang lebih positif.",
 "FWR 13 (83 enrol) guna latar grafik di belakang cikgu. FWR 12 (25 enrol): sudut mula awal / persediaan Tahun 1.",
 "Statistik tanpa sumber, dakwaan \"terbukti\" / \"dijamin\".",
 "Adakah sudut mitos bawa lead umur lebih muda (4.5–6) yang enrol?",
 {"Lokasi":"Dinding putih / kosong dalam centre","Prop":"Kad huruf A–Z, kad suku kata, cop MITOS/FAKTA (dalam edit)","Bunyi":"Buzzer ❌ dan ding ✅"},
 [(0,3,"hook","Cikgu","class","Dinding putih",[("MITOS ATAU FAKTA❓",""),("HAFAL A–Z DULU?","y")],"Cikgu pegang kipas kad A–Z, angkat kening","Anak kena hafal semua huruf A sampai Z dulu?"),
  (3,7,"body","Cikgu","class","Dinding putih",[("❌ MITOS","y")],"Cikgu letak kad, geleng kepala, bunyi buzzer + cop MITOS","Itu mitos."),
  (7,15,"body","Cikgu","card","Close-up kad (tangan cikgu)",[("✅ FAKTA:",""),("BUNYIKAN, TERUS BACA","y")],"Tangan cikgu susun kad BA + CA, tunjuk satu-satu","Di Pantas Baca, anak boleh mula dengan bunyikan dan terus baca, tanpa mengeja. Seawal 4 tahun 6 bulan."),
  (15,22,"body","Cikgu","class","Meja giliran",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu tepuk kerusi kosong sebelah, isyarat 'giliran awak'","Setiap anak dapat giliran 1-to-1 secara bergilir, ikut kemampuan dia."),
  (22,26,"body","Cikgu","class","Dinding putih",[("KELAS MEMBACA",""),("FIZIKAL SEJAK 1995","y")],"Cikgu senyum","Kelas membaca fizikal Minda Optima, sejak 1995."),
  cta(26,30)],
 ["Dinding putih atau kosong","Kad huruf + kad suku kata","Cop MITOS/FAKTA ditambah semasa edit","Jangan guna statistik"])

add("Indoor", "± 35 minit", "Sembang Cikgu: Kenapa Anak Merangkak Membaca", "Direct · klip podcast solo", "TOFU · WhatsForm", "7–9 tahun",
 "[INI SEBAB KENAPA 🎙️] Anak boleh baca, tapi merangkak dan lambat faham? Cikgu terangkan puncanya",
 ["\"Bukan anak malas…\" Cikgu kongsi punca anak merangkak membaca 🎙️", "Kenapa homework jadi lambat bila bacaan masih tersekat-sekat 🎙️"],
 "Sembang Cikgu: Bacaan Lancar Bantu Anak Faham",
 "Satu cikgu, satu mikrofon. Nampak berilmu dan tenang, sesuai untuk ibu bapa anak sekolah (7–9 tahun) yang nak faham punca.",
 "Klip podcast pendek (mikrofon dalam frame, kapsyen besar) ialah format \"authority\" yang naik mendadak 2025–2026. Solo podcast hanya perlu satu orang.",
 "FWR 8 (54 enrol): satu take duduk tenang, terangkan kenapa merangkak susahkan faham buku teks. Retention terbaik pada 30 s.",
 "Nada takut (\"ketinggalan\", \"jangan tunggu\") dan video 45–60 s (purata tonton 3–6 s).",
 "Adakah format podcast tarik lead 7–9 tahun dengan RM/enrol ≤ RM268?",
 {"Lokasi":"Sudut centre, latar logo","Prop":"Mikrofon podcast (atau mikrofon kecil), buku latihan sekolah","Bunyi":"Suara jelas, tiada muzik"},
 [(0,3,"hook","Cikgu","class","Set podcast",[("ANAK BOLEH BACA,",""),("TAPI MERANGKAK?","y")],"Close-up cikgu bercakap ke mikrofon","Anak boleh baca, tapi merangkak dan lambat faham?"),
  (3,10,"body","Cikgu","class","Set podcast",[("INI SEBAB",""),("KENAPA 💡","y")],"Sudut lebar, cikgu terangkan dengan tangan","Bila anak baca satu-satu suku kata, tenaga dia habis untuk sebut. Tak sempat faham ayat."),
  (10,16,"body","Cikgu","card","Close-up buku latihan",[("HOMEWORK",""),("JADI LAMBAT","y")],"Tangan cikgu selak buku latihan sekolah, jari ikut ayat","Sebab tu homework jadi lambat."),
  (16,24,"body","Cikgu","class","Set podcast",[("1-TO-1","y"),("SECARA BERGILIR","")],"Kembali ke cikgu, angguk perlahan","Dalam kelas Pantas Baca, saya dengar setiap anak membaca 1-to-1, bergilir, langkah demi langkah ikut kemampuan anak."),
  (24,28,"body","Cikgu","class","Set podcast",[("KELAS MEMBACA",""),("FIZIKAL SEJAK 1995","y")],"Cikgu senyum ke kamera","Kelas membaca fizikal Minda Optima, sejak 1995."),
  cta(28,32)],
 ["Rakam sembang 5 minit (cikgu jawab 3–4 soalan), potong 30 s terbaik","2 sudut: close-up + lebar (boleh 1 kamera, rakam 2 kali)","Kapsyen besar ikut ucapan","Close-up buku latihan"])

add("Indoor", "± 30 minit", "Intip Kelas Bersama Cikgu", "Direct · tour kelas (POV kamera)", "TOFU · WhatsForm", "5–7 tahun",
 "[INTIP KELAS 👀] Jom saya tunjuk apa sebenarnya berlaku dalam kelas membaca fizikal Pantas Baca",
 ["[BELAJAR SERONOK❗] Ini rupa kelas membaca 1-to-1 secara bergilir 👀", "Ibu ayah selalu tanya: dalam kelas buat apa? Jom tengok 👀"],
 "Intip Kelas Membaca 1-to-1 Secara Bergilir",
 "Ibu bapa ragu kerana tak nampak apa berlaku dalam kelas. Cikgu bawa kamera berjalan dalam kelas (sebelum murid datang) dan tunjuk proses, bukan hasil.",
 "Tour / behind the scenes gaya vlog dengan kamera bergerak: format jujur yang naik untuk perkhidmatan tempatan. Satu talent cukup.",
 "DIRECT WHATSFORM (90 enrol): anak suka datang kelas. Green flag #5: 1-to-1 secara bergilir. Green flag #6: maksimum 8 orang.",
 "Janji tempoh (\"22 sesi\") dan janji hasil. Tunjuk proses sahaja.",
 "Uji sebagai TOFU dan sebagai MOFU retargeting (WhatsForm).",
 {"Lokasi":"Kelas kosong sebelum murid datang","Prop":"Meja giliran, kad Pantas Baca, buku cerita, kerusi kecil","Bunyi":"Muzik vlog ringan + suara cikgu"},
 [(0,3,"hook","Cikgu","class","Pintu kelas",[("INTIP KELAS 👀",""),("PANTAS BACA","y")],"Cikgu buka pintu kelas, pandang kamera, ajak masuk","Jom saya tunjuk kelas kami."),
  (3,8,"body","Cikgu","class","Kelas kosong",[("KUMPULAN KECIL,",""),("MAKSIMUM 8 ORANG","y")],"Kamera pusing perlahan tunjuk kerusi kecil","Kelas kecil, maksimum 8 orang."),
  (8,15,"body","Cikgu","class","Meja giliran",[("GILIRAN","") ,("1-TO-1 SECARA BERGILIR","y")],"Cikgu duduk di meja giliran, tepuk kerusi sebelah","Kat meja ni, setiap anak dapat giliran 1-to-1 secara bergilir dengan saya."),
  (15,21,"body","Cikgu","card","Close-up kad (tangan cikgu)",[("BUNYIKAN,",""),("TERUS BACA","y")],"Tangan cikgu susun kad Pantas Baca atas meja","Anak bunyikan dan terus baca. Tanpa mengeja, ikut kemampuan dia."),
  (21,25,"body","Cikgu","class","Rak buku",[("BELAJAR",""),("SERONOK ❗","y")],"Cikgu ambil buku cerita dari rak, senyum","Belajar dalam suasana yang seronok."),
  cta(25,29)],
 ["Rakam sebelum murid sampai (kelas kosong, kemas)","Kamera bergerak perlahan (gimbal atau tangan stabil)","Close-up kad atas meja giliran","Pilihan: tindih B-roll stok kelas sebenar (izin ibu bapa)"])

# =================== OUTDOOR (luar centre) ===================
add("Outdoor", "± 30 minit", "Jalan Sambil Jawab: 3 Soalan Ibu Ayah", "Direct · walk & talk", "TOFU · WhatsForm", "5–8 tahun",
 "[3 SOALAN 🙋‍♀️] yang ibu ayah selalu tanya saya sebelum hantar anak ke kelas membaca",
 ["Ibu ayah selalu tanya 3 benda ni sebelum daftar 👇", "Dalam perjalanan ke kelas, saya jawab soalan ibu ayah 🚶‍♀️"],
 "3 Soalan Ibu Ayah, Cikgu Jawab",
 "Cikgu berjalan dari parking ke pintu centre sambil jawab 3 soalan biasa. Format senarai mudah diikuti, dan berjalan buat video terasa hidup tanpa perlu pelakon lain.",
 "Walk & talk: pencipta berjalan sambil bercakap ke kamera. Format organik paling mudah untuk satu talent.",
 "DIRECT WHATSFORM: nada positif + label kelas fizikal. Green flag #6: \"tanpa mengeja\", \"sejak 1995\", \"maksimum 8 orang\".",
 "Soalan yang buat ibu bapa rasa bersalah. Jawapan yang janji hasil atau tempoh.",
 "Adakah format senarai FAQ kurangkan lead tak serius (lebih ramai booking per lead)?",
 {"Lokasi":"Laluan parking → pintu centre","Prop":"Beg tangan, fail kelas","Bunyi":"Mikrofon klip (bunyi luar kuat), bunyi 'ding' setiap nombor"},
 [(0,3,"hook","Cikgu","road","Laluan parking",[("3 SOALAN 🙋‍♀️",""),("IBU AYAH SELALU TANYA","y")],"Cikgu berjalan ke arah kamera, angkat 3 jari","Ada 3 soalan yang ibu ayah selalu tanya saya."),
  (3,9,"body","Cikgu","road","Laluan",[("1. UMUR BERAPA","y"),("BOLEH MULA?","")],"Cikgu terus berjalan, turun 1 jari","Satu, umur berapa boleh mula? Seawal 4 tahun 6 bulan."),
  (9,15,"body","Cikgu","road","Laluan",[("2. KENA PANDAI","y"),("EJA DULU?","")],"Jari kedua, cikgu geleng sambil senyum","Dua, kena pandai eja dulu? Tak perlu. Anak belajar bunyikan dan terus baca."),
  (15,22,"body","Cikgu","street","Depan pintu centre",[("3. KELAS","y"),("MACAM MANA?","")],"Cikgu berhenti depan pintu centre, tunjuk papan tanda","Tiga, kelas macam mana? Kelas membaca fizikal, kumpulan kecil, setiap anak dapat giliran 1-to-1 secara bergilir."),
  (22,26,"body","Cikgu","street","Depan pintu centre",[("JUMPA",""),("DALAM KELAS 😊","y")],"Cikgu buka pintu, toleh ke kamera","Jumpa dalam kelas."),
  cta(26,30)],
 ["Mikrofon klip wajib (luar bising)","Rakam waktu pagi/petang (cahaya lembut, bukan tengah hari)","Kamera bergerak ke belakang sambil cikgu berjalan","Elak rakam plat kereta dan orang awam"])

add("Outdoor", "± 30 minit", "Bacaan Ada Di Mana-Mana", "Direct · demo di papan tanda", "TOFU · WhatsForm", "5–7 tahun",
 "[CUBA NI 📍] Setiap papan tanda boleh jadi latihan membaca. Cikgu tunjuk caranya",
 ["Papan tanda kedai pun boleh jadi kelas membaca 📍", "Cara cikgu Pantas Baca ajar anak baca papan tanda 📍"],
 "Bunyikan, Terus Baca: Cikgu Tunjuk",
 "Cikgu berdiri depan papan tanda sebenar dan tunjuk cara bunyikan dan terus baca. Mendidik, positif, dan ibu bapa boleh cuba sendiri (nilai tinggi = tonton lebih lama).",
 "Demo \"cuba ni di rumah\" / edu-tip ialah format yang paling banyak disimpan dan dikongsi. Pesaing Bijak Cilik guna bahasa \"bertahap\" yang tenang.",
 "FWR 10 (7 enrol): bukti membaca papan tanda/menu di luar. FWR 12 (25 enrol): sudut persediaan Tahun 1, 5–7 tahun.",
 "Ayat \"anak anda belum boleh baca\". Nama kedai/jenama orang lain yang jelas (minta izin atau guna papan tanda umum).",
 "Adakah video \"tip\" yang bagi nilai dulu menghasilkan RM/enrol lebih rendah daripada hook masalah?",
 {"Lokasi":"Papan tanda umum (KEDAI, SEKOLAH, MASJID, TAMAN) berhampiran centre","Prop":"Tiada","Bunyi":"Suara cikgu + bunyi 'pop' setiap suku kata"},
 [(0,3,"hook","Cikgu","shop","Depan papan tanda KEDAI",[("CUBA NI 📍",""),("SETIAP PAPAN TANDA","y")],"Cikgu tunjuk papan tanda, toleh ke kamera","Setiap papan tanda boleh jadi latihan membaca."),
  (3,10,"body","Cikgu","shop","Depan papan tanda",[("KE… DAI…",""),("KEDAI!","y")],"Jari cikgu ikut suku kata atas papan tanda, teks pop satu-satu","Kita bunyikan: KE… DAI… terus baca: kedai!"),
  (10,15,"body","Cikgu","street","Tepi jalan",[("TANPA","y"),("MENGEJA","")],"Cikgu berjalan ke papan tanda kedua","Tak perlu eja K-E-D-A-I. Bunyikan, terus baca."),
  (15,22,"body","Cikgu","street","Depan centre",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu sampai depan centre, tunjuk papan tanda Minda Optima","Inilah cara kami dalam kelas membaca fizikal Pantas Baca. Setiap anak dapat giliran 1-to-1 secara bergilir."),
  (22,26,"body","Cikgu","street","Depan centre",[("IKUT KEMAMPUAN",""),("SETIAP ANAK","y")],"Cikgu senyum ke kamera","Langkah demi langkah, ikut kemampuan setiap anak."),
  cta(26,30)],
 ["Pilih 2 papan tanda umum yang mudah (2–3 suku kata)","Teks suku kata pop-up semasa edit","Mikrofon klip","Pakaian sama dengan sesi indoor (kesinambungan)"])

add("Outdoor", "± 20 minit", "Selfie Cikgu Dalam Kereta: Lepas Habis Kelas", "Direct · selfie lo-fi", "TOFU / MOFU · WhatsForm", "5–9 tahun",
 "[CERITA CIKGU 🚗] Baru habis kelas… ada satu benda yang buat saya senyum sampai sekarang 🥰",
 ["Cikgu rakam terus dari kereta lepas habis kelas 🚗", "\"Cikgu, nak baca lagi!\" Satu ayat yang buat hari saya 🥰"],
 "Cerita Cikgu Pantas Baca",
 "Selfie dalam kereta nampak jujur dan peribadi. Cikgu bercerita dari pengalaman sendiri (tanpa nama murid) tentang anak yang dulu takut buku, sekarang minta giliran.",
 "UGC selfie dalam kereta: format lo-fi paling biasa dalam iklan Reels 2026. Pengiklan lain guna cerita orang pertama dengan emoji emosi (\"Cerita Seorang Bapa 🥹\").",
 "DIRECT WHATSFORM: \"tiada lagi menangis, anak suka hadir kelas\". Green flag #7: \"ibu ayah bukan seorang\".",
 "Nama/gambar murid sebenar. Janji perubahan dalam tempoh tertentu. Cerita rekaan: cikgu mesti cerita pengalaman sebenar.",
 "Adakah cerita cikgu (bukan ibu bapa) cukup kuat sebagai bukti sosial?",
 {"Lokasi":"Dalam kereta, parkir depan centre","Prop":"Telefon (kamera depan)","Bunyi":"Suara asli, tiada muzik"},
 [(0,3,"hook","Cikgu","car","Dalam kereta",[("BARU HABIS KELAS",""),("🥰","y")],"Cikgu selfie, senyum, tali beg masih di bahu","Baru habis kelas…"),
  (3,10,"body","Cikgu","car","Dalam kereta",[("DULU DIA",""),("TAKUT BUKU","y")],"Cikgu bercerita, pandang kamera","Arahan: cikgu cerita dengan ayat sendiri tentang seorang murid (tanpa nama) yang dulu takut buku. Pengalaman sebenar sahaja."),
  (10,16,"body","Cikgu","car","Dalam kereta",[("HARI NI DIA MINTA",""),("GILIRAN LAGI","y")],"Cikgu ketawa kecil","Arahan: kongsi apa yang berlaku hari ni (contoh: murid angkat tangan minta baca lagi). Tiada janji tempoh."),
  (16,23,"body","Cikgu","car","Dalam kereta",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu serius sedikit, terangkan","Sebab tu saya suka cara kelas kami. Setiap anak dapat giliran 1-to-1 secara bergilir, ikut kemampuan dia."),
  (23,27,"body","Cikgu","car","Dalam kereta",[("IBU AYAH",""),("BUKAN SEORANG ❤️","y")],"Cikgu senyum","Ibu ayah tak perlu risau seorang diri."),
  cta(27,31,"car","Dalam kereta","Cikgu tuding ke bawah skrin, logo muncul")],
 ["Rakam menegak, kamera depan telefon, enjin mati","Cahaya dari cermin depan (jangan membelakangkan matahari)","Cerita sebenar cikgu, tanpa nama murid","Rakam 2–3 versi cerita"])

add("Outdoor", "± 25 minit", "Sebelum Masuk Tahun 1", "Direct · talking head depan centre", "TOFU · WhatsForm", "5–7 tahun",
 "[PERSEDIAAN TAHUN 1 🎒] Untuk ibu ayah yang anaknya akan masuk Tahun 1, ini yang saya selalu kongsi",
 ["Anak nak masuk Tahun 1? Satu benda yang cikgu nak ibu ayah tahu 🎒", "[📍 KELAS MEMBACA FIZIKAL] Persediaan membaca sebelum Tahun 1 🎒"],
 "Persediaan Membaca Sebelum Tahun 1",
 "Sudut persediaan Tahun 1 menang dalam data dan sesuai dengan musim daftar. Cikgu di depan centre sebenar beri rasa \"dekat rumah\" tanpa jadi video lokasi.",
 "Talking head luar dengan papan tanda centre di belakang. Pesaing guna nama kawasan dalam headline (Alfa Genius \"Kini Di Seksyen 16!\"), sama dengan corak 📍 yang menang dalam MO2.",
 "FWR 12 (25 enrol): \"Belum pandai baca? Umur 6 tahun\", sasaran 5–7. Hook lokasi 📍 RM90–214/enrol (boleh tambah nama kawasan dalam primary text).",
 "Nada takut \"nanti ketinggalan di sekolah\", bandingan dengan kawan sekelas.",
 "Uji 2 versi primary text: biasa lawan baris pertama 📍[KAWASAN]. Kreatif sama, kod berbeza (PB2708A / PB2708B).",
 {"Lokasi":"Depan centre (papan tanda nampak)","Prop":"Beg sekolah kecil, buku cerita","Bunyi":"Mikrofon klip, muzik ceria lembut"},
 [(0,3,"hook","Cikgu","street","Depan centre",[("PERSEDIAAN",""),("TAHUN 1 🎒","y")],"Cikgu angkat beg sekolah kecil ke frame","Untuk ibu ayah yang anaknya akan masuk Tahun 1."),
  (3,10,"body","Cikgu","street","Depan centre",[("YAKIN MEMBACA","y"),("SEBELUM TAHUN 1","")],"Cikgu letak beg, cakap terus ke kamera","Satu benda yang saya selalu kongsi: anak lebih yakin bila dia dah biasa membaca sebelum masuk Tahun 1."),
  (10,16,"body","Cikgu","card","Close-up buku cerita (tangan cikgu)",[("BUNYIKAN,",""),("TERUS BACA","y")],"Tangan cikgu buka buku cerita, jari ikut perkataan","Di Pantas Baca, anak belajar bunyikan dan terus baca. Tanpa mengeja."),
  (16,23,"body","Cikgu","street","Depan centre",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu tunjuk ke arah pintu centre","Kelas membaca fizikal, kumpulan kecil, setiap anak dapat giliran 1-to-1 secara bergilir."),
  (23,27,"body","Cikgu","street","Depan centre",[("UNTUK ANAK",""),("5–7 TAHUN","y")],"Cikgu senyum","Untuk anak 5 hingga 7 tahun, ikut kemampuan setiap anak."),
  cta(27,31,"street","Depan centre","Cikgu tuding ke bawah, papan tanda centre di belakang")],
 ["Papan tanda centre mesti nampak jelas","Satu take talking head, 2 sudut (dekat + separuh badan)","Close-up buku cerita","Rakam versi tanpa sebut kawasan (boleh guna untuk semua centre)"])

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
 ("", "Papan tanda umum berhampiran", "Y06", "30 min"),
 ("", "Depan centre", "Y08 + close-up buku cerita", "25 min"),
 ("", "Dalam kereta", "Y07 (paling akhir, cikgu dah santai)", "20 min"),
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
