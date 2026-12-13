from api import api_request

def get_inventory(restaurant_id):
    payload = {
        "restaurant_id": restaurant_id
    }
    
    return api_request(
        "GET",
        "inventory",
        payload=payload
    )

def get_inventory(restaurant_reference):
    # TODO: Route, parameters and response.
    raise NotImplementedError


def submit_stock_order(restaurant_reference, requirements):
    # TODO: Route and payload.
    raise NotImplementedError