# Fungsi

def pil_outer():
    pilihan_outer = input(
        "Menu utama: Edit jumlah [E] / Tambah barang [T] / Hapus barang [H] / Keluar [X] "
    )
    pilihan_outer = pilihan_outer.upper()
    return pilihan_outer

def pil_inner():
    pilihan_inner = input(
        "jumlah barang : di Tambah [T] / di Kurang [K] / Keluar [X]"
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
    id_barang = input("Masukan ID baru : ")
    if id_barang in my_dict:
        print("barang sudah ada")
        return

    else :
        nama = input("masukan nama : ")

        # input jumlah
        while attemp_jum > 0:
            try:
                jumlah = int(input("masukkan jumlah: "))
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
        temp_list = {id_barang : {
            "nama" : nama,
            "jumlah" : jumlah,
            "harga" : harga
            }
        }
        my_dict.update(temp_list)
        print(f"telah ditambahkan :\nID = {temp_list[id_barang]} \nnama = {temp_list[id_barang]["nama"]}\njumlah = {temp_list[id_barang]["jumlah"]}\nharga = {temp_list[id_barang]["harga"]}")

def f_hbarang():
    id_barang = input("Masukan ID barang : ")

    # kasus ngga ketemu
    if id_barang not in my_dict:
        print("barang tidak ada")
        return

    #kasus ketemu
    else :
        print(f"Ketemu!, {id_barang} {my_dict[id_barang]["nama"]} telah dihapus")
        del my_dict[id_barang]
        return


def f_tjumlah():
    attemp = 3
    id_barang = input("Masukan ID barang : ")
    if id_barang in my_dict:
        while attemp > 0:
            try:
                temp_jumlah = int(input("Masukkan jumlah: "))
                my_dict[id_barang]["jumlah"] += temp_jumlah
                print(f"{my_dict[id_barang]["nama"]} ditambahkan {temp_jumlah} Unit")
                break
            except ValueError:
                attemp = attemp - 1
                if attemp == 0:
                    print("percobaan habis, silakan ulang dari awal")
                    return
                else :
                    print(f"input harus berupa angka! silakan coba lagi. percobaan tersisa : {attemp}")
    else:
        print("Barang tidak ada")

def f_kjumlah():
    attemp = 3
    id_barang = input("Masukan ID barang : ")
    if id_barang in my_dict:
        while attemp > 0:
            try:
                temp_jumlah = int(input("Masukkan jumlah: "))
                my_dict[id_barang]["jumlah"] -= temp_jumlah
                print(f"{my_dict[id_barang]["nama"]} kurang {temp_jumlah} Unit")
                break
            except ValueError:
                attemp = attemp - 1
                if attemp == 0:
                    print("percobaan habis, silakan ulang dari awal")
                    return
                else :
                    print(f"input harus berupa angka! silakan coba lagi. percobaan tersisa : {attemp}")
    else:
        print("Barang tidak ada")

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
            f_tjumlah()
        elif pilihan_in == "K":
            f_kjumlah()
        elif pilihan_in == "X":
            print()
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
        print(f"opsi {pilihan_out} itu invalid")
        print()

    pilihan_out = pil_outer()

print("Selesai")
