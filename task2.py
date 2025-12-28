import random
import numpy as np
import matplotlib.pyplot as plt
import scipy.integrate as spi


def f(x):
    return x ** 2


def draw_plot(a, b):
    x = np.linspace(a - 0.5, b + 0.5, 400)
    y = f(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, "r", linewidth=2)

    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color="gray", alpha=0.3)

    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel("x")
    ax.set_ylabel("f(x)")
    ax.axvline(x=a, color="gray", linestyle="--")
    ax.axvline(x=b, color="gray", linestyle="--")
    ax.set_title(f"Integration plot for f(x) = x^2 from {a} to {b}")
    plt.grid()
    plt.show()


def monte_carlo_integral(a, b, samples, seed=42):
    rng = random.Random(seed)
    total = 0.0
    for _ in range(samples):
        x = rng.uniform(a, b)
        total += f(x)
    return (b - a) * (total / samples)


def reference_integral(a, b):
    value, error = spi.quad(f, a, b)
    return value, error


def main():
    a = 0.0
    b = 2.0
    samples = 100000
    show_plot = True

    if show_plot:
        draw_plot(a, b)

    mc_value = monte_carlo_integral(a, b, samples)
    ref_value, ref_error = reference_integral(a, b)
    abs_error = abs(mc_value - ref_value)

    print(f"Monte Carlo result: {mc_value}")
    print(f"quad result: {ref_value}")
    print(f"quad error: {ref_error}")
    print(f"Absolute error: {abs_error}")

if __name__ == "__main__":
    main()
