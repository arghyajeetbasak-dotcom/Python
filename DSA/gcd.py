num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
while(num1>0 and num2>0):
    if(num1>num2):
        num1=num1%num2
    else:
        num2=num2%num1
if(num1==0):
    print(f"GCD = {num2}")
else:
    print(f"GCD = {num1}")