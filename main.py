# Завд 1
temperatures = [32, 50, 68, 86, 104]

celsius = list(map(lambda f: (f - 32) * 5 / 9, temperatures))

print(celsius)


# Завд 2
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

squares = list(map(lambda x: x ** 2, numbers))
even_numbers = list(filter(lambda x: x % 2 == 0, squares))

print("Квадрати чисел:", squares)
print("Парні числа:", even_numbers)


# Завд3
sentence = "Python is a very interesting programming language"

words = sentence.split()
lengths = list(map(len, words))

print("Довжина слів:", lengths)


# Завд 4
names = ["Anna", "John", "Anna", "Kate", "John", "Mike"]

unique_names = list(filter(lambda name: names.index(name) == names.index(name), set(names)))
full_names = list(map(lambda name: name + " Smith", unique_names))

print("Повні імена:", full_names)