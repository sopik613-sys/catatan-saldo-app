# Catatan Saldo

Aplikasi pencatatan **modal murni**, **transfer/beli saldo**, **profit (fee) terpisah**, dan **pengeluaran harian** berbasis web (single-file HTML) yang dibungkus menjadi APK Android menggunakan **Capacitor**.

---

## ✨ Fitur Utama

### 1. Pencatatan Keuangan & Shift Harian
* **Sisa Modal Murni:** Memantau saldo modal secara real-time di tab **Beranda** dan **Dompet**.
* **Transfer / Beli Saldo:** Tata letak 2 kolom ringkas (**Nominal** & **Fee Otomatis**), tombol cepat nominal aditif (`+20k`, `+25k`, `+35k`, `+50k`), tombol hapus nominal (`×`), toggle biaya TF (**Gratis** / **+Rp2.500**), serta chip platform cepat (**DANA**, **SeaBank**, **GoPay**).
* **Tier Fee Otomatis:** Dihitung otomatis berdasarkan besaran nominal (`<30k = 2k`, `30–49k = 3k`, `50–99k = 4k`, `100–199k = 5k`, `200–499k = 7k`, `≥500k = 10k`) dengan opsi edit manual.
* **Pengeluaran Laci:** Dicatat terpisah dari modal murni, lengkap dengan **daftar preset cepat** yang bisa disimpan & dihapus.
* **Rekap Harian (Cut-off 04:00 WIB):** Riwayat shift otomatis per hari dengan rincian `Modal Awal`, `Modal Akhir`, `Total Transfer`, `Fee`, `Perubahan Modal`, dan `Pengeluaran Laci`. Tersedia fitur **salin ringkasan rekap**.

### 2. Performa & Tampilan
* **Optimal untuk WebView Android:** Render daftar tab **Aktivitas** secara bertahap (*lazy load* 30 item per halaman) dengan flag *dirty state*, animasi modal ringan (`popIn` tanpa `scale`), serta penyesuaian tinggi modal saat keyboard aktif (`68dvh`).
* **Tema Gelap & Terang:** Tersedia *switch* mode gelap/terang di tab **Saya**.
* **Aman (XSS-Safe):** Seluruh input pengguna disaring dengan `escapeHtml()` sebelum ditampilkan.

### 3. Integrasi Native Android (APK)
Project ini menyuntikkan jembatan `@JavascriptInterface` otomatis ke `MainActivity.java` saat proses build di GitHub Actions:
* **Native Biometric (`AndroidBiometric`):** Menggunakan `BiometricPrompt` bawaan Android untuk kunci aplikasi dengan sidik jari. Tersedia di menu **Keamanan** lengkap dengan tombol **Test Sidik Jari**.
* **Native File Export (`AndroidFile`):** Menyimpan file backup JSON langsung ke folder **Download** perangkat.
* **Native Cache Cleaner (`AndroidCache`):** Membaca ukuran dan membersihkan cache aplikasi Android tanpa menghapus data transaksi di `localStorage`.

### 4. Cadangan Data (Backup & Restore)
* **Export / Import JSON:** Simpan dan pulihkan saldo modal serta seluruh riwayat transaksi dengan mudah.
* **Reset Semua Data:** Mengosongkan data aplikasi jika diperlukan.

---

## 🛠️ Struktur Project

```text
catatan-saldo-app/
├── .github/
│   └── workflows/
│       └── build.yml      # Build APK otomatis + suntik Native Bridge
├── www/
│   └── index.html         # Aplikasi utama (HTML, CSS, JS dalam 1 file)
├── package.json           # Konfigurasi & dependency Capacitor
└── README.md
```

---

## 🚀 Cara Build APK (GitHub Actions)

Folder `android/` tidak disimpan di repositori, melainkan dibuat otomatis oleh **GitHub Actions** setiap kali ada `push` ke branch `main`:

1. Pastikan perubahan sudah ada di `www/index.html` atau `.github/workflows/build.yml`.
2. Push ke GitHub:
   ```bash
   git add .
   git commit -m "update: deskripsi perubahan"
   git push origin main
   ```
3. Tunggu proses workflow **Build & Release Debug APK** selesai di tab **Actions**.
4. Unduh file APK terbaru dari tab **Releases**.
5. Install langsung di HP dengan menimpa APK lama (*update*, jangan di-uninstall) agar data transaksi di `localStorage` tetap aman.

---

## 🔒 Penyimpanan Data

Seluruh data tersimpan **100% lokal di perangkat** menggunakan `localStorage`:
* `catatan_saldo_murni_v5` — Saldo modal, riwayat transaksi, dan pengaturan.
* `catatan_exp_presets_v1` — Daftar preset judul pengeluaran.

> **Catatan:** Fitur **Bersihkan Cache** tidak menghapus kedua key `localStorage` di atas.

---

**Versi:** v1.2  
**Developer:** Abdroxzi © 2026 Hak cipta
