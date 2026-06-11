from __future__ import annotations

import hashlib
import hmac
import time
from typing import Any, Dict, Optional
from urllib.parse import urlencode

import requests

from bot.logging_config import setup_logging

BASE_URL = "https://testnet.binancefuture.com"

logger = setup_logging()


class BinanceAPIError(Exception):
    """Raised when Binance returns a non-2xx response or error payload."""

    def __init__(self, message: str, code: Optional[int] = None, status_code: Optional[int] = None):
        super().__init__(message)
        self.code = code
        self.status_code = status_code


class BinanceClient:
    """Thin wrapper around the Binance Futures Testnet REST API."""

    def __init__(self, api_key: str, api_secret: str, timeout: int = 10):
        if not api_key or not api_secret:
            raise ValueError("API key and secret must not be empty.")
        self._api_key = api_key
        self._api_secret = api_secret
        self._timeout = timeout
        self._session = requests.Session()
        self._session.headers.update(
            {
                "X-MBX-APIKEY": self._api_key,
                "Content-Type": "application/json",
            }
        )

    # ------------------------------------------------------------------
    # Internal helpers
    # ------------------------------------------------------------------

    def _sign(self, params: Dict[str, Any]) -> Dict[str, Any]:
        """Append HMAC-SHA256 signature to a params dict."""
        query_string = urlencode(params)
        signature = hmac.new(
            self._api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    def _timestamp(self) -> int:
        return int(time.time() * 1000)

    def _request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        signed: bool = False,
    ) -> Dict[str, Any]:
        url = f"{BASE_URL}{endpoint}"
        params = params or {}

        if signed:
            params["timestamp"] = self._timestamp()
            params = self._sign(params)

        logger.debug("API REQUEST  | %s %s | params=%s", method.upper(), endpoint, params)

        try:
            response = self._session.request(
                method,
                url,
                params=params if method.upper() == "GET" else None,
                data=params if method.upper() == "POST" else None,
                timeout=self._timeout,
            )
        except requests.exceptions.ConnectionError as exc:
            logger.error("Network error reaching %s: %s", url, exc)
            raise BinanceAPIError(f"Network error: {exc}") from exc
        except requests.exceptions.Timeout as exc:
            logger.error("Request timed out after %ss: %s", self._timeout, exc)
            raise BinanceAPIError(f"Request timed out after {self._timeout}s") from exc

        logger.debug(
            "API RESPONSE | %s %s | status=%s | body=%s",
            method.upper(),
            endpoint,
            response.status_code,
            response.text[:500],
        )

        try:
            data = response.json()
        except ValueError:
            logger.error("Non-JSON response: %s", response.text[:300])
            raise BinanceAPIError(f"Non-JSON response (HTTP {response.status_code})")

        if isinstance(data, dict) and "code" in data and data["code"] != 200:
            err_msg = data.get("msg", "Unknown API error")
            err_code = data.get("code")
            logger.error("Binance API error | code=%s | msg=%s", err_code, err_msg)
            raise BinanceAPIError(err_msg, code=err_code, status_code=response.status_code)

        if not response.ok:
            raise BinanceAPIError(
                f"HTTP {response.status_code}: {response.text[:200]}",
                status_code=response.status_code,
            )

        return data

    # ------------------------------------------------------------------
    # Public API methods
    # ------------------------------------------------------------------

    def ping(self) -> bool:
        """Test connectivity to the Binance Futures Testnet."""
        try:
            self._request("GET", "/fapi/v1/ping")
            return True
        except BinanceAPIError:
            return False

    def get_exchange_info(self) -> Dict[str, Any]:
        return self._request("GET", "/fapi/v1/exchangeInfo")

    def place_order(self, **kwargs: Any) -> Dict[str, Any]:
        """
        Place a futures order. Keyword arguments map directly to Binance params:
        symbol, side, type, quantity, price, stopPrice, timeInForce, reduceOnly, etc.
        """
        params = {k: v for k, v in kwargs.items() if v is not None}
        logger.info("Placing order | %s", params)
        result = self._request("POST", "/fapi/v1/order", params=params, signed=True)
        logger.info("Order placed  | orderId=%s | status=%s", result.get("orderId"), result.get("status"))
        return result

    def get_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        params = {"symbol": symbol, "orderId": order_id}
        return self._request("GET", "/fapi/v1/order", params=params, signed=True)

    def cancel_order(self, symbol: str, order_id: int) -> Dict[str, Any]:
        params = {"symbol": symbol, "orderId": order_id}
        return self._request("DELETE", "/fapi/v1/order", params=params, signed=True)

    def get_account(self) -> Dict[str, Any]:
        return self._request("GET", "/fapi/v2/account", signed=True)

# [2025-09-04] session 5

# [2025-09-05] session 9

# [2025-09-06] session 13

# [2025-09-06] session 14

# [2025-09-23] session 63

# [2025-09-24] session 67

# [2025-09-26] session 72

# [2025-09-26] session 73

# [2025-09-26] session 74

# [2025-09-28] session 79

# [2025-10-01] session 87

# [2025-10-07] session 109

# [2025-10-21] session 158

# [2025-10-22] session 162

# [2025-11-02] session 204

# [2025-11-04] session 209

# [2025-11-06] session 216

# [2025-11-06] session 217

# [2025-11-08] session 226

# [2025-11-09] session 231

# [2025-11-11] session 240

# [2025-11-12] session 241

# [2025-11-16] session 254

# [2025-11-21] session 271

# [2025-11-22] session 275

# [2025-11-23] session 279

# [2025-11-27] session 291

# [2025-11-28] session 296

# [2025-11-29] session 298

# [2025-12-02] session 307

# [2025-12-02] session 308

# [2025-12-02] session 309

# [2025-12-06] session 317

# [2025-12-09] session 327

# [2025-12-14] session 338

# [2025-12-18] session 354

# [2025-12-19] session 361

# [2025-12-20] session 364

# [2025-12-23] session 376

# [2025-12-25] session 381

# [2025-12-31] session 401

# [2025-12-31] session 402

# [2026-01-04] session 413

# [2026-01-06] session 421

# [2026-01-11] session 440

# [2026-01-11] session 442

# [2026-01-13] session 452

# [2026-01-14] session 455

# [2026-01-15] session 460

# [2026-01-16] session 463

# [2026-01-19] session 474

# [2026-01-27] session 492

# [2026-01-31] session 508

# [2026-02-02] session 515

# [2026-02-05] session 524

# [2026-02-06] session 528

# [2026-02-10] session 539

# [2026-02-10] session 541

# [2026-02-20] session 569

# [2026-02-20] session 570

# [2026-02-23] session 580

# [2026-03-02] session 606

# [2026-03-06] session 617

# [2026-03-08] session 627

# [2026-03-09] session 632

# [2026-03-16] session 652

# [2026-03-18] session 659

# [2026-03-19] session 661

# [2026-03-21] session 666

# [2026-03-25] session 678

# [2026-03-27] session 684

# [2026-03-28] session 686

# [2026-03-29] session 689

# [2026-03-29] session 690

# [2026-03-30] session 696

# [2026-04-04] session 712

# [2026-04-06] session 716

# [2026-04-08] session 721

# [2026-04-10] session 730

# [2026-04-11] session 737

# [2026-04-14] session 748

# [2026-04-15] session 753

# [2026-04-16] session 754

# [2026-04-16] session 755

# [2026-04-21] session 769

# [2026-04-24] session 776

# [2026-05-03] session 806

# [2026-05-09] session 819

# [2026-05-12] session 823

# [2026-05-13] session 824

# [2026-05-13] session 825

# [2026-05-13] session 826

# [2026-05-19] session 845

# [2026-05-24] session 852

# [2026-05-26] session 858

# [2026-05-27] session 861

# [2026-05-27] session 862

# [2026-05-28] session 866

# [2026-05-29] session 869

# [2026-06-04] session 890

# [2026-06-06] session 896

# [2026-06-11] session 917
