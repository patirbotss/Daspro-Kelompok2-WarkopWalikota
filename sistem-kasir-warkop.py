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
                                                        
                                                        
