import requests
import random
import time
import logging

# Configuration

BASE_URL = "http://backend:3000"

RANDOM_SEED = 42

CUSTOMER_REUSE_RATE = 0.70
DELIVERY_RATE = 0.40

BASE_ORDERS_PER_SECOND = 1
CUSTOMER_ACTIVITY_MULTIPLIER = 1.0

REQUEST_TIMEOUT = 10

rng = random.Random(RANDOM_SEED)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

STREET_NAMES = [
    "Oak",
    "Maple",
    "Cedar",
    "Pine",
    "Elm",
    "Birch",
    "Willow",
    "Park",
    "Lake",
    "Hill"
]

STREET_TYPES = [
    "Street",
    "Avenue",
    "Drive",
    "Road",
    "Lane",
    "Court"
]


def generate_address():
    street_number = rng.randint(1, 9999)
    street_name = rng.choice(STREET_NAMES)
    street_type = rng.choice(STREET_TYPES)

    return {
        "street": f"{street_number} {street_name} {street_type}",
        "city": "Example City",
        "region": "MN",
        "postal_code": "00000"
    }
    
def generate_phone_number():
    return (
        f"555-"
        f"{rng.randint(200, 999):03d}-"
        f"{rng.randint(0, 9999):04d}"
    )


def generate_customer():
    customer = {
        "phone": generate_phone_number()
    }

    # Additional customer information to be determined.

    return customer

