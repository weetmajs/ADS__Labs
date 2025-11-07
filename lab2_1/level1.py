import math

def func(x):
    return math.sqrt(x*x + 9) / math.exp(0.1 * x)

def left_rect_integration(a, b, h):
    x = a
    result = 0
    while x < b:
        result += func(x)
        x += h
    return result * h
