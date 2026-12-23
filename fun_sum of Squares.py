def sumSquares(numbers):
    total=0
    for num in numbers:
        total=total+(num*num)
    return total
list=[2,3,4,4]
print("Sum of Squers=",sumSquares(list))
