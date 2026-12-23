import re
email=input("Enter emial:")
pattern=r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
if re.fullmatch(pattern,email):
    print("Valid Email ID")
else:
    print("Invalid Email ID")
