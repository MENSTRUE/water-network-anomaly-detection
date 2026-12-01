# Arsitektur dan API Contract (ID)

## Topologi yang benar-benar ada

```mermaid
sequenceDiagram
    actor User as Pengguna lokal
    participant UI as frontend/index.html + app.js
    participant API as backend/app.py / FastAPI
    participant M as models/*.joblib
    User->>UI: Pilih 3 CSV SCADA tahun sama
    UI->>API: multipart POST /api/analyze?start_row=0&rows=288
    API->>API: Parse penuh CSV / cek index alignment / 37 kolom
    API->>M: Cek SHA-256 dari reports/ lalu joblib.load (cached)
    API->>API: Ambil 13–1200 pembacaan, buat 74 fitur
    API->>M: A predict + robust score + IF score
    API-->>UI: JSON series/threshold/counts/limitations
    UI-->>User: Grafik, tabel, ringkasan
```

**Teknologi:** frontend HTML/CSS/JavaScript polos (tanpa bundler), navigasi `#dashboard`, `#replay`, `#method` hanyalah hash anchors **bukan router halaman terpisah**. Backend FastAPI/Starlette, pandas, scikit-learn/joblib; tidak ada database, queue, autentikasi, scheduler, layanan cloud atau sensor real-time yang dikonfigurasi.

## Endpoint aktual dari `backend/app.py`

| Method/path | Perilaku | Status bukti |
|---|---|---|
| `GET /` | Mengembalikan `frontend/index.html` | HTTP 200 pada log lokal sebelumnya |
| `GET /static/...` | CSS/JS | HTTP 200 pada log lokal |
| `GET /api/health` | `{status,checkpoint_verified,models,disclaimer}`; jika gagal `status=unavailable` | HTTP 200 + `ready` UI; model SHA lolos log |
| `GET /api/info` | daftar 37 sensor, metadata A/B, hasil chance control, `operationally_validated:false` | kode ada, request manual **belum diverifikasi** |
| `POST /api/analyze` | multipart `flows`,`levels`,`pressures`; query `start_row=0`, `rows=288` (13–1200) | kode & unit logic ada; HTTP upload CSV nyata **belum diverifikasi** |
| `GET /docs` | OpenAPI Swagger otomatis | route framework tersedia; pengujian manual belum dicatat |

**Input:** masing-masing file CSV maksimum 28 MiB; tiga file dari **tahun yang sama** dengan timestamp identik. Kode membacanya penuh (maksimum 28 MiB per file), lalu menggunakan `[start_row:start_row+rows]`, sehingga `rows` membatasi jumlah yang **discore**, bukan jumlah baris yang perlu diunggah/diparse. Pertimbangkan overhead RAM pada server.

**Validasi:** 37 sensor harus identik dengan schema checkpoint, 5 menit antarbaris, tidak duplikat, tidak ada nonfinite, 13–1200 baris terpilih. 12 baris warmup. 422 untuk ValueError/KeyError/ParserError tertentu; 503 untuk RuntimeError. `GET /api/health` mengembalikan HTTP 200 bahkan jika `status='unavailable'`, jadi monitor harus memeriksa **body**, bukan hanya kode HTTP.

**Response /api/analyze:** `mode='research_replay'`, `source='user_supplied_scada'`, `observations`, `scored_observations`, `sensors`, `thresholds`, `counts` dan `series[]` berisi `timestamp`, `isolation_score`, `isolation_alert`, `robust_score`, `robust_alert`, `estimated_leakage_m3h`, serta `limitations`. Output Model A baseline, Model B skor anomali; **bukan probabilitas leak**.

**Batas keamanan:** tidak ada login, TLS, rate limit, verifikasi tipe konten kuat, persistent upload storage, atau audit logging formal; hanya bind ke `127.0.0.1`. `joblib.load` tidak aman bagi berkas tak terpercaya. `/favicon.ico` 404 merupakan kosmetik. Tidak ada command pompa/katup.

**Bukti:** [`backend/app.py`](../../backend/app.py), [`frontend/app.js`](../../frontend/app.js), [`frontend/index.html`](../../frontend/index.html), [`backend/requirements.txt`](../../backend/requirements.txt).
