def find_name(names, target):
    left = 0
    right = len(names) - 1  # 6

    while left <= right:  # 0,6
        middle = (left + right) // 2  # 5

        if names[middle] == target:  # False
            return middle

        elif names[middle] < target:
            left = middle + 1  # left=4

        else:
            right = middle - 1

    return -1


names = ["Aayush", "Bhavana", "Chirag", "Deepanker", "Shbuham", "Yash", "Zara"]

target_name = "Yash"

result = find_name(names, target_name)

if result != -1:
    print("Found at index", result)
else:
    print("Not found!")
