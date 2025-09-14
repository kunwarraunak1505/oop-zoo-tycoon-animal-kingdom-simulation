import random

class Animal:
    def __init__(self, species, name, age, hunger=50, health=100):
        self.species = species
        self.name = name
        self.age = age
        self.hunger = hunger
        self.health = health

    def eat(self, food_amount):
        self.hunger -= food_amount
        if self.hunger < 0:
            self.hunger = 0
        self.health += food_amount // 2  # Health improves with eating

    def check_health(self):
        if self.health < 30:
            print(f"{self.name} the {self.species} needs medical attention!")
        elif self.hunger > 80:
            print(f"{self.name} the {self.species} is very hungry!")

    def __str__(self):
        return f"{self.name} the {self.species} (Age: {self.age}, Hunger: {self.hunger}, Health: {self.health})"


class Mammal(Animal):
    def __init__(self, species, name, age, fur_type, hunger=50, health=100):
        super().__init__(species, name, age, hunger, health)
        self.fur_type = fur_type

    def __str__(self):
        return f"{super().__str__()} Fur type: {self.fur_type}"


class Bird(Animal):
    def __init__(self, species, name, age, wingspan, hunger=50, health=100):
        super().__init__(species, name, age, hunger, health)
        self.wingspan = wingspan

    def __str__(self):
        return f"{super().__str__()} Wingspan: {self.wingspan}"


class Reptile(Animal):
    def __init__(self, species, name, age, scales, hunger=50, health=100):
        super().__init__(species, name, age, hunger, health)
        self.scales = scales

    def __str__(self):
        return f"{super().__str__()} Scales: {self.scales}"


# Sample animals
animals = [
    Mammal("Lion", "Leo", 5, "Golden"),
    Bird("Eagle", "Sky", 3, 2.5),
    Reptile("Crocodile", "Crocky", 10, "Thick"),
    Mammal("Elephant", "Ellie", 20, "Grey"),
    Bird("Penguin", "Pip", 2, 0.8),
]


# Simulate a day at the zoo
for animal in animals:
    food_eaten = random.randint(10, 30)
    animal.eat(food_eaten)
    animal.check_health()
    print(animal)
    print("-" * 20)