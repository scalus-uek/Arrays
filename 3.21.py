arr = [1, 2, 3]
arr2 = [1, 2, 3] # assume len(arr2) <= len(arr)

isSubset = True
arr.sort()
arr2.sort()

idx = 0
while isSubset and idx < len(arr2):
    if arr2[idx] != arr[idx]:
        isSubset = False
    idx += 1

print(isSubset)