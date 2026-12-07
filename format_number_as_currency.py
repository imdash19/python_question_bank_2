# Display a large number as currency, including a dollar sign, commas for thousands, and two decimal places.

amount = float(input("Enter a large number: "))

print("Currency: ${:,.2f}".format(amount))
