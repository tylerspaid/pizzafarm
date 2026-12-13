import config
import inventory
import restaurant_api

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

def schedule_restaurant_operations(operation, scheduler):
    scheduler.add_activity(**operation)

def initiate_restaurant_operations(restaurant_reference, scheduler):
    schedule_restaurant_operations(
        inventory.inventory_operations(restaurant_reference["restaurant_id"]),
        scheduler
    )
    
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
        "transaction_amount": config.FUND_RESTAURANT_VALUE, #hardcode this?
        "memo": config.FUND_RESTAURANT_MEMO #should this just be hardcoded?
    }

def create_restaurant(scheduler):
    restaurant_input = generate_restaurant_info()
    restaurant_reference = restaurant_api.submit_restaurant(
        restaurant_input
    )
        
    fund_restaurant_input = fund_restaurant(restaurant_reference)

    initiate_restaurant_operations(restaurance_reference, scheduler)