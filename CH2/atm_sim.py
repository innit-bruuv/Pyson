print('---------- ATM SIMULATOR ----------')
print()

balance=int(10000)
print('Balance = Rs ' + str(balance))
print()
print('1. Check Balance')
print('2. Deposit Money')
print('3. Withdraw Money')
print()
print('What would you like to do?')
to_do=int(input('1, 2 or 3? >> '))

if to_do==1:
    print('Your balance is Rs ' + str(balance))
elif to_do==2:
    deposit=float(input('How much money do you want to deposit? >> '))
    if deposit<=0:
        print('Invalid Amount!!')
    else:
        balance=balance+deposit
        print('Rs ' + str(deposit) + ' Deposited!')
elif to_do==3:
    withdraw=float(input('How much money do you want to withdraw? >> '))
    if withdraw<=0 or withdraw>balance:
        print('Invalid Amount!!')
    else:
        balance=balance-withdraw
        print('Rs ' + str(withdraw) + ' Withdrawn!')
if to_do!=1:
    if balance==0:
        print('Your account is empty!')
    elif balance>50000:
        print('High Balance (>Rs 50,000)')
    else:
        print('Your account balance is Rs ' + str(balance))