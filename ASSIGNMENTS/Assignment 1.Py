# AASIGNMENT 1: PYTHON OPERATORS

#  Arithmetic Operators
print("Part 1: Arithmetic Operators")

a = 15
b = 4

print("Addition: a + b =", a + b)
print("Subtraction: a - b =", a - b)
print("Multiplication: a * b =", a * b)
print("Division: a / b =", a / b)
print("Floor Division: a // b =", a // b)
print("Modulus: a % b =", a % b)
print("Exponentiation: a ** b =", a ** b)


# Arithmetic Assignment Operators
print("Part 2: Arithmetic Assignment Operators")

x = 10
print("Initial value of x:", x)

x += 5
print("After x += 5:", x)

x *= 2
print("After x *= 2:", x)

x -= 4
print("After x -= 4:", x)

x /= 2
print("After x /= 2:", x)


# COMPARISION OPERATORS
print("Part 3: Comparison Operators")

a = 7
b = 10

print("a == b:", a == b)
print("a != b:", a != b)
print("a > b:", a > b)
print("a < b:", a < b)
print("a >= b:", a >= b)
print("a <= b:", a <= b)


# LOGICAL OPERATORS
print("Part 4: Logical Operators")

x = True
y = False

print("x and y:", x and y)
print("x or y:", x or y)
print("not x:", not x)


# MEMBERSHIP OPERATORS
print("Part 5: Membership Operators")

institute = "Saylani Mass IT"

print("’s’ in institute:", "s" in institute)
print("'Saylani' in institute:", "Mass" in institute)
print("'Saylani' not in institute:", "Saylani" not in institute)


# IDENTITY OPERATORS
print("Part 6: Identity Operators")

a = 5
b = 5
c = 1000

print("a is b:", a is b)
print("a is c:", a is c)
print("c is not b:", c is not b)


#BONUS CHALLENGE
print("Bonus challenge")

# taking username and pswd as input
username = input("enter username: ")
password = input("enter password: ")      

# COMPARE WITH GIVEN USERNAME AND PASSWORD
if username == "Talha" and password == "Axiom123":
      print("Executing")
else:
    print("Invalid")
