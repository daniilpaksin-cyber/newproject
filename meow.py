class Cat:
    def init(self, name, color, age):
        self.name = name
        self.color = color
        self.age = age

    def meow(self):
        return f"{self.name} говорит: Мяу!"

    def description(self):
        return f"Имя: {self.name}, Цвет: {self.color}, Возраст: {self.age} лет"

cat1 = Cat("Мурзик", "серый", 3)
cat2 = Cat("Василиса", "рыжая", 2)
cat3 = Cat("Барсик", "черный", 5)

cats = [cat1, cat2, cat3]

for cat in cats:
    print(cat.description())
    print(cat.meow())
    print("---")
