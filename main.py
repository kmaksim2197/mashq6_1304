import heapq

def solve(nums, k):
    return heapq.nlargest(k, nums)

print(solve([3,2,1,5,6,4], 2))
