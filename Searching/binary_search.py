def binary_search(nums,target):
    left=0
    right=len(nums)-1

    while left<=right:
        middle=(left+right)//2

        if nums[middle]==target:
            return middle

        elif nums[middle]<target:
            left=middle+1

        else:
            right=middle-1

    return -1

print("At position: ",binary_search([11,23,45,66,89,90],11))
print("At position: ",binary_search([11,23,45,66,89,90],23))
print("At position: ",binary_search([11,23,45,66,89,90],45))
print("At position: ",binary_search([11,23,45,66,89,90],66))
print("At position: ",binary_search([11,23,45,66,89,90],89))
print("At position: ",binary_search([11,23,45,66,89,90],90))