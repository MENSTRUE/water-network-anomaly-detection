# Scripts — Windows Local Launcher

Skrip nyata: [`Run_Day46_Web.ps1`](Run_Day46_Web.ps1). Dari root: `powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\Run_Day46_Web.ps1`. Ia mencari `.venv\Scripts\python.exe`; jika tidak ada, membuat venv dan memasang `backend/requirements.txt`. Setelah itu menjalankan `pytest -q tests`, memuat ketiga model setelah checksum check dan menjalankan `uvicorn app:app --app-dir backend --host 127.0.0.1 --port 8000`.

**Perhatian:** bila `.venv` sudah ada tetapi dependencies kurang, skrip **tidak** otomatis install ulang; jalankan `.\.venv\Scripts\python.exe -m pip install -r backend
equirements.txt`. Script bukan installer production dan tidak punya auth/TLS, supervisor proses atau rollback. Tidak mengunduh dataset/model; tiga checkpoint sudah tracked Git. Periksa PowerShell output dan health body `status=ready`. [Deployment](../docs/id/deployment.md), [Recovery](../docs/id/recovery.md).
