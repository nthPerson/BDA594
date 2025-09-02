# Two search helpers (linear vs binary); binary has intentional issues.

def linear_find(items, target):
    """Return index of target or -1 using linear scan."""
    for i, x in enumerate(items):
        if x == target:
            return i
    return -1

def binary_find(sorted_items, target):
    """Binary search; expects sorted input. BUG: off-by-one and not checking precondition."""
    left, right = 0, len(sorted_items)  # BUG: right should be len(...) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_items[mid] == target:
            return mid
        elif sorted_items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1