reg_login=input("Create login - ")
reg_password=input("Create password - ")
print("")
print("Registration successful!")
print("")
#registration

factors=0 #count of security steps. Success = 2
tries=4 #user have 4 attempts for login

while factors < 1 and tries > 0:
    user_login=input("Enter your login - ")
    tries -= 1
    if user_login == reg_login:
        factors += 1
        tries = 4
        print("")
    else:
        print("Incorrect login. You have", tries, "attempts.")
#login check

while factors < 2 and tries > 0:
    user_password=input("Enter your password - ")
    tries -= 1
    if user_password == reg_password:
        factors += 1
        tries = 4
        print("")
    else:
        print("Incorrect password. You have", tries, "attempts.")
#password check

if factors == 2:
    print("You have succcessfully logged in!")