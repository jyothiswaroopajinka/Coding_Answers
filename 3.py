def next_greater_permutation(nums):
    n = len(nums)
    i = n-2
    while(i >=0 and nums[i] >= nums[i+1]):
        i = i-1

    if i>=0:
        j = n-1
        while (nums[j] <= nums[i]):
            j -=1
            #print(nums[j])
        nums[i], nums[j] = nums[j], nums[i]
        #print(nums[i], nums[j])
    l, r = i+1, n-1

    while l < r:
        nums[l], nums[r] = nums[r],nums[l]
        l+=1
        r -=1
    #     print("in loop",nums)
    # print("ansss")
    print("ans",nums)
    return nums
        




#nums = [3,2,1]
nums = [1,2,3]
print(next_greater_permutation(nums))   