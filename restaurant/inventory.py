import inventory_api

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

def inventory_operations(restaurant_id):
    current_inventory = check_inventory(restaurant_id)
    purchasing_requirements = calculate_purchasing_requirements(current_inventory)
    #order items from vendor
    #receive items from vendor + update inventory
    





def check_inventory(restaurant_reference):
    return inventory_api.get_inventory(
        restaurant_reference
    )


def determine_stock_requirements(inventory_data):
    # TODO: Purchasing decision logic
    raise NotImplementedError


def stock_inventory(restaurant_reference, requirements):
    return inventory_api.submit_stock_order(
        restaurant_reference,
        requirements
    )


def inventory_activity(restaurant_reference):
    inventory_data = check_inventory(restaurant_reference)

    requirements = determine_stock_requirements(
        inventory_data
    )

    if requirements:
        stock_inventory(
            restaurant_reference,
            requirements
        )