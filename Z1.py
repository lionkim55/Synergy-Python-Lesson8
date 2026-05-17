n = int(input("Введите количество чисел N: "))

numbers = []

for i in range(n):
    number = int(input("Введите число: "))
    numbers.append(number)

numbers.reverse()

print("Перевернутый массив:")
for number in numbers:
    print(number)