
n = 5
sales = [12, 45, 23, 89, 34]

max_sales = sales[0]
min_sales = sales[0]

for i in range(1, n):
    if sales[i] > max_sales:
        max_sales = sales[i]
    if sales[i] < min_sales:
        min_sales = sales[i]

print(max_sales, min_sales)

