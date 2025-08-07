import math

class Fraction:
    def __init__(self, numerator: int, denominator: int):
        if not isinstance(numerator, int) or not isinstance(denominator, int):
            raise TypeError("Чисельник і знаменник мають бути цілими числами.")
        if denominator == 0:
            raise ValueError("Знаменник не може бути нулем.")

        if denominator < 0:
            numerator = -numerator
            denominator = -denominator

        gcd = math.gcd(numerator, denominator)
        self.numerator = numerator // gcd
        self.denominator = denominator // gcd

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self):
        return f"Fraction({self.numerator}, {self.denominator})"

    def __float__(self):
        return self.numerator / self.denominator

    def _to_fraction(self, value):
        return value if isinstance(value, Fraction) else Fraction(value, 1)

    def __add__(self, other):
        other = self._to_fraction(other)
        return Fraction(
            self.numerator * other.denominator + other.numerator * self.denominator,
            self.denominator * other.denominator
        )

    def __sub__(self, other):
        other = self._to_fraction(other)
        return Fraction(
            self.numerator * other.denominator - other.numerator * self.denominator,
            self.denominator * other.denominator
        )

    def __mul__(self, other):
        other = self._to_fraction(other)
        return Fraction(
            self.numerator * other.numerator,
            self.denominator * other.denominator
        )

    def __truediv__(self, other):
        other = self._to_fraction(other)
        if other.numerator == 0:
            raise ZeroDivisionError("Не можна ділити на нуль.")
        return Fraction(
            self.numerator * other.denominator,
            self.denominator * other.numerator
        )

    def __eq__(self, other):
        other = self._to_fraction(other)
        return self.numerator == other.numerator and self.denominator == other.denominator

    def __ne__(self, other):
        return not self == other

    def __lt__(self, other):
        other = self._to_fraction(other)
        return self.numerator * other.denominator < other.numerator * self.denominator

    def __le__(self, other):
        return self < other or self == other

    def __gt__(self, other):
        return not self <= other

    def __ge__(self, other):
        return not self < other

        # Приклад з тестом
if __name__ == "__main__":
    try:
        print("--- Тестування ініціалізації та представлення ---")
        x = Fraction(1, 2)
        y = Fraction(1, 4)
        z = Fraction(2, 4)
        negative_y = Fraction(1, -4)

        print(f"x = {x}")
        print(f"y = {y}")
        print(f"z (2/4 спрощено) = {z}")
        print(f"y з від'ємним знаменником = {negative_y}")
        print(f"Офіційне представлення x: {repr(x)}")

        print("\n--- Тестування математичних операцій ---")
        result_add = x + y
        print(f"{x} + {y} = {result_add}")

        result_sub = x - y
        print(f"{x} - {y} = {result_sub}")

        result_mul = x * y
        print(f"{x} * {y} = {result_mul}")

        result_div = x / y
        print(f"{x} / {y} = {result_div}")

        print("\n--- Тестування порівняння ---")
        print(f"{x} + {y} == Fraction(3, 4) -> {result_add == Fraction(3, 4)}")
        print(f"{z} == {x} -> {z == x}")
        print(f"{x} == {y} -> {x == y}")

        # Перевірка на помилку ділення на нуль
        print("\n--- Перевірка на помилку ZeroDivisionError ---")
        zero_fraction = Fraction(0, 5)
        try:
            x / zero_fraction
        except ZeroDivisionError as e:
            print(f"Очікувана помилка: {e}")

            # Перевірка на помилку ініціалізації
        print("\n--- Перевірка на помилку ValueError (знаменник = 0) ---")
        try:
            Fraction(1, 0)
        except ValueError as e:
            print(f"Очікувана помилка: {e}")

    except Exception as e:
        print(f"Виникла неочікувана помилка: {e}")