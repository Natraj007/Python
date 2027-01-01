'''a = float(input("Enter the first number:"))
b = float(input("Enter the second number:"))

print(f"First number: {a:.2f}")
print(f"Second number: {b:.2f}")'''

'''print("\n--- Arithmetic Operators ---")

print(f"Addition: {a+b}")
print(f"Substraction: {a-b}")
print(f"Multiplicaton: {a*b}")
print(f"Division: {a/b}")
print(f"Floor Division: {a//b}")
print(f"Modulus (Remainder): {a%b}")
print(f"Exponentiation: {a**b}")*/'''

'''print("\n--- Comparision Operators ---")

print(f"Are numbers equal? {a == b}")
print(f"Are numbers different? {a != b}")
print(f"Is first number greater? {a > b}")
print(f" Is first number smaller? {a < b}")'''

'''print("\n--- Logical Operators ---")

print(f"Both conditions true? {a > 10 and b < 5}")
print(f"At least one condition is true? {a > 20 or b < 5}")
print(f"Is first number not greater than second? {not a > b}")'''

print("\n--- Membership Operators ---")

languages = "Python, Java, C++"

language = input("Enter a programming language: ")

print(f"Is the language available? {language in languages}")
print(f"Is the language NOT available? {language not in languages}")