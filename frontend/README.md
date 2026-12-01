# Frontend — Historical Research Replay

Halaman static **HTML/CSS/JavaScript** tanpa npm/build tool: [`index.html`](index.html), [`styles.css`](styles.css), [`app.js`](app.js). FastAPI menyajikannya dari `/` dan `/static/*`; bukan SPA router. Sidebar `#dashboard`, `#replay`, `#method` memakai **hash anchors** ke section, sehingga layar tetap mirip saat menu dipilih.

**Alur pengguna:** buka `http://127.0.0.1:8000/`, pastikan indikator model verified, pilih tiga CSV `SCADA_Flows`, `SCADA_Levels`, `SCADA_Pressures` dari **tahun sama**. Input **Start row** dan **Readings** (default 0/288; minimal 13 maksimum 1200), klik **Run checkpoint inference**. JavaScript mengirim `FormData` ke `POST /api/analyze`. Saat berhasil, status, mini-metrics, SVG skor IF, threshold dan tabel 60 baris terakhir diisi dari JSON; metadata headline (37 sensors/MAE/19-onsets/p) bersifat **statis hasil riset**, bukan hasil inference yang baru.

**Kesalahan/UI:** tidak memilih ketiga file → pesan; backend 422 → ditampilkan pada status; health offline → status API offline. `Choose File` menggunakan native browser selector. `GET /favicon.ico` 404 bersifat kosmetik. UI tidak mempunyai autentikasi, offline mode atau konfigurasi layanan; tampilan layar sudah ada dari tangkapan lokal, tetapi **sukses post CSV asli belum diaudit**.

**Keamanan:** browser mengirim CSV ke server localhost aktif, bukan ke server publik. Jangan mengubah host ke internet tanpa hardening. Dokumen utama: [Architecture](../docs/id/architecture.md), [API/deployment](../docs/id/deployment.md).
