---
name: charms-edit
description: Edit video CHARMS (HyperFrames + GSAP) daripada footage iPhone pengasas – audit, transkripsi, hook, storyboard, kapsyen, preview, dan tunggu kelulusan sebelum render akhir. Guna bila pengasas minta edit/buat video CHARMS atau taip /charms-edit.
---

# /charms-edit – Aliran kerja video CHARMS

Baca dahulu: `CHARMS-AI-STUDIO/CLAUDE.md`, `brand-dna/`, `../docs/charms/knowledge-base.md`. Guna skills `hyperframes`, `hyperframes-cli`, `media-use`.
Item `[PENDING-MASTER]` / `assets-needed.md` yang belum ada: guna placeholder berlabel & minta aset – JANGAN reka.

## Langkah (ikut turutan; kemas kini status dengan `scripts/set-status.sh`)
1. **Footage**: tanya atau semak folder footage. Cipta projek: `scripts/new-project.sh <nama> <A|B|C|D> <folder>` (SALIN, jangan sentuh asal). Status 01.
2. **Produk & objektif**: kenal pasti produk (rujuk product-library) dan objektif (edukasi/kisah/jualan/viral) → pilih template A/B/C/D.
3. **Audit footage** (ffprobe): durasi, resolusi, fps/VFR, codec (HEVC), orientasi, bunyi, kualiti cahaya/fokus. Laporkan masalah. Status 02.
4. **Transkripsi**: Whisper tempatan (jangan upload). Simpan ke `transcript/` (SRT/JSON + kata penanda masa). Status 03.
5. **Hook terkuat**: cadang 3 pilihan dengan petikan & masa; pilih satu dengan justifikasi.
6. **Storyboard bertanda masa**: jadual (masa | visual | audio/VO | kapsyen | kesan | sumber/dakwaan). Tandakan dakwaan saintifik dengan sumber atau `[SAHKAN]`.
7. **Cadang kapsyen & kesan** ikut template dan CLAUDE.md. Status 04 → **TUNGGU kelulusan storyboard**.
8. **Bina** dalam HyperFrames + GSAP (`composition/`), FFmpeg untuk audio/video, 1080×1920 30fps. Status 05.
9. **Semakan teknikal**: resolusi/fps/codec, sync audio-kapsyen, loudness & true peak, safe-zone, teks terpotong, kontras, logo tak diubah, wajah pengasas tak diubah, `hyperframes` lint/check. Laporkan keputusan jujur.
10. **Preview** draf ke `preview/`. Status 06. Bentangkan & minta maklum balas (07 jika ada semakan).
11. **BERHENTI.** Render akhir hanya selepas pengasas tulis kelulusan eksplisit → status 08 → render ke `render/` & salin ke `exports/` → status 09.

## Larangan
- Jangan render akhir automatik. Jangan ubah/padam footage asal. Jangan upload footage tanpa kebenaran.
- Jangan reka warna/font/logo/dakwaan. Jangan ubah rupa pengasas.
