def find_duplicates(numbers):
    for i in range(len(numbers)):
        for j in range(len(numbers)):
            if i!=j and numbers[i]==numbers[j]:     #i!=j ignored the matching case
                return True
    return False

numbers=[10,22,35,44,11,45]


result=find_duplicates(numbers)

if result:
    print("Duplicate Found")
else:
    print("No Duplicate Found!")