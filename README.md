# Catatan Saldo

Aplikasi pencatatan modal murni, transfer/beli saldo, fee (profit) terpisah, dan pengeluaran harian berbasis **Capacitor v6 (Android)** dengan arsitektur *single-file* (`www/index.html`) dan build otomatis via **GitHub Actions**.

## Fitur Utama

* **Beranda & Shift Harian (Cut-off 04:00 WIB)**
  * Ringkasan Sisa Modal Murni, Fee Hari Ini, dan Pengeluaran Laci Hari Ini.
  * Daftar aktivitas terakhir (bersih dari log penyesuaian saldo).
* **Modal Transfer / Beli Saldo (Cepat & Ringkas)**
  * **Nominal & Fee 1 baris (2 kolom):** Lebih pendek dan tidak terpotong saat keyboard aktif.
  * **Chip nominal aditif:** `+20k`, `+25k`, `+35k`, `+50k` (menambah terus) + tombol hapus (`×`) di dalam input.
  * **Fee otomatis berdasarkan tier nominal** (tetap bisa diedit manual):
    * `< Rp30.000` → `Rp2.000`
    * `Rp30.000 – Rp49.999` → `Rp3.000`
    * `Rp50.000 – Rp99.999` → `Rp4.000`
    * `Rp100.000 – Rp199.999` → `Rp5.000`
    * `Rp200.000 – Rp499.999` → `Rp7.000`
    * `≥ Rp500.000` → `Rp10.000`
  * **Toggle Biaya TF:** `Gratis` / `+Rp2.500`.
  * **Chip Platform cepat:** `DANA`, `SeaBank`, `GoPay` (atau ketik manual).
  * **Ringkasan otomatis:** Menampilkan *Modal Berkurang*, *Fee*, dan *Total Bayar Pembeli*.
* **Pengeluaran Laci**
  * Tidak memotong modal murni.
  * Dilengkapi *preset* nama pengeluaran yang bisa disimpan dan dihapus.
* **Dompet & Riwayat Rekap Harian**
  * Tambah Saldo / Setel Ulang dicatat sebagai `type: 'adjust'` agar rekap hari kemarin tidak ikut bergeser.
  * **Perubahan Modal** menghitung selisih bersih (`r.adj - r.modalCut`).
  * **Salin Ringkasan Rekap** mengambil `Sisa Modal Murni` sesuai modal akhir shift tersebut.
* **Pengaturan & Native Bridge Android**
  * **Keamanan (`AndroidBiometric`):** Kunci aplikasi menggunakan `BiometricPrompt` Android + tombol *Test Sidik Jari*.
  * **Cadangan Data (`AndroidFile`):** Export & Restore JSON langsung ke folder publik `Download`.
  * **Bersihkan Cache (`AndroidCache`):** Membersihkan cache native & WebView tanpa menghapus data transaksi.
  * **Tema:** Mode Gelap & Mode Terang.

## Build APK Otomatis (GitHub Actions)

Setiap `push` ke branch `main` akan menjalankan workflow `.github/workflows/build.yml` untuk mengompilasi APK dan memperbarui **1 file release** pada tag `latest` secara otomatis.

## Info Aplikasi

* **Package ID:** `com.abdroxzi.catatansaldo`
* **Versi:** `v1.2`
* **Developer:** Abdroxzi © 2026 Hak cipta
