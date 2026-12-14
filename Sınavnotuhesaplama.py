sinav1 = int(input("Lütfen Birinci Sınav Notunuzu giriniz:"))
sinav2 = int(input("Lütfen İkinci Sınav Notunuzu giriniz: "))
ortalama = (sinav1 + sinav2) /2
print(f"Ortalama : {ortalama}")
if ortalama >= 50:
    print("GEÇTİNİZ")
else:
    print("KALDINIZ")