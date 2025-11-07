import math

def f(x):
    return 2*x - 3*math.sin(2*x) - 1

def f_prime(x):
    return 2 - 6*math.cos(2*x)  # Для методу Ньютона

# Метод половинного ділення
def bisection(a, b, eps):
    while (b - a) / 2 > eps:
        c = (a + b) / 2
        if f(a) * f(c) < 0:
            b = c
        else:
            a = c
    return (a + b) / 2

# Метод дотичних (Ньютона)
def newton(x0, eps):
    while abs(f(x0)) > eps:
        x0 = x0 - f(x0) / f_prime(x0)
    return x0

# Метод хорд
def secant(a, b, eps):
    x0, x1 = a, b
    while abs(x1 - x0) > eps:
        x2 = x1 - f(x1)*(x1 - x0)/(f(x1) - f(x0))
        x0, x1 = x1, x2
    return x1
