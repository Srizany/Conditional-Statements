num = 3
if num > 0:
    print(num, "is a positive number.")

num = -1
if num > 0:
    print(num, "is a positive number.")


actual_cost = float(input("Please enter the actual product price: "))
sale_amount = float(input("Please enter sales amount: "))

if (sale_amount > actual_cost):
    amount = sale_amount - actual_cost
    print("Total Profit = {0}".format(amount))

else:
    print("No Profit!!!")


