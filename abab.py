books = [
    "Проект Аве Мария",
    "1893",
    "Сумерки",
    "Голодныe игры",
    "50 оттенков серого"
]


def show_menu():
    print("\n=== Читательский Дневник ===")
    print("1 - Добавить книгу")
    print("2 - Показать все книги")
    print("3 - Показать последние 5 прочитанных")
    print("4 - Заменить название по номеру")
    print("5 - Поиск по названию")
    print("6- Статистика")
    print("0 - Выход")


def add_books():
    book = input("Введите название книги: ").strip()
    books.append(book)
    print(f"Книга {book} успешно добавлена!")


def show_all_books():
    if len(books) == 0:
        print("Дневник пуст")
    else:
        for i in range(len(books)):
            print(f"{i + 1.} {books}")


def show_latest_books():
    if len(books) == 0:
        print("Дневник пуст")
    else:
        print(f"Последние 5 книг: {books[-5:]}")
            


def replace_books():
    number = int(input("Введите номер книги: "))
    name = input("Введите название книги:  ")
    if number != len(books):
        books[number - 1] = name
    else:
        number < 1 or number > len(books)
        print("Ошибка, надо изменить номер")


def search_books():
    if len(books) == 0:
        print("Дневник пуст")
    else:
        word = input("Введите название или слово: ").strip().lower()
        found = False
        for i in range(len(books)):
            if word in books[i].lower():
                print(f"Книга найдена:  {i + 1}. {books[i]}")
                found = True
        if not found:
            print(f"Книга не найдена!")


def stats():
    print(f"Всего книг : {len(books)}")
    print(f"Первая прочитанная книга : {books[:1]}")
    print(f"Последняя прочитанная книга : {books[-1:]}")


def error():
    print("Неправильно набрана команда")


def main():
    while True:
        show_menu()
        operation = input("Введите нужную операцию: ").strip()
        if operation == "1":
            add_books()
        elif operation == "2":
            show_all_books()
        elif operation == "3":
            show_latest_books()
        elif operation == "4":
            replace_books()
        elif operation == "5":
            search_books()
        elif operation == "6":
            stats()
        elif operation == "0":
            print("Прощайте!")
            break
        else:
            print("Указанный код не существует, попробуйте снова")

main()