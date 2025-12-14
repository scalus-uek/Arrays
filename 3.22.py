from random import *

def rand_elem(array):
    return array[randrange(0, len(array) - 1)]

arr = [1, 2, 3, 4, 5]
for i in range(5):
    print(rand_elem(arr))