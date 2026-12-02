name = input("Введите имя: ").strip()
birth_year = int(input("Введите год рождения: ").strip())
current_year = 2026
if birth_year > current_year:
    print("Ошибка: год рождения должен быть не позднее 2026.")
else:
    age = current_year - birth_year
    print(f"Привет, {name}! Вам {age} лет.")