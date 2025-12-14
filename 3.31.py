arr = [[-38, 19], [5,40],[-7,11],[29,16]]

min_val = arr[0][0]
min_pos = (0, 0)
max_val = arr[0][0]
max_pos = (0, 0)

for i in range(len(arr)):
    for j in range(len(arr[i])):
        if arr[i][j] < min_val:
            min_val = arr[i][j]
            min_pos = (i, j)
        if arr[i][j] > max_val:
            max_val = arr[i][j]
            max_pos = (i, j)

print(f"min: {min_val} at row: {min_pos[0]}, col: {min_pos[1]}")
print(f"max: {max_val} at row: {max_pos[0]}, col: {max_pos[1]}")
