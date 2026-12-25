

print("hello world")
print("HELLO WORLD 12345")


while True:
    try:
        x = int(input("Please enter a number: "))
        print("%s squared is %s" % (x, x**2))
        break
    except ValueError:
        print("Please enter a valid number!")
        
