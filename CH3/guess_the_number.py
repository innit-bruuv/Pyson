import random

print('########################')
print('### Guess the Number ###')
print('########################')
print()

win=0
lose=0

while True:
    print('(p)lay, (q)uit or (v)iew score')
    to_do=input('p, q or v? >>')
    print()
    if to_do=='q' or to_do=='Q':
        break
    elif to_do=='v' or to_do=='V':
        print('Win = ' + str(win) + ', Lose = ' + str(lose))
        print()
        print()
    elif to_do=='p' or to_do=='V':
        print("I'm thinking of a number between 1 and 100")
        rand_num=random.randint(1,101)
        print()
        print('You have 10 attempts to guess')
        for guess_taken in range(0,10):
            guessed_num=int(input('Take your guess >>'))
            if guessed_num == rand_num:
                print('Correct guess, you win!!')
                print()
                break
            elif guessed_num >= (rand_num + 10):
                print('Too high, guess lower')
                print()
            elif guessed_num <= (rand_num - 10):
                print('Too low, guess higher')
                print()
            elif guessed_num < rand_num:
                print('Little higher')
                print()
            elif guessed_num > rand_num:
                print('Little lower')
                print()
        if guessed_num == rand_num:
            print('YOU WIN!!!')
            win=win+1
        else:
            print('YOU LOSE!!!')
            lose=lose+1
print('Quitting....')