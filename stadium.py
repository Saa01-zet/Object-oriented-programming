class Stadium:
    def __init__(self, name="", opening_date="", country="", city="", capacity=0):
        self.name = name
        self.opening_date = opening_date
        self.country = country
        self.city = city
        self.capacity = capacity

    def input_data(self):
        print("Введите данные о стадионе:")
        self.name = input("Название стадиона: ")
        self.opening_date = input("Дата открытия: ")
        self.country = input("Страна: ")
        self.city = input("Город: ")
        self.capacity = int(input("Вместимость (кол-во мест): "))

    def output_data(self):
        print("\nДанные о стадионе")
        print("Название:", self.name)
        print("Дата открытия:", self.opening_date)
        print("Страна:", self.country)
        print("Город:", self.city)
        print("Вместимость:", self.capacity, "мест")

    def get_name(self):
        return self.name

    def get_opening_date(self):
        return self.opening_date

    def get_country(self):
        return self.country

    def get_city(self):
        return self.city

    def get_capacity(self):
        return self.capacity
stadium = Stadium()
stadium.input_data()
stadium.output_data()