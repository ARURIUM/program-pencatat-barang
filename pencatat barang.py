# Fungsi

def pil_outer():
    pilihan_outer = input(
        "Opsi: Edit [E] / Tambah [T] / Hapus [H] / Keluar [X] "
    )
    pilihan_outer = pilihan_outer.upper()
    return pilihan_outer

def pil_inner():
    pilihan_inner = input(
        "Opsi : Tambah [T] / Hapus [H] "
    )
    pilihan_inner = pilihan_inner.upper()
    return pilihan_inner

def f_tambah():
    id_barang = input("Masukan ID Baru : ")
    if id_barang in my_dict:
        print("barang sudah ada")
    else :
        nama = input("masukan nama : ")
        jumlah = int(input("masukan jumlah : "))
        harga = int(input("masukan harga : "))
        temp = {id_barang : {
            "nama" : nama,
            "jumlah" : jumlah,
            "harga" : harga
            }
        }
        my_dict.update(temp)
        print("telah ditambahkan : ")
        print(temp)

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
    if pilihan_out == "E":
        pilihan_in = pil_inner()
        if pilihan_in == "T":
            f_tambah()
        elif pilihan_in == "H":
            "belum"
        else :
            print(f"opsi invalid, {pilihan_out}")
    elif pilihan_out == "T":
        print(f"masuk T, {pilihan_out}")
    elif pilihan_out == "H":
        print(f"masuk H, {pilihan_out}")
    else:
        print(f"opsi invalid, {pilihan_out}")
    pilihan_out = pil_outer()

print("Selesai")
