
flag = 0
for i in range(3):
    password = input("Enter Your Password")
    
    if password == "333":
        print("Login succesfully")
        flage=1
        break
    else:
        print("Wrong Attempt")
        
if not flag:
    print("Account Locked")
    