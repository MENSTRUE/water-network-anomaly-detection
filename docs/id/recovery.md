# Backup & Disaster Recovery — Runbook (ID)

## Recovery objectives (usulan, belum dibuktikan)

Target pemulihan demo lokal: bisa meng-clone, memverifikasi 3 checkpoint, menjalankan 8 tes unit, membuka health dan replay. RTO/RPO resmi, kebijakan backup perusahaan, lokasi backup kedua: **belum ditentukan/terverifikasi**.

## Inventaris minimum yang harus selamat

| Aset | Primer terverifikasi | Backup kedua |
|---|---|---|
| Source & Markdown | GitHub `MENSTRUE/water-network-anomaly-detection`, commit direkam saat backup | **Belum diverifikasi** |
| Tiga checkpoint | `models/` di repo Git + SHA manifest | **Belum diverifikasi** |
| 10 CSV BattLeDIM | folder lokal D: dan mirror Kaggle yang pernah dipakai | Folder staging **bukan** backup disk independen |
| Metadata YAML/README | Kaggle metadata + rekaman Zenodo | **Belum diverifikasi** |
| Notebook final & laporan | GitHub repo | **Belum diverifikasi** |
| ZIP artefak final Kaggle | hasil run historis; penyimpanan offline saat ini **belum dikonfirmasi** | **Belum diverifikasi** |

## Restore tanpa retraining (jika laptop rusak)

1. Pada PC baru, clone <https://github.com/MENSTRUE/water-network-anomaly-detection>. Catat commit (`git rev-parse HEAD`). Bila repo pernah hilang, gunakan **backup Git mirror** terpisah yang sudah dibuat sebelumnya; saat ini belum ada bukti backup itu.
2. Baca `LICENSE` (belum memilih lisensi), `README.md`, `docs/id/model_card.md`.
3. Cek `models/*.joblib` dengan SHA-256 yang dicatat dalam laporan; mismatch = **STOP**, jangan load.
4. Install environment Python 3.11 lokal (`py -3.11 -m venv .venv`, pip install requirements); run `pytest -q tests` dan hash-load.
5. Jalankan `uvicorn app:app --app-dir backend --host 127.0.0.1 --port 8000`; `GET /api/health` harus `status=ready`.
6. Untuk mencoba replay, cari CSV 2019/2018 dari **backup eksternal terverifikasi** atau Kaggle/Zenodo, cek hash, upload tiga SCADA asli dari tahun sama. Jalankan uji `POST /api/analyze` dan simpan output/timestamp. **Bukti end-to-end belum ada pada baseline audit ini.**
7. Jika kode/artefak berasal dari commit baru, bandingkan perubahan dan manifest sebelum menjalankan deserialisasi joblib.

## Jika GitHub hilang / repo private / dataset hilang

- GitHub hilang: gunakan `git bundle` atau clone `--mirror` yang sudah diuji dari media berbeda; jika tidak ada, source tidak dapat dipulihkan otomatis.
- Dataset hilang: prioritas lokal → backup kedua → input Kaggle eksisting → Zenodo resmi (hindari `2018_SCADA.xlsx` jika 4 CSV tersedia).
- Model hash mismatch: isolasi file; ambil ulang checkpoint dari commit asli yang tepercaya; jangan edit nilai hash hanya supaya aplikasi menyala.
- Dependency tidak cocok: gunakan Python 3.11 + sklearn==1.6.1; bila masih gagal, minta pip-freeze dari lingkungan yang berhasil dan dokumentasikan deviasi.

## Buat backup kedua yang benar-benar terpisah (operator action)

```powershell
# Setelah memilih drive eksternal E: yang nyata; jangan jalankan jika belum ada.
$dest='E:\Backup_Day46_2026-12-01'
if (-not (Test-Path 'E:')) { throw 'Drive eksternal belum terpasang' }
New-Item -ItemType Directory -Force -Path $dest | Out-Null
# Arsip proyek termasuk model; excludes .venv dan data mentah.
$src='D:\porto\100 day\day 46'
robocopy $src (Join-Path $dest 'repository') /E /XD .git .venv __pycache__ /XF *.zip
# robocopy exit code 0..7 adalah nonfatal; audit hasil dan hash setelah salin.
```

Backup tidak dianggap sukses hanya karena perintah `robocopy` berjalan: buat manifest SHA-256, tes ekstraksi/restore di lokasi **lain**, verifikasi jumlah file + model load, simpan tanggal/penanggung jawab. Untuk backup Git history, gunakan `git bundle create ... --all` pada media lain. Dataset resmi harus dibackup sesuai lisensi/kapasitas dan hash. Jangan publikasi file CSV mentah dalam repo ini.
