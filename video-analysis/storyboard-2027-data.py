# Storyboard Baru 2027. Shot: (t0,t1,seg,who,scene,loc,caps,vis,say)
CTA = "Slot terhad. Tekan butang di bawah untuk tanya slot."
def cta(t0, t1, who="Cikgu", vis="Cikgu tuding ke bawah, logo Minda Optima muncul", say=CTA):
    return (t0, t1, "cta", who, "end", "Kad akhir", [("SLOT TERHAD", "y"), ("TANYA SLOT", "")], vis, say)

Y = []
def add(name, style, target, age, hook, alt, headline, why, trend, data, avoid, test, facts, shots, shoot):
    i = len(Y) + 1
    Y.append(dict(id=f"y{i:02d}", code=f"Y{i:02d}", kw=f"PB27{i:02d}", src="y27", name=name, style=style, target=target, age=age,
                  hook=hook, alt=alt, headline=headline, why=why, trend=trend, data=data, avoid=avoid, test=test,
                  facts=facts, shots=shots, dur=shots[-1][1], shoot=shoot))

# ---------- Y01 · POV anak (positif) ----------
add("POV: Hari Aku Tak Takut Buku", "POV anak (teks orang pertama)", "TOFU · WhatsForm", "5–7 tahun",
 "[POV 📚] Hari pertama aku tak takut buku… sebab cikgu bagi aku giliran sendiri",
 ["[POV] Aku yang dulu lari bila nampak buku 😅", "[POV] Bila cikgu tunggu giliran aku, aku berani baca"],
 "Kelas Membaca Fizikal, 1-to-1 Secara Bergilir",
 "Format POV ialah salah satu format Reels paling banyak ditiru 2026. Kami guna suara anak yang positif (seronok, berani), bukan anak yang sedih.",
 "Format POV / suara anak. Dalam Meta Ad Library (MY, Dis 2026) ada iklan pesaing guna suara anak \"Mama sedih ke saya tak pandai\": sudut sedih. Kita ambil format, buang nada sedih.",
 "DIRECT WHATSFORM (90 enrol, 29 booking): nada positif \"belajar seronok\" ialah winning #1 volume.",
 "Nada sedih / anak dipersalahkan, bandingan dengan kawan (WFM 36: RM3,532 untuk 1 enrol).",
 "Adakah POV positif boleh capai RM/enrol ≤ RM291 (DIRECT WHATSFORM)?",
 {"Bakat":"1 anak 5–6 tahun (izin ibu bapa), 1 guru","Lokasi":"Pintu kelas + meja bacaan","Prop":"Beg sekolah kecil, kad Pantas Baca","Bunyi":"Bunyi trending lembut + VO anak (atau teks sahaja)"},
 [(0,3,"hook","Anak","class","Pintu kelas, sudut mata anak",[("POV 📚",""),("HARI AKU TAK TAKUT BUKU","y")],"Kamera paras mata anak, berjalan masuk kelas, guru melambai","(muzik)"),
  (3,8,"body","Anak (VO)","class","Meja",[("DULU AKU","") ,("LARI BILA NAMPAK BUKU 😅","y")],"Anak duduk, pandang kad, senyum malu","Dulu aku lari bila nampak buku."),
  (8,15,"body","Anak (VO)","class","Kelas, 3–4 murid",[("CIKGU BAGI AKU","") ,("GILIRAN SENDIRI","y")],"Guru beri giliran 1-to-1 secara bergilir, anak baca kad","Kat sini cikgu bagi aku giliran sendiri. Seorang-seorang, bergilir."),
  (15,21,"body","Anak (VO)","card","Close-up kad",[("AKU BUNYIKAN,",""),("TERUS BACA","y")],"Jari anak ikut perkataan, bunyikan dan baca","Aku bunyikan, terus baca. Tak payah eja."),
  (21,25,"body","Anak","class","Kelas",[("HARI NI","") ,("AKU NAK BACA LAGI!","y")],"Anak angkat tangan minta giliran lagi, guru senyum","Cikgu, nak baca lagi!"),
  cta(25,29,"VO","Logo + papan tanda centre")],
 ["Rakam paras mata anak (kamera rendah)","VO anak boleh diganti teks atas skrin sahaja","Kelas sebenar dengan giliran 1-to-1","Borang izin ibu bapa"])

# ---------- Y02 · Balas komen ----------
add("Balas Komen: \"6 Tahun Masih Eja, Normal Ke?\"", "Balas komen (comment reply)", "TOFU · WhatsForm", "6–7 tahun",
 "[INI SEBAB KENAPA 💡] Ramai ibu ayah tanya: anak 6 tahun masih eja satu-satu, normal ke?",
 ["Soalan yang paling kerap kami terima minggu ni 👇", "[JAWAPAN CIKGU] Kenapa sesetengah anak masih eja satu-satu"],
 "Cikgu Jawab: Kenapa Anak Masih Mengeja",
 "Format balas komen nampak macam perbualan, bukan iklan. Ia gabungkan hook \"INI SEBAB KENAPA\" yang paling banyak enrol dengan soalan umur 6 tahun.",
 "Video \"reply to comment\" dengan pelekat komen atas skrin: format organik TikTok/Reels yang kini banyak dipakai untuk iklan.",
 "FWR 13 (83 enrol, soalan umur 6 tahun) + FWR 8 (54 enrol, terangkan punca). Hook \"INI SEBAB KENAPA\" RM225–268/enrol.",
 "\"Anak anda\" + masalah (risiko polisi Meta), statistik tanpa sumber.",
 "Boleh format komen kekalkan kadar enrol WhatsForm 9–15% dengan CTR lebih tinggi?",
 {"Bakat":"1 cikgu","Lokasi":"Depan logo Minda Optima","Prop":"Pelekat komen (grafik) atas skrin","Bunyi":"Suara cikgu jelas, tiada muzik kuat"},
 [(0,3,"hook","Cikgu","street","Depan logo",[("💬 \"6 TAHUN MASIH EJA,","") ,("NORMAL KE?\"","y")],"Pelekat komen muncul atas kepala cikgu, cikgu baca dan angguk","Ramai ibu ayah tanya soalan ni."),
  (3,10,"body","Cikgu","street","Depan logo",[("INI SEBAB","") ,("KENAPA 💡","y")],"Cikgu angkat kad bertulis B-U-K-U","Bila anak eja satu-satu, dia sibuk sebut huruf sampai lupa perkataan tu apa."),
  (10,17,"body","Cikgu (VO)","card","Close-up kad",[("BUNYIKAN,",""),("TERUS BACA","y")],"Anak bunyikan 'BU-KU' dan terus sebut 'buku'","Di Pantas Baca, anak belajar bunyikan dan terus baca. Tanpa mengeja."),
  (17,24,"body","Cikgu (VO)","class","Kelas, 3–4 murid",[("1-TO-1","y"),("SECARA BERGILIR","")],"Guru beri giliran seorang demi seorang","Dalam kelas membaca fizikal, setiap anak dapat giliran 1-to-1 secara bergilir, ikut kemampuan dia."),
  (24,28,"body","Cikgu","street","Depan logo",[("IBU AYAH","") ,("BUKAN SEORANG ❤️","y")],"Cikgu senyum ke kamera","Ibu ayah tak perlu risau seorang diri."),
  cta(28,32)],
 ["Sediakan grafik pelekat komen (tanpa nama/gambar sebenar pengomen)","Kad B-U-K-U besar","Satu take talking head","Klip giliran 1-to-1"])

# ---------- Y03 · Vox pop ----------
add("Tanya Ibu Ayah: Dulu Belajar Baca Macam Mana?", "Vox pop / temu bual tepi jalan", "TOFU · WhatsForm", "5–7 tahun",
 "[KAMI TANYA IBU AYAH 🎤] Dulu korang belajar baca macam mana? Jawapan dia… 😂",
 ["\"Dulu cikgu ketuk meja!\" Ibu ayah kongsi cara belajar baca dulu 🎤", "[STREET TALK] Siapa dulu belajar eja A-B-C satu-satu? ✋"],
 "Anak Kita Boleh Belajar Dengan Cara Lain",
 "Ibu bapa sendiri jadi bintang. Gelak dulu, baru masuk cara Pantas Baca. Jawapan sebenar terasa jujur, bukan iklan.",
 "Temu bual tepi jalan (street interview) masih format Reels paling banyak dikongsi di Malaysia.",
 "FWR 9 (40 enrol): gaya street interview + pattern interrupt. DIRECT WHATSFORM: kontrarian \"jangan paksa macam kita dulu\".",
 "Soalan yang buat ibu bapa malu tentang anak sendiri. Tanya tentang diri MEREKA dulu, bukan anak.",
 "Bandingkan dengan FWR 9: adakah vox pop ibu bapa bawa lead umur 5–7 yang lebih serius?",
 {"Bakat":"Presenter + 3–4 ibu/ayah sebenar (izin bertulis)","Lokasi":"Depan centre / kawasan kedai berhampiran","Prop":"Mikrofon kecil berlogo","Bunyi":"Suara asli + bunyi 'ding'"},
 [(0,3,"hook","Presenter + Ibu","street","Depan centre",[("DULU KORANG BELAJAR","") ,("BACA MACAM MANA? 🎤","y")],"Presenter hulur mikrofon kepada seorang ibu, ibu ketawa","Dulu belajar baca macam mana?"),
  (3,8,"body","Ibu / Ayah","street","Tepi jalan",[("\"EJA A-B-C","") ,("SATU-SATU!\"","y")],"Potongan pantas 3 jawapan ibu/ayah sebenar","(Jawapan sebenar ibu bapa, contoh: eja satu-satu, hafal)"),
  (8,13,"body","Presenter","street","Depan centre",[("ANAK SEKARANG","") ,("ADA CARA LAIN","y")],"Presenter tunjuk ke arah kelas","Sekarang anak boleh belajar dengan cara lain."),
  (13,20,"body","VO","class","Kelas, 3–4 murid",[("1-TO-1","y"),("SECARA BERGILIR","")],"Guru beri giliran seorang demi seorang, anak baca kad","Kelas membaca fizikal Pantas Baca: setiap anak dapat giliran 1-to-1 secara bergilir."),
  (20,25,"body","Ibu","street","Depan centre",[("\"SERONOK TENGOK","") ,("DIA SUKA BACA\"","y")],"Ibu (parent sebenar Minda Optima) senyum","(Testimoni sebenar ibu, ikut stok)"),
  cta(25,29,"Presenter","Presenter tuding ke bawah, logo muncul")],
 ["Borang izin setiap orang yang ditemu bual","Rakam 8–10 jawapan, pilih 3 terbaik","Testimoni 20–25 s mesti ibu bapa sebenar (stok)","Kapsyen ikut ucapan sebenar, jangan ubah makna"])

# ---------- Y04 · Klip podcast ----------
add("Sembang Cikgu: Kenapa Anak Merangkak Membaca", "Klip podcast (2 mikrofon)", "TOFU · WhatsForm", "7–9 tahun",
 "[INI SEBAB KENAPA 🎙️] Anak boleh baca, tapi merangkak dan lambat faham? Cikgu terangkan puncanya",
 ["\"Bukan anak malas…\" Cikgu kongsi punca anak merangkak membaca 🎙️", "Kenapa homework jadi lambat bila bacaan masih tersekat-sekat 🎙️"],
 "Sembang Cikgu: Bacaan Lancar Bantu Anak Faham",
 "Klip podcast nampak berilmu dan tenang, sesuai untuk ibu bapa anak sekolah (7–9 tahun) yang nak faham punca, bukan dijual.",
 "Klip podcast pendek (2 mikrofon, kapsyen besar) ialah format \"authority\" yang naik mendadak 2025–2026.",
 "FWR 8 (54 enrol): satu take duduk tenang, terangkan kenapa merangkak susahkan faham buku teks. Retention terbaik pada 30 s.",
 "Nada takut (\"ketinggalan\", \"jangan tunggu\") dan video 45–60 s (purata tonton 3–6 s).",
 "Adakah format podcast tarik lead 7–9 tahun dengan RM/enrol ≤ RM268?",
 {"Bakat":"Guru senior + hos (staf)","Lokasi":"Sudut centre dengan 2 mikrofon","Prop":"Mikrofon podcast, logo belakang","Bunyi":"Suara jelas, tiada muzik"},
 [(0,3,"hook","Guru senior","class","Set podcast",[("ANAK BOLEH BACA,","") ,("TAPI MERANGKAK?","y")],"Close-up guru senior bercakap ke mikrofon","Anak boleh baca, tapi merangkak dan lambat faham?"),
  (3,10,"body","Guru senior","class","Set podcast",[("INI SEBAB","") ,("KENAPA 💡","y")],"Hos angguk, guru senior terangkan dengan tangan","Bila anak baca satu-satu suku kata, tenaga dia habis untuk sebut. Tak sempat faham ayat."),
  (10,17,"body","Guru senior","card","B-roll buku latihan",[("HOMEWORK","") ,("JADI LAMBAT","y")],"B-roll jari anak di buku latihan sekolah","Sebab tu homework jadi lambat."),
  (17,25,"body","Guru senior (VO)","class","Kelas, 3–4 murid",[("1-TO-1","y"),("SECARA BERGILIR","")],"Guru beri giliran, anak baca ayat penuh","Dalam kelas Pantas Baca, guru dengar setiap anak membaca secara 1-to-1, bergilir, langkah demi langkah ikut kemampuan anak."),
  (25,29,"body","Hos","class","Set podcast",[("KELAS MEMBACA","") ,("FIZIKAL SEJAK 1995","y")],"Hos senyum ke kamera","Kelas membaca fizikal Minda Optima, sejak 1995."),
  cta(29,33,"Hos")],
 ["2 mikrofon (boleh pinjam), latar logo","Rakam sembang 5 minit, potong 30 s terbaik","Kapsyen besar ikut ucapan","B-roll homework + giliran 1-to-1"])

# ---------- Y05 · Day in the life ----------
add("Satu Petang Dalam Kelas Pantas Baca", "Vlog \"day in the life\" bercap masa", "TOFU · WhatsForm", "5–7 tahun",
 "[INTIP KELAS 👀] Apa sebenarnya berlaku dalam 1 sesi kelas membaca fizikal Pantas Baca?",
 ["[BELAJAR SERONOK❗] Jom ikut satu petang dalam kelas Pantas Baca 👀", "Ini rupa sebenar kelas membaca 1-to-1 secara bergilir 👀"],
 "Intip Kelas Membaca 1-to-1 Secara Bergilir",
 "Ibu bapa ragu kerana tak nampak apa berlaku dalam kelas. Vlog bercap masa tunjuk proses sebenar dari pintu masuk sampai balik.",
 "Vlog \"day in the life\" / behind the scenes dengan cap masa atas skrin: format jujur yang naik untuk perkhidmatan tempatan.",
 "DIRECT WHATSFORM (90 enrol): anak suka datang kelas. Green flag #5: 1-to-1 secara bergilir. Green flag #6: maksimum 8 orang.",
 "Janji tempoh (\"22 sesi\") dan janji hasil. Tunjuk proses, bukan hasil.",
 "Uji sebagai TOFU dan sebagai MOFU (retargeting WhatsForm, bukan WhatsApp).",
 {"Bakat":"1 guru + 4–6 murid (izin)","Lokasi":"Centre sebenar","Prop":"Jam dinding nampak, kad bacaan, buku cerita","Bunyi":"Bunyi asli kelas + muzik vlog"},
 [(0,3,"hook","Tiada","street","Pintu masuk centre",[("3:00 PTG 👀",""),("INTIP KELAS PANTAS BACA","y")],"Anak masuk centre, letak kasut, sapa guru","(muzik)"),
  (3,8,"body","Guru","class","Kelas",[("3:05 · KUMPULAN KECIL","") ,("MAKSIMUM 8 ORANG","y")],"Wide shot kelas kecil, anak duduk","Kelas kecil, maksimum 8 orang."),
  (8,15,"body","Guru","class","Kelas",[("3:10 · GILIRAN","") ,("1-TO-1 SECARA BERGILIR","y")],"Guru panggil seorang demi seorang ke meja","Setiap anak dapat giliran 1-to-1 secara bergilir dengan guru."),
  (15,21,"body","Anak","card","Close-up kad",[("3:25 · BUNYIKAN,",""),("TERUS BACA","y")],"Jari anak ikut perkataan, baca tanpa mengeja","(Bunyi anak membaca)"),
  (21,25,"body","Anak","class","Pintu kelas",[("4:00 · BALIK","") ,("DENGAN SENYUM 😊","y")],"Anak high-five guru, berlari ke ibu","(muzik)"),
  cta(25,29,"VO","Logo + papan tanda centre")],
 ["Jam/cap masa atas skrin (boleh tambah dalam edit)","Rakam satu sesi penuh, pilih 5 klip","Izin ibu bapa untuk semua murid yang nampak muka","Jangan sebut bilangan sesi atau tempoh"])

# ---------- Y06 · Green screen mitos ----------
add("Mitos atau Fakta: Kena Kenal Semua Huruf Dulu?", "Green screen mitos vs fakta", "TOFU · WhatsForm", "4 tahun 6 bulan–6 tahun",
 "[MITOS ATAU FAKTA❓] Anak kena hafal semua huruf A–Z dulu baru boleh mula membaca?",
 ["[MITOS❌] \"Kena pandai eja dulu baru boleh baca\"", "3 mitos membaca yang ramai ibu ayah percaya ❓"],
 "Mitos Membaca: Cikgu Pantas Baca Jawab",
 "Format mitos/fakta membuka rasa ingin tahu tanpa menakutkan. Ia juga mendidik ibu bapa tentang cara tanpa mengeja.",
 "Green screen \"react\": pencipta berdiri depan tangkapan skrin / tajuk. Pesaing (Edukid \"Anak Belum Kuasai Asas 3M?\", The Reading Room \"ANAK BELUM LANCAR?!\") guna soalan masalah; kita guna soalan mitos yang lebih positif.",
 "FWR 13 (83 enrol) guna green screen. FWR 12 (25 enrol): sudut persediaan Tahun 1, 5–7 tahun.",
 "Statistik tanpa sumber (\"27% murid…\"), dakwaan \"terbukti\" / \"dijamin\".",
 "Adakah sudut mitos bawa lead umur lebih muda (4.5–6) yang enrol?",
 {"Bakat":"1 cikgu","Lokasi":"Green screen / dinding kosong","Prop":"Grafik 'MITOS' & 'FAKTA', kad huruf","Bunyi":"Bunyi buzzer ❌ dan ding ✅"},
 [(0,3,"hook","Cikgu","street","Green screen",[("MITOS ATAU FAKTA❓",""),("HAFAL A–Z DULU?","y")],"Cikgu berdiri depan grafik soalan, angkat kening","Anak kena hafal semua huruf A sampai Z dulu?"),
  (3,8,"body","Cikgu","street","Green screen",[("❌ MITOS","y"),("",""),],"Bunyi buzzer, cop MITOS merah","Itu mitos."),
  (8,16,"body","Cikgu (VO)","card","Close-up kad",[("✅ FAKTA:",""),("BUNYIKAN, TERUS BACA","y")],"Anak bunyikan suku kata dan terus baca perkataan","Di Pantas Baca, anak boleh mula dengan bunyikan dan terus baca, tanpa mengeja. Seawal 4 tahun 6 bulan."),
  (16,23,"body","Cikgu (VO)","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"Guru beri giliran seorang demi seorang","Setiap anak dapat giliran 1-to-1 secara bergilir, ikut kemampuan dia."),
  (23,27,"body","Cikgu","street","Green screen",[("KELAS MEMBACA","") ,("FIZIKAL SEJAK 1995","y")],"Cikgu senyum","Kelas membaca fizikal Minda Optima, sejak 1995."),
  cta(27,31)],
 ["Green screen atau dinding putih + grafik dalam edit","Cop MITOS/FAKTA besar","Klip anak membaca suku kata","Jangan guna statistik"])

# ---------- Y07 · Drama mini ayah ----------
add("Drama Mini: Ayah Pun Dulu Macam Ni", "Drama mini sinematik (siri 2 episod)", "TOFU · WhatsForm", "6–8 tahun",
 "[CERITA SEORANG AYAH 🥹] Dulu ayah pun susah membaca. Sebab tu ayah faham…",
 ["Ayah tak pernah cerita pada sesiapa… sampai hari ni 🥹", "\"Ayah, apa tulis kat menu tu?\" 🥹"],
 "Kelas Membaca Fizikal Untuk Anak 6–8 Tahun",
 "Cerita emosi dari sudut ayah jarang dibuat dalam niche membaca. Ia membina empati tanpa menyalahkan sesiapa dan berakhir dengan bukti yang menggembirakan.",
 "Drama mini bersiri (micro-drama) dan cerita bapa sedang naik dalam Ad Library MY (contoh pengiklan lain: \"Cerita Seorang Bapa 🥹\").",
 "FWR 10 (7 enrol): bukti anak baca menu di kedai makan. FWR 7 (16 enrol): pembukaan sinematik. Green flag #7: \"ibu ayah bukan seorang\".",
 "Kisah sedih berlebihan / malu di depan kawan. Hujung mesti positif.",
 "Uji Ep1 sahaja dulu. Jika RM/enrol ≤ RM300, rakam Ep2 (anak baca menu sendiri).",
 {"Bakat":"1 ayah (pelakon), 1 anak 7 tahun (izin), 1 guru","Lokasi":"Kedai makan, kereta, kelas","Prop":"Menu kedai makan, buku cerita","Bunyi":"Piano lembut, suara VO ayah"},
 [(0,4,"hook","Ayah","shop","Kedai makan",[("CERITA SEORANG","") ,("AYAH 🥹","y")],"Anak tunjuk menu, tanya ayah; ayah tersenyum kecil","(VO) Dulu ayah pun susah membaca."),
  (4,10,"body","Ayah (VO)","car","Dalam kereta",[("AYAH FAHAM","") ,("RASA TU","y")],"Ayah pandang anak di tempat duduk belakang melalui cermin","Sebab tu ayah faham bila anak penat dan tak nak buka buku."),
  (10,18,"body","Ayah (VO)","class","Kelas, 3–4 murid",[("1-TO-1","y"),("SECARA BERGILIR","")],"Guru beri giliran, anak baca dengan tenang","Di kelas membaca fizikal ni, guru bagi dia giliran 1-to-1 secara bergilir. Tak tergesa-gesa, ikut kemampuan dia."),
  (18,25,"body","Anak","shop","Kedai makan",[("\"AYAH, AKU BACA","") ,("SENDIRI!\"","y")],"Anak baca menu dengan suara sendiri, ayah terharu","(Anak baca menu)"),
  (25,28,"body","Ayah","shop","Kedai makan",[("IBU AYAH","") ,("BUKAN SEORANG ❤️","y")],"Ayah usap kepala anak","(muzik)"),
  cta(28,32,"VO","Logo + papan tanda centre")],
 ["Pelakon ayah (atau ayah sebenar dengan izin)","Grade warna sinematik, 9:16","Menu kedai makan ringkas yang anak boleh baca","Ep2 hanya jika Ep1 lepas sasaran"])

# ---------- Y08 · UGC kereta ----------
add("Selfie Ibu Dalam Kereta: Lepas Ambil Anak", "UGC selfie ibu bapa (testimoni sebenar)", "MOFU · Retargeting WhatsForm", "5–9 tahun",
 "[CERITA IBU 📍] Baru ambil anak dari kelas Pantas Baca… dia yang ajak cerita apa dia baca hari ni 🥰",
 ["Ibu ni rakam terus dari kereta lepas ambil anak 🚗", "\"Dulu dia liat, sekarang dia yang ajak…\" 🥰"],
 "Cerita Ibu Bapa Pantas Baca",
 "Testimoni gaya selfie (lo-fi) lebih dipercayai daripada video studio. Hantar ke WhatsForm, bukan WhatsApp, sebab data MO2 tunjuk kualiti lead lebih tinggi.",
 "UGC selfie dalam kereta ialah format testimoni paling biasa dalam iklan Reels 2026 (rakaman telefon, cahaya semula jadi).",
 "Testimoni MOFU: MOI5 RM145, MOT8 RM149, AMT10 RM98/enrol. Tapi WhatsApp cuma 2–6% enrol; WhatsForm (WSTP, WGT, WAT) 9–11%.",
 "Testimoni rekaan atau pelakon sebagai ibu bapa. Testimoni yang sebut tempoh (\"dalam 22 hari\").",
 "Testimoni sama, dua destinasi: WhatsForm lawan WhatsApp. Ukur enrol, bukan kos chat.",
 {"Bakat":"Ibu/ayah SEBENAR Minda Optima (stok, izin bertulis)","Lokasi":"Dalam kereta depan centre","Prop":"Telefon (rakam sendiri)","Bunyi":"Suara asli, tiada muzik"},
 [(0,3,"hook","Ibu","car","Dalam kereta",[("BARU AMBIL ANAK","") ,("DARI KELAS 🥰","y")],"Ibu selfie, anak nampak di belakang (izin)","Baru ambil anak dari kelas…"),
  (3,10,"body","Ibu","car","Dalam kereta",[("DULU DIA","") ,("LIAT NAK BACA","y")],"Ibu bercerita dengan jujur","Arahan: ibu cerita dengan ayat sendiri, keadaan anak sebelum masuk kelas. Tiada skrip, tiada janji tempoh."),
  (10,16,"body","Ibu","car","Dalam kereta",[("SEKARANG DIA","") ,("YANG AJAK CERITA","y")],"Anak di belakang angkat buku cerita","Arahan: ibu kongsi perubahan yang dia nampak, ikut pengalaman sebenar."),
  (16,23,"body","VO","class","Kelas",[("1-TO-1","y"),("SECARA BERGILIR","")],"B-roll guru beri giliran seorang demi seorang","Kelas membaca fizikal Pantas Baca: 1-to-1 secara bergilir, ikut kemampuan anak."),
  cta(23,27,"VO","Logo + papan tanda centre")],
 ["Guna stok testimoni sebenar sahaja","Izin bertulis ibu bapa (muka anak)","Rakam menegak, kamera depan telefon","Jangan edit makna ayat ibu bapa"])

# ---------- Rujukan luar (Meta Ad Library, MY, aktif Dis 2026) ----------
EXT = [
 dict(pg="hazirahmaulana", t="Mama sedih ke saya tak pandai", id="1811816443379111", ambil="Suara/POV anak menarik perhatian dalam 1 saat", elak="Nada sedih & anak rasa tak pandai", y="Y01"),
 dict(pg="Edukid", t="Anak Belum Kuasai Asas 3M?", id="3339004266285113", ambil="Soalan terus dalam headline", elak="Soalan \"anak anda + masalah\" (risiko polisi)", y="Y06"),
 dict(pg="The Reading Room", t="ANAK BELUM LANCAR?!", id="3570138206479224", ambil="Hook pendek 2–3 perkataan", elak="Nada cemas dengan tanda seru berganda", y="Y06"),
 dict(pg="sifututor.my", t="Lambat Membaca Ganggu Pembelajaran Anak!", id="1003688355755123", ambil="Kaitkan bacaan dengan homework / pembelajaran", elak="Nada amaran", y="Y04"),
 dict(pg="sifututor.my", t="Dipercayai Lebih 20,000 Ibubapa & Pelajar Seluruh Malaysia", id="1903225071031819", ambil="Bukti sosial", elak="Nombor besar tanpa sumber (FWR 45: RM873/enrol)", y="Y08"),
 dict(pg="Bijak Cilik", t="Bantu Anak Membaca Secara Bertahap", id="1868895051100819", ambil="Bahasa \"bertahap\" yang tenang", elak="—", y="Y05"),
 dict(pg="ICYM Global", t="Bengkel Asas Membaca Untuk Anak 3 Tahun", id="2234156510503410", ambil="Sudut mula awal", elak="Umur bawah 4 tahun 6 bulan (bukan sasaran kita)", y="Y06"),
 dict(pg="Alfa Genius Learning Centre", t="Kelas Cepat Baca Kini Di Seksyen 16!", id="1182064824344385", ambil="Nama kawasan dalam headline (sama corak 📍 kita)", elak="\"Cepat\" = janji tempoh", y="—"),
 dict(pg="Sihat Bahagia (bukan pendidikan)", t="Cerita Seorang Bapa 🥹", id="1640799731417199", ambil="Cerita dari sudut bapa, emoji emosi", elak="—", y="Y07"),
 dict(pg="Little Caliphs Bandar Putra", t="Klik sini ummi sebelum penuh >>", id="1651198686234648", ambil="Kelangkaan lembut (sama \"slot terhad\")", elak="—", y="CTA"),
 dict(pg="Minda Optima (akaun lain)", t="Sejak1995 :Teknik Yg Plg Mudah & Proven 🏆", id="953647624368986", ambil="\"Sejak 1995\" sah", elak="⚠️ \"Proven\" = red flag #4 (\"terbukti\"). Semak iklan ni", y="—"),
]

TREND = [
 ("Kreatif = sasaran", "Sistem iklan Meta 2026 pilih penonton ikut kreatif. Jadi 8 konsep yang betul-betul berbeza lebih baik daripada 8 versi hook yang sama.", "Setiap Y = format berbeza"),
 ("Nampak organik, bukan iklan", "POV, balas komen, vox pop, selfie kereta. Penonton skrol laju bila nampak \"iklan\".", "Y01, Y02, Y03, Y08"),
 ("Authority / edu-tainment", "Klip podcast, mitos vs fakta. Ibu bapa nak faham punca dulu.", "Y04, Y06 (sama roh hook \"INI SEBAB KENAPA\")"),
 ("Tunjuk proses sebenar", "Behind the scenes / day in the life. Kurangkan ragu sebelum isi borang.", "Y05"),
 ("Drama mini bersiri", "Cerita 2–3 episod, emosi tapi berakhir positif.", "Y07"),
 ("Kapsyen besar + bunyi", "Ramai tonton tanpa suara. Teks 2–3 perkataan setiap shot, kuning untuk kata kunci.", "Semua"),
]
