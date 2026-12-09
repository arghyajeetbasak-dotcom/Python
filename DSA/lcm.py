n1=int(input("Enter first number: "))
n2=int(input("Enter second number: "))
prod=n1*n2
while(n1>0 and n2>0):
    if(n1>n2):
        n1=n1%n2
    else:
        n2=n2%n1
if n1==0:
    lcm=prod//n2
else:
    lcm=prod//n1
print(lcm)