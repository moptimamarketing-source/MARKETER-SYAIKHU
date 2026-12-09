# v5: best result 22 hari, 7-8 murid, seawal 5 tahun, tiada "kelas fizikal"
import importlib.util, math, os
_d = os.path.dirname(os.path.abspath(__file__))
_s = importlib.util.spec_from_file_location('y27base', os.path.join(_d, 'y27_data.py'))
B = importlib.util.module_from_spec(_s); _s.loader.exec_module(B)
EXT, TREND, PARKED, PLAN, SEASON, AGE, JAN_PLAT = B.EXT, B.TREND, B.PARKED, B.PLAN, B.SEASON, B.AGE, B.JAN_PLAT

USP = [
 ("Program Pantas Baca Minda Optima, sejak 1995", "Dah berjaya bantu kanak-kanak membaca"),
 ("1-to-1 secara bergilir", "WAJIB dalam setiap video"),
 ("Kelas kecil: 7 hingga 8 orang murid sahaja", "Jangan sebut \"kelas fizikal\""),
 ("Membaca tanpa mengeja: bunyikan, terus baca", "Kaedah teras"),
 ("Tak kenal huruf pun boleh mula", ""),
 ("Seawal 5 tahun", "Jangan sebut 4 tahun 6 bulan dalam iklan, elak ibu bapa salah faham"),
 ("Kaedah santai dan menarik", ""),
 ("Langkah demi langkah, ikut kemampuan anak", "Ganti semua janji hasil"),
 ("Best result: ada student kami yang pernah membaca dalam masa 22 hari*", "*Mengikut kemampuan anak. Sebut sebagai best result sahaja, bukan janji tempoh"),
]
RULE22 = "\"22 hari\" hanya boleh disebut sebagai BEST RESULT (\"Best result, ada student kami yang pernah membaca dalam masa 22 hari, mengikut kemampuan anak\"). Jangan jadikan tempoh atau janji (contoh: \"anak boleh baca dalam 22 hari\", \"program 22 hari\"). Jangan guna perkataan \"keputusan terbaik\". Bila 22 hari muncul atas skrin, nota *mengikut kemampuan anak mesti nampak."

BODY = ("Program \"Pantas Baca\" Minda Optima, sejak 1995, dah berjaya bantu kanak-kanak membaca seawal 5 tahun. Langkah demi langkah, ikut kemampuan anak.\n\n"
 "✅ Pembelajaran 1-to-1 secara bergilir\n✅ Dalam kelas, 7 hingga 8 orang murid sahaja\n✅ Membaca tanpa mengeja: bunyikan, terus baca\n✅ Tak kenal huruf pun boleh mula\n✅ Kaedah santai dan menarik\n\n"
 "⭐ Best result: ada student kami yang pernah membaca dalam masa 22 hari.*\n*Mengikut kemampuan anak. Setiap anak berbeza.")
CTA_JAN = "Kemasukan Januari 2027, slot terhad. Tekan butang di bawah untuk tanya slot."
CTA_GEN = "Slot terhad. Tekan butang di bawah untuk tanya slot."
U22 = [("BEST RESULT: 22 HARI*", ""), ("*MENGIKUT KEMAMPUAN ANAK", "y")]
UVIS = "Teks USP muncul satu-satu dengan ✅ di sebelah cikgu, cikgu kira dengan jari. Nota *mengikut kemampuan anak nampak jelas"

def S(seg, scene, loc, caps, vis, say, mn=3):
    return dict(seg=seg, scene=scene, loc=loc, caps=caps, vis=vis, say=say, mn=mn)
def C(jan=True, scene="end", loc="Kad akhir", vis="Cikgu tuding ke bawah, logo Minda Optima + butang muncul"):
    return S("cta", scene, loc, [("KEMASUKAN JANUARI 2027", ""), ("SLOT TERHAD", "y")] if jan else [("SLOT TERHAD", "y"), ("TANYA SLOT", "")], vis, CTA_JAN if jan else CTA_GEN, 4)

SH = {
"y01": [
 S("hook","class","Depan logo",[("💬 \"MASUK DARJAH 1 JANUARI NI,",""),("PERLU KE?\"","y")],"Pelekat komen muncul atas kepala cikgu. Cikgu baca komen, senyum, pandang kamera","Ramai ibu ayah tanya saya: anak masuk Darjah 1 Januari ni, perlu ke kelas membaca sekarang?"),
 S("body","class","Depan logo",[("BUKAN SOAL",""),("SEMPAT ATAU TAK","y")],"Cikgu angkat beg sekolah kecil, letak atas meja","Bukan soal sempat atau tak. Yang penting, anak mula dengan cara yang betul, tanpa tekanan."),
 S("body","card","Close-up kad (tangan cikgu)",[("BUNYIKAN,",""),("TERUS BACA","y")],"Tangan cikgu tutup separuh kad: BU… KU… kemudian buka penuh: BUKU","Di Pantas Baca, anak tak perlu mengeja. Dia belajar bunyikan, kemudian terus baca. BU, KU, buku. Tak kenal huruf pun boleh mula."),
 S("body","class","Meja giliran",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu duduk di meja giliran, isyarat tangan 'seorang demi seorang'","Dalam kelas kami, ada 7 hingga 8 orang murid sahaja. Setiap anak dapat giliran 1-to-1 secara bergilir dengan cikgu."),
 S("body","class","Depan logo",U22,UVIS,"Sejak 1995, Minda Optima dah berjaya bantu kanak-kanak membaca seawal 5 tahun. Best result, ada student kami yang pernah membaca dalam masa 22 hari, mengikut kemampuan anak."),
 S("body","class","Depan logo",[("MASUK DARJAH 1",""),("DENGAN LEBIH YAKIN 🎒","y")],"Cikgu senyum ke kamera, peluk beg sekolah kecil","Yang kami nak, anak masuk Darjah 1 dengan lebih yakin dan seronok membaca."),
 C()],
"y02": [
 S("hook","class","Meja, barang sekolah",[("SENARAI SEMAK",""),("DARJAH 1 ✅","y")],"Cikgu susun beg, kasut, kotak pensel atas meja, pandang kamera","Senarai semak Darjah 1, versi cikgu membaca. Ibu ayah tanda sama-sama ya."),
 S("body","card","Close-up meja",[("BEG ✅ KASUT ✅",""),("ALAT TULIS ✅","y")],"Tangan cikgu tanda setiap barang, bunyi 'ding' setiap tanda","Beg sekolah, tanda. Kasut, tanda. Alat tulis, tanda. Semua dah siap."),
 S("body","class","Meja",[("TAPI SATU LAGI…",""),("MEMBACA 📚","y")],"Cikgu angkat kad Pantas Baca, angkat kening","Tapi ada satu lagi yang ramai terlepas pandang: persediaan membaca."),
 S("body","card","Close-up kad (tangan cikgu)",[("TANPA MENGEJA,",""),("TERUS BACA","y")],"Tangan cikgu tunjuk kad BA · CA, kemudian BACA","Di Pantas Baca, anak belajar bunyikan dan terus baca, tanpa mengeja. Kaedah santai dan menarik, tak kenal huruf pun boleh mula."),
 S("body","class","Meja giliran",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu di meja giliran, tepuk kerusi kosong di sebelah","Dalam kelas, ada 7 hingga 8 orang murid sahaja, dan setiap anak dapat giliran 1-to-1 secara bergilir."),
 S("body","class","Meja",U22,UVIS,"Sejak 1995, Minda Optima dah berjaya bantu kanak-kanak membaca seawal 5 tahun. Best result, ada student kami yang pernah membaca dalam masa 22 hari, mengikut kemampuan anak."),
 S("body","class","Meja",[("SENARAI SEMAK",""),("LENGKAP ✅","y")],"Cikgu masukkan kad dalam beg sekolah, zip beg, senyum","Barulah senarai semak Darjah 1 lengkap."),
 C()],
"y03": [
 S("hook","class","Set podcast",[("MINGGU PERTAMA",""),("DARJAH 1 🎙️","y")],"Close-up cikgu bercakap ke mikrofon","Minggu pertama Darjah 1, ada tiga perkara yang saya minta ibu ayah perhatikan masa anak membaca."),
 S("body","class","Set podcast",[("1. MASIH EJA","y"),("SATU-SATU","")],"Cikgu angkat 1 jari","Satu, anak masih eja satu-satu sebelum sebut perkataan. B, U, BU. K, U, KU. Lama baru jumpa buku."),
 S("body","card","Close-up buku latihan",[("2. HOMEWORK","y"),("JADI LAMBAT","")],"Tangan cikgu selak buku latihan, jari ikut arahan soalan","Dua, homework jadi lambat, sebab anak ambil masa nak baca arahan soalan."),
 S("body","class","Set podcast",[("3. MENGELAK","y"),("BILA DISURUH BACA","")],"Cikgu angkat 3 jari, senyum lembut","Tiga, anak mengelak bila disuruh membaca. Itu biasa. Bukan sebab anak malas, selalunya sebab membaca masih terasa susah."),
 S("body","class","Set podcast",[("1-TO-1","y"),("SECARA BERGILIR","")],"Sudut lebar, cikgu terangkan dengan tangan","Di kelas Pantas Baca, anak belajar bunyikan dan terus baca. Dalam kelas ada 7 hingga 8 orang murid sahaja, dan saya dengar setiap anak membaca 1-to-1 secara bergilir."),
 S("body","class","Set podcast",U22,UVIS,"Sejak 1995, Minda Optima dah berjaya bantu kanak-kanak membaca seawal 5 tahun. Best result, ada student kami yang pernah membaca dalam masa 22 hari, mengikut kemampuan anak."),
 C(False)],
"y04": [
 S("hook","class","Pintu kelas",[("KEMASUKAN",""),("JANUARI 2027 👀","y")],"Cikgu buka pintu kelas yang dihias 'Selamat Datang 2027', ajak kamera masuk","Kemasukan Januari 2027 dah dibuka. Jom, saya tunjuk kelas membaca kami sebelum sesi baru bermula."),
 S("body","class","Kelas kosong",[("7–8 ORANG MURID",""),("SAHAJA","y")],"Kamera pusing perlahan tunjuk kerusi-kerusi kecil","Kelas kami kecil. Dalam kelas ada 7 hingga 8 orang murid sahaja."),
 S("body","class","Meja giliran",[("GILIRAN",""),("1-TO-1 SECARA BERGILIR","y")],"Cikgu duduk di meja giliran, tepuk kerusi sebelah","Meja ni meja giliran. Setiap anak akan duduk sini dan dapat giliran 1-to-1 secara bergilir dengan cikgu."),
 S("body","card","Close-up kad (tangan cikgu)",[("BUNYIKAN,",""),("TERUS BACA","y")],"Tangan cikgu susun kad Pantas Baca atas meja","Ini kad Pantas Baca. Anak belajar bunyikan, kemudian terus baca. Tanpa mengeja. Tak kenal huruf pun boleh mula."),
 S("body","class","Rak buku",[("BELAJAR",""),("SERONOK ❗","y")],"Cikgu ambil buku cerita dari rak, senyum","Kaedah kami santai dan menarik, supaya anak seronok datang kelas."),
 S("body","class","Kelas",U22,UVIS,"Sejak 1995, Minda Optima dah berjaya bantu kanak-kanak membaca seawal 5 tahun. Best result, ada student kami yang pernah membaca dalam masa 22 hari, mengikut kemampuan anak."),
 C()],
"y05": [
 S("hook","road","Laluan parking",[("3 SOALAN 🙋‍♀️",""),("IBU AYAH DARJAH 1","y")],"Cikgu berjalan ke arah kamera, angkat 3 jari","Ada tiga soalan yang ibu ayah anak Darjah 1 selalu tanya saya bulan Disember."),
 S("body","road","Laluan",[("1. UMUR BERAPA","y"),("BOLEH MULA?","")],"Cikgu terus berjalan, turun 1 jari","Satu, umur berapa boleh mula? Seawal 5 tahun. Paling ramai yang daftar, umur 5 hingga 7 tahun."),
 S("body","road","Laluan",[("2. KENA PANDAI","y"),("EJA DULU?","")],"Jari kedua, cikgu geleng sambil senyum","Dua, kena pandai eja dulu ke? Tak perlu. Anak belajar bunyikan dan terus baca. Tak kenal huruf pun boleh mula."),
 S("body","street","Depan pintu centre",[("3. KELAS","y"),("MACAM MANA?","")],"Cikgu berhenti depan pintu centre, tunjuk papan tanda","Tiga, kelas macam mana? Kelas kecil, 7 hingga 8 orang murid sahaja, dan setiap anak dapat giliran 1-to-1 secara bergilir."),
 S("body","street","Depan pintu centre",U22,UVIS,"Sejak 1995, Minda Optima dah berjaya bantu kanak-kanak membaca seawal 5 tahun. Best result, ada student kami yang pernah membaca dalam masa 22 hari, mengikut kemampuan anak."),
 S("body","street","Depan pintu centre",[("JUMPA JANUARI",""),("2027 😊","y")],"Cikgu buka pintu, toleh ke kamera, lambai","Jumpa Januari nanti."),
 C()],
"y06": [
 S("hook","school","Papan tanda SEKOLAH (umum)",[("CUBA NI 🎒",""),("HARI PERTAMA SEKOLAH","y")],"Cikgu galas beg sekolah kecil, tunjuk papan tanda","Hari pertama ke sekolah nanti, cuba ajak anak baca papan tanda ni. Saya tunjuk caranya."),
 S("body","school","Papan tanda",[("SE… KO… LAH…",""),("SEKOLAH!","y")],"Jari cikgu ikut suku kata, teks pop satu-satu","Kita tak eja. Kita bunyikan: SE, KO, LAH. Terus baca: sekolah!"),
 S("body","road","Papan tanda KEDAI",[("KE… DAI…",""),("KEDAI!","y")],"Cikgu berjalan ke papan tanda kedua, ulang cara sama","Cuba lagi satu. KE, DAI. Kedai! Tak perlu eja satu-satu huruf."),
 S("body","road","Tepi jalan",[("TANPA","y"),("MENGEJA","")],"Cikgu berjalan ke arah centre sambil bercakap","Inilah cara Pantas Baca. Kaedah santai dan menarik, tak kenal huruf pun boleh mula."),
 S("body","street","Depan centre",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu sampai depan centre, tunjuk papan tanda Minda Optima","Dalam kelas kami ada 7 hingga 8 orang murid sahaja, dan setiap anak dapat giliran 1-to-1 secara bergilir."),
 S("body","street","Depan centre",U22,UVIS,"Sejak 1995, Minda Optima dah berjaya bantu kanak-kanak membaca seawal 5 tahun. Best result, ada student kami yang pernah membaca dalam masa 22 hari, mengikut kemampuan anak."),
 C()],
"y07": [
 S("hook","car","Dalam kereta",[("SETIAP JANUARI…",""),("🥰","y")],"Cikgu selfie, senyum, tali beg masih di bahu","Setiap Januari, ada satu perkara yang saya selalu nampak bila anak baru masuk kelas."),
 S("body","car","Dalam kereta",[("HARI PERTAMA,",""),("MALU-MALU","y")],"Cikgu bercerita, pandang kamera","Arahan: cikgu cerita dengan ayat sendiri tentang anak baru (tanpa nama) yang malu atau takut buku di hari pertama. Pengalaman sebenar sahaja.",7),
 S("body","car","Dalam kereta",[("LEPAS TU DIA",""),("MINTA GILIRAN","y")],"Cikgu ketawa kecil","Arahan: kongsi saat anak mula berani minta giliran membaca. Tiada janji tempoh.",6),
 S("body","car","Dalam kereta",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu serius sedikit, terangkan","Sebab dalam kelas kami, setiap anak dapat giliran 1-to-1 secara bergilir. Dalam kelas ada 7 hingga 8 orang murid sahaja. Tak tergesa-gesa."),
 S("body","car","Dalam kereta",U22,"Cikgu angguk perlahan. Teks USP dan nota *mengikut kemampuan anak muncul di sisi skrin","Anak tak perlu mengeja, dia bunyikan dan terus baca. Best result, ada student kami yang pernah membaca dalam masa 22 hari, mengikut kemampuan anak."),
 S("body","car","Dalam kereta",[("IBU AYAH",""),("BUKAN SEORANG ❤️","y")],"Cikgu senyum","Pantas Baca dah ada sejak 1995. Ibu ayah tak perlu risau seorang diri."),
 C(True,"car","Dalam kereta","Cikgu tuding ke bawah skrin, logo + butang muncul")],
"y08": [
 S("hook","street","Depan centre",[("KEMASUKAN",""),("JANUARI 2027 📍","y")],"Cikgu berdiri depan papan tanda centre, lambai","Kemasukan Januari 2027 untuk kelas membaca Pantas Baca dah dibuka."),
 S("body","street","Depan centre",[("UNTUK ANAK",""),("5–7 TAHUN 🎒","y")],"Cikgu angkat beg sekolah kecil","Untuk anak seawal 5 tahun, sampai 7 tahun."),
 S("body","card","Close-up buku cerita (tangan cikgu)",[("BUNYIKAN,",""),("TERUS BACA","y")],"Tangan cikgu buka buku cerita, jari ikut perkataan","Anak belajar bunyikan dan terus baca. Tanpa mengeja, tak kenal huruf pun boleh mula."),
 S("body","street","Depan centre",[("1-TO-1","y"),("SECARA BERGILIR","")],"Cikgu tunjuk ke arah pintu centre","Dalam kelas ada 7 hingga 8 orang murid sahaja. Setiap anak dapat giliran 1-to-1 secara bergilir."),
 S("body","street","Depan centre",U22,UVIS,"Sejak 1995, Minda Optima dah berjaya bantu kanak-kanak membaca seawal 5 tahun. Best result, ada student kami yang pernah membaca dalam masa 22 hari, mengikut kemampuan anak."),
 S("body","street","Depan centre",[("JUMPA DI KELAS",""),("JANUARI NANTI 😊","y")],"Cikgu senyum, buka pintu centre","Jumpa di kelas Januari nanti."),
 C(True,"street","Depan centre","Cikgu tuding ke bawah, papan tanda centre di belakang")],
}

import re as _re
def _c(t):
    if not isinstance(t,str): return t
    t=_re.sub(r"[Kk]elas [Mm]embaca [Ff]izikal",lambda m:m.group(0)[:13] if False else ("Kelas Membaca" if m.group(0)[0]=="K" and m.group(0)[6]=="M" else ("Kelas membaca" if m.group(0)[0]=="K" else "kelas membaca")),t)
    t=t.replace("seawal 4 tahun 6 bulan","seawal 5 tahun").replace("Seawal 4 tahun 6 bulan","Seawal 5 tahun").replace("4 TAHUN 6 BULAN","5 TAHUN")
    t=t.replace("maksimum 8 orang","7–8 orang murid sahaja").replace("Maksimum 8 orang","7–8 orang murid sahaja")
    t=t.replace("keputusan terbaik","best result").replace("Keputusan terbaik","Best result")
    return t
def _clean(o):
    if isinstance(o,dict): return {k:_clean(v) for k,v in o.items()}
    if isinstance(o,list): return [_clean(v) for v in o]
    if isinstance(o,tuple): return tuple(_clean(v) for v in o)
    return _c(o)

def secs_for(say, mn):
    if say.startswith("Arahan:") or say.startswith("("): return mn
    w = len(say.replace(",", " ").split())
    return max(mn, math.ceil(w / 2.9))

Y = []
for y in B.Y:
    shots, t = [], 0
    for s in SH[y["id"]]:
        d = secs_for(s["say"], s["mn"])
        shots.append((t, t + d, s["seg"], "Cikgu", s["scene"], s["loc"], s["caps"], s["vis"], s["say"])); t += d
    n = dict(y); n["shots"] = shots; n["dur"] = t; n["body"] = BODY
    n["cta"] = CTA_GEN if y["id"] == "y03" else CTA_JAN
    n["shoot"] = [x for x in y["shoot"] if "sesi petang" not in x] + ["Shot USP: nota \"*mengikut kemampuan anak\" mesti nampak bila 22 hari (best result) muncul"]
    if y["id"] == "y05":
        n["test"] = "Adakah sebut umur dengan jelas kurangkan status BAWAH UMUR dalam CC2?"
    Y.append(_clean(n))
