from binance.enums import *
from bot.logging_config import logger


def place_market_order(
        client,
        symbol,
        side,
        quantity):

    logger.info(
        f"MARKET ORDER | "
        f"{symbol} | "
        f"{side} | "
        f"{quantity}"
    )

    response = client.futures_create_order(
        symbol=symbol,
        side=side,
        type=FUTURE_ORDER_TYPE_MARKET,
        quantity=quantity
    )

    logger.info(response)

    return response


def place_limit_order(
        client,
        symbol,
        side,
        quantity,
        price):

    logger.info(
        f"LIMIT ORDER | "
        f"{symbol} | "
        f"{side} | "
        f"{quantity} | "
        f"{price}"
    )

    response = client.futures_create_order(
        symbol=symbol,
        side=side,
        type=FUTURE_ORDER_TYPE_LIMIT,
        quantity=quantity,
        price=price,
        timeInForce="GTC"
    )

    logger.info(response)

    return response