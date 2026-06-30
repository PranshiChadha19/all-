# 1. Swap without using a third variable
print("1. Swap without third variable")
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

a = a + b
b = a - b
a = a - b

print("After swapping:")
print("a =", a)
print("b =", b)


# 2. Swap using XOR
print("\n2. Swap using XOR")
x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

x = x ^ y
y = x ^ y
x = x ^ y

print("After swapping:")
print("x =", x)
print("y =", y)


# 3. Double a number using left shift
print("\n3. Double a number using left shift")
n = int(input("Enter a number: "))
print("Double =", n << 1)


# 4. Check if two numbers have different signs
print("\n4. Check different signs")
p = int(input("Enter first number: "))
q = int(input("Enter second number: "))

if (p ^ q) < 0:
    print("Numbers have different signs.")
else:
    print("Numbers have the same sign.")


# 5. Divide without using /
print("\n5. Divide without using /")
dividend = int(input("Enter dividend: "))
divisor = int(input("Enter divisor: "))

if divisor == 0:
    print("Division by zero is not allowed.")
else:
    quotient = dividend // divisor
    remainder = dividend % divisor
    print("Quotient =", quotient)
    print("Remainder =", remainder)