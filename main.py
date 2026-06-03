class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print("Тварина видає звук")


class Dog(Animal):
    def speak(self):
        print("Гав!")


class Cat(Animal):
    def speak(self):
        print("Мяу!")


dog = Dog("Бобік")
cat = Cat("Мурчик")

dog.speak()
cat.speak()