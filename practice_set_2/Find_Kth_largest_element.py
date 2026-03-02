"""
Find the K'th largest element in an array

Given an interger array nums and integer k, return K'th largest element in the array, It is the K'th largest element in an sorted array, not the Kth disting element.

nums = [3,2,1,5,6,4]
k = 2
output = 5

"""
nums = [3,2,3,1,2,4,5,5,6]
k = 4

import heapq

heap = [-i for i in nums]
heapq.heapify(heap)
i = 1
output = 0
while i<=k:
    output = -heapq.heappop(heap)
    i += 1
print(output)