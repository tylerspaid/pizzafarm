import time
import logging
import requests

from config import (
    BASE_ORDERS_PER_SECOND,
    CUSTOMER_ACTIVITY_MULTIPLIER
)

from customers import select_customer
from orders import generate_order_details
from order_api import select_order_items, submit_order


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def customer_activity():
    customer, is_new = select_customer()

    order_details = generate_order_details()

    order_details["selection"] = (
        select_order_items(customer)
    )

    return submit_order(
        customer,
        is_new,
        order_details
    )


def get_order_interval():
    orders_per_second = (
        BASE_ORDERS_PER_SECOND
        * CUSTOMER_ACTIVITY_MULTIPLIER
    )

    return 1 / orders_per_second


def run():
    logging.info("Customer application started")

    while True:
        try:
            result = customer_activity()
            logging.info("Order completed: %s", result)

        except requests.exceptions.RequestException as e:
            logging.error("Customer request failed: %s", e)

        time.sleep(get_order_interval())


if __name__ == "__main__":
    try:
        run()

    except KeyboardInterrupt:
        logging.info("Customer application stopped")