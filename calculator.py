
#type conversion
a = int(input("Enter value for X: "))
b = int(input("Enter value for y: "))

print(a + b)

#float
x = float(input("Enter value for x: "))
y = float(input("Enter value for y: "))

##round method round()

z = round(x + y, 2)

print(f"{z:,}")

#this is same as
print(round(z, 2))
print(f"{z:.2f}")