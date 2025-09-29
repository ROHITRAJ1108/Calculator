# calculator

number_1=int(input("enter the first number : "))
sign=input("inter the sign : ")
number_2=int(input("enter the second number : "))
if sign=="*":
    print("your result : ",number_1*number_2)
elif sign=="-":
    print("your result : ",number_1-number_2)
elif sign=="+":
    print("your result : ",number_1+number_2)
elif sign=="/":
    print("your result : ",number_1/number_2)
