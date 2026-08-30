def bubble_sort(prices):
    n=len(prices)
    for i in range(n):
        for j in range(0,n-i-1):    #comparing with neighbours
            if prices[j]>prices[j+1]:
                prices[j],prices[j+1]=prices[j+1],prices[j]

    return prices


prices=[45,66,11,23,89,90]
print(bubble_sort(prices))

#Note: bubble sort runs for 5 iteration even if we get our result in 3rd iteration