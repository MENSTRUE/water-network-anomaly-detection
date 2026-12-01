# Instalasi, Inference dan Deployment Status (ID)

## Status: **local research demonstration**

Windows + Python 3.11 pernah berhasil memasang dependency, menjalankan 8 tes unit, memuat checksum ketiga model dan menjalankan server `127.0.0.1:8000` (log sebelumnya). **Belum ada validasi deployment publik, hardware kontrol, stream SCADA hidup, API end-to-end menggunakan CSV asli, atau clean-room installation.** Penggunaan live dilarang untuk keselamatan.

## Jalur A — inference tanpa retraining

```powershell
# PowerShell Windows. Gunakan folder baru/bersih.
git clone https://github.com/MENSTRUE/water-network-anomaly-detection.git
Set-Location water-network-anomaly-detection
py -3.11 -m venv .venv
& .\.venv\Scripts\python.exe -m pip install -r backend
equirements.txt
& .\.venv\Scripts\python.exe -m pytest -q tests
& .\.venv\Scripts\python.exe -c "import sys;sys.path.insert(0,'backend');from app import get_models;print('[CHECKPOINT PASS]',list(get_models()))"
& .\.venv\Scripts\python.exe -m uvicorn app:app --app-dir backend --host 127.0.0.1 --port 8000
```

**Alternatif launcher:** `powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\Run_Day46_Web.ps1`. Perhatikan launcher asli hanya meng-install dependency otomatis saat `.venv\Scripts\python.exe` belum ada; bila venv sudah ada tetapi dependensinya belum dipasang, gunakan `pip install -r` secara eksplisit.

Buka `http://127.0.0.1:8000/` dan `http://127.0.0.1:8000/docs`. `GET /api/health` harus memiliki `status: ready` serta `checkpoint_verified: true`, bukan hanya HTTP 200. `GET /api/info` memberi daftar sensor.

Pilih 3 file SCADA original **2018 atau 2019 yang sama tahun**, sesuai [`Dataset Card`](dataset_card.md); jangan upload CSV `Leakages`/`Demands`. UI: *Choose File* → tiga file → Start row 0, Readings 288 → Run checkpoint inference. Bila file `2019_SCADA_Pressures.csv` sekitar 21,56 MiB, masih di bawah cap per-file 28 MiB. **Belum ada output API hasil inferensi riil yang disimpan sebagai bukti**.

### Tes API via PowerShell tanpa mengubah kode

```powershell
$base='http://127.0.0.1:8000'
Invoke-RestMethod "$base/api/health" | ConvertTo-Json -Depth 4
Invoke-RestMethod "$base/api/info" | Select-Object -ExpandProperty sensors
# Untuk multipart CSV, gunakan halaman browser; nama fields server: flows, levels, pressures.
```

## Checkpoint integrity

Tiga checkpoint sudah tersedia di `models/` setelah clone; lihat [Model Card](model_card.md) untuk SHA-256 persis. `get_models()` membaca `reports/final_manifest.json` dan `reports/detector_artifact_manifest.json`, mencocokkan hash, lalu memanggil joblib. Mengganti model berarti juga mengubah manifest/kontrak: lakukan hanya sebagai eksperimen terpisah dan dengan audit, jangan bypass checksum.

## Dependensi / konfigurasi

`backend/requirements.txt`: FastAPI `>=0.115,<1`, uvicorn `>=0.30,<1`, python-multipart, numpy `>=1.26,<3`, pandas `>=2.2,<3`, scikit-learn **==1.6.1**, joblib, httpx, pytest. `.env.example` hanya berisi `DATASET_ROOT=` opsional tetapi **backend saat ini tidak membaca env tersebut**, jadi mengubahnya tidak mengubah lokasi input UI. Tidak ada npm/build step frontend.

## Risiko dan batas produksi

Aplikasi tidak memiliki autentikasi, TLS, persetujuan operator, monitoring, incident runbook real-time, penyimpanan artefak live, network isolation formal, atau izin data pihak ketiga. Jangan menambahkan `--host 0.0.0.0` agar publik. Keamanan file CSV tak terpercaya dan `joblib` deserialization membutuhkan review terpisah. Jika perlu hosting publik hanya sebagai demo, buat desain deployment terpisah yang **menghilangkan kebutuhan upload data sensitif dan mengunci akses**, baru lakukan security review.
