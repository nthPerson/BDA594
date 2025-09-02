from stats import average, median, variance
from search import linear_find, binary_find

data = [5, 1, 2, 9, 9, 3]
print("avg:", average(data))
print("median:", median(data))     # This mutates data in-place
print("variance:", variance(data))
print("data after median():", data)

print("linear_find 9:", linear_find(data, 9))
print("binary_find 9 (on unsorted data):", binary_find(data, 9))  # Misuse on purpose