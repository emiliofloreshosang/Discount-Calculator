# Discount Calculator

print ("DISCOUNT CALCULATOR")
print ("~~~~~~~~~~~~~~~~~~~~~~~~~")
print ("")

total = 0

while True:

    while True:

        try:
            price = float (input ("Enter the original price (0 to finish): $"))
            print ("")

            if price < 0:
                print ("Price cannot be negative.")
                print ("")

            else:
                break

        except ValueError:
            print ("Please enter a valid number.")
            print ("")

    if price == 0:
        break

    while True:

        try:
            discount = float (input ("Enter The Discount Percentage (%): "))
            print ("")

            if discount > 100 or discount < 0:
                print ("Cannot Accept Discount")
                print ("")

            else:
                break

        except ValueError:
            print ("Please enter a valid number.")
            print ("")

    amount_saved = price * (discount / 100)
    final_price = price - amount_saved

    total = total + amount_saved

    print ("Original Price: $", round(price, 2))
    print ("Discount:", discount, "%")
    print ("Amount Saved: $", round(amount_saved, 2))
    print ("Final Price: $", round(final_price, 2))
    print ("")

    print ("~~~~~~~~~~~~~~~~~~~~~~~~~")
    print ("")

print ("TOTAL MONEY SAVED: $", round(total, 2))
print ("")

#This prgoram is designed to be a simple discount calculator.