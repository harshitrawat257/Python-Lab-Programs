# Program to store Vendor details and generate Annual Purchase Report


vendor_name = input("Enter Vendor Name: ")
year_of_association = int(input("Enter Year of Association: "))
contact_number = input("Enter Contact Number: ")
email_id = input("Enter Email ID: ")


monthly_purchases = []

print("\nEnter monthly purchase amounts:")
for month in range(1, 13):
    amount = float(input(f"Month {month}: Rs. "))
    monthly_purchases.append(amount)


annual_purchase = sum(monthly_purchases)


print("\n--- Annual Purchase / Billing Report ---")
print("Vendor Name:", vendor_name)
print("Year of Association:", year_of_association)
print("Contact Number:", contact_number)
print("Email ID:", email_id)

print("\nMonthly Purchases:")
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

for i in range(12):
    print(months[i], ":", "Rs.", monthly_purchases[i])

print("\nTotal Annual Purchase: Rs.", annual_purchase)
