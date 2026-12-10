items = []

print("Введите позиции (название цена количество). Пустая строка — завершить ввод.")

while True:
    line = input("> ").strip()
    if line == "":
        break

    parts = line.split()
    if len(parts) != 3:
        print("Ошибка: нужно ввести ровно 3 части — название, цену и количество (например: Хлеб 250 2).")
        continue

    name = parts[0]

    try:
        price = float(parts[1].replace(",", "."))
    except ValueError:
        print("Ошибка: цена должна быть числом.")
        continue

    if price <= 0:
        print("Ошибка: цена должна быть больше 0.")
        continue

    try:
        qty = int(parts[2])
    except ValueError:
        print("Ошибка: количество должно быть целым числом.")
        continue

    if qty <= 0:
        print("Ошибка: количество должно быть больше 0.")
        continue

    items.append((name, price, qty))

subtotal = 0.0

for name, price, qty in items:
    line_total = price * qty
    subtotal += line_total
    print(f"{name:<16} {qty} x {price:>6.2f} = {line_total:>8.2f}")

if subtotal >= 30000:
    discount = subtotal * 0.10
elif subtotal >= 10000:
    discount = subtotal * 0.05
else:
    discount = 0.0

total = subtotal - discount

print("-" * 40)
print(f"{'Итого:':<28}{subtotal:>12.2f}")
print(f"{'Скидка:':<28}{discount:>12.2f}")
print(f"{'К оплате:':<28}{total:>12.2f}")