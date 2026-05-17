m = int(input("Введите максимальный вес лодки m (кг): "))
n = int(input("Введите количество рыбаков n: "))

weights = []

for i in range(n):
    weight = int(input(f"Введите вес {i + 1}-го рыбака (кг): "))
    weights.append(weight)

weights.sort()

left = 0
right = n - 1
boats = 0

while left <= right:
    if weights[left] + weights[right] <= m:
        left += 1
        right -= 1
    else:
        right -= 1
    boats += 1

print("Минимальное количество лодок:", boats)