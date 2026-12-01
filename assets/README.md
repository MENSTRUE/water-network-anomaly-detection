# Visual Assets — Bukti, bukan dekorasi

File yang terdaftar pada audit tree: `distribution_shift.png` (perbedaan distribusi 2018/2019), `model_a_diagnostics.png` (error regresi), `event_onset_hit_fraction.png` (retrospective onset-window match), `hit_vs_alarm_burden.png` (trade-off alarm yang tidak cocok), `monthly_alert_fractions.png` (drift alert bulanan); semuanya dirender dari root README via relative paths.

Terdapat pula `Screenshot 2026-12-01 075129.png` dan `Screenshot 2026-12-01 075142.png` di repo. **Konteks pengambilan/izin pemakaian publik dan apakah menunjukkan hasil inferensi yang sukses belum diverifikasi**; jangan menulis caption 'end-to-end PASS' hanya karena screenshot tersebut ada. `assets/.gitkeep` historis dipertahankan; jangan buat grafik baru/placeholder hanya demi dekorasi.

Grafik berasal dari notebook penelitian, bukan metrik tes independen. Model B 19/19 adalah temporal match dengan kontrol p≈0,139, bukan accuracy. Diagram Mermaid arsitektur berada pada `README.md` dan `docs/id/architecture.md`. Bila menambah visual, pastikan source plot/commit/tanggal dan link relatif valid.
