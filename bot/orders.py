from __future__ import annotations

from typing import Any, Dict, Optional

from bot.client import BinanceClient
from bot.logging_config import setup_logging
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_stop_price,
    validate_symbol,
)

logger = setup_logging()


class OrderManager:
    """High-level order placement logic on top of BinanceClient."""

    def __init__(self, client: BinanceClient):
        self._client = client

    # ------------------------------------------------------------------
    # Public methods
    # ------------------------------------------------------------------

    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: str | float,
    ) -> Dict[str, Any]:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)

        logger.info(
            "Market order | symbol=%s | side=%s | qty=%s",
            symbol, side, quantity,
        )

        return self._client.place_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity,
        )

    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: str | float,
        price: str | float,
        time_in_force: str = "GTC",
    ) -> Dict[str, Any]:
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)
        price = validate_price(price, "LIMIT")

        logger.info(
            "Limit order  | symbol=%s | side=%s | qty=%s | price=%s | tif=%s",
            symbol, side, quantity, price, time_in_force,
        )

        return self._client.place_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce=time_in_force,
        )

    def place_stop_market_order(
        self,
        symbol: str,
        side: str,
        quantity: str | float,
        stop_price: str | float,
    ) -> Dict[str, Any]:
        """Bonus: Stop-Market order — triggers a market order at stopPrice."""
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)
        stop_price = validate_stop_price(stop_price, "STOP_MARKET")

        logger.info(
            "Stop-Market  | symbol=%s | side=%s | qty=%s | stopPrice=%s",
            symbol, side, quantity, stop_price,
        )

        return self._client.place_order(
            symbol=symbol,
            side=side,
            type="STOP_MARKET",
            quantity=quantity,
            stopPrice=stop_price,
        )

    def place_stop_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: str | float,
        price: str | float,
        stop_price: str | float,
        time_in_force: str = "GTC",
    ) -> Dict[str, Any]:
        """Bonus: Stop-Limit order — triggers a limit order at stopPrice."""
        symbol = validate_symbol(symbol)
        side = validate_side(side)
        quantity = validate_quantity(quantity)
        price = validate_price(price, "STOP")
        stop_price = validate_stop_price(stop_price, "STOP")

        logger.info(
            "Stop-Limit   | symbol=%s | side=%s | qty=%s | price=%s | stopPrice=%s",
            symbol, side, quantity, price, stop_price,
        )

        return self._client.place_order(
            symbol=symbol,
            side=side,
            type="STOP",
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            timeInForce=time_in_force,
        )


def format_order_response(response: Dict[str, Any]) -> str:
    """Return a human-readable summary of an order response."""
    lines = [
        "─" * 50,
        "  ✅  ORDER PLACED SUCCESSFULLY",
        "─" * 50,
        f"  Order ID    : {response.get('orderId', 'N/A')}",
        f"  Symbol      : {response.get('symbol', 'N/A')}",
        f"  Side        : {response.get('side', 'N/A')}",
        f"  Type        : {response.get('type', 'N/A')}",
        f"  Status      : {response.get('status', 'N/A')}",
        f"  Orig Qty    : {response.get('origQty', 'N/A')}",
        f"  Executed Qty: {response.get('executedQty', 'N/A')}",
        f"  Avg Price   : {response.get('avgPrice', 'N/A')}",
        f"  Price       : {response.get('price', 'N/A')}",
        f"  Stop Price  : {response.get('stopPrice', 'N/A')}",
        f"  Time In Force: {response.get('timeInForce', 'N/A')}",
        f"  Client Order ID: {response.get('clientOrderId', 'N/A')}",
        "─" * 50,
    ]
    return "\n".join(lines)

# [2025-09-06] session 12

# [2025-09-08] session 16

# [2025-09-08] session 17

# [2025-09-14] session 33

# [2025-09-19] session 49

# [2025-09-28] session 77

# [2025-09-29] session 80

# [2025-10-02] session 89

# [2025-10-04] session 97

# [2025-10-05] session 102

# [2025-10-05] session 103

# [2025-10-06] session 107

# [2025-10-07] session 110

# [2025-10-09] session 121

# [2025-10-09] session 122

# [2025-10-11] session 126

# [2025-10-11] session 127

# [2025-10-13] session 132

# [2025-10-24] session 169

# [2025-10-25] session 176

# [2025-10-27] session 184

# [2025-10-28] session 187

# [2025-10-29] session 188

# [2025-10-30] session 191

# [2025-11-02] session 203

# [2025-11-04] session 211

# [2025-11-05] session 212

# [2025-11-10] session 235

# [2025-11-10] session 236

# [2025-11-20] session 265

# [2025-11-25] session 286

# [2025-11-29] session 299

# [2025-12-03] session 311

# [2025-12-05] session 315

# [2025-12-06] session 318

# [2025-12-08] session 323

# [2025-12-08] session 324

# [2025-12-10] session 329

# [2025-12-12] session 332

# [2025-12-13] session 336

# [2025-12-16] session 343

# [2025-12-19] session 360

# [2025-12-20] session 365

# [2025-12-20] session 366

# [2025-12-27] session 387

# [2026-01-01] session 403

# [2026-01-03] session 411

# [2026-01-07] session 426

# [2026-01-08] session 427

# [2026-01-11] session 441

# [2026-01-15] session 462

# [2026-01-16] session 464

# [2026-01-25] session 487

# [2026-01-27] session 491

# [2026-01-28] session 496

# [2026-01-31] session 509

# [2026-02-01] session 512

# [2026-02-02] session 516

# [2026-02-10] session 540

# [2026-02-11] session 542

# [2026-02-13] session 547

# [2026-02-16] session 555

# [2026-02-16] session 556

# [2026-02-17] session 560

# [2026-02-19] session 567

# [2026-02-22] session 579

# [2026-02-25] session 589

# [2026-02-27] session 598

# [2026-03-01] session 603

# [2026-03-08] session 626

# [2026-03-14] session 643

# [2026-03-15] session 647

# [2026-03-17] session 656

# [2026-03-23] session 670

# [2026-03-23] session 671

# [2026-03-25] session 679

# [2026-03-26] session 683

# [2026-03-28] session 687

# [2026-03-30] session 694

# [2026-04-05] session 714

# [2026-04-06] session 717

# [2026-04-09] session 725

# [2026-04-09] session 726

# [2026-04-10] session 728

# [2026-04-10] session 729

# [2026-04-17] session 759

# [2026-04-29] session 798

# [2026-05-01] session 803

# [2026-05-05] session 808

# [2026-05-06] session 811

# [2026-05-07] session 817

# [2026-05-10] session 820

# [2026-05-17] session 836

# [2026-05-17] session 837

# [2026-05-20] session 847

# [2026-05-22] session 848

# [2026-05-25] session 855

# [2026-05-25] session 856

# [2026-05-27] session 863

# [2026-06-02] session 883

# [2026-06-09] session 906

# [2026-06-12] session 922
