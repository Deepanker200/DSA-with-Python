orders=["burger","fries","burger","pizza","Fries","Burger"]

def count_orders(orders):
    freq={}

    for dish in orders:
        if dish in freq:
            freq[dish]+=1
        else:
            freq[dish]=1
    return freq


count1=count_orders(orders)
print(count1)

