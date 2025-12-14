def compare(array1, array2):
    if(len(array1) != len(array2)):
        return False
    
    for i in range(len(array1)):
        if(array1[i] != array2[i]):
            return False

    return True

arr1, arr2 = ["water","book","sky"], ["water","book","sky"]
arr3, arr4 = [True,False], [True,False,True]
arr5, arr6 = [5,3,1], [5,3,1]
arr7, arr8 = [3,2,1], [3,2]

print('Array 1:', arr1)
print('Array 2:', arr2)
if compare(arr1, arr2):
    print('Arrays are the same')
else:
    print('Arrays are different')