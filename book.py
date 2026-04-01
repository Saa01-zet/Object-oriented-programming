class Book:
    def __init__(self, title="", year=0, publisher="", genre="", author="", price=0.0):
        self.title = title
        self.year = year
        self.publisher = publisher
        self.genre = genre
        self.author = author
        self.price = price

    def input_data(self):
        print("Введите данные о книге:")
        self.title = input("Название книги: ")
        self.year = int(input("Год выпуска: "))
        self.publisher = input("Издатель: ")
        self.genre = input("Жанр: ")
        self.author = input("Автор: ")
        self.price = float(input("Цена: "))

    def output_data(self):
        print("\nДанные о книге")
        print("Название:", self.title)
        print("Год выпуска:", self.year)
        print("Издатель:", self.publisher)
        print("Жанр:", self.genre)
        print("Автор:", self.author)
        print("Цена:", self.price, "руб")

    def get_title(self):
        return self.title

    def get_year(self):
        return self.year

    def get_publisher(self):
        return self.publisher

    def get_genre(self):
        return self.genre

    def get_author(self):
        return self.author

    def get_price(self):
        return self.price
book = Book()
book.input_data()
book.output_data()