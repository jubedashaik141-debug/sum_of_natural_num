import re
email=input("enter email")
pattern=r'^[A-Za-z0-9]@.com{10}$,]
if re.fullmatch(email,pattern):
    print("valid email")
else:
    print("Not valid email")
