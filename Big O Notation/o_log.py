def log(arr1,find1):
    left=0
    right=len(arr1)-1

    while left<=right:
        middle=(left+right)//2

        if arr1[middle]==find1:
            return middle

        elif arr1[middle]<find1:
            left=middle+1

        else:
            right=middle-1

    return 1

print(log([12,14,15,16,20,66,70],14))