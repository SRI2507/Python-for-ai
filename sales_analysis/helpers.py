def calculate_total(quantity,price):
    return quantity * price

def format_currency(amount):
    return f"${amount:,.2f}"

#:.2f in the format string rounds floating point numbers to 2 decimal places 