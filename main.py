import json

# 1 ЗАВДАННЯ


prod = {
    "ківі": 80,
    "кавун": 75
}

def add_item(name , price = 1):
    prod[name] = price
    return print(f'Продукт і ціну товару {name} додано до списку "продукти"')

def total_price(prod):
    total_sum = sum(prod.values())
    return print(f"Загальна сума ваших покупок {total_sum}")

def show_items(prod):
        if not prod:
            print("У списку немає продуктів.")
            return
        print("Список продуктів:\n")
        for i,(v, price) in enumerate(prod.items(), start=1): #v - позначили як ключ #price позначили як занчення
            print(f"{i}. {v}: {price}")
        return

def hello():
    a = int(input("Оберіть операцію:\n"
                  "1 - додати товар\n"
                  "2 - підрахувати загальну суму покупок\n"
                  "3 - вивести список товарів та їхні ціни\n"
                  "4 - завершити програму\n"))
    return a

def zapit():
    n = input("Вкажіть товар який ви хочете добавити у список покупок: ")
    p = int(input("Вкажіть ціну цього товару: "))
    return n, p

a = hello()
while True:
    if a == 1:
        name, price = zapit()
        add_item(name, price)
        a = hello()
    elif a == 2:
        total_price(prod)
        a = hello()
    elif a == 3:
        show_items(prod)
        a = hello()
    elif a == 4:
        print(f"Робота програми успішно завершена :)")
        break
    else:
        print(f"Ви ввели не існуючий оператор{a}, будь ласка спробуйте ще раз: ")
        a = hello()


# with open("books.json", "a", encoding="utf-8") as f:
#     json.dump(f, data)
#
# def add_item(name, avtor, rik):
#     added = {
#         "name": name,
#         "avtor": avtor,
#         "rik": rik
#     }
#     data.append(added)
# print(added)






# 2 ЗАВДАННЯ


# with open("books.json", "w", encoding="utf-8") as f:
#     f.write("[]")
#
#
#
# def r_book():
#     with open ("books.json", "r", encoding="UTF-8") as f:
#         return json.load(f)
#
#
#
#
# def hello():
#     global a
#     a = input("Привіт додамо твою першу книгу! Введи так або ні: ").strip().lower()
#     prov = add_book(a)
#     print(prov)
#     return prov
#
#
#
#
# def add_book(a = "так"):
#     if a == "так":
#         global name
#         name = input("Введи назву книги: ")
#         avtor = input("Введи автора книги: ")
#         rik = int(input("Введи рік написання книги: "))
#         data_add = {
#             "name": name,
#             "avtor": avtor,
#             "rik": rik
#         }
#         data = r_book()
#         data.append(data_add)
#         with open("books.json", "w", encoding="utf-8") as f:
#             json.dump(data, f, indent=4, ensure_ascii=False)
#         prov = "Вітаю ти створив свою першу книгу та записав її до бази."
#     elif a == "ні":
#         prov = "Щож шкода, що ти не захотів скористатися моєю програмою :("
#     else:
#         prov = f"Ви ввели не існуючий оператор: {a}, спробуйте ще раз."
#     return prov
#
#
#
#
# def diya():
#     global b
#     b = int(input("Вибери наступну дію:\n"
#                   "(додати нову книгу) - 1\n"
#                   "(видалити наявну книгу) - 2\n"
#                   "(показати всі записані книги) - 3\n"
#                   "(завершити дію програми) - 4\n"
#                   "Введіть дію: "))
#
#
#
#
# def show_books():
#     data = r_book()
#     if not data:
#         print("У базі немає записаних книг.")
#         return
#     print("Список книг:\n")
#     for i, book in enumerate(data, start=1):
#         print(f"{i}.Назва: {book["name"]}")
#         print(f"  Автор: {book["avtor"]}")
#         print(f"  Рік написання: {book["rik"]}\n")
#
#
#
#
# prov = hello()
#
#
# while a not in ("так", "ні"):
#     prov = hello()
#
#
# if prov == "Щож шкода, що ти не захотів скористатися моєю програмою :(":
#     exit()
# else:
#     diya()
#
#
#
# while True:
#     if b == 1:
#         add_book()
#         print(f"Ви додали нову книгу під назвою: {name}")
#         diya()
#     elif b == 2:
#         del_book = input("Введіть назву книги яку ви хочете видалити: ")
#         data = r_book()
#         data = [book for book in data if book["name"] != del_book]
#         with open ("books.json", "w", encoding="UTF-8") as f:
#             json.dump(data, f, ensure_ascii=False, indent=4)
#         print(f"Ви видалили книгу: {del_book}")
#         diya()
#     elif b == 3:
#         show_books()
#         diya()
#     elif b == 4:
#         print("Ви успішно завершили програму :)")
#         break
#     else:
#         print(f"Ви ввели не існуючий оператор: {b}")
#         diya()