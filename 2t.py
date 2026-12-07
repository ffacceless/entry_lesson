class Animal:
    def __init__(self, name, age):
        if age < 0:
            raise ValueError("неправильный возраст")
        self.name = name
        self.age = age

    def speak(self):
        return "звук животного"


class Cat(Animal):
    def __init__(self, name, age, color):
        super().__init__(name, age)
        self.color = color

    def speak(self):
        return "мяу"


class Dog(Animal):
    def __init__(self, name, age, breed):
        super().__init__(name, age)
        self.breed = breed

    def speak(self):
        return "гав"


class Zoo:
    def __init__(self):
        self.animals = []

    def add_animal(self, animal):
        self.animals.append(animal)

    def voices(self):
        res = []
        for a in self.animals:
            res.append(a.speak())
        return res
zoo = Zoo()
zoo.add_animal(Cat("Мурка", 2, "рыжий"))
zoo.add_animal(Dog("Шарик", 4, "дворняга"))
zoo.add_animal(Dog("Барбос", 1, "овчарка"))
zoo.add_animal(Dog("Снежок", 5, "белый"))
print(zoo.voices())