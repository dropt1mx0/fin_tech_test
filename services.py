import requests
from config import API_KEY

BASE_URL = f"https://v6.exchangerate-api.com/v6/{API_KEY}"


def get_exchange_rate(base_currency: str, target_currency: str) -> float | None:
    """Получает курс одной валюты относительно другой (например, USD в EUR)."""
    url = f"{BASE_URL}/pair/{base_currency.upper()}/{target_currency.upper()}"

    try:
        response = requests.get(url)
        data = response.json()

        if data.get("result") == "success":
            return data.get("conversion_rate")
        else:
            print(f"Ошибка API: {data.get('error-type')}")
            return None
    except Exception as e:
        print(f"Ошибка запроса: {e}")
        return None


def convert_currency(
    amount: float, base_currency: str, target_currency: str
) -> float | None:
    """Конвертирует указанную сумму из одной валюты в другую."""
    rate = get_exchange_rate(base_currency, target_currency)
    if rate:
        return amount * rate
    return None


def get_popular_rates(base_currency: str = "USD") -> dict | None:
    """Получает курсы популярных валют относительно базовой."""
    popular_currencies = ["EUR", "RUB", "GBP", "JPY", "CNY"]
    rates = {}

    for target in popular_currencies:
        if target != base_currency.upper():
            rate = get_exchange_rate(base_currency, target)
            if rate:
                rates[target] = rate

    return rates if rates else None