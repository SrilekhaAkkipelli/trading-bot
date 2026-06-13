#  Trading Bot — Binance Futures Testnet

A clean, modular Python CLI application to place orders on the **Binance Futures Testnet (USDT-M)**.

##  Features

| Feature | Details |
|---|---|
| Order types | `MARKET`, `LIMIT`, `STOP_MARKET` (bonus), `STOP` / Stop-Limit (bonus) |
| Sides | `BUY` and `SELL` |
| Interface | `argparse`-powered CLI |
| Logging | Structured file + console logging (rotating, DEBUG to file, INFO to console) |
| Error handling | Validation errors, API errors, network failures — all caught and reported cleanly |
| Structure | Separated client / order / validator / CLI layers |

---

##  Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── __main__.py        # enables `python -m bot`
│   ├── client.py          # Binance REST API wrapper (signing, requests, error handling)
│   ├── orders.py          # High-level order placement logic
│   ├── validators.py      # Input validation (symbol, side, type, qty, price)
│   ├── logging_config.py  # Rotating file + console logger
│   └── cli.py             # argparse CLI entry point
├── logs/
│   ├── market_order.log   # Sample MARKET order log
│   └── limit_order.log    # Sample LIMIT order log
├── README.md
└── requirements.txt
```

---

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/trading-bot.git
cd trading-bot
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
source venv/bin/activate        # macOS / Linux
venv\Scripts\activate           # Windows
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Get Binance Futures Testnet credentials

1. Visit [https://testnet.binancefuture.com](https://testnet.binancefuture.com)
2. Log in / register with your GitHub account
3. Go to **API Key** section → generate a key pair
4. Copy your **API Key** and **Secret Key**

### 5. Export your credentials

```bash
export BINANCE_API_KEY="your_api_key_here"
export BINANCE_API_SECRET="your_api_secret_here"
```

>   Never hard-code credentials in source files or commit them to Git.

---

## How to Run

All commands are run from the project root with `python -m bot`.

### Check connectivity

```bash
python -m bot ping
```

### View account balances

```bash
python -m bot account
```

### Place a MARKET order

```bash
# BUY 0.001 BTC at market price
python -m bot place-order --symbol BTCUSDT --side BUY --type MARKET --qty 0.001

# SELL 0.01 ETH at market price
python -m bot place-order --symbol ETHUSDT --side SELL --type MARKET --qty 0.01
```

### Place a LIMIT order

```bash
# BUY 0.001 BTC at $60,000
python -m bot place-order --symbol BTCUSDT --side BUY --type LIMIT --qty 0.001 --price 60000

# SELL 0.001 BTC at $70,000
python -m bot place-order --symbol BTCUSDT --side SELL --type LIMIT --qty 0.001 --price 70000
```

### Place a STOP-MARKET order (bonus)

```bash
# Trigger a market SELL if price drops to $80,000
python -m bot place-order --symbol BTCUSDT --side SELL --type STOP_MARKET --qty 0.001 --stop-price 80000
```

### Place a STOP-LIMIT order (bonus)

```bash
# Trigger a limit SELL at $81,500 if price drops to $82,000
python -m bot place-order --symbol BTCUSDT --side SELL --type STOP --qty 0.001 --price 81500 --stop-price 82000
```

---

##  Sample Output

```
──────────────────────────────────────────────────
    ORDER REQUEST SUMMARY
──────────────────────────────────────────────────
  Symbol     : BTCUSDT
  Side       : BUY
  Order Type : MARKET
  Quantity   : 0.001
──────────────────────────────────────────────────

──────────────────────────────────────────────────
    ORDER PLACED SUCCESSFULLY
──────────────────────────────────────────────────
  Order ID    : 4751839201
  Symbol      : BTCUSDT
  Side        : BUY
  Type        : MARKET
  Status      : FILLED
  Orig Qty    : 0.001
  Executed Qty: 0.001
  Avg Price   : 67823.50
  Price       : 0
  Stop Price  : N/A
  Time In Force: GTC
  Client Order ID: abc123
──────────────────────────────────────────────────
```

---

##  Assumptions

- **Testnet only**: The base URL is hard-coded to `https://testnet.binancefuture.com`. No mainnet trading.
- **USDT-M perpetuals**: Only USDT-margined contracts are tested (e.g., `BTCUSDT`, `ETHUSDT`).
- **No leverage setting**: Leverage defaults to whatever is set on your testnet account (usually 20×). Adjust via the Testnet UI if needed.
- **Time-in-force**: Defaults to `GTC` (Good Till Cancelled) for all non-market orders.
- **Credentials via environment variables**: No `.env` file dependency — export `BINANCE_API_KEY` and `BINANCE_API_SECRET` before running.
- **Quantity precision**: Users are responsible for passing quantities that conform to the symbol's lot-size filter (e.g., 0.001 BTC minimum on testnet).

---

##  Dependencies

```
requests>=2.31.0
```

Only the standard library + `requests` — no third-party Binance SDK required.

---

## Logging

Logs are written to `logs/trading_bot.log` (rotating, max 5 MB, 3 backups kept).

- **DEBUG** level in the file: full request params, raw response bodies
- **INFO** level on console: order summaries, success/failure
- **ERROR** level: API errors, network failures, unexpected exceptions

Sample log entries from real testnet runs are in `logs/market_order.log` and `logs/limit_order.log`.

# [2025-09-04] session 6

# [2025-09-13] session 30

# [2025-09-14] session 34

# [2025-09-17] session 42

# [2025-09-20] session 53

# [2025-09-21] session 54

# [2025-09-23] session 62

# [2025-09-23] session 64

# [2025-09-25] session 69

# [2025-09-27] session 76

# [2025-09-28] session 78

# [2025-10-01] session 86

# [2025-10-04] session 98

# [2025-10-06] session 108

# [2025-10-08] session 116

# [2025-10-08] session 117

# [2025-10-09] session 123

# [2025-10-16] session 141

# [2025-10-17] session 144

# [2025-10-21] session 156

# [2025-10-23] session 166

# [2025-10-25] session 175

# [2025-10-30] session 192

# [2025-11-04] session 210

# [2025-11-06] session 215

# [2025-11-09] session 232

# [2025-11-12] session 243

# [2025-11-13] session 247

# [2025-11-15] session 253

# [2025-11-22] session 274

# [2025-11-25] session 288

# [2025-11-29] session 297

# [2025-12-01] session 306

# [2025-12-07] session 320

# [2025-12-07] session 322

# [2025-12-10] session 328

# [2025-12-11] session 330

# [2025-12-11] session 331

# [2025-12-17] session 349

# [2025-12-17] session 350

# [2025-12-18] session 355

# [2025-12-18] session 356

# [2025-12-21] session 369

# [2025-12-21] session 370

# [2025-12-21] session 371

# [2025-12-24] session 379

# [2025-12-27] session 385

# [2025-12-27] session 386

# [2025-12-28] session 393

# [2025-12-31] session 400

# [2026-01-01] session 405

# [2026-01-04] session 414

# [2026-01-06] session 422

# [2026-01-10] session 436

# [2026-01-15] session 461

# [2026-01-17] session 468

# [2026-01-24] session 484

# [2026-01-28] session 497

# [2026-01-29] session 500

# [2026-02-01] session 511

# [2026-02-03] session 520

# [2026-02-03] session 521

# [2026-02-09] session 535

# [2026-02-09] session 536

# [2026-02-16] session 554

# [2026-02-17] session 559

# [2026-02-18] session 563

# [2026-02-18] session 564

# [2026-02-21] session 575

# [2026-02-24] session 584

# [2026-02-25] session 588

# [2026-02-27] session 599

# [2026-03-04] session 610

# [2026-03-05] session 611

# [2026-03-05] session 612

# [2026-03-06] session 618

# [2026-03-07] session 623

# [2026-03-07] session 624

# [2026-03-09] session 631

# [2026-03-10] session 635

# [2026-03-10] session 636

# [2026-03-12] session 639

# [2026-03-15] session 648

# [2026-03-15] session 649

# [2026-03-16] session 651

# [2026-03-20] session 664

# [2026-03-22] session 668

# [2026-03-30] session 695

# [2026-03-31] session 699

# [2026-04-04] session 710

# [2026-04-07] session 718

# [2026-04-08] session 722

# [2026-04-08] session 723

# [2026-04-09] session 724

# [2026-04-11] session 739

# [2026-04-12] session 741

# [2026-04-16] session 756

# [2026-04-17] session 758

# [2026-04-18] session 762

# [2026-04-27] session 790

# [2026-04-27] session 791

# [2026-04-28] session 793

# [2026-04-29] session 797

# [2026-04-29] session 799

# [2026-05-02] session 804

# [2026-05-04] session 807

# [2026-05-06] session 813

# [2026-05-11] session 822

# [2026-05-14] session 829

# [2026-05-20] session 846

# [2026-05-29] session 867

# [2026-05-30] session 873

# [2026-05-30] session 874

# [2026-06-01] session 879

# [2026-06-03] session 888

# [2026-06-09] session 907

# [2026-06-10] session 913

# [2026-06-11] session 918

# [2026-06-11] session 919

# [2026-06-12] session 924

# [2026-06-13] session 926
