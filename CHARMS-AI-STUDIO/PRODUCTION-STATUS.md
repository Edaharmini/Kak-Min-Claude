# Sistem status pengeluaran
01 Assets received • 02 Footage audit • 03 Transcription completed • 04 Storyboard awaiting approval •
05 Editing in progress • 06 Preview ready • 07 Founder revisions • 08 Approved • 09 Final rendering completed

Peraturan:
- Status disimpan dalam `projects/<nama>/status.json` (guna `scripts/set-status.sh`).
- 04→05 perlu kelulusan storyboard. 06→09 perlu kelulusan eksplisit pengasas (08) – render akhir DILARANG sebelum itu.
- 07 boleh kembali ke 05/06 berulang kali.
- Simpan: footage asal (salinan), komposisi boleh-edit, aset projek.
