def selection_sort(prices):
    n=len(prices)

    for i in range(n):      #which position to fill?
        min_index=i         #assume minimun is at i position
        for j in range(i+1,n):
            if prices[j]<prices[min_index]:  
                min_index=j

        prices[i],prices[min_index]=prices[min_index],prices[i]

    return prices

prices=[45,66,11,23,89,90]
print(selection_sort(prices))