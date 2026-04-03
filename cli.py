import argparse
from dotenv import load_dotenv
from bot.validators import validate_inputs
from bot.orders import place_market_order, place_limit_order
from bot.logging_config import setup_logger

load_dotenv()
logger = setup_logger("cli")

def print_order_summary(symbol, side, order_type, quantity, price):
    print("\n--- Order Request ---")
    print(f"  Symbol:     {symbol}")
    print(f"  Side:       {side}")
    print(f"  Type:       {order_type}")
    print(f"  Quantity:   {quantity}")
    if price:
        print(f"  Price:      {price}")

def print_order_response(response: dict):
    print("\n--- Order Response ---")
    print(f"  Order ID:     {response.get('orderId')}")
    print(f"  Status:       {response.get('status')}")
    print(f"  Executed Qty: {response.get('executedQty')}")
    print(f"  Avg Price:    {response.get('avgPrice', 'N/A')}")

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol",    required=True, help="Trading pair, e.g. BTCUSDT")
    parser.add_argument("--side",      required=True, help="BUY or SELL")
    parser.add_argument("--type",      required=True, help="MARKET or LIMIT", dest="order_type")
    parser.add_argument("--quantity",  required=True, type=float, help="Order quantity")
    parser.add_argument("--price",     required=False, type=float, help="Limit price (required for LIMIT orders)")
    args = parser.parse_args()

    try:
        validate_inputs(args.symbol, args.side, args.order_type, args.quantity, args.price)
        print_order_summary(args.symbol, args.side, args.order_type, args.quantity, args.price)

        if args.order_type.upper() == "MARKET":
            response = place_market_order(args.symbol, args.side, args.quantity)
        else:
            response = place_limit_order(args.symbol, args.side, args.quantity, args.price)

        print_order_response(response)
        print("\nOrder placed successfully!")
        logger.info("Order completed successfully.")

    except ValueError as e:
        print(f"\nValidation error: {e}")
        logger.warning(f"Validation error: {e}")
    except Exception as e:
        print(f"\nFailed to place order: {e}")
        logger.error(f"Order failed: {e}")

if __name__ == "__main__":
    main()