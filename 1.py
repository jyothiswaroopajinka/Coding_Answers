
def find_min(nums):
    low = 0
    high = len(nums) - 1
    while low < high:
        m = (low + high)//2
        if nums[m] > nums[high]:
            low = m + 1
        else:
            high = m
    return nums[low]

nums = [3,4,5,1,2]
print(find_min(nums)) 

nums2 = [4, 5, 6, 7, 0, 1, 2]
print(find_min(nums2)) 