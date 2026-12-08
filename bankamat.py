
balance = 100000
menu = ["mablag'ni kurish","naxt pul yechish","parolni uzgartirish","tulovlar","sms xabarnomasi"]
tulovlar = ["kamunal","jarima","mobile","internet"]
tulovKamunal= ["gaz", "elektr","suv","chiqindi"]
sms = False
saveParol = 1234
parol = int(input("parol:"))
if parol == saveParol:
    print("xush kelibsiz!")
    while True:
        for i in range(len(menu)):
            print(f"{i+1}. {menu[i]}")
        k_menu = int(input("tanlang:"))
        if k_menu == 1:
           print(f"sizning hisobingizda {balance} so'm bor")
        elif k_menu == 2:
            money = int(input("summa kiriting:"))
            if balance > money:
                balance -= money
                print(f"siz {money} som pul yechib oldiz!")
            else:
                print("hisobingizda mablag' yetarli emas !")
                print(f"sizning hisobingizda {balance} so'm bor")
        elif k_menu == 3:
            print("\nPAROLNI UZGARTIRISH")

            eskiParol = int(input("eski parolni kiriting: "))

            if eskiParol == saveParol:
                yangiParol = int(input("yangi parolni kiriting: "))

                if 1000 <= yangiParol <= 9999:
                    qaytaParol = int(input("yangi parolni qayta kiriting: "))

                    if yangiParol == qaytaParol:
                        saveParol = yangiParol
                        print("parol muvaffaqiyatli uzgartirildi!")
                    else:
                        print("parollar mos kelmadi!")
                else:
                    print("parol 4 xonali bolishi kerak!")
            else:
               print("eski parol xato!")
        elif k_menu == 4:
            print("\nTULOVLAR")
            for i in range(len(tulovlar)):
                print(f"{i + 1}. {tulovlar[i]}")

            k_tulov = int(input("tulov turini tanlang: "))

            # Kommunal tulovlar
            if k_tulov == 1:
                print("\nKOMMUNAL TULOVLAR")

                for i in range(len(tulovKamunal)):
                    print(f"{i + 1}. {tulovKamunal[i]}")

                kommunal = int(input("tanlang: "))

                if 1 <= kommunal <= len(tulovKamunal):
                    hisob = input("hisob raqamini kiriting: ")
                    money = int(input("summa kiriting: "))

                    if money > 0 and balance >= money:
                        balance -= money
                        print("kommunal tulov amalga oshirildi!")
                        print(f"qolgan mablag': {balance} so'm")
                    else:
                        print("mablag' yetarli emas yoki summa notog'ri!")
                else:
                    print("notog'ri tanlov!")
                    # Jarima tulovi
            elif k_tulov == 2:
                    print("\nJARIMA TULOVI")

                    jarima = input("jarima raqamini kiriting: ")
                    money = int(input("summa kiriting: "))

                    if money > 0 and balance >= money:
                        balance -= money
                        print("jarima tulovi amalga oshirildi!")
                        print(f"qolgan mablag': {balance} so'm")
                    else:
                        print("mablag' yetarli emas yoki summa notog'ri!")

                # Mobil aloqa tulovi
            elif k_tulov == 3:
                print("\nMOBIL ALOQA TULOVI")

                operator = ["Uzmobile", "Beeline", "Ucell", "UMS", "Perfectum"]

                for i in range(len(operator)):
                    print(f"{i + 1}. {operator[i]}")

                k_operator = int(input("operatorni tanlang: "))

                if 1 <= k_operator <= len(operator):
                    raqam = input("telefon raqamini kiriting: ")
                    money = int(input("summa kiriting: "))

                    if money > 0 and balance >= money:
                        balance -= money
                        print("mobil aloqa tulovi amalga oshirildi!")
                        print(f"qolgan mablag': {balance} so'm")
                    else:
                        print("mablag' yetarli emas yoki summa notog'ri!")
                else:
                    print("notog'ri operator!")

            # Internet tulovi
            elif k_tulov == 4:
                print("\nINTERNET TULOVI")

                internet = input("shartnoma raqamini kiriting: ")
                money = int(input("summa kiriting: "))

                if money > 0 and balance >= money:
                    balance -= money
                    print("internet tulovi amalga oshirildi!")
                    print(f"qolgan mablag': {balance} so'm")
                else:
                    print("mablag' yetarli emas yoki summa notog'ri!")

            else:
                print("notog'ri tanlov!")
                # 5. SMS xabarnomasi
        elif k_menu == 5:
            print("\nSMS XABARNOMASI")

            if sms == False:
                print("SMS xabarnomasi yoqilmagan")
                javob = input("SMS xabarnomasini yoqasizmi (ha/yuq): ")

                if javob == "ha":
                        sms = True
                        print("SMS xabarnomasi yoqildi!")
                else:
                        print("SMS xabarnomasi yoqilmadi!")

            else:
                print("SMS xabarnomasi yoqilgan")
                javob = input("SMS xabarnomasini uchirasizmi (ha/yuq): ")

                if javob == "ha":
                        sms = False
                        print("SMS xabarnomasi uchirildi!")



        else:
           print("notog'ri tanlov!")

        cencel = input("\ndavom etasizmi (ha/yuq): ")

        if cencel == "yuq":
            break


else:
   print("parol xato!")
