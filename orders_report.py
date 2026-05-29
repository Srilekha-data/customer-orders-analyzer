customer_sales = {}

file = open("orders.txt", "r")

for line in file:
    data = line.strip().split(",")

    customer = data[0]
    amount = int(data[1])

    if customer in customer_sales:
        customer_sales[customer] += amount
    else:
        customer_sales[customer] = amount

file.close()

print("Customer Sales Report")
print("---------------------")

for customer, total in customer_sales.items():
    print(customer, ": $", total)