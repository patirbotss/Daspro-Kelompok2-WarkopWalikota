#SISTEM KASIR UNTUK WARKOP WALIKOTA

#KELOMPOK 2
#MUHAMMAD FATIR RAMADHAN
#DZAKWAN JAYA AQLI
#MOHAMMAD ISHAQ RAMADHAN
#BINTANG RIZKIANSYAH

kode = [1, 2, 3, 4]
menu = ["Kopi Susu Gula Aren", "Es Teh Tarik", "Pisang Epe Cokelat Keju", "Jalangkote (isi 3)"]
kategori = ["Minuman Dingin", "Minuman Dingin", "Makanan", "Makanan"]
harga = [15000, 12000, 18000, 10000]
stok = [10, 8, 5, 12]

def garis():
  print("-------------------------------------------------------------------------------------")


#BAGIAN 266250072	/ Mohammad Ishaq Ramadhan
def pesanan(ishak_kode, ishak_menu, ishak_kategori, ishak_harga, ishak_stok):
  pesanan = [0,0,0,0]
  ishak_selesai = False

  while ishak_selesai == False:
      garis()
      print("MENUNYA")
      garis()
      for ishak_i in range(4):
          print(f"{ishak_i + 1}. {ishak_menu[ishak_i]:<35} | {ishak_kategori[ishak_i]:<25} | {ishak_harga[ishak_i]:<10} | {ishak_stok[ishak_i]:<10}")
          garis() 
      print("0. Order selesai")
      ishak_pilihan = input("pilih berdasarkan angka (1/2/3/4/0) : ")

      if not ishak_pilihan.isdigit():
          bersih()
          print("tidak valid, Input harus angka!")
      else:
          ishak_kode = int(ishak_pilihan)

          if ishak_kode == 0:
              ishak_selesai = True
          elif ishak_kode > 4:
              print("Tidak tersedia")
          else:
              ishak_index = ishak_kode - 1
              ishak_porsi = input("Jumlah Porsi : ").strip()

              if not ishak_porsi.isdigit():
                  print("tidak valid, Input harus angka!")
              else:
                  ishak_porsi_int = int(ishak_porsi)

                  if ishak_porsi_int <= 0:
                      print("Porsi harus lebih dari nol")
                  else:
                      ishak_sisa_stok = ishak_stok[ishak_index] - pesanan[ishak_index]

                      if ishak_porsi_int > ishak_sisa_stok:
                          print("Stok tidak cukup, yang tersedia hanya" + str(ishak_sisa_stok))
                      else:
                          pesanan[ishak_index] = pesanan[ishak_index] + ishak_porsi_int
                          print("Pesanan ditambahkan")

  ishak_total_porsi = 0
  for ishak_i in range(4):
      ishak_total_porsi = ishak_total_porsi + pesanan[ishak_index]

  if ishak_total_porsi == 0:
      print("Belum ada menu yang di pesan...")
      return pesanan

  ishak_konfirmasi = input("Konfirmasi pesanan? (y/t)? : ").strip().lower()

  if ishak_konfirmasi == "y":
      for ishak_i in range(4):
          ishak_stok[ishak_i] = ishak_stok[ishak_i] - pesanan[ishak_i]
      print("Pesanan telah dikonfirmasi, Silahkan menunggu")
  else:
      for ishak_i in range(4):
          pesanan = 0
      print("Pesanan dibatalkan.")

  return pesanan


#BAGIAN 266250086 / BINTANG RIZKIANSYAH
#MENENTUKAN DISKON DARI TOTAL PORSI, VALIDITAS VOUCHER DAN PENENTUAN PAJAK 
def bintang_diskon_biaya(bintang_subtotal, bintang_total_porsi, bintang_pisang_epe, bintang_voucher_valid):
    if bintang_total_porsi >=4: 
        bintang_diskon_khusus = 8000
    else:
        bintang_diskon_khusus = 0

    if bintang_voucher_valid == True:
        bintang_diskon_voucher = 5000
    else:
        bintang_diskon_voucher = 0

    bintang_subtotal_setelah_diskon = bintang_subtotal - bintang_diskon_khusus

    if bintang_pisang_epe >= 2:
        bintang_pajak_pb1 = 0
    else:
        bintang_pajak_pb1 = bintang_subtotal_setelah_diskon * 5 // 100

    bintang_total_bayar = bintang_subtotal_setelah_diskon + bintang_pajak_pb1 - bintang_diskon_voucher
  
    return [bintang_diskon_khusus, bintang_diskon_voucher, [bintang_subtotal_setelah_diskon], [bintang_pajak_pb1, bintang_total_bayar]]


#BAGIAN 266250070	/ Dzakwan Jaya Aqli
#PENGECEKAN VOUCHER PELANGGAN BERDASARKAN 8 KARAKTER, 3 NAMA AKHIR DARI PELANGGAN, 3 KARAKTER ACAK, 2 SELISIH DARI NOMOR NIM AKHIR KETUA KELOMPOK
def dzakwan_cek_voucher(dzakwan_kode_voucher, dzakwan_nama_pelanggan, dzakwan_digit_akhir_nim):
    if len(dzakwan_kode_voucher) != 8:
        return False

    dzakwan_tiga_huruf_nama = dzakwan_nama_pelanggan[-3:].upper()
    dzakwan_tiga_huruf_voucher = dzakwan_kode_voucher[:3]
    dzakwan_dua_angka_voucher = dzakwan_kode_voucher[-2:]

    if len(dzakwan_tiga_huruf_nama) != 3 or not dzakwan_tiga_huruf_nama.isalpha():
        return False

    if dzakwan_tiga_huruf_voucher != dzakwan_tiga_huruf_nama:
        return False

    if not dzakwan_tiga_huruf_voucher.isalpha() or not dzakwan_tiga_huruf_voucher.isupper():
        return False

    if not dzakwan_dua_angka_voucher.isdigit():
        return False
    
    dzakwan_angka_pertama = int(dzakwan_dua_angka_voucher[0])
    dzakwan_angka_kedua = int(dzakwan_dua_angka_voucher[1])

    if dzakwan_angka_pertama >= dzakwan_angka_kedua:
        dzakwan_selisih_angka = dzakwan_angka_pertama - dzakwan_angka_kedua
    else:
        dzakwan_selisih_angka = dzakwan_angka_kedua - dzakwan_angka_pertama

    if dzakwan_selisih_angka == dzakwan_digit_akhir_nim:
          return True
      else:
          return False



#BAGIAN 266250065 /	MUHAMMAD FATIR RAMADHAN
#BAGIAN STRUK, MENGAMBIL SEMUA VARIABEL DAN DI SATUKAN DALAM BENTUK FOR DAN PRINT
def fatir_struk(fatir_nama_pelanggan, fatir_pesanan, fatir_nama_menu, fatir_harga_menu, fatir_subtotal, fatir_diskon_khusus, fatir_diskon_voucher, fatir_subtotal_setelah_diskon, fatir_pajak, fatir_total_bayar):

    garis()
    print(f"Nama : {fatir_nama_pelanggan}")

    for fatir_i in range(4):
        if fatir_pesanan[fatir_i] > 0:
            fatir_total_item = fatir_pesanan[fatir_i] * fatir_harga_menu[fatir_i]
            print(f"{fatir_nama_menu[fatir_i]} x {fatir_pesanan[fatir_i]} = Rp {fatir_total_item}")
    garis()
    print(f"Subtotal : Rp {fatir_subtotal}")
    print(f"Diskon khusus : Rp {fatir_diskon_khusus}")
    print(f"Subtotal setelah diskon khusus : Rp {fatir_subtotal_setelah_diskon}")
    print(f"Voucher Rp {fatir_diskon_voucher}")
    print(f"Pajak : Rp {fatir_pajak}")
    print(f"Total Bayar : Rp {fatir_total_bayar}")
    garis()

    with open("Laporan_warkop_walikota.txt", "a", encoding="utf-8") as fatir_file_laporan:
        fatir_file_laporan.write(f"=============\n")
        fatir_file_laporan.write(f"Pelanggan = {fatir_nama_pelanggan}\n")

        for fatir_i in range(4):
            if fatir_pesanan[fatir_i] > 0:
                fatir_total_item = fatir_pesanan[fatir_i] * fatir_harga_menu[fatir_i]
                fatir_file_laporan.write(
                    f"{fatir_nama_menu[fatir_i]} x {fatir_pesanan[fatir_i]} = {fatir_total_item}\n"
                )
        fatir_file_laporan.write(f"SUBTOTAL = {fatir_subtotal}\n")
        fatir_file_laporan.write(f"DISKON KHUSUS = {fatir_diskon_khusus}")
        fatir_file_laporan.write(f"SUBTOTAL SETELAH DISKON = {fatir_subtotal_setelah_diskon}")
        fatir_file_laporan.write(f"VOUCHER = {fatir_diskon_voucher}\n")
        fatir_file_laporan.write(f"PB1 = {fatir_pajak}\n")
        fatir_file_laporan.write(f"TOTAL={fatir_total_bayar}\n")
        fatir_file_laporan.write(f"==============")
        fatir_file_laporan.write(f" \n")



# BAGIAN 266250065 / MUHAMMAD FATIR RAMADHAN
# MENU UTAMA BERTUJUAN AGAR SEMUA PROGRAM BISA BERJALAN SECARA LINEAR
def fatir_tutup_kasir():
    fatir_total_pendapatan = 0
    fatir_file_laporan = open("Laporan_warkop_walikota.txt", "r")

    for fatir_baris in fatir_file_laporan:
        if fatir_baris.startswith("TOTAL="):
            fatir_nominal = fatir_baris[6:].strip()
            if fatir_nominal.isdigit():
                fatir_total_pendapatan = fatir_total_pendapatan + int(fatir_nominal)

    fatir_file_laporan.close()
    print("Kasir di tutup")
    print(f"Total Pendapatan : Rp {fatir_total_pendapatan:,.0f}")


with open("Laporan_warkop_walikota.txt", "a") as file_awal:
    file_awal.close()

garis()
print("SISTEM KASIR WARKOP WALIKOTA - KELOMPOK 2")
garis()

nim_ketua = input("masukkan angka NIM terakhir ketua (0-9) : ").strip()
while len(nim_ketua) !=1 or not nim_ketua.isdigit():
    print("masukkan tepat satu angka dari 0 sampai 9.")
    nim_ketua = input("masukkan angka NIM terakhir ketua (0-9) : ").strip()
digit_nim_ketua = int(nim_ketua)

main_menu = True
while main_menu == True:
    print("MENU KASIR")
    print("1. Transaksi pelanggan")
    print("2. Tutup kasir")
    user = input("Pilih menu kasir : ").strip()

    if user == "1":
        nama_pelanggan = input("Nama pelanggan : ").strip()
        while nama_pelanggan == "":
            print("Nama pelanggan tidak boleh kosong!")
            nama_pelanggan = input("Nama pelanggan : ").strip()

        pesanan = ishak_pesanan(kode, menu, kategori, harga, stok)

        subtotal = 0
        total_porsi = 0
        jumlah_pisang_epe = pesanan[2]

        for i in range(4):
            subtotal = subtotal + pesanan[i] * harga[i]
            total_porsi = total_porsi + pesanan[i]

        if total_porsi == 0:
            print("Transaksi tidak dibuat karena tidak ada pesanan yang dikonfirmasi")

        else:
            kode_voucher = input("Masukkan kode voucher(Tekan ENTER jika tidak ada) : ")
            voucher_valid = False

            if kode_voucher != "":
                voucher_valid = dzakwan_cek_voucher(kode_voucher, nama_pelanggan, digit_nim_ketua)
                if voucher_valid == True:
                    print("Voucher Valid. selamat dapat potongan Rp 5.000!")
                else:
                    print("Voucher tidak valid.")
                
            hasil_biaya = bintang_diskon_biaya(subtotal, total_porsi, jumlah_pisang_epe, voucher_valid)
            print(hasil_biaya)
            diskon_khusus = hasil_biaya[0]
            diskon_voucher = hasil_biaya[1]
            subtotal_setelah_diskon = hasil_biaya[2]
            pajak_pb1 = hasil_biaya[3]
            total_bayar = hasil_biaya[4]

            fatir_struk(nama_pelanggan, pesanan, menu, harga, subtotal, diskon_khusus, diskon_voucher, subtotal_setelah_diskon, pajak_pb1, total_bayar)

    elif user == "2":
        fatir_tutup_kasir()
        main_menu = False
    else:
        print("Pilihan tidak tersedia. Masukkan 1 atau 2. ")

print("Program selesai")
                                                        
                                                        
