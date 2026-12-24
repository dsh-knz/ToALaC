def zero(x):
    return 0


def successor(x):
    return x + 1


def recursion(n, base, step):
    result = base
    for _ in range(n):
        result = step(result)
    return result


def add(a, b):
    # Сложение по двоичным разрядам: XOR и перенос.
    # Число шагов ограничено длиной чисел + 1.
    n = successor(max(a.bit_length(), b.bit_length()))
    for _ in range(n):
        if b == 0:
            break
        a, b = a ^ b, (a & b) << 1
    return a


def multiply(a, b):
    return recursion(b, zero(a), lambda r: add(r, a))


def power(a, b):
    return recursion(b, successor(zero(a)),
                     lambda r: multiply(r, a))


def f(x):
    return power(x, x)


if __name__ == "__main__":
    while True:
        value = input("Введите x (x >= 0, q - выход): ").strip()
        if value.lower() == "q":
            break
        try:
            x = int(value)
            if x < 0:
                print("Ошибка: x должен быть неотрицательным")
            else:
                print("Результат:", f(x))
        except ValueError:
            print("Ошибка: введите целое число")
