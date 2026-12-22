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
    w = v - x
    result = w + s
    return result
