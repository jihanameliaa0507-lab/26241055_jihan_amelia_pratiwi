nama = input ("masukkan nama: ").strip() 
nim = input ("masukkn NIM : ").strip()

print ("====== MANIPULASI STRING ======")
# 1. tampilkan nama dalam huruf kapital semua
print ("nama kapital :", nama.title())

# 2. tampilkan nama dengan title ()
print ("nama title  :", nama.title())

# 3. hitung panjang nama
print ("panjang nama :", len(nama))

# 4. tampilkan huruf pertama dan terakhir nama
print("huruf awal  :", nama [0])
print("huruf akhir  :", nama [-1])

# 5. ambil dua karakter awal dan akhir NIM
print("awal NIM   :", nim [:2])
print("akhir NIM    :", nim [-2:])

# 6. ulangi NIM sebanyak dua kali
print("NIM diulangi  :", nim * 2)
print("==================================")