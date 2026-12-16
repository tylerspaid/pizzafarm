from config import rng, DELIVERY_RATE
from generators import generate_address

def select_fulfillment():
    if rng.Random() < DELIVERY_RATE:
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

def order_activity_definition(restaurant_id):
    return {
        "name": f"Customer Orders Activity",
        "function": orders_activity,
        "interval": config.CUSTOMER_ORDER_INTERVAL,
        "maximum": config.CUSTOMER_ORDER_MAXIMUM,    #check config, passing, and processing of this value for intended results
        "args": (restaurant_id,)
        "delay": None #implement check for delay as in restaurant.continue_restaurant_operations
    }