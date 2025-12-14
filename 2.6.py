matrix = [
   [0,0,0],
   [0,0,0],
   [0,0,0]
]
for i in range(len(matrix)):
    for j in range(len(matrix)):
        if i == j:
            matrix[i][j] = 1
    print(' '.join(str(x) for x in matrix[i]))