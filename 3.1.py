arr = [34,7,19,4,21,8]

idx = 0
total = 0
while idx < len(arr):
    if arr[idx] % 2 == 0:
        total += 1
    idx += 1
print(total)