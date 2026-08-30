def quick_sort(numbers):
    if len(numbers)<=1:
        return numbers

    pivot=numbers[-1]
    smaller=[]
    larger=[]

    for number in numbers[:-1]:
        if number<pivot:
            smaller.append(number)
        else:
            larger.append(number)

    return quick_sort(smaller)+[pivot]+quick_sort(larger)


numbers=[99, 44, 6, 2, 1, 5, 63, 87, 283, 4, 4,0]
result=quick_sort(numbers)
print("Final Sorted Result: ", result)