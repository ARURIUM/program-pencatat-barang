# Fungsi
def pil_outer():
    pilihan_outer = input(
        "Pilih pilihan2 : Edit [E] / Tambah [T] / Hapus [H] / Keluar [X]"
    )
    pilihan_outer = pilihan_outer.upper()
    return pilihan_outer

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
        return my_dict.append(temp)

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
pilihan = pil_outer()

while pilihan != "X":
    if pilihan == "E":
        print(f"masuk E, {pilihan}")
    elif pilihan == "T":
        print(f"masuk T, {pilihan}")
    elif pilihan == "H":
        print(f"masuk H, {pilihan}")
    else:
        print(f"opsi invalid, {pilihan}")
    pilihan = pil_outer()

print("Selesai")
