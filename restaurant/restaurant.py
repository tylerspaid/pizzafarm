import config

from generators import (
    generate_address,
    generate_phone_number
)

from products import (
    PIZZA_INGREDIENTS,
    PIZZA_PRODUCTS,
    SECONDARY_PRODUCTS
)

from accounting_ledger import submit_transaction

import restaurant_api


def generate_restaurant():
    return {
        "phone_number": generate_phone_number(),
        "street": generate_address()["street"],
        "city": generate_address()["city"],
        "state": generate_address()["state"],
        "postal_code": generate_address()["postal_code"],
    }

def fund_restaurant(restaurant_reference):
    return {
        "restaurant_id": restaurant_reference[0],
        "transaction_amount": config.FUND_RESTAURANT_VALUE, #hardcode this?
        "memo": config.FUND_RESTAURANT_MEMO #should this just be hardcoded?
    }
    
def restaurant_activity():
    if config.RESTAURANT_COUNT < 1:
        restaurant_input = generate_restaurant()
        config.RESTAURANT_COUNT += 1

        restaurant_reference = restaurant_api.submit_restaurant(
            restaurant_input
        )

        fund_restaurant_input = fund_restaurant(restaurant_reference)
        restauraunt_transaction_reference = submit_transaction(fund_restaurant_input)
            

    if config.INITIALIZE_INVENTORY:
        inventory = generate_inventory()

        restaurant_api.submit_inventory(
            restaurant_reference,
            inventory
        )

    return [restaurant_reference, restaurant_transaction_reference]