#1
firstname  = input("Enter your first name  : ")
lastname = input("Enter your last name : ")
if firstname != "" and lastname != "" :
    print("Welcome",firstname,lastname,"!")
else:
    print("Both fist and last name must be provided ! ")
#2
username = input("Enter your username : ")
passwrod = input("Enter your password : ")
if passwrod == "password123" and username == "admin" :
    print ("Login successful ! ")
elif username != "admin" and passwrod == "password123":
    print("Invalid username ! ")
else : 
    print("Invalid password ! ")
