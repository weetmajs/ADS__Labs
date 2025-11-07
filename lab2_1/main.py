from level1 import left_rect_integration
from level2 import bisection, newton, secant
from level3 import runge_kutta

# Level 1
print("=== LEVEL 1 ===")
res1 = left_rect_integration(3, 8, 1.0)
print(f"Integral result (left rectangles): {res1:.6f}\n")

# Level 2
print("=== LEVEL 2 ===")
eps = 1e-5
root_bis = bisection(0, 3, eps)
root_new = newton(2, eps)
root_sec = secant(0, 3, eps)

print(f"Bisection root: {root_bis:.6f}")
print(f"Newton root: {root_new:.6f}")
print(f"Secant root: {root_sec:.6f}\n")

# Level 3
print("=== LEVEL 3 ===")
sol = runge_kutta(1, 0, 2, 0.1)
for x, y in sol:
    print(f"x = {x:.1f}, y = {y:.6f}")
