print("=================================")
print("          KALKULATOR")
print("=================================")

angka1 = float(input("Masukkan angka pertama: "))
operator = input("Masukkan operator(+,-,*,/): ")
angka2 = float(input("Masukkan angka kedua: "))

if operator == "+":
    hasil = angka1 + angka2

elif operator == "-":
    hasil = angka1 - angka2

elif operator == "*":
    hasil = angka1 * angka2

elif operator == "/":
    if angka2 == 0:
        print("Eror: Tidak bisa dibagi dengan 0.")
        exit()
    hasil = angka1 / angka2

else:
    print("Operator tidak valid.")
    exit()

print("-----------------------------")
print(f"Hasil: {hasil}")
print("-----------------------------")
