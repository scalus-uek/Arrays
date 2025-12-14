def occurs(num, arr):
    return num in arr

arr = [15, 38, 7, 23, 14]
num = int(input("Enter number "))
if occurs(num, arr):
    print(f"Number {num} appears in the array")
else:
    print(f"Number {num} does not appear in the array")