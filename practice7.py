user="Jon Snow"
Password=6789

attempt=1
while attempt<=3:
    input_user=str(input("Enter username: "))
    input_password=int(input("Enter password: "))
    for i in range(1):
      if input_user==user:
       if input_password==Password:
        print("Login Successful")
        break
        exit()
       else:
        print("Incorrect Password")
    else:
        print("Login Failed")
    attempt+=1
else:
 print("Account locked. Try again later.")
 