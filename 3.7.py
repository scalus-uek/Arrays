arr = ["Genowefa", "Onufry", "Celestyna", "Alojzy", "Pankracy"]

max_len = 0
idx = 0
for index, i in enumerate(arr):
    if len(i) > max_len:
        max_len = len(i)
        idx = index

print(arr[idx])