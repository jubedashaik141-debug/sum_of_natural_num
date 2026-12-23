def calc_bill(price,qty=1,disscount=0):
    total=price*qty
    return total-total*disscount/100
print(calc_bill(250,30))
print(calc_bill(150,25,10))
print(calc_bill(qty=3,price=100))
