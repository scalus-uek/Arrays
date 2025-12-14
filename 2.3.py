# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]

# Calculates expenses
# Use loop statements
totals_cat = [0, 0, 0]
total_week = [0, 0, 0, 0]
week_idx = 0
total_month = 0
for week in monthly_expenses:
    for cat in range(len(week)):
        totals_cat[cat] += week[cat]
        total_month += week[cat]
        total_week[week_idx] += week[cat]
    week_idx += 1
        


# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food:', totals_cat[0])
print('Transport:', totals_cat[1])
print('Utilities:', totals_cat[2])
print('Week 1:', total_week[0])
print('Week 2:', total_week[1])
print('Week 3:', total_week[2])
print('Week 4:', total_week[3])
print('---------------')
print('TOTAL:', total_month)