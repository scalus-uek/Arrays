categories = ["Food", "Transport", "Rent","Entertainment"]
expenses = [500, 150, 1000, 200]

max_exp = 0
idx_max = 0
for i in range(len(expenses)):
    if expenses[i] > max_exp:
        max_exp = expenses[i]
        idx_max = i

print('Most expensive category', categories[idx_max])