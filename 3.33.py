arr = [[1,2,3,4,5], [6,7,8,9,10], [11,12,13,14,15]]

for row in arr:
    print(row)
print()

for row in arr:
    row[0], row[-1] = row[-1], row[0]

for row in arr:
    print(row)
