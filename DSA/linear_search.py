target=int(input("Enter the element to search: "))
nums=[56,12,7,4,9,23,34,2]
n=len(nums)
for i in range(0,n):
    if(nums[i]==target):
        print(f"{target} found at index {i}")
        break
else:
    print(f"{target} not found")