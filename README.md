VIDEO PRESENTASI DAN LIVE EDIT SILANG : https://youtu.be/wMtyDLHX7WU

# KASIR-WALIKOTA
TUGAS MEMENUHI UAS MATA KULIAH ALGORITMA DAN PEMOGRAMAN 

ANGGOTA KELOMPOK 2:

266250065	/ MUHAMMAD FATIR RAMADHAN / BAGIAN STRUK DAN MENU UTAMA

266250070	/ DZAKWAN JAYA AQLI / BAGIAN VOUCHER

266250072	/ MOHAMMAD ISHAQ RAMADHAN / BAGIAN PENERIMA PESANAN

266250086	/ BINTANG RIZKIANSYAH BAGIAN DISKON DAN PENERUS VOUCHER


### Deskripsi
Program ini merupakan sistem kasir sederhana berbasis terminal yang dibuat menggunakan Python. Program digunakan untuk mencatat pesanan pelanggan, memeriksa stok menu, menghitung diskon dan pajak sesuai aturan Kelompok 2, mencetak struk, serta menyimpan transaksi ke file laporan.

### Daftar Menu
| Kode | Nama Menu | Kategori | Harga | Stok Awal |
|---|---|---|---:|---:|
| 1 | Kopi Susu Gula Aren | Minuman Dingin | Rp15.000 | 10 |
| 2 | Es Teh Tarik | Minuman Dingin | Rp12.000 | 8 |
| 3 | Pisang Epe Cokelat Keju | Makanan | Rp18.000 | 5 |
| 4 | Jalangkote (isi 3) | Makanan | Rp10.000 | 12 |

### Aturan Khusus Kelompok 2
1. **Diskon khusus:** potongan Rp8.000 apabila total pesanan mencapai minimal 4 porsi.
2. **Voucher:** kode harus terdiri dari tepat 8 karakter, diawali 3 huruf terakhir nama pelanggan dalam huruf kapital, dan diakhiri 2 angka yang selisihnya sama dengan digit terakhir NIM ketua kelompok. Voucher yang valid mendapat potongan Rp5.000.
3. **Pajak PB1:** sebesar 5% dari subtotal setelah diskon. Pajak gratis apabila pelanggan memesan minimal 2 porsi Pisang Epe Cokelat Keju.

### Pembagian Tugas Fungsi
Pembagian berikut mengikuti fungsi utama yang digunakan dalam program:

| Anggota | Tanggung Jawab | Fungsi |
|---|---|---|
| Anggota 1 — ishak | Menampilkan menu, menerima pesanan, memeriksa ketersediaan stok, dan memperbarui stok setelah pesanan dikonfirmasi. | `ishak_pesanan()` |
| Anggota 2 — Bintang | Menghitung diskon khusus, potongan voucher, pajak PB1, dan total pembayaran. | `bintang_diskon_biaya()` |
| Anggota 3 — dzakwan | Memeriksa keabsahan kode voucher dan mengembalikan nilai `True` atau `False`. | `dzakwan_cek_voucher()` |
| Anggota 4 — fatir | Mencetak struk, menyimpan transaksi, dan membaca laporan saat kasir ditutup. | `fatir_struk()`, `fatir_tutup_kasir()` |

> Nama panggilan pada tabel mengikuti awalan fungsi di kode program. Sesuaikan apabila pembagian anggota atau nama fungsi berubah.

### Cara Menjalankan Program
1. Pastikan Python 3 sudah terpasang.
2. Buka terminal pada folder yang berisi file program.
3. Jalankan perintah berikut:

   ```bash
   python3 TugasAkhir_Kelompok2_WarkopWalikota.py
   ```

   Jika nama file program berbeda, sesuaikan nama file pada perintah tersebut.

Program tidak memerlukan library eksternal.

### Alur Penggunaan
1. Jalankan program dan pilih menu transaksi pelanggan.
2. Masukkan nama pelanggan.
3. Pilih menu dan jumlah porsi, lalu konfirmasi pesanan.
4. Masukkan kode voucher apabila memilikinya. Tekan Enter jika tidak menggunakan voucher.
5. Program menghitung diskon, pajak, dan total pembayaran, kemudian menampilkan struk.
6. Transaksi disimpan ke file `laporan_warkop_walikota.txt`.
7. Pilih **TUTUP KASIR** untuk membaca laporan dan menampilkan total pendapatan.

### File Laporan
File `laporan_warkop_walikota.txt` digunakan untuk menyimpan riwayat transaksi. Program menambahkan transaksi baru ke akhir file agar catatan transaksi sebelumnya tidak langsung tertimpa.

### Batasan Teknis
Program mengikuti batasan sintaks pada instruksi tugas, yaitu tidak menggunakan:
- `import` atau library/modul eksternal;
- dictionary, set, dan list comprehension;
- `lambda` dan `try-except`;
- class atau konsep OOP.

Program menggunakan konsep dasar Python seperti variabel, tipe data primitif, list paralel, manipulasi string, percabangan, perulangan, fungsi `def`, dan `open()`.



