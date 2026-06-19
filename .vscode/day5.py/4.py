def Bubblesort(nums):
    L=len(nums)
    c=0
    for j in range(L):
        for i in range(L-1-j):
            if nums[i]> nums[i+1]:
                nums[i],nums[i+1]=nums[i+1],nums[i]
            print(c,j,i,nums)
    return nums
nums = [5,4,3,1,2]
print(Bubblesort(nums))