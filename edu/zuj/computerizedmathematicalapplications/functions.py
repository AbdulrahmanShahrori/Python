import math

def greet():
    print("Hello!")

greet()

print("")

def greet(name):
    print("Hello, " + name)

greet("Abdulrahman")

print("")

def add(a, b):
    return a+b

result = add(1, 2)

print(result)

print("")

def square(x):
    return x**2

print(square(3))

print("")

def f():
    print(3)

f()

print("")

def g(x):
    return x**3 + 2 * x**2 - 7 * x - 11

print(g(2.51718))

print("")

def h(x):
    if(x % 2 == 0):
        return "even"

    else:
        return "odd"

print(h(3))

print(h(6))

print("")

def j(x):
    if(x > 0):
        return x ** 3 + 2 * x ** 2 - 7 * x -11

    else:
        return x ** 2 - 7 * x - 1

print(j(1))

print(j(3))

print(j(-1))

print("")

def k(n):
    for i in range(1, n):
        if i % 2 == 0:
            print(i)

k(8)

print("")

def A(x, y, z):
    return (x + y + z) / 3

print(A(4, 6, 8))

print("")

print(math.sqrt(9))

print("")

print(math.pow(2.718, 2))

print("")

print(math.pi)

print("")

r = 4

a = (r ** 2) * math.pi

print(a)

print("")

print(math.sin(math.pi / 2))

print("")

print(math.tan(math.pi / 4))

print("")

print(math.cos(math.pi/6))

print("")

print(math.exp(1))

print("")

print(math.floor(1.9))

print("")

print(math.ceil(1.1))

print("")

print(math.fabs(-67))

print("")

print(math.factorial(4))

print("")