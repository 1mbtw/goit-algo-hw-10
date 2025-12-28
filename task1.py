import pulp


def main():
    model = pulp.LpProblem("Maximize_Production", pulp.LpMaximize)

    lemonade = pulp.LpVariable("Lemonade", lowBound=0, cat="Integer")
    fruit_juice = pulp.LpVariable("Fruit_Juice", lowBound=0, cat="Integer")

    model += lemonade + fruit_juice

    model += 2 * lemonade + fruit_juice <= 100
    model += lemonade <= 50
    model += lemonade <= 30
    model += 2 * fruit_juice <= 40

    model.solve()

    print("Status:", pulp.LpStatus[model.status])
    print("Lemonade:", lemonade.value())
    print("Fruit Juice:", fruit_juice.value())
    print("Total:", pulp.value(model.objective))


if __name__ == "__main__":
    main()
