import time
import logging
import requests

from config import (
    BASE_RESTAURANTS_PER_MINUTE,
    RESTAURANT_CREATION_MULTIPLIER
)

from restaurant import restaurant_activity

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
    #vv create?
def get_restaurant_interval():
    rate = (
        BASE_RESTAURANTS_PER_MINUTE
        * RESTAURANT_CREATION_MULTIPLIER
    )

    return 60 / rate


def run():
    logging.info("Restaurant application started")

    while True:
        try:
            result = restaurant_activity()
            logging.info("Restaurant created: %s", result)

        except requests.exceptions.RequestException as e:
            logging.error("Restaurant request failed: %s", e)

        time.sleep(get_restaurant_interval())


if __name__ == "__main__":
    try:
        run()

    except KeyboardInterrupt:
        logging.info("Restaurant application stopped")