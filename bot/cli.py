#!/usr/bin/env python3
"""
trading_bot CLI — place orders on Binance Futures Testnet.

Usage examples:
  python -m bot.cli place-order --symbol BTCUSDT --side BUY  --type MARKET --qty 0.001
  python -m bot.cli place-order --symbol BTCUSDT --side SELL --type LIMIT  --qty 0.001 --price 50000
  python -m bot.cli place-order --symbol BTCUSDT --side BUY  --type STOP_MARKET --qty 0.001 --stop-price 80000
  python -m bot.cli place-order --symbol BTCUSDT --side BUY  --type STOP   --qty 0.001 --price 82000 --stop-price 81000
  python -m bot.cli ping
  python -m bot.cli account
"""

from __future__ import annotations

import argparse
import os
import sys
from typing import Optional

from bot.client import BinanceAPIError, BinanceClient
from bot.logging_config import setup_logging
from bot.orders import OrderManager, format_order_response
from bot.validators import ValidationError

logger = setup_logging()

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _get_client() -> BinanceClient:
    api_key = os.getenv("BINANCE_API_KEY", "").strip()
    api_secret = os.getenv("BINANCE_API_SECRET", "").strip()

    if not api_key or not api_secret:
        print(
            "❌  BINANCE_API_KEY and BINANCE_API_SECRET environment variables must be set.\n"
            "    Export them before running:\n"
            "      export BINANCE_API_KEY=your_key\n"
            "      export BINANCE_API_SECRET=your_secret"
        )
        sys.exit(1)

    return BinanceClient(api_key=api_key, api_secret=api_secret)


def _print_request_summary(args: argparse.Namespace) -> None:
    print("\n" + "─" * 50)
    print("  📋  ORDER REQUEST SUMMARY")
    print("─" * 50)
    print(f"  Symbol     : {args.symbol.upper()}")
    print(f"  Side       : {args.side.upper()}")
    print(f"  Order Type : {args.type.upper()}")
    print(f"  Quantity   : {args.qty}")
    if getattr(args, "price", None):
        print(f"  Price      : {args.price}")
    if getattr(args, "stop_price", None):
        print(f"  Stop Price : {args.stop_price}")
    print("─" * 50 + "\n")


# ---------------------------------------------------------------------------
# Subcommand handlers
# ---------------------------------------------------------------------------

def cmd_ping(args: argparse.Namespace) -> None:
    client = _get_client()
    if client.ping():
        print("✅  Binance Futures Testnet is reachable.")
        logger.info("Ping successful.")
    else:
        print("❌  Could not reach Binance Futures Testnet.")
        logger.error("Ping failed.")
        sys.exit(1)


def cmd_account(args: argparse.Namespace) -> None:
    client = _get_client()
    try:
        data = client.get_account()
        assets = [a for a in data.get("assets", []) if float(a.get("walletBalance", 0)) > 0]
        print("\n" + "─" * 50)
        print("  💼  ACCOUNT BALANCES (non-zero)")
        print("─" * 50)
        for asset in assets:
            print(
                f"  {asset['asset']:<8}  wallet={asset['walletBalance']}  "
                f"unrealisedPnl={asset['unrealizedProfit']}"
            )
        print("─" * 50)
    except BinanceAPIError as exc:
        print(f"❌  API Error: {exc}")
        sys.exit(1)


def cmd_place_order(args: argparse.Namespace) -> None:
    _print_request_summary(args)

    client = _get_client()
    manager = OrderManager(client)
    order_type = args.type.upper()

    try:
        if order_type == "MARKET":
            response = manager.place_market_order(
                symbol=args.symbol,
                side=args.side,
                quantity=args.qty,
            )
        elif order_type == "LIMIT":
            response = manager.place_limit_order(
                symbol=args.symbol,
                side=args.side,
                quantity=args.qty,
                price=args.price,
            )
        elif order_type == "STOP_MARKET":
            response = manager.place_stop_market_order(
                symbol=args.symbol,
                side=args.side,
                quantity=args.qty,
                stop_price=args.stop_price,
            )
        elif order_type == "STOP":
            response = manager.place_stop_limit_order(
                symbol=args.symbol,
                side=args.side,
                quantity=args.qty,
                price=args.price,
                stop_price=args.stop_price,
            )
        else:
            print(f"❌  Unsupported order type: {order_type}")
            sys.exit(1)

    except ValidationError as exc:
        print(f"❌  Validation Error: {exc}")
        logger.warning("Validation error: %s", exc)
        sys.exit(1)
    except BinanceAPIError as exc:
        print(f"❌  API Error (code={exc.code}): {exc}")
        logger.error("API error placing order: %s", exc)
        sys.exit(1)

    print(format_order_response(response))


# ---------------------------------------------------------------------------
# Argument parser
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="trading_bot",
        description="Simplified trading bot for Binance Futures Testnet (USDT-M)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    # ping
    subparsers.add_parser("ping", help="Check connectivity to Binance Futures Testnet")

    # account
    subparsers.add_parser("account", help="Show non-zero account balances")

    # place-order
    po = subparsers.add_parser("place-order", help="Place a futures order")
    po.add_argument("--symbol",     required=True,  help="Trading pair, e.g. BTCUSDT")
    po.add_argument("--side",       required=True,  choices=["BUY", "SELL", "buy", "sell"])
    po.add_argument(
        "--type",
        required=True,
        choices=["MARKET", "LIMIT", "STOP_MARKET", "STOP",
                 "market", "limit", "stop_market", "stop"],
        help="Order type",
    )
    po.add_argument("--qty",        required=True,  type=float, help="Order quantity")
    po.add_argument("--price",      required=False, type=float, help="Limit price (LIMIT/STOP orders)")
    po.add_argument("--stop-price", required=False, type=float, dest="stop_price",
                    help="Stop trigger price (STOP_MARKET/STOP orders)")

    return parser


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    dispatch = {
        "ping":        cmd_ping,
        "account":     cmd_account,
        "place-order": cmd_place_order,
    }

    handler = dispatch.get(args.command)
    if handler:
        handler(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
