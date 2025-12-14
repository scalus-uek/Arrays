arr = [15, 8, 31, 47, 2, 19]
# for the record arr[::-1] is much easier

for i in range(len(arr) - 1, -1, -1):
    print(arr[i], end=' ')