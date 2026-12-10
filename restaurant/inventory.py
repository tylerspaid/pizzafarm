import inventory_api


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