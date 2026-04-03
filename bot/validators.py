valid_symbols = ["BTCUSDT", "ETHUSDT", "BNBUSDT", "ADAUSDT", "XRPUSDT", "SOLUSDT", "DOTUSDT", "DOGEUSDT", "AVAXUSDT", "MATICUSDT"]
valid_sides = ["BUY", "SELL"]
valid_order_types = ["LIMIT", "MARKET", "STOP_LIMIT"]


def validate_inputs(symbol, side, order_type, quantity, price):
    if symbol.upper() not in valid_symbols:
        raise ValueError(f"Invalid symbol '{symbol}'. Chose from: {valid_symbols}")
    
    if side.upper() not in valid_sides:
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL.")

    if order_type.upper() not in valid_order_types:
        raise ValueError(f"Invalid order type '{order_type}'. Must be {valid_order_types}")
    
    if float(quantity) <= 0:
        raise ValueError("Quantity must be greater than 0.0")

    if order_type.upper() == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        if float(price) <= 0:
            raise ValueError("Price must be greater than 0")