"""
Q1)Swapping two numbers without using 3rd variable"""
def Q01():
    a = 10
    b = 20

    a = a + b
    b = a - b
    a = a - b

    print("a =", a)
    print("b =", b)
#Q01()


"""
Q2)Calculate simple interest """
def Q02():
    amount = float(input("Enter principal amount : "))
    interest = float(input("Enter rate of interest  : "))
    years = float(input("Enter number of years  : "))


    si_interest = (amount * interest * years)/100
    print(f"Simple interest on {amount} at r.o.e {interest} in {years} years is {si_interest} ")
#Q02()