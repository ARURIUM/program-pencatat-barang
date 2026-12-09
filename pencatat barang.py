def pil_outer():
    pilihan_outer = input(
        "Pilih pilihan2 : Edit [E] / Tambah [T] / Hapus [H] / Keluar [X]"
    )
    pilihan_outer = pilihan_outer.upper()
    return pilihan_outer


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
