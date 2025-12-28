# goit-algo-hw-10

## Task 1 - Production optimization

Goal: make as many drinks as possible with limited resources.

Constraints:
- Water: `2*Lemonade + 1*Fruit_Juice <= 100`
- Sugar: `1*Lemonade <= 50`
- Lemon juice: `1*Lemonade <= 30`
- Fruit puree: `2*Fruit_Juice <= 40`

Optimal plan (integer units):
- Lemonade = 30
- Fruit Juice = 20
- Total = 50

## Task 2 - Monte Carlo integration

Function: f(x) = x^2, interval [0, 2].

I use Monte Carlo and compare with `quad`.

Plot:
- To show the plot, set `show_plot = True` in `task2.py`.
- To hide the plot, set `show_plot = False`.

Example run (seed=42, samples=100000):
- Monte Carlo result: 2.6694938517
- quad result: 2.6666666667
- Absolute error: 0.0028271850

Conclusion:
- Monte Carlo is close to quad.
- With more samples the error goes down.
