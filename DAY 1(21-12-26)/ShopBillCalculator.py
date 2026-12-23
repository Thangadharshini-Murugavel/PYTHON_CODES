product_price = "1499.50"
quantity = "3"
discount = "10"
delivery_charge = "50"

product_price = float(product_price)
quantity = int(quantity)
discount = int(discount)
delivery_charge = int(delivery_charge)

total_product_cost = (product_price*quantity)
discount_amt = discount*total_product_cost/100
final_bill = (total_product_cost-discount_amt)+delivery_charge
final_bill = str(final_bill)
print(final_bill)
print(type(final_bill))


