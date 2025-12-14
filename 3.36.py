def convert_2d_to_1d(arr_2d):
    arr_1d = []
    for row in arr_2d:
        for item in row:
            arr_1d.append(item)
    return arr_1d

arr1 = [
    [2, 3],
    [1, 5]
]

arr2 = [
    [5, 0, 3, 7, 5],
    [9, 0, 9, 1, 2]
]

arr3 = [
    [2, 1],
    [3, 5],
    [7, 4],
    [2, 6]
]

print(convert_2d_to_1d(arr1))
print(convert_2d_to_1d(arr2))
print(convert_2d_to_1d(arr3))
