# main.py

"""
Main execution script to demonstrate the DRY principle.
This script imports the business logic from the 'pricing' module
and uses it to process a list of products.
"""

# Import our single, reusable function from the pricing module.
from pricing import calculate_and_format_price

def run_demo():
    """
    Runs the demonstration of the pricing calculations.
    """
    # Product data could come from a database, but we'll define it here.
    products = {
        "Laptop": 1200.00,
        "Mouse": 25.00,
        "Keyboard": 75.50,
        "Monitor": 300.00
    }

    print("--- Standard Prices (10% off) ---")
    for name, price in products.items():
        # We call our centralized function for each product.
        formatted_price = calculate_and_format_price(price)
        print(f"{name}: {formatted_price}")

    print("\n--- Special Holiday Sale (25% off) ---")
    for name, price in products.items():
        # The logic is flexible enough to handle different discounts.
        formatted_price = calculate_and_format_price(price, discount=0.25)
        print(f"{name}: {formatted_price}")

    print("\n--- Prices in Euros (€) with no discount ---")
    for name, price in products.items():
        # And also different currencies.
        formatted_price = calculate_and_format_price(price, discount=0.0, currency_symbol='€')
        print(f"{name}: {formatted_price}")

if __name__ == "__main__":
    run_demo()