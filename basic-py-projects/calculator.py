def add(a, b, c):
    return a + b + c

def subtract(a, b, c):
    return a - b - c

def multiply(a, b, c):
    return a * b * c

def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero"
    return a / b

print("Simple Calculator")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

choice = input("Enter choice (1/2/3/4): ")
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
c = float(input("Enter third number: "))

if choice == '1':
    print("Result:", add(a, b, c))
elif choice == '2':
    print("Result:", subtract(a, b, c))
elif choice == '3':
    print("Result:", multiply(a, b, c))
elif choice == '4':
    print("Result:", divide(a, b))
else:
    print("Invalid choice")