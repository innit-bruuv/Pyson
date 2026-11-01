bill=input('What is the total bill? ')
tip_percent=input('Tip Percentage? ')
people_num=input('Number of people? ')
print()
print('Bill: ' + bill)
tip=(float(tip_percent)/100)*float(bill)
print('Tip: ' + str(tip))
total=float(bill) + float(tip)
print('Total: ' + str(total))
print('Each person pays: ' + str(float(total)/float(people_num)))

# Improvement:
# instead of repeatedly converting the variable data to float, get the variable input in float
bill=float(input('What is the total bill? '))