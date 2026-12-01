# Metodologi, Eksperimen, dan Evaluasi (ID)

## Pertanyaan penelitian

1. Dapatkah sensor SCADA saat ini dan riwayatnya memperkirakan **total debit kebocoran simulasi**, dan apakah model generalisasi 2018→2019?
2. Seberapa dekat episode perubahan sensor yang tidak lazim dengan onset kebocoran resmi, dan apakah hasilnya lebih tinggi daripada *chance alignment*?

## Audit & pencegahan leakage

Sumber: 10 CSV asli BattLeDIM, 105.120 timestep lima-menit/tahun; target A adalah **jumlah** seluruh `Leakages.csv` pada timestamp yang sama, bukan label positif/negatif biner. YAML resmi menyatakan 33 kejadian dan hanya dipakai untuk evaluasi B. Tidak ada `Leakages.csv` atau metadata event yang dimasukkan sebagai fitur. Terdapat leak sejak 2018 dan bocor tumpang tindih; split temporal tidak menjadikan data train normal/leak-free.

## Model A — regression nowcasting

- Fitur kandidat: `base` = 37 sensor same-time; `temporal` = 37 current, 37 × lag 1/12/288, 37 rerata satu jam sebelumnya, empat fitur kalender = 189. Buang 288 baris awal masing-masing tahun, tersisa 104.832/tahun.
- CV: tiga expanding windows 2018 dengan jeda 288 baris, kandidat `DummyRegressor(mean)`, Ridge current/temporal (`alpha=1000`), HistGradientBoosting current/temporal (`max_iter=180`, learning rate 0,05; max leaf 17; max depth 5; min leaf 150; L2 15).
- Pilih *mean CV MAE* terkecil **hanya** dari 2018: mean baseline **8,062**, HGB temporal 8,861, HGB current 9,822, Ridge current 13,612, Ridge temporal 13,971.
- Refit pada 2018 penuh; 2019 eksploratif MAE 49,335; R² −2,396. Target rerata 2018 25,524 vs 2019 74,651 m³/h (full-year), perbandingan bergeser ≈2,925×. Pilihan CV 2018 tidak diseleksi ulang menggunakan 2019.
- Tidak ada train neural network/learning curves pada model terpilih; confusion matrix/per-class **tidak relevan** untuk target regresi.

## Model B — anomaly scores

- Raw: 37 sensor yang sama. Fitur: 37 delta 5 menit + 37 deviasi terhadap rolling mean **12 pengamatan sebelumnya**, buang 12 baris pertama per tahun.
- Fit Jan–Jun 2018: 52.116 baris. Kalibrasi Jul–Des 2018: 52.992 baris, threshold quantile 0,99. Evaluasi 2019: 105.108 baris (perhitungan eksploratif).
- Robust baseline: `max(abs((feature−median)/(max(1.4826 × MAD, 1e−6))))`. Threshold 120000.00000000455; besaran sangat besar karena sejumlah fitur skala MAD nyaris nol; **jangan** menafsirkannya sebagai probabilitas.
- Isolation Forest: `SimpleImputer(median)`, `StandardScaler`, `IsolationForest(n_estimators=150,max_samples=2048,contamination='auto',random_state=42,n_jobs=-1)`. Skor `-decision_function`, threshold 0,12105465213349516.
- Alert point digabung per episode jika pemisah antar-alert ≤6 jam. Satu episode hanya boleh dicocokkan sekali dengan satu onset antara waktu start dan +24 jam.
- Hasil: robust 18/19 match, 581 episode unmatched; IF 19/19, 474 unmatched. Median delay berturut-turut 7,625 dan 9,5 jam. Episode tak cocok **bukan** false positive terverifikasi sebab leak lama dapat tetap aktif.
- Kontrol: 200 pergeseran circular whole-day dari alarm 2019, frekuensi alarm dipertahankan tetapi waktu onset diacak. Observasi robust 18, null mean 18,57, p≈0,945; IF observasi 19, null mean 17,215, p≈0,139. Tidak cukup bukti superioritas statistik dari eksperimen ini; periodisitas juga membatasi kontrol.

## Standar pembacaan hasil

Ini *exploratory reused evaluation*, bukan final blind test, karena 2019 sudah diperiksa pada V1–V6. 19/19 bukan accuracy, recall deteksi sebenarnya, atau atribusi kausal. Perbaikan harus dirancang pra-registrasi dengan **jaringan atau periode baru**, beban alarm dan definisi klaim jelas, tanpa mengubah ambang demi 2019.

## Artefak yang langsung mendukung

- [`model_a_summary.json`](../../reports/model_a_summary.json) dan [`model_a_2018_model_selection.csv`](../../reports/model_a_2018_model_selection.csv)
- [`event_matching_summary.csv`](../../reports/event_matching_summary.csv), [`chance_alignment_control_summary.csv`](../../reports/chance_alignment_control_summary.csv)
- [`research_verdict.json`](../../reports/research_verdict.json), [`final_manifest.json`](../../reports/final_manifest.json)
- [`notebook final`](../../notebooks/Day46_WaterNetwork_FINAL_Research.ipynb)
