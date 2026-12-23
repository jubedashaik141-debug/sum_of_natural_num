import re
x=input("Enter any string:")
y=input("enter any string2:")
if (re.match(x,y)):
    print("matched....")
else:
    print("Not matched...")
