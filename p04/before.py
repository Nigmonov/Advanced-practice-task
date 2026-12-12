def price(t, n, v):
    if t == 1:
        p = 100 * n
    elif t == 2:
        p = 180 * n
    if v:
        p = p * 90 // 100
    return p
