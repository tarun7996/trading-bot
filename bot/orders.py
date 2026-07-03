from binance.enums import *
from bot.client import client
from bot.logging_config import logger


def place_market_order(symbol, side, quantity):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_MARKET,
            quantity=quantity
        )

        logger.info(f"Market Order Success: {order}")
        return order

    except Exception as e:
        logger.info(f"Request: MARKET {side} {symbol} Qty={quantity}")
        logger.info(f"Response: {order}")
        raise


def place_limit_order(symbol, side, quantity, price):
    try:
        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=ORDER_TYPE_LIMIT,
            quantity=quantity,
            price=price,
            timeInForce=TIME_IN_FORCE_GTC
        )

        logger.info(f"Request: LIMIT {side} {symbol} Qty={quantity} Price={price}")
        logger.info(f"Response: {order}")
        return order

    except Exception as e:
        logger.error(f"Limit Order Failed: {e}")
        raise