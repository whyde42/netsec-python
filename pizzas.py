pizzas = ['pepperoni', 'cheese', 'vegetable']
friends_pizzas = pizzas[:]

friends_pizzas.append('mushroom')

for pizza in pizzas:
    print("\nI like " + pizza.title() + " pizza.")
print("\nI really love pizza!")

for pizza in friends_pizzas:
    print("\nMy friend likes " + pizza.title() + " pizza.")
print("\nMy friend really loves pizza!")
