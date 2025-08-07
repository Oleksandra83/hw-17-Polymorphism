class Author:
    """
    Клас, що представляє автора.

    Атрибути:
    - name (str): Ім'я автора.
    - country (str): Країна, з якої походить автор.
    - birthday (str): Дата народження автора.
    - books (list): Список книг цього автора (екземпляри класу Book).
    """
    def __init__(self, name: str, country: str, birthday: str):
        self.name = name
        self.country = country
        self.birthday = birthday
        self.books = []

    def __str__(self):
        """
        Повертає рядок для зручного читання, коли об'єкт Author виводиться на друк.
        """
        return f"Автор: {self.name}, Країна: {self.country}, Дата народження: {self.birthday}"

    def __repr__(self):
        """
        Повертає рядок, який може бути використаний для відтворення об'єкта.
        """
        return f"Author(name='{self.name}', country='{self.country}', birthday='{self.birthday}')"


class Book:
    """
    Клас, що представляє книгу.

    Атрибути:
    - name (str): Назва книги.
    - year (int): Рік видання.
    - author (Author): Екземпляр класу Author, автор книги.
    - total_books (class variable): Лічильник для всіх створених книг.
    """
    total_books = 0

    def __init__(self, name: str, year: int, author: Author):
        self.name = name
        self.year = year
        self.author = author
        # Збільшуємо лічильник при створенні нової книги
        Book.total_books += 1

    def __str__(self):
        """
        Повертає рядок для зручного читання, коли об'єкт Book виводиться на друк.
        """
        return f"Книга: '{self.name}', Рік: {self.year}, Автор: {self.author.name}"

    def __repr__(self):
        """
        Повертає рядок, який може бути використаний для відтворення об'єкта.
        """
        return f"Book(name='{self.name}', year={self.year}, author={self.author.name})"


class Library:
    """
    Клас, що представляє бібліотеку.

    Атрибути:
    - name (str): Назва бібліотеки.
    - books (list): Список усіх книг в бібліотеці.
    - authors (list): Список усіх авторів в бібліотеці.
    """
    def __init__(self, name: str):
        self.name = name
        self.books = []
        self.authors = []

    def __str__(self):
        """
        Повертає рядок для зручного читання, коли об'єкт Library виводиться на друк.
        """
        return f"Бібліотека '{self.name}' з {len(self.books)} книгами та {len(self.authors)} авторами."

    def __repr__(self):
        """
        Повертає рядок, який може бути використаний для відтворення об'єкта.
        """
        return f"Library(name='{self.name}')"

    def new_book(self, name: str, year: int, author: Author) -> Book:
        """
        Створює нову книгу, додає її до бібліотеки та до списку книг автора.

        Параметри:
        - name (str): Назва книги.
        - year (int): Рік видання.
        - author (Author): Екземпляр класу Author.

        Повертає:
        - Book: Екземпляр нової книги.
        """
        # Перевіряємо, чи автор вже є у списку
        if author not in self.authors:
            self.authors.append(author)

        new_book_instance = Book(name, year, author)
        self.books.append(new_book_instance)
        author.books.append(new_book_instance)
        return new_book_instance

    def group_by_author(self, author: Author) -> list:
        """
        Повертає список книг, написаних певним автором.

        Параметри:
        - author (Author): Екземпляр класу Author.

        Повертає:
        - list: Список книг автора.
        """
        return [book for book in self.books if book.author == author]

    def group_by_year(self, year: int) -> list:
        """
        Повертає список книг, виданих у певному році.

        Параметри:
        - year (int): Рік видання.

        Повертає:
        - list: Список книг, виданих у вказаному році.
        """
        return [book for book in self.books if book.year == year]


# --- Приклад використання класів ---
if __name__ == '__main__':
    # 1. Створюємо екземпляр бібліотеки
    my_library = Library("Міська Бібліотека")
    print(my_library)

    # 2. Створюємо екземпляри авторів
    author1 = Author("Шевченко Тарас", "Україна", "09.03.1814")
    author2 = Author("Франко Іван", "Україна", "27.08.1856")
    print(author1)
    print(repr(author2))

    # 3. Додаємо книги до бібліотеки за допомогою методу new_book()
    book1 = my_library.new_book("Кобзар", 1840, author1)
    book2 = my_library.new_book("Гайдамаки", 1841, author1)
    book3 = my_library.new_book("Захар Беркут", 1883, author2)

    # 4. Демонстрація роботи методів
    print("\n--- Загальна інформація ---")
    print(f"Загальна кількість книг у світі: {Book.total_books}")
    print(my_library)
    print("Список усіх книг у бібліотеці:")
    for book in my_library.books:
        print(f" - {book}")

    print("\n--- Групування за автором ---")
    authors_books = my_library.group_by_author(author1)
    print(f"Книги автора '{author1.name}':")
    for book in authors_books:
        print(f" - {book}")

    print("\n--- Групування за роком ---")
    books_by_year = my_library.group_by_year(1841)
    print("Книги, видані у 1841 році:")
    for book in books_by_year:
        print(f" - {book}")
