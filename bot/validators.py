from __future__ import annotations

import re
from decimal import Decimal, InvalidOperation
from typing import Optional

VALID_SIDES = {"BUY", "SELL"}
VALID_ORDER_TYPES = {"MARKET", "LIMIT", "STOP_MARKET", "STOP"}


class ValidationError(ValueError):
    """Raised when user-supplied input fails validation."""


def validate_symbol(symbol: str) -> str:
    symbol = symbol.strip().upper()
    if not re.match(r"^[A-Z]{2,20}$", symbol):
        raise ValidationError(
            f"Invalid symbol '{symbol}'. Expected format: BTCUSDT, ETHUSDT, etc."
        )
    return symbol


def validate_side(side: str) -> str:
    side = side.strip().upper()
    if side not in VALID_SIDES:
        raise ValidationError(
            f"Invalid side '{side}'. Must be one of: {', '.join(sorted(VALID_SIDES))}"
        )
    return side


def validate_order_type(order_type: str) -> str:
    order_type = order_type.strip().upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValidationError(
            f"Invalid order type '{order_type}'. "
            f"Must be one of: {', '.join(sorted(VALID_ORDER_TYPES))}"
        )
    return order_type


def validate_quantity(quantity: str | float) -> str:
    try:
        qty = Decimal(str(quantity))
    except InvalidOperation:
        raise ValidationError(f"Invalid quantity '{quantity}'. Must be a positive number.")
    if qty <= 0:
        raise ValidationError(f"Quantity must be greater than 0, got {quantity}.")
    return str(qty)


def validate_price(price: Optional[str | float], order_type: str) -> Optional[str]:
    if order_type == "MARKET":
        return None  # price not required / not used for MARKET orders

    if price is None or str(price).strip() == "":
        raise ValidationError(f"Price is required for {order_type} orders.")

    try:
        p = Decimal(str(price))
    except InvalidOperation:
        raise ValidationError(f"Invalid price '{price}'. Must be a positive number.")
    if p <= 0:
        raise ValidationError(f"Price must be greater than 0, got {price}.")
    return str(p)


def validate_stop_price(stop_price: Optional[str | float], order_type: str) -> Optional[str]:
    """Validate stop price — required only for STOP / STOP_MARKET orders."""
    if order_type not in {"STOP", "STOP_MARKET"}:
        return None

    if stop_price is None or str(stop_price).strip() == "":
        raise ValidationError(f"Stop price is required for {order_type} orders.")

    try:
        sp = Decimal(str(stop_price))
    except InvalidOperation:
        raise ValidationError(f"Invalid stop price '{stop_price}'. Must be a positive number.")
    if sp <= 0:
        raise ValidationError(f"Stop price must be greater than 0, got {stop_price}.")
    return str(sp)

# [2025-09-01] session 1

# [2025-09-04] session 7

# [2025-09-10] session 21

# [2025-09-11] session 23

# [2025-09-13] session 31

# [2025-09-17] session 43

# [2025-09-18] session 47

# [2025-09-18] session 48

# [2025-09-21] session 55

# [2025-09-25] session 68

# [2025-09-29] session 81

# [2025-09-29] session 82

# [2025-09-30] session 83

# [2025-09-30] session 84

# [2025-10-03] session 92

# [2025-10-03] session 93

# [2025-10-06] session 106

# [2025-10-07] session 111

# [2025-10-08] session 115

# [2025-10-10] session 124

# [2025-10-11] session 125

# [2025-10-12] session 128

# [2025-10-16] session 142

# [2025-10-16] session 143

# [2025-10-19] session 150

# [2025-10-21] session 157

# [2025-10-23] session 165

# [2025-10-23] session 167

# [2025-10-24] session 170

# [2025-10-25] session 177

# [2025-10-26] session 182

# [2025-10-26] session 183

# [2025-10-30] session 190

# [2025-10-31] session 196

# [2025-10-31] session 197

# [2025-11-01] session 198

# [2025-11-03] session 208

# [2025-11-07] session 222

# [2025-11-09] session 230

# [2025-11-12] session 242

# [2025-11-13] session 248

# [2025-11-16] session 255

# [2025-11-18] session 258

# [2025-11-19] session 260

# [2025-11-19] session 261

# [2025-11-22] session 276

# [2025-11-25] session 287

# [2025-11-30] session 304

# [2025-11-30] session 305

# [2025-12-06] session 316

# [2025-12-07] session 321

# [2025-12-12] session 333

# [2025-12-12] session 334

# [2025-12-13] session 337

# [2025-12-15] session 340

# [2025-12-16] session 344

# [2025-12-19] session 362

# [2025-12-22] session 375

# [2025-12-24] session 380

# [2025-12-25] session 382

# [2025-12-29] session 395

# [2025-12-29] session 396

# [2025-12-29] session 397

# [2025-12-30] session 399

# [2026-01-01] session 404

# [2026-01-03] session 412

# [2026-01-08] session 428

# [2026-01-09] session 432

# [2026-01-12] session 448

# [2026-01-14] session 456

# [2026-01-17] session 469

# [2026-01-19] session 475

# [2026-01-20] session 476

# [2026-01-21] session 477

# [2026-01-27] session 493

# [2026-01-29] session 498

# [2026-01-29] session 499

# [2026-01-30] session 501

# [2026-02-05] session 525

# [2026-02-06] session 526

# [2026-02-06] session 527

# [2026-02-09] session 537

# [2026-02-13] session 548

# [2026-02-14] session 549

# [2026-02-15] session 553

# [2026-02-19] session 568

# [2026-02-20] session 571

# [2026-02-21] session 576

# [2026-02-24] session 583

# [2026-03-01] session 602

# [2026-03-02] session 605

# [2026-03-06] session 619

# [2026-03-08] session 625

# [2026-03-11] session 638

# [2026-03-12] session 640

# [2026-03-12] session 641

# [2026-03-13] session 642

# [2026-03-14] session 644

# [2026-03-19] session 660

# [2026-03-23] session 672

# [2026-03-24] session 677

# [2026-03-25] session 680

# [2026-03-26] session 682

# [2026-03-28] session 685

# [2026-04-04] session 711

# [2026-04-05] session 713

# [2026-04-06] session 715

# [2026-04-11] session 738

# [2026-04-12] session 740

# [2026-04-13] session 745

# [2026-04-14] session 749

# [2026-04-17] session 757

# [2026-04-18] session 760

# [2026-04-18] session 761

# [2026-04-19] session 763

# [2026-04-19] session 764

# [2026-04-21] session 768

# [2026-04-24] session 775

# [2026-04-24] session 777

# [2026-04-25] session 781

# [2026-04-26] session 784

# [2026-04-27] session 789

# [2026-04-28] session 792

# [2026-04-30] session 802

# [2026-05-05] session 809

# [2026-05-05] session 810

# [2026-05-06] session 812

# [2026-05-07] session 818

# [2026-05-14] session 830

# [2026-05-15] session 831

# [2026-05-16] session 835

# [2026-05-17] session 838

# [2026-05-25] session 857

# [2026-05-29] session 868

# [2026-05-31] session 876

# [2026-06-01] session 880

# [2026-06-03] session 887

# [2026-06-04] session 889

# [2026-06-05] session 895

# [2026-06-06] session 897

# [2026-06-07] session 899

# [2026-06-08] session 902

# [2026-06-12] session 923

# [2026-06-13] session 927
