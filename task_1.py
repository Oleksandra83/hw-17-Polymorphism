class Animal:
    """Базовий клас, що представляє тварину."""
    def talk(self):
        raise NotImplementedError("Метод 'talk' має бути реалізований у підкласі.")

class Dog(Animal):
    """Клас Dog реалізує метод talk."""
    def talk(self):
        print("woof woof")

class Cat(Animal):
    """Клас Cat реалізує метод talk."""
    def talk(self):
        print("meow")

def perform_talk(animal: Animal):
    """
    Приймає об'єкт класу-нащадка Animal і викликає його метод talk.
    """
    if not isinstance(animal, Animal):
        raise TypeError("Очікується об'єкт, який успадковує клас Animal.")
    animal.talk()

# --- Демонстрація ---
if __name__ == "__main__":
    dog = Dog()
    cat = Cat()

    print("Dog says:")
    perform_talk(dog)

    print("\nCat says:")
    perform_talk(cat)

    print("\n✅ Програму завершено.")