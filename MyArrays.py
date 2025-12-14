def secondLargest(arr):
    _arr = arr.copy()
    _arr.sort(reverse=True)
    return _arr[1]

def diffMinMax(arr):
    return max(arr) - min(arr)

def median(arr):
    _arr = arr.copy()
    _arr.sort()
    l = len(_arr)
    if l % 2 == 0:
        return (_arr[int(l / 2)] + _arr[int((l / 2) - 1)]) / 2
    else:
        return (_arr[int((l - 1) / 2)])
    
def minMax(arr):
    return [min(arr), max(arr)]

def hyphenate(arr):
    return '-'.join(str(i) for i in arr)
