def Bubblesort(nums):
    L=len(nums)
    for i in range(L):
        if nums[0]>nums[1]:
           nums[0], nums[1] = nums[1], nums[0]

    return nums
nums = [5, 4, 3, 1, 2]
print(Bubblesort(nums))