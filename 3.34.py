def identity_matrix(n):
    m = []
    for i in range(n):
        row = [0] * n
        row[i] = 1
        m.append(row)
    return m

def print_2d(arr):
    for row in arr:
        for val in row:
            print(val, end=" ")
        print()

print_2d(identity_matrix(3))
print()
print_2d(identity_matrix(5))
print()
print_2d(identity_matrix(8))
