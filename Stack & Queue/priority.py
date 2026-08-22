import heapq


hospital = []

heapq.heappush(hospital, (3, "Broken Finger"))
heapq.heappush(hospital, (1, "Heart Attack"))
heapq.heappush(hospital, (2, "High fever"))

print(hospital)
print(heapq.heappop(hospital))  # (1, "Heart Attack")
print(heapq.heappop(hospital))  # (2, "High fever")
print(heapq.heappop(hospital))  # (3, "Broken Finger")
