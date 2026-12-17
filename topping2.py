prompt = "\nWelcome to the Pizza Shop! Please select a topping!"
prompt += "\n(Enter 'quit' when you are finished.)\n"
prompt += ">"
active = True
while active:

    topping = input(prompt)

    if topping == 'quit':
        active = False
    else:
        print(f"Adding {topping} to your pizza!")