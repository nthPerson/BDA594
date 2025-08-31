from stats import average, median, variance

data = [5, 1, 2, 9, 9, 3]
print("avg:", average(data))
print("median:", median(data))     # note: stats.median mutates data
print("variance:", variance(data))
print("data after:", data)         # show mutation surprise