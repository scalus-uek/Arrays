arr = [1, 2, 3, 4, 5]
num = int(input("Enter number: "))

count = 0
for i in arr:
    if i > num:
        count += 1

print(count)