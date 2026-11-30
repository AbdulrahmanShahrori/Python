for i in range(7):
    print(i)

print("")

for i in range(3, 7):
    print(i)

print("")

for i in range(1, 7, 2):
    print(i)

sum = 0

for i in range(1, 8):
    sum += i

avg = sum / 8

print(sum)

print(avg)

print("")

for n in range(1,11):
    if(n % 2 == 0):
        print(n)

print("")

for i in range(1, 4):
    for j in range(2, 5):
        print(i, j)

print("")

n = 5

for i in range(1, 11):
    print(n, " x ", i, " = ", n * i)

print("")

x = 2

while x <= 5 and x >= 2:
    print(x)
    x += 1

print("")

while x >= 2 and x <= 10:
    print(x)
    x += 5

print("")

for i in range(5):
    if(i == 2):
        continue
    print(i)

print("")

for i in range(1, 20):
    if i > 7:
        break
    if i % 2 == 0:
        print(i)

print("")