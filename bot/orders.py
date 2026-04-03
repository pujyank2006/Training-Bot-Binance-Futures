from bot.client import send_order
from bot.logging_config import setup_logger

logger = setup_logger("orders")

def place_market_order(symbol: str, side: str, quantity: float) -> dict:
    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": "MARKET",
        "quantity": quantity,
    }
    logger.info(f"Placing MARKET order: {params}")
    return send_order(params)

def place_limit_order(symbol: str, side: str, quantity: float, price: float) -> dict:
    params = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": "LIMIT",
        "quantity": quantity,
        "price": price,
        "timeInForce": "GTC",
    }
    logger.info(f"Placing LIMIT order: {params}")
    return send_order(params)