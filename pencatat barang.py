import csv

def pil_outer():
    # input menu utama
    pilihan_outer = input(
        "Menu utama: Edit jumlah [E] / Tambah barang [T] / Hapus barang [H] / Keluar [X] "
    )
    pilihan_outer = pilihan_outer.upper()
    return pilihan_outer

def pil_inner():
    # input jumlah barang
    pilihan_inner = input(
        "jumlah barang : di Tambah [T] / di Kurang [K] / batal [X]"
    )
    pilihan_inner = pilihan_inner.upper()
    return pilihan_inner

def f_tbarang():
    attempt_jum = 3
    attempt_har = 3
    jumlah = None
    harga = None

    id_barang = input("Masukan ID baru (batal [X]) : ")

    # opsi membatalkan
    if id_barang == "X" or id_barang == "x":
        print("dibatalkan")
        return

    # validasi jika barang sudah ada
    if id_barang in my_dict:
        print("gagal!, barang sudah ada")
        return

    # menambahkan barang baru
    else :
        # input nama
        nama = input("masukan nama : ")

        # input jumlah
        while attempt_jum > 0:
            try:
                jumlah = int(input("masukkan jumlah: "))

                # guard agar jumlah >= 0
                if jumlah < 0:
                    attempt_jum -= 1

                    if attempt_jum == 0:
                        print("percobaan habis, silakan ulang dari awal")
                        return
                    else:
                        print(f"jumlah tidak boleh negatif! silakan coba lagi. percobaan tersisa: {attempt_jum}")
                        print()

                    continue
                break

            # jika memasukan selain angka
            except ValueError:
                attempt_jum -= 1
                if attempt_jum == 0:
                    print("percobaan habis, silakan ulang dari awal")
                    return
                else :
                    print(f"input harus berupa angka! silakan coba lagi. percobaan tersisa : {attempt_jum}")
                    print()
        if jumlah is None:
            return

        # input harga
        while attempt_har > 0:
            try:
                harga = int(input("Masukkan harga: "))


                # guard agar harga tidak 0
                if harga == 0:
                    attempt_har -= 1

                    if attempt_jum == 0:
                        print("percobaan habis, silakan ulang dari awal")
                        return
                    else:
                        print(f"harga tidak boleh nol! silakan coba lagi. percobaan tersisa: {attempt_har}")
                        print()

                    continue

                # guard agar harga > 0
                if harga < 0:
                    attempt_har -= 1

                    if attempt_jum == 0:
                        print("percobaan habis, silakan ulang dari awal")
                        return
                    else:
                        print(f"harga tidak boleh negatif! silakan coba lagi. percobaan tersisa: {attempt_har}")
                        print()

                    continue
                break

            # jika memasukan selain angka
            except ValueError:
                attempt_har = attempt_har - 1
                if attempt_har == 0:
                    print("percobaan habis, silakan ulang dari awal")
                    return
                else :
                    print(f"input harus berupa angka! silakan coba lagi. percobaan tersisa : {attempt_har}")
                    print()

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
        print(f"berhasil!,ditambahkan :\nID = {temp_list[id_barang]} \nnama = {temp_list[id_barang]["nama"]}\njumlah = {temp_list[id_barang]["jumlah"]}\nharga = {temp_list[id_barang]["harga"]}")

def f_hbarang():
    attempt = 3
    id_barang = input("Masukan ID barang : ")

    # kasus jika barang tdk ketemu
    if id_barang not in my_dict:
        print("gagal!, barang tidak ada")
        return

    #kasus jika barang ketemu
    else :
        print(f"Ketemu!, {id_barang} {my_dict[id_barang]["nama"]}")

        # pilihan untuk membatalkan hapus
        while attempt > 0:
            pilihan = input("apakah ingin dihapus ? [Y/N]").upper()
            if pilihan == "Y":
                print(f"berhasil!, {id_barang} {my_dict[id_barang]["nama"]} dihapus")
                del my_dict[id_barang]
                break
            elif pilihan == "N":
                print("dibatalkan")
                break
            else :
                if attempt == 0:
                    print("percobaan habis, silakan ulang dari awal")
                    return
                else :
                    attempt -= 1
                    print(f"gagal!, input invalid. percobaan tersisa : {attempt}")
                    print()


def f_tjumlah():
    attempt = 3

    # validasi jika ID barang ada di list
    id_barang = input("Masukan ID barang : ")
    if id_barang in my_dict:

        # input jumlah yang akan ditambahkan
        while attempt > 0:
            try:
                temp_jumlah = int(input("Masukkan jumlah: "))

                # tolak jika jumlah nol
                if temp_jumlah == 0:
                    attempt -= 1
                    if attempt == 0:
                        print("percobaan habis, silakan ulang dari awal")
                        return
                    else :
                        print(f"input tidak boleh nol! silakan coba lagi. percobaan tersisa : {attempt}")
                        print()

                # tolak jika jumlah negatif
                elif temp_jumlah < 0:
                    attempt = attempt - 1
                    if attempt == 0:
                        print("percobaan habis, silakan ulang dari awal")
                        return
                    else :
                        print(f"input tidak boleh negatif! silakan coba lagi. percobaan tersisa : {attempt}")
                        print()

                else:
                    my_dict[id_barang]["jumlah"] += temp_jumlah
                    print(f"berhasil!, {my_dict[id_barang]["nama"]} ditambahkan {temp_jumlah} Unit")
                    break

            # jika memasukan selain angka
            except ValueError:
                attempt = attempt - 1
                if attempt == 0:
                    print("percobaan habis, silakan ulang dari awal")
                    return
                else :
                    print(f"input harus berupa angka! silakan coba lagi. percobaan tersisa : {attempt}")
                    print()

   # kasus jika ID barang tidak ketemu
    else:
        print("gagal!, barang tidak ada")

def f_kjumlah():
    # deklarasi variabe attempt
    attempt = 3

    # validasi jika ID barang ada di list
    id_barang = input("Masukan ID barang : ")
    if id_barang in my_dict:

        # guard agar barang yg dikurang harus > 0
        if my_dict[id_barang]["jumlah"] > 0:

            # input jumlah yang akan dikurang
            while attempt > 0:
                try:
                    temp_jumlah = int(input("Masukkan jumlah: "))

                    # mengecek jika jumlah dikurang sama dengan jumlah barang
                    if my_dict[id_barang]["jumlah"] >= temp_jumlah:
                        if attempt == 0:
                            print("percobaan habis, silakan ulang dari awal")
                            return

                        # berhasil! jika jumlah dikurang sama dengan jumlah barang
                        elif temp_jumlah == my_dict[id_barang]["jumlah"]:
                            my_dict[id_barang]["jumlah"] -= temp_jumlah
                            print(f"berhasil!, {my_dict[id_barang]["nama"]} dikurang {temp_jumlah} Unit")
                            break

                        # tolak jika jumlah nol
                        elif temp_jumlah == 0:
                             attempt -= 1
                             print(f"input tidak boleh nol! silakan coba lagi. percobaan tersisa : {attempt}")
                             print()

                        # tolak jika jumlah negatif
                        elif temp_jumlah < 0:
                            attempt -= 1
                            print(f"input tidak boleh negatif! silakan coba lagi. percobaan tersisa : {attempt}")
                            print()

                    # jika memasukan jumlah dikurang lebih dari jumlah barang
                    elif my_dict[id_barang]["jumlah"] < temp_jumlah:
                        attempt -= 1
                        if attempt == 0:
                            print("percobaan habis, silakan ulang dari awal")
                            return
                        print(f"gagal!, barang tidak mencukupi, sisa : {my_dict[id_barang]["jumlah"]}. percobaan tersisa : {attempt}")
                        print()

                    # berhasil! jika tidak jumlah dikurang tidak negatif, tidak nol, tidak dikurang lebih dari jumlah barang
                    else :
                        my_dict[id_barang]["jumlah"] -= temp_jumlah
                        print(f"berhasil!, {my_dict[id_barang]["nama"]} dikurang {temp_jumlah} Unit")

                # jika memasukan selain angka
                except ValueError:
                    attempt -= 1
                    if attempt == 0:
                        print("percobaan habis, silakan ulang dari awal")
                        return
                    else :
                        print(f"input harus berupa angka! silakan coba lagi. percobaan tersisa : {attempt}")
                        print()

        # jika jumlah barang adalah 0
        else:
            print(f"gagal!,{my_dict[id_barang]["nama"]} kosong")
            return

    # kasus jika ID barang tidak ketemu
    else:
        print("gagal!, barang tidak ada")

def simpan_csv(data):

    # membuka file data.csv dalam mode write
    with open("data.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = ["id_barang", "nama", "jumlah", "harga"]

        # membuat objek DictWriter
        writer = csv.DictWriter(file, fieldnames=fieldnames)

        # menuliskan nama kolom berdasarkan fieldnames
        writer.writeheader()

        # melakukan iterasi dictionary & menulis data ke csv
        for id_barang, detail in data.items():
            writer.writerow({
                "id_barang": id_barang,
                "nama": detail["nama"],
                "jumlah": detail["jumlah"],
                "harga": detail["harga"]
            })

def baca_csv():
    # membuat dictionary kosong
    data = {}

    # membuka file data.csv dalam mode read
    with open("data.csv", "r", newline="", encoding="utf-8") as file:

        # membuat objek DictReader
        reader = csv.DictReader(file)

        # melakukan iterasi & memasukan data ke dictionary
        for row in reader:
            data[row["id_barang"]] = {
                "nama": row["nama"],
                "jumlah": int(row["jumlah"]),
                "harga": int(row["harga"])
            }

    return data

# --- Main ---

# memuat csv
try:
    my_dict = baca_csv()
except FileNotFoundError:
    my_dict = {}

pilihan_out = pil_outer()

while pilihan_out != "X":

    # mengedit barang
    if pilihan_out == "E":
        pilihan_in = pil_inner()

        # menambahkan jumlah barang
        if pilihan_in == "T":
            f_tjumlah()
            simpan_csv(my_dict)

        # mengurangi jumlah barang
        elif pilihan_in == "K":
            f_kjumlah()
            simpan_csv(my_dict)

        # keluar dari menu mengedit jumlah barang
        elif pilihan_in == "X":
            print("dibatalkan")

        # jika memasukan selain dari opsi edit jumlah
        else :
            print("gagal!, opsi invalid")
        print()

    # menambahkan barang baru
    elif pilihan_out == "T":
        f_tbarang()
        simpan_csv(my_dict)
        print()

    # menghapus barang yg sudah ada
    elif pilihan_out == "H":
        f_hbarang()
        simpan_csv(my_dict)
        print()

    # jika memasukan opsi diluar menu utama
    else:
        print("gagal!, opsi invalid")
        print()

    pilihan_out = pil_outer()

print("Selesai")
