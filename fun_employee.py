def allowances(hra,ta,da):
    alo_amt(hra+ta+da)
    print(f"Allowences amount:{alo_amt}")
    return alo_amt

def deduction(loan,pt):
    ded_amt(loan+pt)
    print(f"Deduction Amount:{ded_amt}")
    return ded_amt

def grossal(basic,allow):
    gro_amt(basic+allow)
    print(f"Grossal Amount:{gro_amt})
    return gro_amt

def netsal(gro,ded):
    net_amt(gro+ded)
    print(f"netsel Amount:{net_amt})
    return net_amt

Employee_Id=int(input("Enter a Employee Id:"))
basic=float(input("Enter basic salary:"))
ta=float(input("Enter TA amount:"))
da=float(input("Enter DA amount:"))















