import requests
import random
import time

BASE_URL = "http://127.0.0.1:5000"

# Simulamos propiedades existentes
PROPERTY_IDS = [1, 2, 3]


def get_random_price():
    return random.randint(70000, 120000)


def send_price(property_id, price):
    url = f"{BASE_URL}/price-history"

    payload = {
        "property_id": property_id,
        "price": price,
        "currency": "USD"
    }

    response = requests.post(url, json=payload)

    print(f"Property {property_id} → Price {price}")
    print("Response:", response.json())
    print("-" * 40)


def run_bot():
    print("🚀 Bot iniciado")

    while True:
        print("Ejecutando ciclo...")

        for property_id in PROPERTY_IDS:
            price = get_random_price()
            send_price(property_id, price)

        print("Esperando próxima ejecución...\n")
        time.sleep(10)


if __name__ == "__main__":
    run_bot()