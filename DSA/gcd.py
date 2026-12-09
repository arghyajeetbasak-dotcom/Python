a=int(input("Enter first number: "))
b=int(input("Enter second number: "))
while(a>0 and b>0):
    if a>b:
        a=a%b
    else:
        b=b%a
if b==0:
    print(a)
else:
    print(b)