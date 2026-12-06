# CHARMS-AI-STUDIO – Brand System & Production Rules

Workspace pengeluaran video AI untuk **CHARMS Cosmetic Skincare** (Fasyeera Empire Sdn. Bhd.).
Pengasas (bukan editor profesional) beri footage iPhone + arahan kreatif; Claude uruskan pengeditan teknikal.
Fakta syarikat: `../docs/charms/knowledge-base.md` (wajib baca). Perincian brand: `brand-dna/`.

> STATUS SISTEM: **CHARMS MASTER VIDEO EDITING SYSTEM belum diterima.** Bahagian bertanda `[PENDING-MASTER]`
> hanyalah ruang kosong. Jangan reka nilai. Minta pengasas tampal/muat naik dokumen itu, kemudian kemas kini fail ini + `brand-dna/`.

## 1. Identiti brand
- Jenama halal skincare Malaysia, ditubuhkan 2012; syarikat: Fasyeera Empire Sdn. Bhd.
- DNA: **Halal + Science + Multifunctional + Education**. "Simplify the routine. Not the science."
- Prinsip: Knowledge over trends. Evidence over hype. Trust over virality.
- Nada: berpengetahuan, jujur, mesra, profesional. Bahasa lalai: Bahasa Melayu santai-profesional (ikut arahan pengasas; BM/EN campuran bila perlu).
- Pantang: jangan sound hype/sensasi, jangan janji hasil, jangan dakwa produk "tak wujud di luar negara", jangan bandingkan jenama lain.

## 2. Visual DNA & warna  `[PENDING-MASTER]`
- Palet rasmi: BELUM DIBEKAL. Guna placeholder berlabel `PLACEHOLDER-COLOR` dalam komposisi; jangan teka hex.
- Peraturan am (tanpa nilai): kekalkan konsistensi palet dalam semua template; kontras teks mesti boleh dibaca atas footage; elak kesan berlebihan.
- Warna kulit pengasas/model tidak boleh di-grade sehingga berubah ketara (lihat §5).

## 3. Hierarki tipografi  `[PENDING-MASTER]`
- Font rasmi: BELUM DIBEKAL. Guna font sistem sementara berlabel placeholder.
- Hierarki dikekalkan: Hook/Tajuk > Sub-tajuk/Key point > Kapsyen > Nota kecil/sumber/disclaimer.
- Kapsyen: 1–2 baris, ejaan BM betul, dalam safe-zone TikTok (elak 150px bawah, ~120px atas, sisi kanan ikon).

## 4. Perlindungan logo
- Fail logo rasmi: BELUM DIBEKAL → guna kotak `PLACEHOLDER-LOGO` dan minta fail.
- Bila ada: jangan ubah warna, regangkan, putar, tambah bayang/glow, tukar susunan, atau cipta variasi baharu. Kekalkan clear space dan saiz minimum. Jangan letak atas latar yang menjejaskan keterbacaan.
- Packaging/produk dalam footage tidak boleh dilukis semula atau diubah labelnya.

## 5. Pemeliharaan rupa pengasas
- Jangan ubah wajah, badan, kulit, gigi, mata. Tiada beauty filter, face-smoothing, reshape, AI face swap/generation.
- Color grading minimum & natural; sahkan kulit tidak berubah tona.
- Tiada AI-generated pengasas atau suara klon. Footage asal = sumber kebenaran.

## 6. Ketepatan saintifik (wajib)
- Hanya guna dakwaan yang ada sumber dalam `../docs/charms/` (jurnal 2025, n=20, +3.23% kecerahan, -5.75% kemerahan; DPPH/TPC/TFC; halal DNA screening 2023).
- Bahasa evidence-based: "dalam kajian ... dilaporkan", bukan "terbukti/menjamin". Nyatakan saiz sampel & sumber bila guna angka.
- Tiada dakwaan perubatan (rawat/sembuh), tiada before/after yang tak dibenarkan, tiada testimoni rekaan.
- Angka rasmi: RM14.37m (2025), 1M+ produk, 15,000 reseller, 51% repeat. Jangan pakai angka lama (420K+/3,000+).
- Tidak pasti? Tanda `[SAHKAN]` dalam storyboard dan tanya pengasas.

## 7. Gaya penyuntingan
- Hook dalam 3 saat pertama; ritma pantas tetapi tidak panik; potong jeda/"err"; kekalkan kesahihan suara pengasas.
- Kapsyen sentiasa ada (kebanyakan tonton senyap). Penekanan kata kunci sahaja.
- Animasi GSAP: ease halus, durasi 0.2–0.5s, konsisten. Elak kesan murahan.
- Setiap video ada satu mesej + satu CTA. `[PENDING-MASTER]` untuk peraturan gaya terperinci.

## 8. Audio & sound design
- Suara pengasas mesti jelas: normalisasi ke sekitar -14 LUFS (sasaran awal, sahkan dengan Master System), true peak ≤ -1 dBTP.
- Muzik: ducking di bawah suara (-18 hingga -24 dB relatif); guna hanya trek berlesen dalam `audio-library/` (catat sumber/lesen).
- SFX minimum & halus. Tiada muzik tanpa lesen. `[PENDING-MASTER]` untuk bank bunyi rasmi.

## 9. Format video
- Lalai: **1080×1920, 9:16, 30 fps, MP4, H.264, AAC**. Lain-lain nisbah hanya bila diminta.
- Footage iPhone (.MOV, kadang HEVC/VFR): salin ke projek, tukar ke CFR 30 fps untuk kerja, jangan sentuh asal.

## 10. Preview sebelum render akhir (WAJIB)
- Jangan sekali-kali jana video akhir secara automatik. Hasilkan **preview** (resolusi rendah/draft) dahulu.
- Render akhir hanya selepas pengasas tulis kelulusan eksplisit ("Lulus / Approved"). Status mesti 08 → 09.
- Simpan: footage asal, komposisi boleh-edit, aset projek.

## 11. Keselamatan data & footage
- Jangan alih/namakan semula/padam footage asal. Semua suntingan guna **salinan** dalam `projects/<nama>/footage/`.
- Proses setempat (local). Jangan muat naik footage pengasas ke perkhidmatan pihak ketiga tanpa kebenaran. Transkripsi: Whisper tempatan.
- Jangan commit footage/render ke git (lihat `.gitignore`).

## 12. Aliran kerja & status
Guna `/charms-edit`. Status projek 01–09 dalam `projects/<nama>/status.json` (lihat `PRODUCTION-STATUS.md`).
Template: `templates/` (A Science Explainer, B Founder Story, C Product Conversion, D Viral Education).
Kemahiran HyperFrames/GSAP: skills `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, `media-use`.
