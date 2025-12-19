print("choice 1:Add")
print("choice 2:Sub")
print("choice 3:Mul")
print("choice 4:Div")
choice=int(input("Enter your choice:"))
n1=int(input("Enter a number:"))
n2=int(input("Enter a number:"))

if choice==1:
    a=n1+n2
    print("Add:",a)
elif choice==2:
    s=n1-n2
    print("Subtraction:",s)
elif choice==3:
    m=n1*n2
    print("Multiplication:",m)   
elif choice==4:
    d=n1/n2
    print("Division:",d) 
else:
    print("Invalid choice")    