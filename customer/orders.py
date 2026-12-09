from config import rng, DELIVERY_RATE
from generators import generate_address

def select_fulfillment():
    if rng.random() < DELIVERY_RATE:
        return "delivery"

    return "pickup"


def generate_order_details():
    fulfillment = select_fulfillment()

    order_details = {
        "fulfillment": fulfillment
    }

    if fulfillment == "delivery":
        order_details["delivery_address"] = (
            generate_address()
        )

    return order_details