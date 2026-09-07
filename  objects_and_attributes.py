class Dog:

    family = 'Canids'

    def __init__(self, name, age, breed):

        self.name = name
        self.age = age
        self.breed = breed


dog_one = Dog('Rocky', 5, 'Labrador')
dog_two = Dog('Luna', 3, 'German Shepherd')

print(f'The dog is called {dog_one.name}')
print(f'It is {dog_one.age} years old')
print(f'It is a {dog_one.breed}')
print(f'It belongs to the {dog_one.family} family')

print(f'The dog is called {dog_two.name}')
print(f'It is {dog_two.age} years old')
print(f'It is a {dog_two.breed}')
print(f'It belongs to the {dog_two.family} family')

print(type(dog_one))
print(type(dog_two))
print(type(Dog))