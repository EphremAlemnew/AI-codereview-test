def calculate_average_order_value(orders):
    if not orders:
        return 0
    
    total = 0
    valid_count = 0
    
    for order in orders:
        if order.get("status") != "cancelled":
            total += order.get("amount", 0)
            valid_count += 1
    
    return total / valid_count if valid_count > 0 else 0