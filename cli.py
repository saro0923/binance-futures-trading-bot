import argparse
from bot.client import BinanceFuturesClient
from bot.orders import place_market_order, place_limit_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.logging_config import logger


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        help="Trading pair (e.g. BTCUSDT)"
    )

    parser.add_argument(
        "--side",
        required=True,
        choices=["BUY", "SELL"]
    )

    parser.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT"]
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=float
    )

    parser.add_argument(
        "--price",
        type=float
    )

    args = parser.parse_args()

    try:

        validate_side(args.side)
        validate_order_type(args.type)
        validate_quantity(args.quantity)

        if args.type == "LIMIT":
            if args.price is None:
                raise ValueError(
                    "Price is required for LIMIT orders"
                )

            validate_price(args.price)

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol   : {args.symbol}")
        print(f"Side     : {args.side}")
        print(f"Type     : {args.type}")
        print(f"Quantity : {args.quantity}")

        if args.price:
            print(f"Price    : {args.price}")

        client = BinanceFuturesClient().get_client()

        if args.type == "MARKET":

            response = place_market_order(
                client,
                args.symbol,
                args.side,
                args.quantity
            )

        else:

            response = place_limit_order(
                client,
                args.symbol,
                args.side,
                args.quantity,
                args.price
            )

        print("\n========== ORDER RESPONSE ==========")
        print("Order ID        :", response.get("orderId"))
        print("Client Order ID :", response.get("clientOrderId"))
        print("Symbol          :", response.get("symbol"))
        print("Side            :", response.get("side"))
        print("Order Type      :", response.get("type"))
        print("Status          :", response.get("status"))
        print("Executed Qty    :", response.get("executedQty"))
        print("Price           :", response.get("price"))

        if response.get("avgPrice"):
            print("Avg Price       :", response.get("avgPrice"))

        print("\n✅ Order placed successfully")

    except ValueError as e:

        logger.error(f"Validation Error: {e}")

        print(f"\n❌ Validation Error: {e}")

    except Exception as e:

        logger.error(f"API Error: {e}")

        print(f"\n❌ API Error: {e}")


if __name__ == "__main__":
    main()