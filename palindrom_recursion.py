"""def palindrom(n):
    if n==n[::-1]:
        return "palindrom"
    else:
        return "not a palindrom"

print(palindrom("RADAR"))"""



def palindrom(name):
    if name==name[::-1]:
        return "palindrom"
    return "not a palindrom"
name=input("Enter a name:")
print(name, ":", palindrom(name))
