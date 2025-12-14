def transpose_matrix(m):
    return [list(row) for row in zip(*m)]

def print_2d(arr):
    for row in arr:
        for val in row:
            print(val, end=" ")
        print()

m1 = [[1,2,3],[4,5,6],[7,8,9]]
m2 = [[1,2,3,4,5],[6,7,8,9,0]]
m3 = [[5,6,7,8]]

print_2d(transpose_matrix(m1))
print()
print_2d(transpose_matrix(m2))
print()
print_2d(transpose_matrix(m3))
