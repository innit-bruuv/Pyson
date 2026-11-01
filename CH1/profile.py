# Getiing user info to create profile
print('Hello, What is your name?')
user_name=input('>>')
print('What is your age?')
user_age=input('>>')
print('What is your favourite food?')
user_fav_food=input('>>')
print('What is your favourite number?')
user_fav_num=input('>>')

print()     # prints empty line

# Printing user profile
print('====== YOUR PROFILE ======')
print()
print('Hello, ' + user_name + '!')
print('Your name has ' + len(user_name) + ' characters.')
print('You are currently ' + user_age + ' years old.')
print('Next year you will be ' + str(int(user_age) + 1) +  ' years old.')
print()
print('Your favourite food is  ' + user_fav_food + '.')
print('Your favourite number is ' + user_fav_num + '.')
print()
print('If your favourite number is doubled, it becomes ' + str(int(user_fav_num) * 2) + '.')
print('If your favourite number is squared, it becomes ' + str(int(user_fav_num) ** 2) +'.')
print()
print('==========================')