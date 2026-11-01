# Prints the number 1 to 50 skipping any multiples of 3
for i in range(1,51):
    if i % 3 == 0:
        continue
    else:
        print(i)