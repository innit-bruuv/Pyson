# Print multiplication table (1x to 10x) for a number the user inputs
num = float(input("Type a number. >> "))
for i in range(10):
    i = i+1
    print(str(num*i))