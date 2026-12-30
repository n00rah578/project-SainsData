# DestinaWise — Sistem Rekomendasi Tempat Wisata di 5 Kota Besar Indonesia

> **Status Proyek:** 🚧 *Work in Progress (WIP)* — Data bersih, backend inti (tanpa ML), suite pengujian backend, dan tampilan awal Streamlit sudah dapat dijalankan secara lokal. Ekspor model SVD (`model.pkl`), peta interaktif Folium, serta integrasi beberapa halaman tab masih dalam tahap penyelesaian.

Aplikasi web berbasis **Streamlit** untuk menjelajahi rekomendasi tempat wisata di 5 kota besar Indonesia (**Yogyakarta, Bandung, Jakarta, Semarang, dan Surabaya**) lengkap dengan filter harga/rating/kota/kategori, informasi demografi pengunjung berdasarkan kelompok usia, analitik destinasi, dan fitur impor dataset CSV.

---

## Status Pengerjaan Saat Ini

| Modul | Status | Keterangan |
| :--- | :--- | :--- |
| **Data Preprocessing (`output/`)** | ✅ Selesai | `places_with_demographics.csv` (437 × 16) & `rating_clean.csv` (9.921 × 3) |
| **Backend (`projectPSD/backend/`)** | ✅ Selesai | Loader CSV ber-cache, *schema adapter*, validator CSV, *overwrite/upsert* CSV, filter/search (*fallback* non-SVD), analitik, & *bookmark* |
| **Pengujian Backend (`tests/test_backend.py`)** | ✅ Lolos (7/7) | Seluruh unit test modul backend lulus terhadap dataset asli |
| **Frontend (`projectPSD/`)** | 🟡 Berjalan | Halaman *Explore*, *Detail*, dan UI *Unggah CSV* sudah rapi; masih perlu penyesuaian kecil untuk data asli |
| **Integrasi Upload CSV & Tab Lain** | 🟡 Proses | Backend sudah siap, namun tombol impor di `upload_csv_view.py` dan tab *Highest Rated*, *Travel Insights*, & *Saved Places* belum disambungkan di UI |
| **Model SVD (`model.pkl`)** | ⏳ Menunggu | Evaluasi di `MachineLearning.ipynb` sudah jalan; sel ekspor `pickle.dump` ke `projectPSD/models/model.pkl` belum ditambahkan |
| **Peta Interaktif (Folium)** | ⏳ Menunggu | Halaman detail masih memakai *placeholder* koordinat + tautan Google Maps |

---

## Struktur Folder

```text
project-SainsData/
├── dataSETFIKS/                        # Data mentah asli (tidak diubah oleh aplikasi)
│   ├── tourism_with_id.csv             # 437 destinasi × 13 kolom
│   ├── tourism_rating.csv              # 10.000 baris rating × 3 kolom
│   └── user.csv                        # 300 pengguna (usia 18–40 tahun)
├── notebooks/
│   ├── preprocessing_dan_demografi.ipynb
│   └── MachineLearning.ipynb           # Training & evaluasi model SVD
├── output/                             # Dataset bersih sumber utama aplikasi
│   ├── places_with_demographics.csv    # 437 destinasi × 16 kolom
│   └── rating_clean.csv                # 9.921 baris rating × 3 kolom
├── projectPSD/                         # Aplikasi Streamlit (jalankan perintah dari sini)
│   ├── .streamlit/config.toml
│   ├── assets/                         # Gambar & custom CSS
│   ├── backend/
│   │   ├── repositories/               # destination_repo.py & model_repo.py
│   │   ├── schemas/                    # destination.py (kontrak & adapter kolom CSV → UI)
│   │   ├── services/                   # recommendation, csv_ingestion, analytics, bookmark
│   │   └── validators/                 # csv_validator.py
│   ├── components/                     # Komponen UI (navbar, footer, filter_bar, card)
│   ├── config/                         # constants.py & paths.py
│   ├── data/                           # mock_data.py (fallback & template CSV)
│   ├── models/                         # (Tempat meletakkan model.pkl nanti)
│   ├── tests/
│   │   └── test_backend.py             # Skrip uji 7 kelompok fungsi backend
│   ├── utils/                          # formatters.py & filters.py
│   ├── views/                          # explore_view, detail_view, upload_csv_view
│   ├── app.py                          # Entry point Streamlit
│   └── state.py                        # Manajemen st.session_state
└── README.md
```

---

## Cara Menjalankan secara Lokal

### 1. Clone repositori

```bash
git clone https://github.com/n00rah578/project-SainsData
```

### 2. Install dependensi inti

Library yang dibutuhkan untuk menjalankan aplikasi dan pengujian backend saat ini:

```bash
pip install streamlit pandas numpy
```

### 3. Masuk ke folder `projectPSD`

Penting agar konfigurasi `.streamlit/config.toml` serta seluruh *import* modul dan path relatif (`../output/`) terbaca dengan benar:

```bash
cd projectPSD
```

### 4. Jalankan pengujian backend (opsional)

```bash
python tests/test_backend.py
```

Output yang diharapkan di akhir:
```text
[OK] 1/7 config/paths.py & repositories/
[OK] 2/7 backend/schemas/destination.py
[OK] 3/7 backend/validators/csv_validator.py
[OK] 4/7 backend/services/csv_ingestion_service.py
[OK] 5/7 backend/services/recommendation_service.py & utils/filters.py
[OK] 6/7 backend/services/analytics_service.py
[OK] 7/7 backend/services/bookmark_service.py

=== SEMUA 7 KELOMPOK UJI BACKEND LOLOS ===
```

*(Peringatan `WARNING streamlit.runtime.caching.cache_data_api: No runtime found...` adalah hal normal saat skrip dijalankan via `python` di luar server Streamlit.)*

### 5. Jalankan aplikasi Streamlit

```bash
streamlit run app.py
```

Aplikasi akan terbuka otomatis di browser (biasanya di `http://localhost:8501`).

---

## Ringkasan Dataset & Evaluasi Model

- **Jumlah destinasi:** 437 tempat wisata (`rating` tempat: `3.4 – 5.0`, rata-rata `4.44`).
- **Sebaran 5 kota:** Yogyakarta (126), Bandung (124), Jakarta (84), Semarang (57), Surabaya (46).
- **Sebaran 6 kategori:** Taman Hiburan (135), Budaya (117), Cagar Alam (106), Bahari (47), Tempat Ibadah (17), Pusat Perbelanjaan (15).
- **Harga tiket gratis (`Price = 0`):** 137 destinasi (`31,4%`).
- **Durasi kunjungan (`Time_Minutes`):** 232 baris kosong pada data mentah (`53,1%`) telah diisi median `60` menit.
- **Data rating & demografi:** 9.921 baris interaksi bersih dari 300 pengguna (rentang usia **18–40 tahun**: `Remaja (18-22)`, `Muda (23-30)`, `Tua (31-40)`). Rentang responden per tempat: 12–39 (median 22).
- **Evaluasi model SVD (`notebooks/MachineLearning.ipynb`):** Split 80:20 (`random_state=42`; 7.936 train / 1.985 test) menghasilkan model sementara terbaik `baseline` dengan **RMSE `1.4460`** dan **MAE `1.2468`**.

### Skenario *Edge Case* yang Bisa Dicoba

- **Filter kosong (3 kombinasi Kota × Kategori):**
  - `Bandung` + `Bahari`
  - `Semarang` + `Pusat Perbelanjaan`
  - `Yogyakarta` + `Tempat Ibadah`
- **Anggaran Rp0:** `137` destinasi gratis tersedia via `max_price=0` di backend.

---

## Tim Pengembang (Kelompok 1 — IF-3)

| Peran | Nama | Fokus Utama |
| :--- | :--- | :--- |
| **Data Engineer** | Nindya Dzirah Awdyren | Pembersihan dataset, segmentasi demografi usia, & EDA |
| **ML Engineer** | Leatry Zhalsabila Putri | Training, evaluasi (RMSE/MAE), & ekspor `model.pkl` (SVD) |
| **Backend & Integration Developer** | Nafhan Zahrah Apriawan | Data/model loader, validator, ingestion CSV, logika filter & integrasi |
| **Frontend & GIS/Map Developer** | Muhammad Shahril Ramdan | Antarmuka Streamlit & peta interaktif Folium |
| **UI/UX & Tester** | Ihsan Rizky Muharrom | Desain antarmuka, *user journey*, & *black-box testing* |
| **Technical Writer** | Fawwaz Ash Shiddiq | Dokumentasi, laporan, materi presentasi, & alur demo |

---
