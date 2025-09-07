def calculate_discount(price, discount_percent):
    """calculates the final price after applying a discount."""
    # Calculate discounted price
    final_price=price*((100-discount_percent)/100)
    # Apply the discount only if its higher than or equal to 20%
    if discount_percent>=20:
        return round(final_price,3)
    else:
        return round(price,3)
    
price=float(input("Enter the product price: "))
discount_percent=float(input("Enter the product discount: "))
# Call the function
final_price=calculate_discount(price, discount_percent)

print(f"Final price: {final_price}Kshs")