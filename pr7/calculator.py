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
    return recursion(b, a, successor)


def multiply(a, b):
    return recursion(b, zero(a), lambda r: add(r, a))


def power(a, b):
    return recursion(b, successor(zero(a)),
                     lambda r: multiply(r, a))


def f(x):
    return power(x, x)


if __name__ == "__main__":
    try:
        x = int(input("Введите x (x >= 0): "))
        if x < 0:
            print("Ошибка: x должен быть неотрицательным")
        else:
            print("Результат:", f(x))
    except ValueError:
        print("Ошибка: введите целое число")
