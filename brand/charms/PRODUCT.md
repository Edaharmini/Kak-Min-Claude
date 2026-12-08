# CHARMS Cream Powder Foundation — Angel Edition (rujukan untuk Claude)

Dikumpul daripada gambar & video yang diberikan pengguna. Bahasa kandungan: Bahasa Melayu santai (gaya jualan Live / TikTok / Reels).

## Produk
- Jenama: **CHARMS** ("Raise Your Life", sejak 2012) — pengilang berlesen: Fasyeera Empire Sdn. Bhd. (1188697-U), Shah Alam, Selangor. www.charms.my
- Produk: **Cream Powder Foundation – Angel Edition**, 7g, **SPF15**, jar kaca segi empat penutup emas, kotak pink bertabur emas.
- Tagline kotak: *Perfect Coverage | Sebum Control | Easy Touch Up*
- Tag poster: "NEW YOU, NEW ANGEL". Teks poster: "membantu menutup cela pada wajah, memudarkan jeragat dengan kemasan yang ringan dan tidak bercapuk" / "tekstur halus & lembut".
- Halal JAKIM (MS 2200:2008), Dermatologist Tested, bebas paraben & bahan kimia merbahaya, sesuai semua jenis kulit (dari gambar swatch – pek lama), award: Asia Pacific Super Health Brand 2018–2020, Asia Pacific Excellence Brand 2018/2019.
- Label belakang: sesuai kulit normal–sedikit berminyak; mudah diadun dengan span/berus; finish semi-matte/powdery; liputan sheer → penuh; sesuai touch-up. Cara guna: ambil sedikit pada hujung jari, dap seluruh muka & leher, ulang sehingga liputan dikehendaki; guna dengan Charms Hydrating Essence untuk prep kulit.
- Batch pada kotak yang diberi: MFG AUG 25, EXP AUG 28.

## 4 shade
| Shade | Rujukan |
|---|---|
| White Fairy | cerah/kuning lembut |
| White Dolly | cerah neutral-peach |
| Royal Edition | beige kuning hangat |
| Pinkish Pinkish | peach-pink |

## Senarai bahan (label)
Talc, Microcrystalline Wax, Hydrolyzed Candelilla Wax, Beeswax, Butyrospermum Parkii (Shea Butter), Ethylhexyl Methoxycinnamate, Capryllic/Capric Triglyceride, Polyglyceryl-3-Diisostearate, Titanium Dioxide, **Cocos Nucifera (Coconut) Oil**, Sodium Hyaluronate (Collagen), Propolis Extract, **Tocopherol Acetate (Vitamin E)**, Sea Cucumber Extract, **Citrus Aurantium Dulcis (Orange) Callus Culture Extract (Stemcell)**, CI 77499, CI 77491, Iron Oxide, Fragrance, Phenoxyethanol, Caprylyl Glycol. May contain CI 77891, CI 77491 & CI 75470.

## 3 bahan utama untuk kandungan pemasaran (arahan pengguna)
1. **Minyak Kelapa Dara** (label: *Cocos Nucifera (Coconut) Oil* — label tak tulis "virgin"; pengguna minta guna istilah "minyak kelapa dara") → melembapkan & melembutkan kulit, foundation tak nampak kering/berkerak.
2. **Vitamin E** (*Tocopherol Acetate*) → antioksidan, bantu lindungi kulit daripada faktor luaran & kekalkan kelembapan.
3. **Citrus Aurantium Dulcis** (ekstrak kalus oren / stemcell) → kaya antioksidan, bantu wajah nampak segar & berseri.

## Arahan kandungan daripada pengguna
- **Fokus: TUTUP CELA.** Jangan sebut / jangan jadikan fokus "jeragat" / "memudarkan jeragat" (copy asal poster ada, tapi pengguna minta ditutup/dielak).
- Jangan buat tuntutan perubatan (merawat, menghilangkan, memudarkan). Guna bahasa kosmetik: "membantu menutup cela", "nampak segar", "melembapkan".
- **CTA tetap:** "Jom Grab sekarang" · "Beli lebih, jimat lebih (dahulu "Beli 2 harga lagi jimat"; harga berbeza mengikut akaun, jangan letak harga)" · "Jom Join Live".
- Video 9:16 (1080×1920), 30fps, dibina dengan HyperFrames dalam `videos/`.

## Produk lain dalam gambar (BUKAN fokus video ini)
**Hydra Fresh Tinted Moisturiser** (CHARMS) — gambar 04–06: tip minyak zaitun + testimoni (Nur Hidayah, Eka, Majrimah, Umie Qamarina, Faridah, Taty Nhazlia Abd Manan). Simpan untuk kegunaan akan datang.

## Fail
`brand/charms/images/` 01–09 (nama fail menerangkan isi). `brand/charms/video/`: `demo-aplikasi-18s.mp4` (demo sapu di pipi/dagu, ada jeragat/cela di dagu pada awal), `produk-tangan-4s.mp4` (2 jar di tangan). Video asal tiada suara jelas (audio sangat perlahan) — dibuang.

## Muzik & logo halal (arahan pengguna: muzik ikut syarat TikTok)
- Muzik: `brand/charms/audio/bgm-original.m4a` — muzik asal yang dijana sendiri (`tools/make_music.py`), tiada sampel/lesen pihak ketiga. Model MusicGen tempatan berlesen bukan-komersial → jangan guna untuk iklan. Untuk akaun perniagaan TikTok, boleh juga ganti dengan lagu dari Commercial Music Library dalam apl.
- Logo halal JAKIM: `brand/charms/images/10-logo-halal-jakim-crop.png` (dipotong daripada pek produk; MS 2200:2008). Mesti ada pada semua video.
- Klip demo muka: guna `demo-aplikasi-18s-lembut.mp4` (kulit dilembutkan sedikit atas permintaan pengguna — jeragat di pipi; tepi tudung/cermin mata kekal). Asal kekal dalam `demo-aplikasi-18s.mp4`.
- Klip muka terkini: `demo-aplikasi-18s-bersih.mp4` = klip "lembut" + tompok merah kecil (jeragat pipi, jerawat dagu) dikesan automatik per frame dan diganti warna kulit sekeliling (`tools/soften_blemish.py`, numpy sahaja). Dipakai oleh V1 & V3.
- Jerawat dagu sengaja dikekalkan 2 saat pertama (shot "Sebelum"), lenyap perlahan 2.0–2.5s.
