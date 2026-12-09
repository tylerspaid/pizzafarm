import requests

from config import BASE_URL, REQUEST_TIMEOUT


def api_request(method, route, payload=None, params=None):
    response = requests.request(
        method,
        f"{BASE_URL}/api/{route}",
        json=payload,
        params=params,
        timeout=REQUEST_TIMEOUT
    )

    response.raise_for_status()

    result = response.json()

    if result.get("success"):
        return result["data"]

    raise RuntimeError(
        f"{method} {route} failed: {result.get('message')}"
    )