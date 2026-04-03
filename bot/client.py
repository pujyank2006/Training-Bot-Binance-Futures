import time
import hmac
import hashlib
import requests
import os
from bot.logging_config import setup_logger

logger = setup_logger("client")

BASE_URL = "https://testnet.binancefuture.com"

import time

def get_server_time():
    # Returns current local time in milliseconds
    return int(time.time() * 1000)

def get_credentials():
    api_key = os.getenv("BINANCE_API_KEY")
    secret_key = os.getenv("BINANCE_SECRET_KEY")
    if not api_key or not secret_key:
        raise EnvironmentError("Missing BINANCE_API_KEY or BINANCE_SECRET_KEY in environment.")
    return api_key, secret_key

def sign_params(params: dict, secret: str) -> str:
    query = "&".join(f"{k}={v}" for k, v in params.items())
    return hmac.new(secret.encode(), query.encode(), hashlib.sha256).hexdigest()

def send_order(params: dict) -> dict:
    api_key, secret = get_credentials()

    params["timestamp"] = get_server_time()
    params["recvWindow"] = 10000
    params["signature"] = sign_params(params, secret)

    headers = {"X-MBX-APIKEY": api_key}
    url = f"{BASE_URL}/fapi/v1/order"

    logger.debug(f"Sending order request: {params}")

    try:
        response = requests.post(url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        logger.debug(f"Order response: {data}")
        return data
    except requests.exceptions.HTTPError as e:
        logger.error(f"HTTP error: {e.response.text}")
        raise
    except requests.exceptions.RequestException as e:
        logger.error(f"Network error: {e}")
        raise