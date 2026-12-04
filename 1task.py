class Cat:
    def __init__(self,n,a):
        self.name=n
        self.age=a
    def meow(self):
        return "Мяу! Меня зовут "+self.name
    def happy_birthday(self):
        self.age+=1
        return self.name+" празднует день рождения — ему "+str(self.age)+"!"
cat = Cat("Барсик", 3)
print(cat.meow())
print(cat.happy_birthday())
print(cat.age)
