def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.

    Parameters:
    price (float): The original price of the item.
    discount_percent (float): The discount percentage to apply.

    Returns:
    float: The final price after applying the discount, or the original price if discount is less than 20%.
    """
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        final_price = price - discount_amount
        return final_price
    else:
        return price

def get_user_input():
    """
    Get user input for price and discount percentage, ensuring valid input.
    
    Returns:
    tuple: Contains the original price and discount percentage as floats.
    """
    while True:
        try:
            original_price = float(input("Enter the original price of the item: $"))
            discount_percentage = float(input("Enter the discount percentage: "))
            return original_price, discount_percentage
        except ValueError:
            print("Invalid input. Please enter numeric values.")

# Main program
if __name__ == "__main__":
    original_price, discount_percentage = get_user_input()
    final_price = calculate_discount(original_price, discount_percentage)
    print(f"The final price is: ${final_price:.2f}")