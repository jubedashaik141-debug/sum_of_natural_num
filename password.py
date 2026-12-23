"""import re
password=input("Enter password:")
pattern=r'^[A-Za-z0-9@?._]{8,}$'
if re.match(pattern,password):
    print("valid passoword")
else:
    print("Invalid passord")"""



import re
email = input("Enter Email : ")
pattern = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
if re.match(pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")
          
