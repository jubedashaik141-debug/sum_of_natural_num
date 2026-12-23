def factorial(fact=5):
    result = 1
    for i in range(1, fact + 1):
        result = result * i

    return result

print(factorial)  
