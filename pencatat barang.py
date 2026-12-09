# Fungsi

def pil_outer():
    pilihan_outer = input(
        "opsi: Edit jumlah [E] / Tambah barang [T] / Hapus barang [H] / Keluar [X] "
    )
    pilihan_outer = pilihan_outer.upper()
    return pilihan_outer

def pil_inner():
    pilihan_inner = input(
        "jumlah barang : Tambah [T] / Kurang [K] / Keluar [X]"
    )
    pilihan_inner = pilihan_inner.upper()
    return pilihan_inner

def f_tbarang():
    # deklarasi awal variabel
    attemp_jum = 3
    attemp_har = 3
    jumlah = None
    harga = None

    # Validasi jika barang sudah ada
    id_barang = input("Masukan ID Baru : ")
    if id_barang in my_dict:
        print("barang sudah ada")
        return

    else :
        nama = input("masukan nama : ")

        # input jumlah
        while attemp_jum > 0:
            try:
                jumlah = int(input("Masukkan jumlah: "))
                break
            except ValueError:
                attemp_jum = attemp_jum - 1
                if attemp_jum == 0:
                    print("percobaan habis, silakan ulang dari awal")
                    return
                else :
                    print(f"input harus berupa angka! silakan coba lagi. percobaan tersisa : {attemp_jum}")
        if jumlah is None:
            return

        # input harga
        while attemp_har > 0:
            try:
                harga = int(input("Masukkan harga: "))
                break
            except ValueError:
                attemp_har = attemp_har - 1
                if attemp_har == 0:
                    print("percobaan habis, silakan ulang dari awal")
                    return
                else :
                    print(f"input harus berupa angka! silakan coba lagi. percobaan tersisa : {attemp_har}")
        if harga is None:
            return

        # memperbarui barang
        temp = {id_barang : {
            "nama" : nama,
            "jumlah" : jumlah,
            "harga" : harga
            }
        }
        my_dict.update(temp)
        print("telah ditambahkan : ")
        print(temp)

def f_hbarang():
    id_barang = input("Masukan ID Barang : ")

    # kasus ngga ketemu
    if id_barang not in my_dict:
        print("barang tidak ada")
        return

    #kasus ketemu
    else :
        print(f"Ketemu!, id {id_barang} telah dihapus")
        del my_dict[id_barang]
        return

# Dictionary sementara

my_dict = {
    "089686598018" : {
        "nama" : "Chitato Kecil Sapi Panggang",
        "jumlah" : 3,
        "harga" : 2000
    },

    "089686605037" : {
        "nama" : "Jetz Coklat",
        "jumlah" : 5,
        "harga" : 1500
    },

    "089686732009" : {"nama" : "Chitato Lite Rumput Laut",
        "jumlah" : 4,
        "harga" : 2000
    },

    "8888166994430" : {
        "nama" : "Walens Choco Soes",
        "jumlah" : 1,
        "harga" : 1500
    },

    "8994834003370" : {
        "nama" : "Tictac Crunchy Stick",
        "jumlah" : 2,
        "harga" : 1500
    },
}

# Main
pilihan_out = pil_outer()

while pilihan_out != "X":

    # mengedit barang dalam dict
    if pilihan_out == "E":
        pilihan_in = pil_inner()
        if pilihan_in == "T":
            print("Fungsi Tambah belum tersedia")
        elif pilihan_in == "K":
            print("Fungsi Kurang belum tersedia")
        elif pilihan_in == "X":
            print()
        else :
            print(f"opsi invalid, {pilihan_in}")
        print()

    # menambahkan barang baru
    elif pilihan_out == "T":
        f_tbarang()
        print()

    # menghapus barang yg sudah ada
    elif pilihan_out == "H":
        f_hbarang()
        print()

    else:
        print(f"opsi invalid, {pilihan_out}")
        print()

    pilihan_out = pil_outer()

print("Selesai")
