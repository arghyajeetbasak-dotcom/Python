n=int(input("Enter the number: "))
m=n
largest=0
while(m!=0):
    digit=m%10
    if(digit>largest):
        largest=digit
    m=m//10
print(f"Largest digit = {largest}")