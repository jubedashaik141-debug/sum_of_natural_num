def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)




while True:
    print("Enter\n1. FACT\n2. NCR\n3. SUM OF L\n4. SQ OF L\n5. EXIT")
    ch = int(input("Enter a number : "))
    match ch :
        case 1:
            num = int(input("Enter a number to find its factorial : "))
            fact = factorial(num)
            print("Factorial of ",num," is ",fact)
        case 2:
            n = int(input("Enter a value of n : "))
            r = int(input("Enter a value of r : "))
            nCr = factorial(n)/(factorial(r)*factorial(n-r))
            print("nCr value =", nCr)
        case 3:
            s=0
            l=[1,2,3,4,5,6]
            for i in l:
                s+=i
            print("Sum of elements in list is ",s)
        case 4:
            s=0
            l=[1,2,3,4,5,6]
            for i in l:
                s+=i*i
            print("Sum of square of elements in list is ",s)
        case 5:
            break      




