def rotate(arr,left,right):
    while(left<right):
        arr[left],arr[right]=arr[right],arr[left]
        left+=1
        right-=1
arr=[3,9,5,6,7,2,10,9]
k=3
n=len(arr)
k=k%n
left=n-k
rotate(arr,left,n-1)
rotate(arr,0,left-1)
rotate(arr,0,n-1)
print(arr)