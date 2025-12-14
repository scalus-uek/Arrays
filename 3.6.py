arr = [15, 8, 31, 47, 2, 19]

idx = 0
total = 0

while idx < len(arr):
    total += arr[idx]
    idx += 1

print(total / idx)