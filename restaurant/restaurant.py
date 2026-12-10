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
        "restaurant_id": restaurant_reference["restaurant_id"],
        "transaction": config.FUND_RESTAURANT_VALUE, #hardcode this?
        "memo": config.FUND_RESTAURANT_MEMO #should this just be hardcoded?
 
    }

def generate_inventory():
    return {
        "ingredients": PIZZA_INGREDIENTS.copy(),
        "secondary_products": SECONDARY_PRODUCTS.copy()
    }


def restaurant_activity():
    if config.RESTAURANT_COUNT < 1
            restaurant = generate_restaurant()

            restaurant_reference = restaurant_api.submit_restaurant(
                restaurant
            )
            restauraunt_transaction = fund_restaurant(restaurant_reference)
                
            restaurant_transaction_reference = ledger_api.submit_accounting_ledger(
                restaurant_transaction
            )

        if config.INITIALIZE_MENU:
            menu = generate_menu()

            restaurant_api.submit_menu(
                restaurant_reference,
                menu
            )

        if config.INITIALIZE_INVENTORY:
            inventory = generate_inventory()

            restaurant_api.submit_inventory(
                restaurant_reference,
                inventory
            )

        return restaurant_reference