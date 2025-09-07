# PLP Academy Python Assignment: Discount Calculator

## Overview
This assignment is part of the PLP Academy's Python learning module (Week 3). The goal is to practice function creation, user input handling, and conditional logic in Python by implementing a simple discount calculator.

## Description
The program prompts the user to enter a product price and a discount percentage. It then calculates the final price after applying the discount, but only applies the discount if it is 20% or higher. Otherwise, the original price is returned. The result is displayed to the user, rounded to three decimal places.

## Features
- Accepts user input for product price and discount percentage.
- Calculates the discounted price if the discount is at least 20%.
- Returns the original price if the discount is less than 20%.
- Rounds the final price to three decimal places.
- Displays the final price in Kenyan Shillings (Kshs).

## Usage
1. Run the script using Python 3:
   ```bash
   python function.py
   ```
2. Enter the product price when prompted.
3. Enter the discount percentage when prompted.
4. The program will display the final price after applying the discount (if applicable).

## Example
```
Enter the product price: 1000
Enter the product discount: 25
Final price: 750.0Kshs
```

If the discount is less than 20%:
```
Enter the product price: 1000
Enter the product discount: 10
Final price: 1000.0Kshs
```

## Function Details
- **Function Name:** `calculate_discount`
- **Parameters:**
  - `price` (float): The original price of the product.
  - `discount_percent` (float): The discount percentage to apply.
- **Returns:**
  - The final price after applying the discount (rounded to three decimal places), or the original price if the discount is less than 20%.

## Requirements
- Python 3.x

## Author
Bravin Vulimwa-PLP Academy

## License
This assignment is for educational purposes only.
