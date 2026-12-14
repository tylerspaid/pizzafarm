from api import api_request

def get_inventory(restaurant_id):
    return api_request(
        "GET",
        "restaurant_inventory/current",
        params={"restaurant_id": restaurant_id}
    )

def initialize_restaurant_inventory_table(restaurant_id):
    payload = {
        "restaurant_id": restaurant_id
    }
    
    return api_request(
        "POST",
        "restaurant_inventory/initialize",
        payload=payload
    )

def submit_stock_order(restaurant_id, requirements):
        payload = {
        "restaurant_id": restaurant_id,
        "requirements": requirements
    }
    
    return api_request(
        "POST",
        "restaurant_inventory/initialize",
        payload=payload
    )
