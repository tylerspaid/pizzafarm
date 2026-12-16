import inventory_api
import config

def check_inventory(restaurant_id):
    restaurant_inventory = inventory_api.get_inventory(restaurant_id)
    return restaurant_inventory

def calculate_purchasing_requirements(current_inventory):
    current_inventory = {
        item["inventory_id"]: item["amount"]
        for item in current_inventory
    }

    purchasing_requirements = {}

    for inventory_id, item in config.INVENTORY_TARGETS.items():
        current_amount = current_inventory.get(inventory_id, 0)

        order_amount = max(0, item["target"] - current_amount)

        purchasing_requirements[inventory_id] = {
            "name": item["name"],
            "amount": order_amount,
        }

    return purchasing_requirements

def stock_inventory(restaurant_id, purchasing_requirements):
    return inventory_api.submit_stock(
        restaurant_reference,
        purchasing_requirements
    )

def inventory_operations(restaurant_id):
    current_inventory = check_inventory(restaurant_id)
    if not current_inventory:
        inventory_api.initialize_restaurant_inventory_table(restaurant_id)
    purchasing_requirements = calculate_purchasing_requirements(current_inventory)
    stock_inventory(restaurant_id, purchasing_requirements)
    # eventually check accounting for available balance, adjust order if necessary
    # order items from vendor
    # receive items from vendor + update inventory
    # receive net30 bill and pay it

def inventory_operation_definition(restaurant_id):
    return {
        "name": f"Restaurant {restaurant_id} inventory",
        "function": inventory_operations,
        "interval": config.INVENTORY_CHECK_INTERVAL,
        "maximum": config.INVENTORY_CHECK_MAXIMUM,    #check config, passing, and processing of this value given none for intended results
        "args": (restaurant_id,)
        "delay": None #implement check for delay as in restaurant.continue_restaurant_operations
    }