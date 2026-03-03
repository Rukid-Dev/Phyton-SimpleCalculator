
sifre = 1234
Istifadeci_kod = int(input("Sifrenizi Daxil Edin: "))
Balans = 1000
kredit = 0

while Istifadeci_kod != sifre:
    print("Sifre Yanlisdir, Tekrar Daxil Edin: ")
    Istifadeci_kod = int(input("Sifrenizi Daxil Edin: "))
    if Istifadeci_kod == sifre:
        print("Sifre Dogrudur, Xos Geldiniz!")
print("1. Balans")
print("2. Pul Cixarmaq")
print("3. Pul Kocurmek")
print("4. Kredit")
print("5. Kredit Ode")
secim = int(input("Select a opinion: "))
if secim == 1:
    print("Balansiniz: 1000 USD")
elif secim == 2:
    pul_cixarmaq = int(input("Cixarmaq Istediyiniz Meblegi Daxil Edin: "))
    if pul_cixarmaq > Balans:
        print("Balansinizda Kifayet Qeder Pul Yoxdur!")
    else:
        Balans -= pul_cixarmaq
        print("Yeni Balansiniz: ", Balans, "AZN")
elif secim == 3:
    pul_kocurmek = int(input("Kocurmek Istediyiniz Meblegi Daxil Edin: "))
    if pul_kocurmek > Balans:
        print("Balansinizda Kifayet Qeder Pul Yoxdur!")
    else:
        Balans += pul_kocurmek
        print("Yeni Balansiniz: ", Balans, "AZN")
elif secim == 4:
    kredit = int(input("Kredit Meblegini Daxil Edin: "))
    if kredit > 5000:
        print("Kredit Meblegi Maksimum 5000 AZN Ola Biler!")
    else:
        Balans += kredit
        print("Yeni Balansiniz: ", Balans, "AZN")
elif secim == 5:
    kredit_ode = int(input("Odemek Istediyiniz Kredit Meblegini Daxil Edin: "))
    if kredit_ode > kredit:
        print("Odemek Istediyiniz Kredit Meblegi Kifayet Qeder Deyildir!")
    else:
        Balans -= kredit_ode
        kredit -= kredit_ode
        print("Yeni Balansiniz: ", Balans, "AZN")
        print("Qalan Kredit Meblegi: ", kredit, "AZN")
    







