import math

def dydx(x, y):
    return (1 + y) / math.tan(x)

def runge_kutta(x0, y0, xn, h):
    results = []
    x, y = x0, y0

    while x <= xn:
        results.append((x, y))

        k1 = h * dydx(x, y)
        k2 = h * dydx(x + h/2, y + k1/2)
        k3 = h * dydx(x + h/2, y + k2/2)
        k4 = h * dydx(x + h, y + k3)

        y += (k1 + 2*k2 + 2*k3 + k4) / 6
        x += h

    return results
