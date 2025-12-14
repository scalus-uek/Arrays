arr = [-15, 8, -31, 47, -2, 19]

min_val = arr[0]
max_val = arr[0]
for i in arr:
    if i > max_val:
        max_val = i
    if i < min_val:
        min_val = i

print(min_val, max_val)