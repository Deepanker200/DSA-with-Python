def linear_search(nums,target):
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


nums=[45,66,11,23,89,90]
print("At position: ",linear_search(nums,23))