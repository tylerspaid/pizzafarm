# create_restaurant:
#   check existing restaurants, compare to max, generate more if not max on interval
#      + last restaurant created time
#   continue running existing restaurants

import config
import inventory
import restaurant_api
import time
from accounting_ledger import submit_transaction
from datetime import datetime

from generators import (
    generate_address,
    generate_phone_number
)

from products import (
    PIZZA_INGREDIENTS,
    PIZZA_PRODUCTS,
    SECONDARY_PRODUCTS
)

def schedule_restaurant_operations(operation, scheduler):
    scheduler.add_activity(**operation)

def initiate_restaurant_operations(restaurant_reference, scheduler):
    schedule_restaurant_operations(
        inventory.inventory_operation_definition(
            restaurant_reference[0]["restaurant_id"]
        ),
        scheduler
    )

def check_existing_restaurants():
    return restaurant_api.check_existing_restaurants()

# move vvv to generators?
def generate_restaurant_info():
    return {
        "phone_number": generate_phone_number(),
        "street": generate_address()["street"],
        "city": generate_address()["city"],
        "state": generate_address()["state"],
        "postal_code": generate_address()["postal_code"],
    }

def fund_restaurant(restaurant_reference):
    return {
        "restaurant_id": restaurant_reference[0]["restaurant_id"],
        "transaction_amount": config.FUND_RESTAURANT_VALUE,
        "memo": config.FUND_RESTAURANT_MEMO
    }

def create_restaurant(scheduler):
    restaurant_input = generate_restaurant_info()
    restaurant_reference = restaurant_api.submit_restaurant(
    restaurant_input
    )
        
    fund_restaurant_input = fund_restaurant(restaurant_reference)

    print("item:", repr(restaurant_reference), flush=True)
    print("item type:", type(restaurant_reference), flush=True)
    initiate_restaurant_operations(restaurant_reference, scheduler)

def continue_restaurant_operations(scheduler):
    existing_restaurants = check_existing_restaurants()
    if existing_restaurants:
        for item in existing_restaurants:
            restaurant_reference = [item]
            initiate_restaurant_operations(
                restaurant_reference,
                scheduler
            )

        last_created_time = datetime.fromisoformat(
            existing_restaurants[0]["created_at"]
        ).timestamp()

        next_restaurant_delay = max(
            0,
            last_created_time
            + config.RESTAURANT_CREATION_INTERVAL
            - time.time()
        )

        existing_restaurant_count = len(existing_restaurants)

        return next_restaurant_delay, existing_restaurant_count
    return 0, 0
        
