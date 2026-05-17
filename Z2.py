n = int(input("Введите количество чисел N: "))

numbers = list(map(int, input("Введите числа через пробел: ").split()))

numbers = [numbers[-1]] + numbers[:-1]

print("Измененный массив:", *numbers)