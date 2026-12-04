n=int(input("Enter the number: "))
total=0
for i in range(1,n+1):
    if(n%i==0 and i!=n):
        total+=i
if (total==n):
    print(f"{n} is a perfect number")
else:
    print(f"{n} is not a perfect number")