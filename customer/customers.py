from config import rng, CUSTOMER_REUSE_RATE
from generators import generate_phone_number
from customer_api import get_existing_customer

def generate_customer():
    customer = {
        "phone": generate_phone_number()
    }

    return customer


def select_customer():
    if rng.random() < CUSTOMER_REUSE_RATE:
        customer = get_existing_customer()

        if customer is not None:
            return customer, False

    return generate_customer(), True