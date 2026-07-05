salary=int(input("salary:"))
age=int(input("age:"))
if(salary>=20000 or age<=25):
    loan=int(input("Loan:"))
    if(loan<=50000):
        print("you are eligible for loan")
    else:
         print("maximul loan amount is 50000")

else:
    print("you are not eligible")

