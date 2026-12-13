import inventory_api






def check_inventory(restaurant_id):
    restaurant_inventory = inventory_api.get_inventory(restaurant_id)
    return restaurant_inventory

def inventory_operations(restaurant_id):
    current_inventory = check_inventory(restaurant_id)
    #check current inventory
    #calculate needed inventory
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