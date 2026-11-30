# Analisis Video Winning — MO2

Sumber: 7 fail video dalam `Downloads\Compressed` (dianalisis 2026-12-01). KOD = nama fail tanpa `.mp4`, ruang/simbol ditukar ke `-`.

**Kaedah:** transkrip auto (faster-whisper `medium`, BM) dibetulkan dengan subtitle yang dibakar dalam video; senarai shot dari scene-detect ffmpeg + semakan frame setiap 1.5 s; frame diambil di tengah setiap shot (540px, JPG q5).

**Nota pemetaan `scene`:** senarai pilihan tiada kategori untuk ruang dalam centre yang bukan kelas. Aku guna `street` untuk dinding logo/kaunter/pejabat/koridor centre dan taman luar, `night` untuk rakaman di rumah (atas katil) dan bilik malap/sofa, `school` untuk latar animasi bilik darjah 3D, `card` untuk close-up buku/lembaran. Medan `loc` sentiasa terangkan lokasi sebenar.

**Nota teks atas skrin:** `cap` hanya senaraikan teks besar/grafik. Semua video juga ada subtitle kecil kuning ikut ucapan (sama dengan transkrip). Dalam beberapa video, kata semasa disorot kuning gaya karaoke — itu tak ditanda `y`; `y` hanya untuk teks yang memang ditekankan (warna/saiz/cop berbeza).

**Tidak termasuk:** nombor telefon (ada kelihatan pada banner/papan tanda di latar beberapa shot) dan nama kanak-kanak.


---

## FEB-KFTY-H12V3-1

### A. Maklumat asas

- Nama fail: `FEB KFTY H12V3-1.mp4`
- Panjang (saat): 51.6
- Nisbah: 9:16
- Format: talking head (cikgu/presenter) + B-roll kelas & green-screen
- Bakat: Cikgu/presenter wanita (bertudung krim, blazer krim, cermin mata, mic klip); kanak-kanak lelaki membaca di rumah; kanak-kanak dalam kelas; ibu bapa + anak (gambar kejayaan)
- Muzik: ada — muzik latar perlahan bawah suara (jenis tepat: tak jelas, bunyi ceria/lembut)
- Subtitle dibakar dalam video: ya — 2 lapis: teks besar huruf besar (kata semasa disorot kuning gaya karaoke) + subtitle kecil kuning ikut ucapan

### B. Transkrip penuh (dengan masa)

[00:00–00:02] CIKGU: "Anak dah masuk 6 tahun"  
[00:02–00:04] CIKGU: "tapi masih lagi tak lancar baca."  
[00:04–00:07] CIKGU: "Jangan tunggu sampai dia masuk sekolah dan rasa ketinggalan."  
[00:07–00:10] CIKGU: "Ada cara yang lebih mudah untuk bantu dia catch up."  
[00:10–00:15] CIKGU: "Ha, parents nak tak anak lancar dalam jangka masa yang singkat?"  
[00:15–00:19] ANAK: "(membaca buku dengan suara — perkataan tak jelas)"  
[00:19–00:22] CIKGU: "Kami di Minda Optima boleh settlekan masalah anda."  
[00:22–00:27] CIKGU: "Pantas Baca by Minda Optima menggunakan teknik yang santai tanpa mengeja."  
[00:27–00:31] CIKGU: "Anak boleh belajar dengan fun dan tanpa stress."  
[00:31–00:34] CIKGU: "Dengan kumpulan kecil, 7-8 orang murid sahaja."  
[00:34–00:39] CIKGU: "Best result, boleh membaca dalam masa 22 hari mengikut kemampuan."  
[00:39–00:44] CIKGU: "Jangan lepaskan peluang, berikan pendidikan yang terbaik untuk anak. Kami dah berjaya bantu"  
[00:44–00:48] CIKGU: "lebih daripada 50,000 orang kanak-kanak di seluruh Malaysia."  
[00:48–00:52] CIKGU: "Jadi daftarkan anak anda ke Minda Optima. Klik je button sekarang."  

### C. Senarai shot

```json
[
  {
    "t": [
      0,
      2
    ],
    "seg": "hook",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima di centre",
    "cap": [
      [
        "ANAK DAH",
        ""
      ],
      [
        "MASUK 6 TAHUN",
        ""
      ]
    ],
    "vis": "Medium shot cikgu depan dinding logo besar Minda Optima (maskot budak bercermin mata pegang buku), angkat jari telunjuk, ekspresi serius-mesra. Kamera statik.",
    "say": "Anak dah masuk 6 tahun",
    "frame": "FEB-KFTY-H12V3-1-shot01.jpg"
  },
  {
    "t": [
      2,
      4
    ],
    "seg": "hook",
    "who": "Cikgu",
    "scene": "school",
    "loc": "Green screen — latar animasi 3D",
    "cap": [
      [
        "TAPI MASIH LAGI",
        ""
      ],
      [
        "TAK LANCAR BACA",
        ""
      ]
    ],
    "vis": "Cikgu (cutout) depan watak kartun 3D budak lelaki baju hijau pegang kertas, latar merah jambu dengan glow merah di keliling cikgu (rasa 'masalah'). Medium shot.",
    "say": "tapi masih lagi tak lancar baca.",
    "frame": "FEB-KFTY-H12V3-1-shot02.jpg"
  },
  {
    "t": [
      4,
      7
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "school",
    "loc": "Green screen — bilik darjah 3D",
    "cap": [
      [
        "SAMPAI DIA",
        ""
      ],
      [
        "MASUK SEKOLAH",
        ""
      ],
      [
        "DAN RASA KETINGGALAN",
        ""
      ]
    ],
    "vis": "Cikgu cutout depan bilik darjah 3D (papan hitam penuh formula matematik, jam dinding, siluet murid). Sekitar saat 6 latar bertukar hitam-putih untuk rasa 'ketinggalan'.",
    "say": "Jangan tunggu sampai dia masuk sekolah dan rasa ketinggalan.",
    "frame": "FEB-KFTY-H12V3-1-shot03.jpg"
  },
  {
    "t": [
      7,
      10
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima di centre",
    "cap": [
      [
        "LEBIH MUDAH",
        ""
      ],
      [
        "DIA CATCH UP",
        ""
      ]
    ],
    "vis": "Kembali ke dinding logo; cikgu tuding dua jari telunjuk ke kamera, senyum. Medium shot statik.",
    "say": "Ada cara yang lebih mudah untuk bantu dia catch up.",
    "frame": "FEB-KFTY-H12V3-1-shot04.jpg"
  },
  {
    "t": [
      10,
      12
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Bilik di centre — rak buku putih",
    "cap": [],
    "vis": "Medium shot cikgu berdiri depan rak kaca putih penuh kotak buku cerita/Pantas Baca, pokok hiasan di kanan; tangan dikepal di depan, senyum lebar.",
    "say": "Ha, parents nak tak",
    "frame": "FEB-KFTY-H12V3-1-shot05.jpg"
  },
  {
    "t": [
      12,
      15
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Bilik di centre — rak buku putih",
    "cap": [
      [
        "ANAK LANCAR",
        ""
      ],
      [
        "MASA YANG SINGKAT",
        ""
      ]
    ],
    "vis": "Sama lokasi, jump cut lebih dekat; cikgu angkat jari telunjuk, ekspresi teruja. Teks masuk dengan kesan blur.",
    "say": "anak lancar dalam jangka masa yang singkat?",
    "frame": "FEB-KFTY-H12V3-1-shot06.jpg"
  },
  {
    "t": [
      15,
      19
    ],
    "seg": "body",
    "who": "Anak",
    "scene": "night",
    "loc": "Bilik tidur di rumah, atas katil",
    "cap": [],
    "vis": "Close-up kanak-kanak lelaki meniarap atas katil (cadar tosca corak daun putih), jari tunjuk perkataan dalam buku cerita sambil membaca kuat. Handheld, rakaman telefon (rasa UGC/testimoni).",
    "say": "(anak membaca — tak jelas)",
    "frame": "FEB-KFTY-H12V3-1-shot07.jpg"
  },
  {
    "t": [
      19,
      22
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Pejabat/bilik menunggu centre",
    "cap": [
      [
        "KAMI BOLEH",
        ""
      ],
      [
        "SETTLEKAN MASALAH",
        ""
      ],
      [
        "ANDA!",
        ""
      ]
    ],
    "vis": "Medium shot cikgu dalam bilik (tingkap dengan pelekat monyet, pokok, sofa kelabu), tangan dikepal, senyum yakin.",
    "say": "Kami di Minda Optima boleh settlekan masalah anda.",
    "frame": "FEB-KFTY-H12V3-1-shot08.jpg"
  },
  {
    "t": [
      22,
      24
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo kecil (panel kayu) di centre",
    "cap": [],
    "vis": "Medium shot cikgu depan logo Minda Optima kecil, tangan dikepal di dada. Subtitle sahaja: 'Pantas Baca by Minda Optima'.",
    "say": "Pantas Baca by Minda Optima",
    "frame": "FEB-KFTY-H12V3-1-shot09.jpg"
  },
  {
    "t": [
      24,
      27
    ],
    "seg": "body",
    "who": "Cikgu + Anak",
    "scene": "class",
    "loc": "Dalam kelas",
    "cap": [
      [
        "TEKNIK SANTAI",
        ""
      ],
      [
        "TANPA MENGEJA",
        ""
      ]
    ],
    "vis": "B-roll close-up kanak-kanak perempuan (rambut bob, baju putih) membaca helaian kertas; murid lain di belakang. Cikgu cutout kecil di bawah kiri, gradient biru di bahagian bawah skrin.",
    "say": "menggunakan teknik yang santai tanpa mengeja.",
    "frame": "FEB-KFTY-H12V3-1-shot10.jpg"
  },
  {
    "t": [
      27,
      28
    ],
    "seg": "body",
    "who": "Cikgu + Anak",
    "scene": "class",
    "loc": "Dalam kelas (meja biru, mural)",
    "cap": [],
    "vis": "B-roll top-angle beberapa kanak-kanak lelaki mewarna di meja biru, mural hutan di dinding. Cikgu cutout bawah tengah.",
    "say": "Anak boleh belajar",
    "frame": "FEB-KFTY-H12V3-1-shot11.jpg"
  },
  {
    "t": [
      28,
      31
    ],
    "seg": "body",
    "who": "Cikgu + Anak",
    "scene": "class",
    "loc": "Dalam kelas (meja merah)",
    "cap": [
      [
        "FUN DAN",
        ""
      ],
      [
        "TANPA STRESS",
        ""
      ]
    ],
    "vis": "Dua klip pantas: tangan kanak-kanak mewarna di meja merah penuh pensel warna; kanak-kanak perempuan baju merah jambu tunduk mewarna. Cikgu cutout bawah kanan.",
    "say": "dengan fun dan tanpa stress.",
    "frame": "FEB-KFTY-H12V3-1-shot12.jpg"
  },
  {
    "t": [
      31,
      34
    ],
    "seg": "body",
    "who": "Cikgu + Anak",
    "scene": "class",
    "loc": "Dalam kelas (meja biru, kerusi hijau)",
    "cap": [
      [
        "KUMPULAN KECIL",
        ""
      ],
      [
        "7-8 MURID",
        ""
      ]
    ],
    "vis": "Wide shot kelas terang: meja biru, kerusi hijau, mural bunga & kumbang; beberapa murid sedang menulis. Cikgu cutout bawah tengah tunjuk isyarat tangan.",
    "say": "Dengan kumpulan kecil, 7-8 orang murid sahaja.",
    "frame": "FEB-KFTY-H12V3-1-shot13.jpg"
  },
  {
    "t": [
      34,
      39
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo kecil (panel kayu) di centre",
    "cap": [
      [
        "BEST RESULT",
        ""
      ],
      [
        "22 HARI",
        ""
      ],
      [
        "MENGIKUT KEMAMPUAN ANAK",
        "y"
      ]
    ],
    "vis": "Medium shot cikgu depan logo kecil, tangan bergerak menerang. 'MENGIKUT KEMAMPUAN ANAK' dalam cop/kotak merah condong (gaya stamp).",
    "say": "Best result, boleh membaca dalam masa 22 hari mengikut kemampuan.",
    "frame": "FEB-KFTY-H12V3-1-shot14.jpg"
  },
  {
    "t": [
      39,
      44
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima di centre",
    "cap": [],
    "vis": "Medium shot cikgu depan dinding logo besar; angkat jari telunjuk pada 'jangan lepaskan peluang', tangan dikepal selepas itu. Subtitle sahaja.",
    "say": "Jangan lepaskan peluang, berikan pendidikan yang terbaik untuk anak. Kami dah berjaya bantu",
    "frame": "FEB-KFTY-H12V3-1-shot15.jpg"
  },
  {
    "t": [
      44,
      46
    ],
    "seg": "body",
    "who": "(gambar arkib)",
    "scene": "street",
    "loc": "Kolaj gambar lama kelas & kedai centre",
    "cap": [],
    "vis": "Kolaj foto lama bertindih (bergerak): murid membaca di kerusi kelas, kanak-kanak di sofa, foto kedai lama berpapan tanda 'Kelas Cepat Baca @ Minda Optima' (bukti sejarah/lama bertapak).",
    "say": "lebih daripada 50,000 orang",
    "frame": "FEB-KFTY-H12V3-1-shot16.jpg"
  },
  {
    "t": [
      46,
      48
    ],
    "seg": "body",
    "who": "Ibu bapa + anak",
    "scene": "class",
    "loc": "Depan logo di centre",
    "cap": [
      [
        "50 RIBU",
        "y"
      ],
      [
        "KANAK-KANAK",
        ""
      ],
      [
        "DI SELURUH MALAYSIA",
        ""
      ]
    ],
    "vis": "Montaj pantas 3 klip (~0.6 s sekeping) dengan confetti: ibu + anak pegang sijil; ayah + anak perempuan pegang 'Sijil Pencapaian'; keluarga dengan buku Pantas Baca & kotak hadiah. '50 RIBU' saiz paling besar.",
    "say": "kanak-kanak di seluruh Malaysia.",
    "frame": "FEB-KFTY-H12V3-1-shot17.jpg"
  },
  {
    "t": [
      48,
      52
    ],
    "seg": "cta",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima di centre",
    "cap": [
      [
        "JOM DAFTAR",
        ""
      ],
      [
        "SEKARANG",
        ""
      ],
      [
        "KLIK BUTTON",
        ""
      ],
      [
        "SEKARANG",
        ""
      ]
    ],
    "vis": "Medium shot cikgu depan dinding logo besar, tangan dikepal lalu tuding ke bawah (arah butang). Statik.",
    "say": "Jadi daftarkan anak anda ke Minda Optima. Klik je button sekarang.",
    "frame": "FEB-KFTY-H12V3-1-shot18.jpg"
  }
]
```

### D. Frame

18 frame dalam folder `frames-winning-MO2/` (FEB-KFTY-H12V3-1-shot01.jpg … FEB-KFTY-H12V3-1-shot18.jpg) dan dalam `frames-winning-MO2.zip`.

### E. Ringkasan analisis

- **Hook 3 saat pertama:** Masalah umur spesifik: 'Anak dah masuk 6 tahun tapi masih tak lancar baca' + visual green-screen kartun 3D/latar merah (rasa bimbang) dalam 2 s pertama.
- **Bukti:** B-roll anak membaca sendiri di rumah, kelas sebenar (kumpulan kecil), kolaj gambar lama centre, montaj ibu bapa + anak dengan sijil, '50 ribu kanak-kanak'.
- **CTA:** 'Jom daftar sekarang' / 'Klik je button sekarang'.
- **22 sesi/tempoh/harga/bandingan:** ⚠️ '22 hari' (Best result, 'mengikut kemampuan anak'); ⚠️ '50,000 kanak-kanak'; tiada harga; tiada bandingan dengan kawan.


---

## kfty-feb-h19-4-b4-fizikal

### A. Maklumat asas

- Nama fail: `kfty feb h19-4-b4 fizikal.mp4`
- Panjang (saat): 43.1
- Nisbah: 9:16
- Format: talking head (cikgu/presenter) + B-roll kelas & gambar arkib
- Bakat: Cikgu/presenter wanita — 2 pakaian: blazer hitam + tudung krim (hook & B-roll overlay awal), blazer krim (bahagian lain); guru senior wanita (bertudung, berusia) dengan buku latihan; kanak-kanak dalam kelas; kanak-kanak lelaki membaca di rumah
- Muzik: ada — muzik latar perlahan; jenis tepat tak jelas
- Subtitle dibakar dalam video: ya — teks besar (gaya 'FIZIKAL' ungu-oren gradient, lain-lain putih bergaris hitam) + subtitle kecil kuning ikut ucapan

### B. Transkrip penuh (dengan masa)

[00:00–00:03] CIKGU: "Jangan paksa anak membaca macam kita dulu."  
[00:03–00:07] CIKGU: "Cuba guna teknik lain yang lebih seronok dan mudah untuk anak kuasai."  
[00:07–00:10] CIKGU: "Parents tak nak anak ketinggalan dekat sekolah kan?"  
[00:10–00:14] CIKGU: "Dengan guru pakar berpengalaman lebih daripada 20 tahun,"  
[00:14–00:18] CIKGU: "setiap pembelajaran anak akan diperhatikan dan dipantau secara teliti."  
[00:18–00:21] CIKGU: "Anak akan belajar teknik membaca tanpa perlu mengeja"  
[00:21–00:27] CIKGU: "dan boleh lancar dalam jangka masa 22 hari sahaja, mengikut kemampuan anak."  
[00:27–00:30] ANAK: "(membaca buku dengan suara — perkataan tak jelas)"  
[00:30–00:34] CIKGU: "Jangan lepaskan peluang, berikan pendidikan yang terbaik untuk anak."  
[00:34–00:39] CIKGU: "Kami dah berjaya bantu lebih daripada 50,000 orang kanak-kanak di seluruh Malaysia."  
[00:39–00:42] CIKGU: "Jadi daftarkan anak anda ke Minda Optima."  
[00:42–00:43] CIKGU: "Klik je button sekarang."  

### C. Senarai shot

```json
[
  {
    "t": [
      0,
      3
    ],
    "seg": "hook",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima di centre (kabinet kayu, poster promosi kecil di kanan)",
    "cap": [
      [
        "KELAS BACAAN",
        ""
      ],
      [
        "FIZIKAL",
        "y"
      ],
      [
        "SEJAK 1995",
        ""
      ]
    ],
    "vis": "Medium shot cikgu (blazer hitam, tudung krim) depan logo besar, jari telunjuk diangkat ('jangan'), ekspresi tegas. Jump cut ke close sedikit pada ~2.7 s. Poster kecil di kanan tertulis '10 … OFF' (butiran tak jelas). 'FIZIKAL' besar gradient oren-ungu.",
    "say": "Jangan paksa anak membaca macam kita dulu.",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot01.jpg"
  },
  {
    "t": [
      3,
      4
    ],
    "seg": "hook",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima di centre",
    "cap": [
      [
        "KELAS BACAAN",
        ""
      ],
      [
        "FIZIKAL",
        "y"
      ],
      [
        "SEJAK 1995",
        ""
      ]
    ],
    "vis": "Jump cut; cikgu isyarat 'tanda petik' dengan dua tangan.",
    "say": "Cuba guna teknik lain",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot02.jpg"
  },
  {
    "t": [
      4,
      7
    ],
    "seg": "body",
    "who": "Cikgu + Anak",
    "scene": "class",
    "loc": "Dalam kelas",
    "cap": [],
    "vis": "B-roll kanak-kanak lelaki (baju putih, mic klip) duduk di kerusi biru menulis/membaca lembaran; cikgu (blazer hitam) cutout bawah tengah, gradient biru bawah.",
    "say": "yang lebih seronok dan mudah untuk anak kuasai.",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot03.jpg"
  },
  {
    "t": [
      7,
      10
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dinding mural doodle (kelas)",
    "cap": [],
    "vis": "Cikgu (blazer krim) depan dinding putih bermural (awan, titisan hujan, aiskrim); ~9 s tanda soal '?' kuning animasi muncul. Ekspresi senyum-menyindir, tangan terbuka.",
    "say": "Parents tak nak anak ketinggalan dekat sekolah kan?",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot04.jpg"
  },
  {
    "t": [
      10,
      11
    ],
    "seg": "body",
    "who": "Guru senior + Cikgu",
    "scene": "card",
    "loc": "Bilik guru/meja",
    "cap": [
      [
        "DIPANTAU",
        ""
      ],
      [
        "GURU PAKAR",
        ""
      ]
    ],
    "vis": "B-roll guru wanita senior (tudung, berusia) tunjuk buku latihan Pantas Baca ke kamera; cikgu cutout bawah kiri.",
    "say": "Dengan guru pakar",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot05.jpg"
  },
  {
    "t": [
      11,
      14
    ],
    "seg": "body",
    "who": "(gambar arkib) + Cikgu",
    "scene": "class",
    "loc": "Kolaj gambar lama kelas",
    "cap": [
      [
        "DIPANTAU",
        ""
      ],
      [
        "GURU PAKAR",
        ""
      ]
    ],
    "vis": "Kolaj foto lama bertindih: murid membaca di kerusi kelas, guru bertudung putih mengajar murid lelaki (era lama). Cikgu cutout bawah kiri.",
    "say": "berpengalaman lebih daripada 20 tahun,",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot06.jpg"
  },
  {
    "t": [
      14,
      16
    ],
    "seg": "body",
    "who": "Anak + Cikgu",
    "scene": "class",
    "loc": "Dalam kelas",
    "cap": [],
    "vis": "B-roll tangan guru membimbing kanak-kanak perempuan (baju merah) & murid lain menulis/membaca lembaran. Cikgu cutout bawah tengah, gradient biru.",
    "say": "setiap pembelajaran anak akan diperhatikan",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot07.jpg"
  },
  {
    "t": [
      16,
      18
    ],
    "seg": "body",
    "who": "Anak + Cikgu",
    "scene": "class",
    "loc": "Dalam kelas",
    "cap": [
      [
        "DI PANTAU",
        ""
      ],
      [
        "SECARA TELITI",
        ""
      ]
    ],
    "vis": "B-roll dua kanak-kanak perempuan bertudung di meja; cikgu cutout bawah kanan.",
    "say": "dan dipantau secara teliti.",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot08.jpg"
  },
  {
    "t": [
      18,
      24
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dalam kelas — dinding mural (roket, layang-layang, bintang), meja biru",
    "cap": [],
    "vis": "Cikgu (blazer krim) berdiri dalam kelas kosong bermural; kamera push-in/jump cut dari medium-wide ke medium. Teks kecil 'TEKNIK … MEMBACA' bertiup masuk ~20 s (sebahagian tak jelas). Senyum, tangan dikepal.",
    "say": "Anak akan belajar teknik membaca tanpa perlu mengeja dan boleh lancar dalam jangka masa 22 hari sahaja,",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot09.jpg"
  },
  {
    "t": [
      24,
      27
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dalam kelas — dinding mural",
    "cap": [
      [
        "BEST RESULT",
        ""
      ],
      [
        "22 HARI",
        ""
      ],
      [
        "MENGIKUT KEMAMPUAN ANAK",
        "y"
      ]
    ],
    "vis": "Medium close cikgu, isyarat 2 jari (peace) lalu senyum. 'MENGIKUT KEMAMPUAN ANAK' dalam cop merah condong.",
    "say": "mengikut kemampuan anak.",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot10.jpg"
  },
  {
    "t": [
      27,
      30
    ],
    "seg": "body",
    "who": "Anak",
    "scene": "night",
    "loc": "Bilik tidur di rumah, atas katil",
    "cap": [],
    "vis": "Close-up kanak-kanak lelaki meniarap atas katil (cadar tosca) membaca buku cerita, jari tunjuk baris. Handheld. Diakhiri transisi flash putih/blur.",
    "say": "(anak membaca — tak jelas)",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot11.jpg"
  },
  {
    "t": [
      30,
      35
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima di centre",
    "cap": [],
    "vis": "Medium cikgu (blazer krim) depan logo besar, jari telunjuk diangkat lalu tangan dikepal. Subtitle sahaja.",
    "say": "Jangan lepaskan peluang, berikan pendidikan yang terbaik untuk anak. Kami dah berjaya bantu",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot12.jpg"
  },
  {
    "t": [
      35,
      39
    ],
    "seg": "body",
    "who": "(gambar arkib) + Anak",
    "scene": "street",
    "loc": "Kolaj: kedai lama centre + kelas",
    "cap": [
      [
        "50 RIBU",
        "y"
      ],
      [
        "KANAK-KANAK",
        ""
      ],
      [
        "DI SELURUH MALAYSIA",
        ""
      ]
    ],
    "vis": "Kolaj foto bergerak dengan confetti: murid lama membaca, papan tanda kedai lama 'Kelas Cepat Baca @ Minda Optima', kanak-kanak di meja merah dalam kelas. Gradient biru bawah.",
    "say": "lebih daripada 50,000 orang kanak-kanak di seluruh Malaysia.",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot13.jpg"
  },
  {
    "t": [
      39,
      43
    ],
    "seg": "cta",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima di centre",
    "cap": [
      [
        "KELAS BACAAN",
        ""
      ],
      [
        "FIZIKAL",
        "y"
      ],
      [
        "SEJAK 1995",
        ""
      ],
      [
        "JOM DAFTAR",
        ""
      ],
      [
        "SEKARANG",
        ""
      ],
      [
        "KLIK BUTTON",
        ""
      ],
      [
        "SEKARANG!",
        ""
      ]
    ],
    "vis": "Medium cikgu depan logo, tuding ke kamera lalu tangan dikepal. Lockup 'KELAS BACAAN FIZIKAL SEJAK 1995' muncul semula di atas, CTA di tengah.",
    "say": "Jadi daftarkan anak anda ke Minda Optima. Klik je button sekarang.",
    "frame": "kfty-feb-h19-4-b4-fizikal-shot14.jpg"
  }
]
```

### D. Frame

14 frame dalam folder `frames-winning-MO2/` (kfty-feb-h19-4-b4-fizikal-shot01.jpg … kfty-feb-h19-4-b4-fizikal-shot14.jpg) dan dalam `frames-winning-MO2.zip`.

### E. Ringkasan analisis

- **Hook 3 saat pertama:** Kenyataan kontrarian 'Jangan paksa anak membaca macam kita dulu' + label besar 'KELAS BACAAN FIZIKAL SEJAK 1995' (positioning fizikal & lama bertapak) sejak frame pertama.
- **Bukti:** Guru senior berpengalaman, gambar arkib kelas lama, B-roll kelas dipantau, anak membaca di rumah, '50 ribu kanak-kanak'.
- **CTA:** 'Jom daftar sekarang' / 'Klik button sekarang!'
- **22 sesi/tempoh/harga/bandingan:** ⚠️ '22 hari' (Best result, mengikut kemampuan anak); ⚠️ '50,000 kanak-kanak'; ⚠️ 'guru pakar >20 tahun'; ⚠️ poster kecil di latar shot 1–2 tertulis '10 … OFF' (promosi — butiran tak jelas, sahkan). Tiada bandingan kawan.


---

## KFTY-VH1-SEPT-FULL-1

### A. Maklumat asas

- Nama fail: `KFTY VH1 SEPT FULL (1).mp4`
- Panjang (saat): 50.3
- Nisbah: 9:16
- Format: talking head (cikgu, banyak lokasi & sudut) + demo kelas + anak membaca di rumah
- Bakat: Cikgu/staf wanita (tudung merah jambu, vest biru gelap jalur merah STAFF, cermin mata, mic klip); pelajar lelaki di meja (demo bacaan); guru senior wanita; kanak-kanak lelaki dalam kelas; kanak-kanak perempuan membaca di rumah
- Muzik: ada — muzik latar + banyak kesan bunyi (whoosh, pop) untuk teks animasi; jenis tepat tak jelas
- Subtitle dibakar dalam video: ya — teks besar animasi pelbagai gaya (retro bergaris, kartun putih bergaris hitam, kuning 3D) + subtitle kecil kuning ikut ucapan

### B. Transkrip penuh (dengan masa)

[00:00–00:03] CIKGU: "Parents, perasan tak?"  
[00:03–00:05] CIKGU: "Kalau anak masih merangkak membaca,"  
[00:05–00:08] CIKGU: "macam mana dia nak faham buku teks sekolah nanti?"  
[00:08–00:10] CIKGU: "Dari awal lagi dia dah ketinggalan."  
[00:10–00:13] CIKGU: "Jangan biarkan anak terus hilang semangat nak belajar."  
[00:13–00:19] CIKGU: "Dengan teknik yang santai dan menyeronokkan, anak akan rasa membaca itu mudah. (Wow.)"  
[00:19–00:23] CIKGU: "Okay, cuba baca… (selebihnya tak jelas; subtitle: 'key cuba baca tali ni tuli')"  
[00:23–00:26] CIKGU: "Kelas kecil, 7 hingga 8 orang murid je."  
[00:26–00:32] CIKGU: "Pembelajaran secara 1 to 1 dan bergilir dengan guru pakar berpengalaman lebih daripada 20 tahun."  
[00:32–00:38] CIKGU: "Hasilnya, ada yang boleh membaca dalam masa 22 hari sahaja mengikut tahap mereka."  
[00:38–00:45] ANAK: "Hari ini hari jadi saya. Saya suka hati. (membaca dari buku)"  
[00:45–00:50] CIKGU: "Berani tunggu lagi, atau nak anak pandai baca hari ni? Klik je link sekarang."  

### C. Senarai shot

```json
[
  {
    "t": [
      0,
      3
    ],
    "seg": "hook",
    "who": "Cikgu",
    "scene": "night",
    "loc": "Bilik gelap/malap dengan dinding kaca (bilik kosong di centre)",
    "cap": [
      [
        "PARENTS",
        ""
      ],
      [
        "PERASAN TAK!",
        "y"
      ]
    ],
    "vis": "Dibuka dengan kerusi putih kosong di bilik malap; cikgu berjalan masuk & duduk (wide), kemudian potong ke close-up duduk. 'PARENTS' teks retro putih bergaris oren di atas, 'PERASAN TAK!' hijau-tosca huruf demi huruf.",
    "say": "Parents, perasan tak?",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot01.jpg"
  },
  {
    "t": [
      3,
      5
    ],
    "seg": "hook",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dinding mural laut (ikan, kuda laut) dalam kelas",
    "cap": [
      [
        "MERANGKAK",
        ""
      ],
      [
        "MEMBACA",
        "y"
      ]
    ],
    "vis": "Extreme close-up sudut rendah, cikgu dekat dengan lensa (gaya wide-angle lucu), perkataan 'MERANGKAK' berpusing keliling kepala, 'MEMBACA' besar di atas.",
    "say": "Kalau anak masih merangkak membaca,",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot02.jpg"
  },
  {
    "t": [
      5,
      8
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "night",
    "loc": "Bilik malap dinding kaca — duduk di kerusi putih",
    "cap": [],
    "vis": "Medium cikgu duduk, kedua tangan terbuka (gaya 'macam mana?'), dahi berkerut. Subtitle sahaja.",
    "say": "macam mana dia nak faham buku teks sekolah nanti?",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot03.jpg"
  },
  {
    "t": [
      8,
      10
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "night",
    "loc": "Bilik malap dinding kaca",
    "cap": [
      [
        "DARI AWAL",
        ""
      ],
      [
        "DAH",
        ""
      ],
      [
        "KETINGGALAN",
        ""
      ]
    ],
    "vis": "Close-up cikgu tuding ke kamera, kemudian bangun/condong ke kamera. Teks putih ringkas muncul ikut kata.",
    "say": "Dari awal lagi dia dah ketinggalan.",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot04.jpg"
  },
  {
    "t": [
      10,
      13
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dalam centre — rak buku putih, dinding kuning",
    "cap": [],
    "vis": "Medium cikgu berdiri depan rak buku, jump cut ke close-up muka serius. Subtitle sahaja.",
    "say": "Jangan biarkan anak terus hilang semangat nak belajar.",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot05.jpg"
  },
  {
    "t": [
      13,
      16
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima (kuning, panel kayu)",
    "cap": [
      [
        "TEKNIK",
        ""
      ],
      [
        "SANTAI",
        ""
      ]
    ],
    "vis": "Medium cikgu depan logo, jump cut ke close-up dengan isyarat tangan; 'TEKNIK SANTAI' gaya kartun putih bergaris hitam dengan garis 'pop'.",
    "say": "Dengan teknik yang santai dan menyeronokkan,",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot06.jpg"
  },
  {
    "t": [
      16,
      19
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima",
    "cap": [
      [
        "MUDAH",
        ""
      ]
    ],
    "vis": "Close-up condong, cikgu ekspresi lega/senyum; 'MUDA(H)' huruf melompat. Akhir shot medium, cikgu kata 'wow'.",
    "say": "anak akan rasa membaca itu mudah. Wow.",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot07.jpg"
  },
  {
    "t": [
      19,
      23
    ],
    "seg": "body",
    "who": "Cikgu + Pelajar",
    "scene": "class",
    "loc": "Bilik kelas — meja hijau kanak-kanak",
    "cap": [],
    "vis": "Demo: cikgu melutut di meja hijau dengan helaian bacaan, pelajar lelaki (baju kelabu) duduk di depan. Kesan 'speed lines' komik di sekeliling. Kamera sudut atas.",
    "say": "Okay, cuba baca… (tak jelas)",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot08.jpg"
  },
  {
    "t": [
      23,
      26
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Koridor dengan bilik-bilik kelas berdinding kaca",
    "cap": [
      [
        "KELAS KECIL",
        ""
      ],
      [
        "7-8 ORANG",
        ""
      ]
    ],
    "vis": "Medium ke close-up cikgu di koridor, tangan dikepal. Teks kartun dengan garis 'pop'.",
    "say": "Kelas kecil, 7 hingga 8 orang murid je.",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot09.jpg"
  },
  {
    "t": [
      26,
      29
    ],
    "seg": "body",
    "who": "Anak",
    "scene": "card",
    "loc": "Dalam kelas",
    "cap": [
      [
        "SECARA 1 TO 1",
        ""
      ],
      [
        "BERGILIR",
        ""
      ]
    ],
    "vis": "Close-up kanak-kanak lelaki (baju kuning) membaca buku latihan huruf 'g', tangan guru tunjuk dengan pensel. Murid lain di belakang.",
    "say": "Pembelajaran secara 1 to 1 dan bergilir",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot10.jpg"
  },
  {
    "t": [
      29,
      32
    ],
    "seg": "body",
    "who": "Guru senior",
    "scene": "class",
    "loc": "Bilik guru/meja",
    "cap": [
      [
        "BERPENGALAMAN LEBIH",
        ""
      ],
      [
        "DARIPADA",
        ""
      ]
    ],
    "vis": "Medium guru wanita senior (tudung kelabu, berusia) duduk di meja, tangan di dagu, pegang kertas — imej 'pakar'.",
    "say": "dengan guru pakar berpengalaman lebih daripada",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot11.jpg"
  },
  {
    "t": [
      32,
      33
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Koridor bilik kelas kaca",
    "cap": [
      [
        "20 TAHUN",
        "y"
      ]
    ],
    "vis": "Close-up cikgu tuding jari ke kamera; '20 TAHUN' huruf melompat besar.",
    "say": "20 tahun.",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot12.jpg"
  },
  {
    "t": [
      33,
      38
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Koridor bilik kelas kaca",
    "cap": [
      [
        "22 HARI",
        "y"
      ],
      [
        "MENGIKUT KEMAMPUAN",
        ""
      ]
    ],
    "vis": "Medium cikgu berjalan/berdiri di koridor, jump cut ke close-up dengan isyarat 2 jari; teks '22 HARI' berpusing masuk.",
    "say": "Hasilnya, ada yang boleh membaca dalam masa 22 hari sahaja mengikut tahap mereka.",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot13.jpg"
  },
  {
    "t": [
      38,
      45
    ],
    "seg": "body",
    "who": "Anak",
    "scene": "night",
    "loc": "Di rumah (atas katil/tilam)",
    "cap": [],
    "vis": "Close-up kanak-kanak perempuan (rambut panjang, baju putih) membaca buku bergambar dengan pensel penunjuk, kemudian jari dewasa tunjuk perkataan. Handheld, audio anak membaca jelas. Akhir shot transisi 'koyak' putih.",
    "say": "Hari ini hari jadi saya. Saya suka hati.",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot14.jpg"
  },
  {
    "t": [
      45,
      50
    ],
    "seg": "cta",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dinding logo Minda Optima (kuning)",
    "cap": [
      [
        "DAFTAR",
        ""
      ],
      [
        "SEKARANG",
        ""
      ],
      [
        "KLIK LINK",
        ""
      ],
      [
        "SEKARANG",
        "y"
      ]
    ],
    "vis": "Medium cikgu depan logo, isyarat ibu jari/tangan, teks kuning 3D melompat ('DAFTAR SEKARANG' lalu 'KLIK LINK SEKARANG').",
    "say": "Berani tunggu lagi, atau nak anak pandai baca hari ni? Klik je link sekarang.",
    "frame": "KFTY-VH1-SEPT-FULL-1-shot15.jpg"
  }
]
```

### D. Frame

15 frame dalam folder `frames-winning-MO2/` (KFTY-VH1-SEPT-FULL-1-shot01.jpg … KFTY-VH1-SEPT-FULL-1-shot15.jpg) dan dalam `frames-winning-MO2.zip`.

### E. Ringkasan analisis

- **Hook 3 saat pertama:** Pembukaan sinematik (kerusi kosong, bilik malap, cikgu masuk) + soalan 'Parents, perasan tak?' dan close-up wide-angle lucu 'MERANGKAK MEMBACA' — tenaga tinggi, banyak teks bergerak.
- **Bukti:** Demo bacaan di meja, kelas kecil (koridor bilik kaca), guru senior, dan bukti terkuat: anak perempuan membaca ayat penuh di rumah dengan audio jelas.
- **CTA:** 'Berani tunggu lagi atau nak anak pandai baca hari ni? Klik je link sekarang.' (cabaran + urgency)
- **22 sesi/tempoh/harga/bandingan:** ⚠️ '22 hari' ('ada yang… mengikut tahap mereka'); ⚠️ 'guru pakar >20 tahun'; 'pandai baca hari ni' boleh dibaca sebagai janji pantas — semak; tiada harga/bandingan kawan.


---

## KFTY-DS-1-SEPT-FULL-1

### A. Maklumat asas

- Nama fail: `KFTY DS 1 SEPT FULL (1).mp4`
- Panjang (saat): 30.1
- Nisbah: 9:16
- Format: talking head (street interview style, pegang mic) + B-roll kelas
- Bakat: Cikgu/staf wanita (tudung merah jambu, vest biru gelap jalur merah tertulis STAFF, cermin mata, pegang mic wireless); kanak-kanak dalam kelas; kanak-kanak lelaki membaca di rumah
- Muzik: ada — muzik latar perlahan + kesan bunyi (whoosh/pop); jenis tepat tak jelas
- Subtitle dibakar dalam video: ya — teks besar animasi (putih/kuning, gaya 3D 'bouncy') + subtitle kecil kuning ikut ucapan

### B. Transkrip penuh (dengan masa)

[00:00–00:03] CIKGU: "Anak 4 tahun dah mula kenal huruf dan bunyi dengan betul?"  
[00:03–00:04] (SFX): "(kesan bunyi — reaksi 'Betul ke ni?!')"  
[00:04–00:07] CIKGU: "Jangan tunggu sampai umur 7 tahun baru nak mula."  
[00:07–00:10] CIKGU: "Waktu tu anak nak ikut cikgu dekat sekolah pun struggle."  
[00:10–00:14] CIKGU: "Dengan teknik 1 to 1 dan bergilir dalam kumpulan kecil,"  
[00:14–00:16] CIKGU: "anak akan lebih fokus dan cepat tangkap."  
[00:16–00:19] CIKGU: "Tak perlu hafal suku kata, tak perlu mengeja."  
[00:19–00:22] CIKGU: "Anak boleh lancar membaca seawal 22 hari sahaja, mengikut tahap mereka."  
[00:22–00:25] ANAK: "(membaca buku dengan suara — perkataan tak jelas)"  
[00:25–00:27] CIKGU: "Tunggu apa lagi parents?"  
[00:27–00:29] CIKGU: "Slot adalah sangat-sangat terhad."  
[00:29–00:30] CIKGU: "Klik je link sekarang."  

### C. Senarai shot

```json
[
  {
    "t": [
      0,
      3
    ],
    "seg": "hook",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Luar centre (deretan kedai, tempat letak kereta, banner Minda Optima di tingkat atas)",
    "cap": [
      [
        "ANAK 4 TAHUN",
        ""
      ],
      [
        "DAH KENAL HURUF & BUNYI!",
        "y"
      ]
    ],
    "vis": "Medium close-up cikgu berdiri di tepi jalan depan shoplot, pegang mic wireless hitam, kereta merah di belakang. Gaya 'street interview'. Teks condong, baris 2 kuning.",
    "say": "Anak 4 tahun dah mula kenal huruf dan bunyi dengan betul?",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot01.jpg"
  },
  {
    "t": [
      3,
      4
    ],
    "seg": "hook",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Luar centre",
    "cap": [
      [
        "BETUL KE NI?!",
        "y"
      ]
    ],
    "vis": "Flash hitam-putih, zoom-in pantas ke muka cikgu (reaksi 'tak percaya'), teks merah condong.",
    "say": "(SFX reaksi)",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot02.jpg"
  },
  {
    "t": [
      4,
      7
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Luar centre",
    "cap": [],
    "vis": "Medium close-up cikgu angkat jari telunjuk memberi amaran; latar shoplot & van putih. Subtitle sahaja.",
    "say": "Jangan tunggu sampai umur 7 tahun baru nak mula.",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot03.jpg"
  },
  {
    "t": [
      7,
      10
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Luar centre (sudut lain)",
    "cap": [],
    "vis": "Close-up sudut lain, cikgu berkerut dahi, jari telunjuk ke atas. Hujung shot ada transisi 'retak/koyak' putih menegak.",
    "say": "Waktu tu anak nak ikut cikgu dekat sekolah pun struggle.",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot04.jpg"
  },
  {
    "t": [
      10,
      11
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dalam centre — rak buku putih, dinding kuning",
    "cap": [
      [
        "TEKNIK 1 TO 1",
        ""
      ],
      [
        "BERGILIR",
        "y"
      ]
    ],
    "vis": "Wide-medium cikgu berdiri depan rak putih penuh kotak buku, meja kayu di depan. Teks besar kuning bergerak.",
    "say": "Dengan teknik 1 to 1 dan bergilir",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot05.jpg"
  },
  {
    "t": [
      11,
      14
    ],
    "seg": "body",
    "who": "Anak + Cikgu",
    "scene": "card",
    "loc": "Dalam kelas",
    "cap": [
      [
        "KUMPULAN KECIL",
        ""
      ],
      [
        "7-8 PELAJAR",
        ""
      ]
    ],
    "vis": "Close-up kanak-kanak lelaki (baju kuning) membaca buku latihan huruf 'g', tangan guru tunjuk dengan pensel. Murid lain di belakang. Teks muncul hujung shot.",
    "say": "dalam kumpulan kecil,",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot06.jpg"
  },
  {
    "t": [
      14,
      16
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dalam centre — rak buku putih",
    "cap": [
      [
        "LEBIH FOKUS",
        "y"
      ]
    ],
    "vis": "Medium cikgu pegang kotak Pantas Baca, berjalan dari rak. Teks kuning 'LEBIH FOKUS' melompat masuk.",
    "say": "anak akan lebih fokus dan cepat tangkap.",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot07.jpg"
  },
  {
    "t": [
      16,
      17
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dalam centre — meja dengan kotak Pantas Baca",
    "cap": [
      [
        "TANPA HAFAL SUKU KATA",
        "y"
      ]
    ],
    "vis": "Medium cikgu di belakang meja, kotak Pantas Baca di depan, tangan bergerak.",
    "say": "Tak perlu hafal suku kata,",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot08.jpg"
  },
  {
    "t": [
      17,
      18
    ],
    "seg": "body",
    "who": "Anak + Cikgu",
    "scene": "card",
    "loc": "Dalam kelas",
    "cap": [],
    "vis": "Close-up kanak-kanak perempuan (baju merah jambu, rambut ikat) membaca buku teks besar; cikgu cutout bawah kanan.",
    "say": "tak perlu mengeja.",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot09.jpg"
  },
  {
    "t": [
      18,
      20
    ],
    "seg": "body",
    "who": "Anak + Cikgu",
    "scene": "card",
    "loc": "Dalam kelas",
    "cap": [],
    "vis": "Dua klip pantas: kanak-kanak lelaki tulis/baca lembaran suku kata (pakai, kuki) dari atas; kanak-kanak perempuan rambut bob reben hitam membaca. Cikgu cutout bawah kanan.",
    "say": "Anak boleh lancar membaca seawal 22 hari sahaja,",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot10.jpg"
  },
  {
    "t": [
      20,
      22
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dalam centre — meja dengan kotak Pantas Baca",
    "cap": [
      [
        "22 HARI",
        "y"
      ],
      [
        "MENGIKUT KEMAMPUAN",
        ""
      ]
    ],
    "vis": "Medium cikgu tunjuk isyarat 2 jari, confetti jatuh. '22 HARI' kuning besar bergaris biru.",
    "say": "mengikut tahap mereka.",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot11.jpg"
  },
  {
    "t": [
      22,
      25
    ],
    "seg": "body",
    "who": "Anak",
    "scene": "night",
    "loc": "Bilik tidur di rumah, atas katil",
    "cap": [],
    "vis": "Close-up kanak-kanak lelaki meniarap atas katil (cadar tosca corak daun), jari tunjuk baris dalam buku cerita sambil membaca. Handheld.",
    "say": "(anak membaca — tak jelas)",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot12.jpg"
  },
  {
    "t": [
      25,
      30
    ],
    "seg": "cta",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dalam centre — dinding logo Minda Optima (dinding kuning)",
    "cap": [
      [
        "KLIK LINK",
        ""
      ],
      [
        "SEKARANG",
        ""
      ]
    ],
    "vis": "Gaya selfie: close-up handheld condong, cikgu dekat dengan kamera, ibu jari tuding ke bawah (arah butang), ekspresi bersemangat; di hujung tapak tangan ke kamera (melambai/tutup). Logo Minda Optima di belakang. Teks kuning-oren 'KLIK LINK SEKARANG' muncul ~29 s sahaja.",
    "say": "Tunggu apa lagi parents? Slot adalah sangat-sangat terhad. Klik je link sekarang.",
    "frame": "KFTY-DS-1-SEPT-FULL-1-shot13.jpg"
  }
]
```

### D. Frame

13 frame dalam folder `frames-winning-MO2/` (KFTY-DS-1-SEPT-FULL-1-shot01.jpg … KFTY-DS-1-SEPT-FULL-1-shot13.jpg) dan dalam `frames-winning-MO2.zip`.

### E. Ringkasan analisis

- **Hook 3 saat pertama:** Soalan provokatif 'Anak 4 tahun dah kenal huruf & bunyi?' gaya street interview di luar centre, terus disusuli flash hitam-putih 'BETUL KE NI?!' (pattern interrupt).
- **Bukti:** B-roll kanak-kanak membaca dalam kelas (latihan suku kata, buku), anak membaca sendiri di rumah; tiada testimoni ibu bapa.
- **CTA:** 'Tunggu apa lagi parents? Slot sangat-sangat terhad. Klik je link sekarang.' (urgency slot terhad)
- **22 sesi/tempoh/harga/bandingan:** ⚠️ '22 hari' ('seawal… mengikut tahap mereka'); ⚠️ klaim 'slot sangat-sangat terhad' — sahkan; tiada harga/bandingan kawan. Nota: banner dengan nombor telefon kelihatan di latar shot 1–4.


---

## KFTY-DS-5-SEPT-FULL

### A. Maklumat asas

- Nama fail: `KFTY DS 5 SEPT FULL.mp4`
- Panjang (saat): 30.1
- Nisbah: 9:16
- Format: talking head (duduk di meja) + B-roll kelas
- Bakat: Cikgu/staf wanita (tudung merah jambu, vest biru gelap jalur merah STAFF, cermin mata, mic klip); kanak-kanak dalam kelas; kanak-kanak lelaki membaca di rumah
- Muzik: ada — muzik latar perlahan + kesan bunyi; jenis tepat tak jelas
- Subtitle dibakar dalam video: ya — subtitle kecil kuning sepanjang video; teks besar animasi kuning (gaya 3D) hanya dari saat 10

### B. Transkrip penuh (dengan masa)

[00:00–00:04] CIKGU: "Parents perasan tak, kalau anak masih merangkak membaca,"  
[00:04–00:07] CIKGU: "macam mana dia nak faham buku teks yang ada di sekolah nanti?"  
[00:07–00:10] CIKGU: "Dari awal lagi dia dah ketinggalan."  
[00:10–00:14] CIKGU: "Dengan teknik 1 to 1 dan bergilir dalam kumpulan kecil,"  
[00:14–00:16] CIKGU: "anak akan lebih fokus dan cepat tangkap."  
[00:16–00:19] CIKGU: "Tak perlu hafal suku kata, tak perlu mengeja."  
[00:19–00:22] CIKGU: "Anak boleh lancar membaca seawal 22 hari sahaja, mengikut tahap mereka."  
[00:22–00:25] ANAK: "(membaca buku dengan suara — perkataan tak jelas)"  
[00:25–00:27] CIKGU: "Tunggu apa lagi parents?"  
[00:27–00:29] CIKGU: "Slot adalah sangat-sangat terhad."  
[00:29–00:30] CIKGU: "Klik je link sekarang."  

### C. Senarai shot

```json
[
  {
    "t": [
      0,
      10
    ],
    "seg": "hook",
    "who": "Cikgu",
    "scene": "night",
    "loc": "Dalam centre — duduk di meja kayu, dinding putih panel + panel kayu menegak",
    "cap": [],
    "vis": "Satu take panjang medium shot cikgu duduk di belakang meja kayu (meja penuhi 1/3 bawah frame), tangan bergerak menerang, ekspresi prihatin. Kamera statik. Tiada teks besar — subtitle kuning sahaja. Hujung shot transisi 'retak/koyak' putih menegak.",
    "say": "Parents perasan tak, kalau anak masih merangkak membaca, macam mana dia nak faham buku teks yang ada di sekolah nanti? Dari awal lagi dia dah ketinggalan.",
    "frame": "KFTY-DS-5-SEPT-FULL-shot01.jpg"
  },
  {
    "t": [
      10,
      11
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dalam centre — rak buku putih, dinding kuning",
    "cap": [
      [
        "TEKNIK 1 TO 1",
        ""
      ],
      [
        "BERGILIR",
        "y"
      ]
    ],
    "vis": "Wide-medium cikgu berdiri depan rak putih penuh kotak buku, meja kayu di depan. Teks besar kuning bergerak.",
    "say": "Dengan teknik 1 to 1 dan bergilir",
    "frame": "KFTY-DS-5-SEPT-FULL-shot02.jpg"
  },
  {
    "t": [
      11,
      14
    ],
    "seg": "body",
    "who": "Anak + Cikgu",
    "scene": "card",
    "loc": "Dalam kelas",
    "cap": [
      [
        "KUMPULAN KECIL",
        ""
      ],
      [
        "7-8 PELAJAR",
        ""
      ]
    ],
    "vis": "Close-up kanak-kanak lelaki (baju kuning) membaca buku latihan huruf 'g', tangan guru tunjuk dengan pensel; huruf 'A/E' animasi melompat. Teks muncul hujung shot.",
    "say": "dalam kumpulan kecil,",
    "frame": "KFTY-DS-5-SEPT-FULL-shot03.jpg"
  },
  {
    "t": [
      14,
      16
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dalam centre — rak buku putih",
    "cap": [
      [
        "LEBIH FOKUS",
        "y"
      ]
    ],
    "vis": "Medium cikgu pegang kotak Pantas Baca, berjalan dari rak.",
    "say": "anak akan lebih fokus dan cepat tangkap.",
    "frame": "KFTY-DS-5-SEPT-FULL-shot04.jpg"
  },
  {
    "t": [
      16,
      18
    ],
    "seg": "body",
    "who": "Cikgu + Anak",
    "scene": "card",
    "loc": "Dalam kelas",
    "cap": [
      [
        "TANPA HAFAL",
        ""
      ],
      [
        "SUKU KATA",
        ""
      ]
    ],
    "vis": "Cikgu di meja dengan kotak Pantas Baca, kemudian close-up kanak-kanak perempuan (baju merah jambu) membaca buku; cikgu cutout bawah tengah.",
    "say": "Tak perlu hafal suku kata, tak perlu mengeja.",
    "frame": "KFTY-DS-5-SEPT-FULL-shot05.jpg"
  },
  {
    "t": [
      18,
      20
    ],
    "seg": "body",
    "who": "Anak + Cikgu",
    "scene": "card",
    "loc": "Dalam kelas",
    "cap": [],
    "vis": "Klip pantas kanak-kanak lelaki tulis/baca lembaran suku kata dari atas; kanak-kanak perempuan rambut bob membaca. Cikgu cutout bawah kanan.",
    "say": "Anak boleh lancar membaca seawal 22 hari sahaja,",
    "frame": "KFTY-DS-5-SEPT-FULL-shot06.jpg"
  },
  {
    "t": [
      20,
      22
    ],
    "seg": "body",
    "who": "Cikgu",
    "scene": "class",
    "loc": "Dalam centre — meja dengan kotak Pantas Baca",
    "cap": [
      [
        "22 HARI",
        "y"
      ],
      [
        "MENGIKUT KEMAMPUAN",
        ""
      ]
    ],
    "vis": "Medium cikgu dengan confetti jatuh; '22 HARI' kuning besar.",
    "say": "mengikut tahap mereka.",
    "frame": "KFTY-DS-5-SEPT-FULL-shot07.jpg"
  },
  {
    "t": [
      22,
      25
    ],
    "seg": "body",
    "who": "Anak",
    "scene": "night",
    "loc": "Bilik tidur di rumah, atas katil",
    "cap": [],
    "vis": "Close-up kanak-kanak lelaki meniarap atas katil (cadar tosca corak daun) membaca buku cerita, jari tunjuk baris. Handheld.",
    "say": "(anak membaca — tak jelas)",
    "frame": "KFTY-DS-5-SEPT-FULL-shot08.jpg"
  },
  {
    "t": [
      25,
      30
    ],
    "seg": "cta",
    "who": "Cikgu",
    "scene": "street",
    "loc": "Dalam centre — dinding logo Minda Optima (dinding kuning)",
    "cap": [
      [
        "SLOT SANGAT",
        ""
      ],
      [
        "TERHAD",
        ""
      ],
      [
        "KLIK LINK",
        ""
      ],
      [
        "SEKARANG",
        ""
      ]
    ],
    "vis": "Gaya selfie handheld condong, close-up cikgu, ibu jari tuding ke bawah. Logo Minda Optima di belakang.",
    "say": "Tunggu apa lagi parents? Slot adalah sangat-sangat terhad. Klik je link sekarang.",
    "frame": "KFTY-DS-5-SEPT-FULL-shot09.jpg"
  }
]
```

### D. Frame

9 frame dalam folder `frames-winning-MO2/` (KFTY-DS-5-SEPT-FULL-shot01.jpg … KFTY-DS-5-SEPT-FULL-shot09.jpg) dan dalam `frames-winning-MO2.zip`.

### E. Ringkasan analisis

- **Hook 3 saat pertama:** Soalan terus kepada ibu bapa: 'Parents perasan tak, kalau anak masih merangkak membaca…' — talking head duduk, tiada teks besar 10 s pertama (bergantung pada suara & ekspresi).
- **Bukti:** Sama seperti DS1 (body dikongsi dari saat 10): B-roll kelas, latihan suku kata, anak membaca di rumah.
- **CTA:** 'Tunggu apa lagi parents? Slot sangat terhad. Klik je link sekarang.'
- **22 sesi/tempoh/harga/bandingan:** ⚠️ '22 hari' ('seawal… mengikut tahap mereka'); ⚠️ 'slot sangat terhad' — sahkan; tiada harga/bandingan kawan. Nota: hook berbeza, body + CTA hampir sama dengan KFTY DS 1.


---

## nina-H2-2-Body2-fizikal

### A. Maklumat asas

- Nama fail: `nina H2-2-Body2 fizikal.mp4`
- Panjang (saat): 48.7
- Nisbah: 9:16
- Format: talking head (presenter) + B-roll kelas + montaj testimoni ibu bapa + gambar cawangan
- Bakat: Presenter wanita muda (tudung coklat-krim, sweater krim longgar, mic headset); guru senior wanita; kanak-kanak dalam kelas; ibu bapa + anak (klip testimoni, termasuk panggilan video 'feedback parents kelas online')
- Muzik: ada — muzik latar + SFX whoosh untuk transisi; jenis tepat tak jelas
- Subtitle dibakar dalam video: ya — teks besar putih bercahaya merah jambu (huruf demi huruf) + subtitle kecil kuning; lockup 'KELAS MEMBACA FIZIKAL SEJAK 1995' (kuning-ungu) di hook & CTA

### B. Transkrip penuh (dengan masa)

[00:00–00:03] PRESENTER: "Anak selalu merungut susah nak baca? Jangan paksa mereka mengeja."  
[00:03–00:07] PRESENTER: "Teknik kami memudahkan anak membaca dengan seronok dan tanpa stress."  
[00:07–00:12] PRESENTER: "Kami menggunakan teknik tanpa mengeja yang buat anak mudah faham, lebih cepat membaca."  
[00:12–00:15] PRESENTER: "Dengan bimbingan guru pakar yang berpengalaman lebih 20 tahun,"  
[00:15–00:19] PRESENTER: "setiap pembelajaran anak dipantau dan diperhatikan secara teliti."  
[00:19–00:22] PRESENTER: "Dalam satu kelas mempunyai 7-8 pelajar,"  
[00:22–00:24] PRESENTER: "pembelajaran secara one to one dan bergilir-gilir."  
[00:24–00:26] PRESENTER: "Jangan terkejut dengan hasilnya —"  
[00:26–00:31] PRESENTER: "sekarang anak mereka dah boleh baca menu restoran, surat khabar dan buku cerita."  
[00:31–00:37] PRESENTER: "Minda Optima telah membantu lebih 50,000 pelajar menguasai kemahiran membaca dengan teknik yang terbukti berkesan."  
[00:37–00:42] PRESENTER: "Sejak 1995, kelas fizikal ada 12 cawangan di area Selangor."  
[00:42–00:44] PRESENTER: "Mummy daddy, jangan lepaskan peluang."  
[00:44–00:47] PRESENTER: "Slot sangat-sangat terhad, siapa cepat dia dapat tau."  
[00:47–00:49] PRESENTER: "Klik button WhatsApp sekarang-sekarang."  

### C. Senarai shot

```json
[
  {
    "t": [
      0,
      2
    ],
    "seg": "hook",
    "who": "Presenter",
    "scene": "class",
    "loc": "Dalam centre — meja putih depan rak buku, dinding kuning & panel kayu",
    "cap": [
      [
        "Anak",
        ""
      ],
      [
        "Selalu merungut",
        ""
      ],
      [
        "KELAS MEMBACA",
        "y"
      ],
      [
        "FIZIKAL",
        "y"
      ],
      [
        "SEJAK 1995",
        "y"
      ]
    ],
    "vis": "Medium presenter berdiri di belakang meja, ekspresi 'merungut' dilebih-lebihkan (meniru anak), tangan di meja. Teks putih glow merah jambu + lockup kuning-ungu di tengah.",
    "say": "Anak selalu merungut susah nak baca?",
    "frame": "nina-H2-2-Body2-fizikal-shot01.jpg"
  },
  {
    "t": [
      2,
      3
    ],
    "seg": "hook",
    "who": "Presenter",
    "scene": "class",
    "loc": "Dalam centre — depan rak buku",
    "cap": [
      [
        "Jangan paksa (huruf demi huruf)",
        ""
      ],
      [
        "KELAS MEMBACA",
        "y"
      ],
      [
        "FIZIKAL",
        "y"
      ],
      [
        "SEJAK 1995",
        "y"
      ]
    ],
    "vis": "Medium presenter angkat jari telunjuk, ekspresi tegas. Akhir shot whip-pan/blur ke shot seterusnya.",
    "say": "Jangan paksa mereka mengeja.",
    "frame": "nina-H2-2-Body2-fizikal-shot02.jpg"
  },
  {
    "t": [
      3,
      7
    ],
    "seg": "body",
    "who": "Presenter",
    "scene": "class",
    "loc": "Dalam centre — depan rak buku",
    "cap": [
      [
        "Teknik…",
        ""
      ],
      [
        "Dengan Membaca",
        ""
      ],
      [
        "Tanpa Stress",
        ""
      ]
    ],
    "vis": "Masuk dengan transisi blur, medium presenter; pada 'tanpa stress' kedua tangan dibuka ke atas, mata pejam lega, kesan 'speed lines' komik di tepi frame.",
    "say": "Teknik kami memudahkan anak membaca dengan seronok dan tanpa stress.",
    "frame": "nina-H2-2-Body2-fizikal-shot03.jpg"
  },
  {
    "t": [
      7,
      12
    ],
    "seg": "body",
    "who": "Presenter",
    "scene": "street",
    "loc": "Dinding logo Minda Optima — meja putih dengan flyer oren",
    "cap": [
      [
        "Gunakan teknik",
        ""
      ],
      [
        "T(anpa mengeja)",
        ""
      ],
      [
        "Yang buat",
        ""
      ],
      [
        "Faham",
        ""
      ]
    ],
    "vis": "Medium presenter di belakang meja putih (flyer oren tertulis 'PANTAS BACA'/tawaran di atas meja — teks halus tak jelas), tangan dikepal lalu dibuka.",
    "say": "Kami menggunakan teknik tanpa mengeja yang buat anak mudah faham, lebih cepat membaca.",
    "frame": "nina-H2-2-Body2-fizikal-shot04.jpg"
  },
  {
    "t": [
      12,
      15
    ],
    "seg": "body",
    "who": "Guru senior",
    "scene": "card",
    "loc": "Bilik guru/meja",
    "cap": [
      [
        "Berpengalaman",
        ""
      ],
      [
        "Guru pakar",
        ""
      ]
    ],
    "vis": "Medium guru wanita senior (tudung kelabu) duduk di meja, tunjuk buku latihan Pantas Baca dengan pen ke kamera.",
    "say": "Dengan bimbingan guru pakar yang berpengalaman lebih 20 tahun,",
    "frame": "nina-H2-2-Body2-fizikal-shot05.jpg"
  },
  {
    "t": [
      15,
      16
    ],
    "seg": "body",
    "who": "—",
    "scene": "class",
    "loc": "Transisi",
    "cap": [],
    "vis": "Flash putih / blur transisi.",
    "say": "setiap pembelajaran",
    "frame": "nina-H2-2-Body2-fizikal-shot06.jpg"
  },
  {
    "t": [
      16,
      18
    ],
    "seg": "body",
    "who": "Anak + guru",
    "scene": "card",
    "loc": "Dalam kelas",
    "cap": [
      [
        "Dipantau",
        ""
      ],
      [
        "Da(n)…",
        ""
      ]
    ],
    "vis": "Close-up dari belakang bahu: tangan guru bimbing kanak-kanak lelaki menulis pada lembaran bergambar.",
    "say": "anak dipantau dan diperhatikan",
    "frame": "nina-H2-2-Body2-fizikal-shot07.jpg"
  },
  {
    "t": [
      18,
      19
    ],
    "seg": "body",
    "who": "Presenter",
    "scene": "street",
    "loc": "Dinding logo Minda Optima",
    "cap": [
      [
        "Secara teliti",
        ""
      ]
    ],
    "vis": "Medium presenter, tangan terbuka menerang.",
    "say": "secara teliti.",
    "frame": "nina-H2-2-Body2-fizikal-shot08.jpg"
  },
  {
    "t": [
      19,
      24
    ],
    "seg": "body",
    "who": "Presenter + Anak",
    "scene": "class",
    "loc": "Dalam kelas (meja biru, kerusi kuning)",
    "cap": [
      [
        "Mempunyai",
        ""
      ],
      [
        "7-8",
        ""
      ],
      [
        "Pelajar",
        ""
      ],
      [
        "1 to 1",
        ""
      ],
      [
        "Dan (bergilir)",
        ""
      ]
    ],
    "vis": "Presenter berdiri dalam kelas, murid menulis di belakang; lalu close-up kanak-kanak perempuan (face shield) membaca buku latihan di kerusi, tangan guru tunjuk dengan pen. Transisi blur antara klip.",
    "say": "Dalam satu kelas mempunyai 7-8 pelajar, pembelajaran secara one to one dan bergilir-gilir.",
    "frame": "nina-H2-2-Body2-fizikal-shot09.jpg"
  },
  {
    "t": [
      24,
      27
    ],
    "seg": "body",
    "who": "Presenter",
    "scene": "street",
    "loc": "Dinding logo Minda Optima",
    "cap": [
      [
        "Jangan terkejut",
        ""
      ],
      [
        "Dan hasilnya",
        ""
      ]
    ],
    "vis": "Medium presenter angkat jari telunjuk, ekspresi teruja.",
    "say": "Jangan terkejut dengan hasilnya —",
    "frame": "nina-H2-2-Body2-fizikal-shot10.jpg"
  },
  {
    "t": [
      27,
      31
    ],
    "seg": "body",
    "who": "Ibu bapa + Presenter",
    "scene": "street",
    "loc": "Split screen: klip testimoni + presenter",
    "cap": [
      [
        "Dah boleh",
        ""
      ],
      [
        "Restoran",
        ""
      ],
      [
        "Baca menu",
        ""
      ],
      [
        "Buku cerita",
        ""
      ]
    ],
    "vis": "Separuh atas: klip panggilan video ibu bertudung berlabel 'FEEDBACK PARENTS KELAS ONLINE' + klip ibu & anak lelaki di depan kedai (testimoni). Separuh bawah: presenter, tangan terbuka. Diakhiri presenter penuh skrin depan logo ('Buku cerita').",
    "say": "sekarang anak mereka dah boleh baca menu restoran, surat khabar dan buku cerita.",
    "frame": "nina-H2-2-Body2-fizikal-shot11.jpg"
  },
  {
    "t": [
      31,
      37
    ],
    "seg": "body",
    "who": "Ibu bapa + anak",
    "scene": "street",
    "loc": "Montaj testimoni — luar centre/kedai waktu malam",
    "cap": [
      [
        "Dah Bantu",
        ""
      ],
      [
        "Lebih",
        ""
      ],
      [
        "50,000",
        "y"
      ],
      [
        "Pelajar",
        ""
      ],
      [
        "Membaca Dengan",
        ""
      ],
      [
        "Terbukti",
        "y"
      ],
      [
        "Berkesan",
        "y"
      ],
      [
        "HAPPY",
        ""
      ],
      [
        "TEKNIK BERBEZA",
        ""
      ],
      [
        "★★★★★ RECOMMENDED",
        ""
      ]
    ],
    "vis": "Grid 4 panel klip testimoni ibu bapa (ibu bertudung, ibu berpurdah, bapa) bersama anak, ditemu bual di luar centre waktu malam; subtitle kecil putih-kuning setiap klip (cth. 'alhamdulillah', 'tak perubahan', 'naik meningkat'). Sticker bintang 5 & label merah 'RECOMMENDED'.",
    "say": "Minda Optima telah membantu lebih 50,000 pelajar menguasai kemahiran membaca dengan teknik yang terbukti berkesan.",
    "frame": "nina-H2-2-Body2-fizikal-shot12.jpg"
  },
  {
    "t": [
      37,
      40
    ],
    "seg": "body",
    "who": "Presenter",
    "scene": "street",
    "loc": "Dinding logo Minda Optima",
    "cap": [
      [
        "Sejak",
        ""
      ],
      [
        "1995",
        "y"
      ],
      [
        "Kelas fizikal",
        ""
      ],
      [
        "Ada",
        ""
      ]
    ],
    "vis": "Medium presenter depan logo besar, jari telunjuk ke atas.",
    "say": "Sejak 1995, kelas fizikal ada",
    "frame": "nina-H2-2-Body2-fizikal-shot13.jpg"
  },
  {
    "t": [
      40,
      42
    ],
    "seg": "body",
    "who": "Presenter",
    "scene": "street",
    "loc": "Grid gambar cawangan",
    "cap": [
      [
        "Sri Damansara",
        ""
      ],
      [
        "Ampang",
        ""
      ],
      [
        "Taman Melawati",
        ""
      ],
      [
        "KLTS",
        ""
      ]
    ],
    "vis": "Grid 2x2 gambar luar bangunan 4 cawangan (papan tanda Pantas Baca / mindaoptima) berlabel nama + alamat kecil; presenter cutout di tengah bawah, tangan terbuka.",
    "say": "12 cawangan di area Selangor.",
    "frame": "nina-H2-2-Body2-fizikal-shot14.jpg"
  },
  {
    "t": [
      42,
      49
    ],
    "seg": "cta",
    "who": "Presenter",
    "scene": "street",
    "loc": "Dinding logo Minda Optima",
    "cap": [
      [
        "KELAS MEMBACA",
        "y"
      ],
      [
        "FIZIKAL",
        "y"
      ],
      [
        "SEJAK 1995",
        "y"
      ],
      [
        "Sekarang",
        ""
      ],
      [
        "Whatsapp",
        ""
      ]
    ],
    "vis": "Medium presenter depan logo, tangan terbuka, kemudian dua jari tuding ke atas (kiri-kanan), ekspresi mendesak. Lockup kuning-ungu muncul semula atas.",
    "say": "Mummy daddy, jangan lepaskan peluang. Slot sangat-sangat terhad, siapa cepat dia dapat tau. Klik button WhatsApp sekarang-sekarang.",
    "frame": "nina-H2-2-Body2-fizikal-shot15.jpg"
  }
]
```

### D. Frame

15 frame dalam folder `frames-winning-MO2/` (nina-H2-2-Body2-fizikal-shot01.jpg … nina-H2-2-Body2-fizikal-shot15.jpg) dan dalam `frames-winning-MO2.zip`.

### E. Ringkasan analisis

- **Hook 3 saat pertama:** Masalah yang ibu bapa kenal: 'Anak selalu merungut susah nak baca?' dengan lakonan ekspresi + lockup 'KELAS MEMBACA FIZIKAL SEJAK 1995' dari frame pertama.
- **Bukti:** Paling kuat dari segi bukti sosial: klip testimoni ibu bapa sebenar (grid 4 panel, 'RECOMMENDED', bintang 5), hasil konkrit (baca menu restoran/surat khabar/buku cerita), gambar cawangan sebenar, guru senior.
- **CTA:** 'Klik button WhatsApp sekarang-sekarang' + urgency 'slot sangat-sangat terhad, siapa cepat dia dapat'.
- **22 sesi/tempoh/harga/bandingan:** ⚠️ '50,000 pelajar'; ⚠️ '12 cawangan di area Selangor' (grid tunjuk 4 termasuk KL — sahkan); ⚠️ 'guru pakar >20 tahun'; ⚠️ 'slot terhad'; flyer oren di meja mungkin ada harga/tawaran (teks tak jelas). Tiada sebut '22 hari'; tiada bandingan kawan.


---

## SKB1-V1

### A. Maklumat asas

- Nama fail: `SKB1 V1.mp4`
- Panjang (saat): 36.4
- Nisbah: 9:16
- Format: talking head (presenter lelaki) + B-roll kelas/stok + CTA luar
- Bakat: Presenter lelaki muda (rambut ikal, cermin mata, polo ungu gelap, mic klip); guru senior wanita; kanak-kanak dalam kelas; beberapa klip B-roll nampak seperti stok footage (guru & murid bukan dari centre — sahkan)
- Muzik: ada — muzik latar rancak + SFX (whoosh, zap kilat); jenis tepat tak jelas
- Subtitle dibakar dalam video: ya — subtitle putih dengan kata kunci disorot kuning + sticker teks animasi (oren 3D, hijau, teal)

### B. Transkrip penuh (dengan masa)

[00:00–00:02] PRESENTER: "Parents!"  
[00:02–00:05] PRESENTER: "Umur 6 tahun, anak sepatutnya boleh baca buku cerita sendiri."  
[00:05–00:07] PRESENTER: "Kalau dia masih terkial-kial nak kenal huruf,"  
[00:07–00:10] PRESENTER: "itu tandanya kena bertindak cepat."  
[00:10–00:14] PRESENTER: "Di Minda Optima, kami dah bantu ribuan anak membaca sejak 1995."  
[00:14–00:17] PRESENTER: "Teknik artikulasi unik, tak perlu mengeja."  
[00:17–00:20] PRESENTER: "Kelas secara one to one, secara bergilir,"  
[00:20–00:22] PRESENTER: "cikgu fokus penuh pada anak anda."  
[00:22–00:27] PRESENTER: "Anak boleh baca lancar seawal 22 hari, mengikut kemampuan."  
[00:27–00:31] PRESENTER: "Guru berpengalaman selama 30 tahun."  
[00:31–00:35] PRESENTER: "Klik link sekarang, jangan tunggu lama-lama"  
[00:35–00:36] PRESENTER: "macam lagu. (tak jelas — subtitle: 'lama macam lagu')"  

### C. Senarai shot

```json
[
  {
    "t": [
      0,
      8
    ],
    "seg": "hook",
    "who": "Presenter",
    "scene": "street",
    "loc": "Dinding logo Minda Optima (dinding putih)",
    "cap": [
      [
        "BELUM",
        ""
      ],
      [
        "PANDAI BACA?",
        "y"
      ],
      [
        "6 tahun",
        ""
      ]
    ],
    "vis": "Wide-medium presenter berdiri depan logo; mula dengan badan tunduk/tersembunyi di belakang teks, kemudian condong ke kamera dengan ekspresi risau, tangan bergerak. Teks oren 3D 'BELUM PANDAI BACA?' kekal di atas, sticker '??', sticker teal '6 tahun' dan sticker kartun budak perempuan membaca buku muncul ikut ayat.",
    "say": "Parents! Umur 6 tahun, anak sepatutnya boleh baca buku cerita sendiri. Kalau dia masih terkial-kial nak kenal huruf,",
    "frame": "SKB1-V1-shot01.jpg"
  },
  {
    "t": [
      8,
      9
    ],
    "seg": "hook",
    "who": "Presenter",
    "scene": "street",
    "loc": "Dinding logo Minda Optima",
    "cap": [
      [
        "(segitiga amaran merah + teks merah — tak jelas)",
        "y"
      ]
    ],
    "vis": "Skrin digelapkan, segitiga amaran merah besar muncul keliling presenter (rasa bahaya/amaran).",
    "say": "itu tandanya kena bertindak",
    "frame": "SKB1-V1-shot02.jpg"
  },
  {
    "t": [
      9,
      10
    ],
    "seg": "body",
    "who": "Presenter",
    "scene": "street",
    "loc": "Dinding logo Minda Optima",
    "cap": [],
    "vis": "Presenter angkat tangan tinggi dengan kesan kilat/elektrik ungu di tepi frame.",
    "say": "cepat.",
    "frame": "SKB1-V1-shot03.jpg"
  },
  {
    "t": [
      10,
      15
    ],
    "seg": "body",
    "who": "Presenter",
    "scene": "night",
    "loc": "Duduk di sofa biru, dinding putih",
    "cap": [
      [
        "RIBUAN RIBUAN",
        ""
      ],
      [
        "sejak 199(5)",
        ""
      ]
    ],
    "vis": "Medium presenter duduk di sofa biru, tangan dikepal; jump cut, jari telunjuk ke atas. 'RIBUAN' oren bergerak melintang, sticker hijau 'sejak 1995'.",
    "say": "Di Minda Optima, kami dah bantu ribuan anak membaca sejak 1995.",
    "frame": "SKB1-V1-shot04.jpg"
  },
  {
    "t": [
      15,
      18
    ],
    "seg": "body",
    "who": "Presenter",
    "scene": "night",
    "loc": "Sofa biru",
    "cap": [],
    "vis": "Jump cut lebih dekat, presenter menerang dengan tangan. Subtitle sahaja.",
    "say": "Teknik artikulasi unik, tak perlu mengeja.",
    "frame": "SKB1-V1-shot05.jpg"
  },
  {
    "t": [
      18,
      19
    ],
    "seg": "body",
    "who": "Anak",
    "scene": "card",
    "loc": "Dalam kelas",
    "cap": [],
    "vis": "Close-up kanak-kanak perempuan (baju hitam) membaca buku teks dengan pensel penunjuk.",
    "say": "Kelas secara one to one,",
    "frame": "SKB1-V1-shot06.jpg"
  },
  {
    "t": [
      19,
      20
    ],
    "seg": "body",
    "who": "Anak",
    "scene": "card",
    "loc": "Dalam kelas",
    "cap": [
      [
        "Be(rgilir) — animasi",
        ""
      ]
    ],
    "vis": "Close-up kanak-kanak lelaki (hoodie hijau) dengan buku latihan konsonan (huruf a e i o u).",
    "say": "secara bergilir,",
    "frame": "SKB1-V1-shot07.jpg"
  },
  {
    "t": [
      20,
      23
    ],
    "seg": "body",
    "who": "Guru + Anak (stok?)",
    "scene": "class",
    "loc": "Kelas (nampak stok footage)",
    "cap": [
      [
        "FOKUS",
        "y"
      ]
    ],
    "vis": "Guru wanita (rambut panjang, kardigan) berdiri membimbing kanak-kanak perempuan berambut kerinting menulis. Nampak seperti stok footage.",
    "say": "cikgu fokus penuh pada anak anda.",
    "frame": "SKB1-V1-shot08.jpg"
  },
  {
    "t": [
      23,
      25
    ],
    "seg": "body",
    "who": "Anak (stok?)",
    "scene": "card",
    "loc": "Perpustakaan (nampak stok footage)",
    "cap": [],
    "vis": "Close-up kanak-kanak lelaki bercermin mata (baju biru) senyum lebar membaca buku. Nampak seperti stok footage.",
    "say": "Anak boleh baca",
    "frame": "SKB1-V1-shot09.jpg"
  },
  {
    "t": [
      25,
      28
    ],
    "seg": "body",
    "who": "Anak",
    "scene": "card",
    "loc": "Meja kelas",
    "cap": [
      [
        "22 Hari!",
        "y"
      ]
    ],
    "vis": "Top-down kanak-kanak lelaki (baju kuning) mewarna/membaca buku aktiviti bergambar, confetti jatuh. '22 Hari!' oren 3D.",
    "say": "seawal 22 hari, mengikut kemampuan.",
    "frame": "SKB1-V1-shot10.jpg"
  },
  {
    "t": [
      28,
      31
    ],
    "seg": "body",
    "who": "Guru senior",
    "scene": "class",
    "loc": "Bilik guru/meja",
    "cap": [
      [
        "30 TAHUN",
        "y"
      ]
    ],
    "vis": "Medium close guru wanita senior (tudung kelabu) bercakap ke kamera dengan isyarat tangan (gaya temu bual).",
    "say": "Guru berpengalaman selama 30 tahun.",
    "frame": "SKB1-V1-shot11.jpg"
  },
  {
    "t": [
      31,
      35
    ],
    "seg": "cta",
    "who": "Presenter",
    "scene": "street",
    "loc": "Taman luar bangunan (pokok, bangunan tinggi)",
    "cap": [
      [
        "click the link 🔗",
        ""
      ]
    ],
    "vis": "Medium-wide presenter berdiri di taman, tuding ke kamera; grafik butang 'click the link' dengan ikon tangan klik.",
    "say": "Klik link sekarang, jangan tunggu lama-lama",
    "frame": "SKB1-V1-shot12.jpg"
  },
  {
    "t": [
      35,
      36
    ],
    "seg": "cta",
    "who": "Presenter",
    "scene": "street",
    "loc": "Taman luar bangunan",
    "cap": [],
    "vis": "Close-up presenter senyum lebar ke kamera (penutup mesra).",
    "say": "macam lagu (tak jelas).",
    "frame": "SKB1-V1-shot13.jpg"
  }
]
```

### D. Frame

13 frame dalam folder `frames-winning-MO2/` (SKB1-V1-shot01.jpg … SKB1-V1-shot13.jpg) dan dalam `frames-winning-MO2.zip`.

### E. Ringkasan analisis

- **Hook 3 saat pertama:** Teks besar 'BELUM PANDAI BACA?' sejak frame 1 + 'Parents!' + standard umur ('umur 6 tahun sepatutnya boleh baca buku cerita sendiri') dan kesan amaran merah/kilat.
- **Bukti:** Klaim 'ribuan anak sejak 1995', B-roll kanak-kanak membaca (sebahagian nampak stok), guru senior '30 tahun'. Tiada testimoni ibu bapa.
- **CTA:** 'Klik link sekarang, jangan tunggu lama-lama' (lokasi luar, nada santai).
- **22 sesi/tempoh/harga/bandingan:** ⚠️ '22 hari' ('seawal… mengikut kemampuan'); ⚠️ 'guru berpengalaman 30 tahun' (video lain sebut 20 tahun — tak konsisten); ⚠️ B-roll stok mungkin bukan pelajar sebenar; 'umur 6 tahun sepatutnya…' ialah bandingan norma umur (bukan dengan kawan). Tiada harga.
