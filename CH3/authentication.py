password = "Secret"
print("Welcome USER,")
print("Type the password to authorize and continue.")
inp = ''
while True:
    inp = input("Password: ")
    if inp == password:
        break
    else:
        print("Incorrect Password")
        continue
print("Authentication Confirmed!")