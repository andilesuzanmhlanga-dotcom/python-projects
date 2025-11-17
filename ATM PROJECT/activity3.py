UserName = "Thabz45"
PassWord = "12345"
for i in range(3):
        username = input("Type your username: ")
        password = input("Type your password: ")

        if username == UserName and password == PassWord:
            print("Logging In")
        break
        else:
        print("wrong username or password")  
else:
    print("too many attempts slima")