# Project Probstat – Wi-Fi RSSI Indoor

Repository Kelompok IV untuk project mata kuliah Probabilitas dan Statistika (INF12107).

## Judul
**Analisis Kualitas Jaringan Wi-Fi Berdasarkan Kekuatan Sinyal (RSSI) pada Lingkungan Indoor Menggunakan Pendekatan Probabilitas dan Statistika**

## Dataset
Kami menggunakan UJIIndoorLoc. Dataset memiliki 520 kolom WAP dengan nilai RSSI; nilai `100` berarti access point tidak terdeteksi. Dataset tidak memiliki throughput, latency, atau packet loss, sehingga kesimpulan dibatasi pada karakteristik RSSI dan deteksi access point.

Sumber:
- [UCI UJIIndoorLoc](https://archive.ics.uci.edu/dataset/310/ujiindoorloc)
- [Kaggle UjiIndoorLoc](https://www.kaggle.com/datasets/giantuji/UjiIndoorLoc)

Dataset mentah tidak disertakan karena ukurannya besar. Unduh file dari sumber di atas dan tempatkan di `data/` jika ingin menjalankan notebook.

## Struktur Repository
- `notebooks/` – preprocessing dan analisis Python
- `reports/` – laporan project dan daftar kelompok
- `figures/` – grafik hasil EDA
- `tables/` – tabel hasil analisis
- `app/` – dashboard tambahan (opsional)
- `data/` – dataset lokal, tidak dilacak Git

## Menjalankan Notebook
```bash
pip install pandas numpy scipy matplotlib seaborn jupyter
jupyter notebook notebooks/
```

## Catatan
Aplikasi/dashboard bukan output wajib panduan dosen. Jika dibuat, dashboard berfungsi sebagai pelengkap visualisasi, bukan pengganti laporan dan notebook.
