def euler_method(f, x0, y0, h, steps):
    x = x0
    y = y0

    results = []

    for i in range(steps):
        y = y + h * f(x, y)
        x = x + h
        results.append((x, y))

    return results


def func(x, y):
    return x + y


x0 = 0
y0 = 1
h = 0.1
steps = 10

solution = euler_method(func, x0, y0, h, steps)

print("Euler Method Approximation:\n")
for x, y in solution:
    print(f"x = {x:.2f}, y = {y:.4f}")