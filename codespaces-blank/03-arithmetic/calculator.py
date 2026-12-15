# Read two numbers
a = float(input("Enter the first number: "))
b = float(input("Enter the second number: "))
# Print the sum, difference, product and quotient
if b != 0:
    print("Quotient:", a / b)
else:
    print("Cannot divide by zero")
print("Sum:", a + b)
print("Difference:", a - b)
print("Product:", a * b)
print("Quotient:", a / b)