n = int(input("Enter the number of inputs: "))

x = list(map(int, input("Enter x values: ").split()))
y = list(map(int, input("Enter y values: ").split()))

print("x:", x)
print("y:", y)

l1 = []

for i in range(len(x)):
    l1.append(x[i] * y[i])

print("x*y:", l1)

l2 = []

for i in range(len(x)):
    l2.append(x[i] ** 2)

print("x*x:", l2)


def sumx(x):
    sum_x = 0

    for i in x:
        sum_x = sum_x + i

    return sum_x


def sumy(y):
    sum_y = 0

    for i in y:
        sum_y = sum_y + i

    return sum_y


def sumxy(l1):
    sum_xy = 0

    for i in l1:
        sum_xy = sum_xy + i

    return sum_xy


def sumsq(l2):
    sum_sq = 0

    for i in l2:
        sum_sq = sum_sq + i

    return sum_sq

sx = sumx(x)
sy = sumy(y)
sxy = sumxy(l1)
ssq = sumsq(l2)

print("Sum of x:", sx)
print("Sum of y:", sy)
print("Sum of x*y:", sxy)
print("Sum of x^2:", ssq)


m = ((n * sxy) - sx*sy) / ((n * ssq) - ((sx)**2)) 
c = ((sy - (m * sx)) / n) 


print("The value of m is :- ", m, "The value of c is :- ", c) 
p = int(input("Enter any value according the list to get the corresponding equation :- ")) 

# Corrected by making this a proper f-string
print(f"y = {m * p} + {c}") 
k=m*p+c
print(f'y=',k)

print("\n\n")
