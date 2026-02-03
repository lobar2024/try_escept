# 1. Foydalanuvchidan son kiritish (matn bo‘lsa xato)
try:
    n = int(input("1) Son kiriting: "))
    print("Kiritilgan son:", n)
except ValueError:
    print("Iltimos, son kiriting!")


# 2. Ikki sonni bo‘lish (0 ga bo‘linmasin)
try:
    a = int(input("2) a = "))
    b = int(input("2) b = "))
    print("Natija:", a / b)
except ZeroDivisionError:
    print("Nolga bo‘lib bo‘lmaydi!")
except ValueError:
    print("Faqat son kiriting!")


# 3. Ro‘yxat va indeks
lst = [10, 20, 30, 40]
try:
    idx = int(input("3) Indeks kiriting: "))
    print("Element:", lst[idx])
except IndexError:
    print("Bunday indeks mavjud emas!")
except ValueError:
    print("Indeks son bo‘lishi kerak!")


# 4. Lug‘atdan kalit bo‘yicha qiymat olish
data = {"name": "Ali", "age": 18}
try:
    key = input("4) Kalit kiriting: ")
    print("Qiymat:", data[key])
except KeyError:
    print("Kalit topilmadi!")


# 5. Stringni butun songa aylantirish
try:
    text = input("5) Matn kiriting: ")
    number = int(text)
    print("Natija:", number)
except ValueError:
    print("Bu matnni songa aylantirib bo‘lmaydi!")
