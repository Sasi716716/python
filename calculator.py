n1=int(input("Enter a value of n1:"))
ope=input("Enter a operator (+,-,*,/,%):")
n2=int(input("Enter a value of n2:"))
if ope =='+':
    print("Addition:",n1+n2)
elif ope =='-':
    print("Subtraction:",n1-n2)
elif ope =='*':
    print("Multiplication:",n1*n2)
elif ope =='/':
    print("Division:",n1/n2)
elif ope =='%':
    print("Moduis:",n1%n2)
else:
    print("Invalid operatoe please try again")