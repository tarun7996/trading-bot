import argparse
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price
)
from bot.orders import place_market_order, place_limit_order


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:

        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)

        print("\n========== ORDER REQUEST ==========")
        print(f"Symbol   : {symbol}")
        print(f"Side     : {side}")
        print(f"Type     : {order_type}")
        print(f"Quantity : {quantity}")

        if order_type == "MARKET":

            order = place_market_order(
                symbol,
                side,
                quantity
            )

        else:

            price = validate_price(args.price)

            print(f"Price    : {price}")

            order = place_limit_order(
                symbol,
                side,
                quantity,
                price
            )

        print("\n========== ORDER RESPONSE ==========")
        print(f"Order ID     : {order['orderId']}")
        print(f"Status       : {order['status']}")
        print(f"Executed Qty : {order['executedQty']}")

        if "avgPrice" in order:
            print(f"Average Price: {order['avgPrice']}")

        print("\n✅ Order Placed Successfully")

    except Exception as e:

        print("\n❌ Error")
        print(e)


if __name__ == "__main__":
    main()