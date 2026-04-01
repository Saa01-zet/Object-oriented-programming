class Car:
    def __init__(self, model="", year=0, manufacturer="", engine_volume=0.0, color="", price=0.0):
        self.model = model
        self.year = year
        self.manufacturer = manufacturer
        self.engine_volume = engine_volume
        self.color = color
        self.price = price

    def input_data(self):
        print("Введите данные об автомобиле:")
        self.model = input("Название модели: ")
        self.year = int(input("Год выпуска: "))
        self.manufacturer = input("Производитель: ")
        self.engine_volume = float(input("Объем двигателя (л): "))
        self.color = input("Цвет: ")
        self.price = float(input("Цена: "))

    def output_data(self):
        print("\nДанные об автомобиле")
        print("Модель:", self.model)
        print("Год выпуска:", self.year)
        print("Производитель:", self.manufacturer)
        print("Объем двигателя:", self.engine_volume, "л")
        print("Цвет:", self.color)
        print("Цена:", self.price, "руб")

    def get_model(self):
        return self.model

    def get_year(self):
        return self.year

    def get_manufacturer(self):
        return self.manufacturer

    def get_engine_volume(self):
        return self.engine_volume

    def get_color(self):
        return self.color

    def get_price(self):
        return self.price
car = Car()
car.input_data()
car.output_data()
