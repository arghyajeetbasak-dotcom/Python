class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        n=len(nums)
        temp=[]
        for i in range(0,n):
            if(nums[i]!=0):
                temp.append(nums[i])
        z=len(temp)
        for i in range(0,z):
            nums[i]=temp[i]
        for i in range(z,n):
            nums[i]=0
arr=[3,9,0,2,7,0,0,4,13,29]
o=Solution()
o.moveZeroes(arr)