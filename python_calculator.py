
#!/usr/bin/env python
# coding: utf-8

# In[1]:


def get_number(prompt):
    while True:
        try:
            number = float(input(prompt))
            return number
        except ValueError:
            print("Please enter a valid number.")

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

again = "yes"

while again == "yes":
    a = get_number("First number: ")
    b = get_number("Second number: ")
    operation = input("Enter +, -, * or /: ").strip()

    if operation == "+":
        result = add(a, b)
    elif operation == "-":
        result = subtract(a, b)
    elif operation == "*":
        result = multiply(a, b)
    elif operation == "/":
        result = divide(a, b)
    else:
        result = "Unknown operation"

    print("Result:", result)
    again = input("Calculate again? (yes/no): ").strip().lower()

print("Calculator closed.")

