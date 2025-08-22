def calculate_discount(price, discount_percent):
    """
    This function calculates the final price after applying a discount.
    - price: original price of the item
    - discount_percent: discount percentage to apply
    """
    if discount_percent >= 20:
        # Calculate discounted price
        discount_amount = (discount_percent / 100) * price
        final_price = price - discount_amount
        return final_price
    else:
        # No discount applied
        return price


# Main program
try:
    # Prompt the user for input
    price = float(input("Enter the original price of the item: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Call the function
    final_price = calculate_discount(price, discount_percent)

    # Print the result
    if discount_percent >= 20:
        print(f"Discount applied! Final price: {final_price:.2f}")
    else:
        print(f"No discount applied. Price remains: {final_price:.2f}")

except ValueError:
    print("Invalid input! Please enter numeric values.")
