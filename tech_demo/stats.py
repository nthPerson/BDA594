# Simple stats helpers for a list of numbers.

def average(nums):
    s = 0
    for i in range(len(nums)):
        s += nums[i]
    return s / len(nums)  # BUG: ZeroDivisionError if nums == []

def median(nums):
    nums.sort()  # IN-PLACE side effect (surprising to callers)
    n = len(nums)
    mid = n // 2
    if n % 2 == 0:
        return (nums[mid] + nums[mid-1]) / 2
    else:
        return nums[mid]

def variance(nums):
    # very naive variance (population), could be more readable/robust
    avg = average(nums)
    s = 0
    for x in nums:
        s += (x - avg) * (x - avg)
    return s / len(nums)  # same empty-list edge case

