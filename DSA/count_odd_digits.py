n=int(input("Enter the number: "))
m=n
count=0
while(m!=0):
    digit=m%10
    if(digit%2!=0):
        count+=1
    m=m//10
print(f"Number of odd digits: {count}")