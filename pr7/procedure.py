def sample(a, b):
    x = a + 2
    y = b - 1
    z = x + y
    if z > 0:
        t = z + 1
    else:
        t = 1 - z
    r = t * x
    s = r + 1
    u = x - y
    v = u * 2
    w = v + x
    result = w + s
    print(f"x = {x}, y = {y}, z = {z}, t = {t}")
    print(f"r = {r}, s = {s}, u = {u}, v = {v}, w = {w}")
    return result


if __name__ == "__main__":
    print("Примеры выполнения процедуры (a > 0, b < 0)")
    for a, b in [(1, -3), (1, -2), (4, -1)]:
        print(f"\na = {a}, b = {b}")
        print("result =", sample(a, b))
