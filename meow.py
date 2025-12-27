from abc import ABC, abstractmethod


class Animal(ABC):
    def init(self, name, age):
        self._name = name
        self._age = age

    @abstractmethod
    def make_sound(self):
        pass

    @abstractmethod
    def info(self):
        pass


class Cat(Animal):
    def init(self, name, age, color):
        super().init(name, age)
        self.color = color

    def make_sound(self):
        return "Мяу"

    def info(self):
        return f"Котик: {self._name}, возраст: {self._age}, цвет: {self.__color}"


class Kitten(Cat):
    def make_sound(self):
        return "Мяяяу!"


class Shelter:
    def __init(self):
        self.animals = []

    def add_animal(self, animal):
        self.__animals.append(animal)

    def show_animals(self):
        if not self.__animals:
            print("Приют пуст")
            return
        for animal in self.__animals:
            print(animal.info())
            print("Звук:", animal.make_sound())
            print("-" * 20)

    def get_count(self):
        return len(self.__animals)


def main():
    shelter = Shelter()

    cat1 = Cat("Мурзик", 3, "серый")
    cat2 = Cat("Барсик", 5, "черный")
    kitten = Kitten("Пушок", 1, "рыжий")

    shelter.add_animal(cat1)
    shelter.add_animal(cat2)
    shelter.add_animal(kitten)

    shelter.show_animals()
    print("Всего животных в приюте:", shelter.get_count())


if __name == "main":
    main()
