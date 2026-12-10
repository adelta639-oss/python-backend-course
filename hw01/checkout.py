from decimal import Decimal, InvalidOperation


def parse_item(raw_line: str) -> tuple[str, Decimal, int] | tuple[None, str]:
    parts = raw_line.split()
    if len(parts) != 3:
        return None, "Нужно ввести ровно 3 значения: название цена количество (например: Хлеб 250 2)."

    name, price_raw, qty_raw = parts

    try:
        price = Decimal(price_raw.replace(",", "."))
    except InvalidOperation:
        return None, f"Некорректная цена '{price_raw}': ожидалось число."

    if not price.is_finite() or price <= 0:
        return None, "Цена должна быть больше 0."

    try:
        qty = int(qty_raw)
    except ValueError:
        return None, f"Некорректное количество '{qty_raw}': ожидалось целое число."

    if qty <= 0:
        return None, "Количество должно быть больше 0."

    return name, price, qty


def calculate_discount(subtotal: Decimal) -> Decimal:
    if subtotal >= Decimal("30000"):
        return subtotal * Decimal("0.10")
    if subtotal >= Decimal("10000"):
        return subtotal * Decimal("0.05")
    return Decimal("0.00")


def print_receipt(items: list[tuple[str, Decimal, int]]) -> None:
    line_width = 40
    subtotal = Decimal("0.00")

    for name, price, qty in items:
        line_total = price * qty
        subtotal += line_total
        print(f"{name:<16} {qty} x {price:>6.2f} = {line_total:>8.2f}")

    discount = calculate_discount(subtotal)
    total = subtotal - discount

    print("-" * line_width)
    print(f"{'Итого:':<28}{subtotal:>12.2f}")
    print(f"{'Скидка:':<28}{discount:>12.2f}")
    print(f"{'К оплате:':<28}{total:>12.2f}")


def main() -> None:
    items: list[tuple[str, Decimal, int]] = []
    print("Введите позиции (название цена количество). Пустая строка — завершить ввод.")

    while True:
        raw = input("> ").strip()
        if not raw:
            break

        parsed = parse_item(raw)
        if parsed[0] is None:
            print(f"Ошибка: {parsed[1]}")
            continue

        name, price, qty = parsed  # type: ignore[misc]
        items.append((name, price, qty))

    print_receipt(items)


if __name__ == "__main__":
    main()