

num1=float(input("enter first number: "))
num2=float(input("enter second  number: "))
operator=input("operators are +,-,*,/,//,%,**: ")
if operator=="+":
    result=num1+num2
elif operator=="-":
     result=num1-num2
elif operator=="*":
     result=num1*num2
elif operator == "/":
     if num2!=0:
        result=num1/num2
     else:
         "error value can't divided by zero"
elif operator=="//":
    if num2!=0:
       result=num1//num2
    else:
       "invalid operator"

elif operator=="%":
     result=num1%num2
elif operator=="**":
     result=num1**num2
else:
     print("invalid operator")

print("result",result)



