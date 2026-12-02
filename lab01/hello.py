name = input("Введите имя: ").strip()
birth_year = int(input("Введите год рождения: ").strip())
current_year = 2026
age = current_year - birth_year
print(f"Привет, {name}! Вам {age} лет.")