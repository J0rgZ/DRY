# pricing.py

"""
This module contains reusable logic for handling product pricing.
By centralizing this logic, we adhere to the DRY principle.
"""

def calculate_and_format_price(price, discount=0.10, currency_symbol='$'):
  """
  Calculates the discounted price and formats it into a currency string.
  
  This function is the single source of truth for price calculations.
  If the discount logic changes, we only need to update it here.
  
  Args:
    price (float): The original price of the product.
    discount (float): The discount percentage (e.g., 0.10 for 10%).
    currency_symbol (str): The currency symbol to use for formatting.
    
  Returns:
    A formatted string representing the final price.
  """
  final_price = price * (1 - discount)
  return f"{currency_symbol}{final_price:.2f}"