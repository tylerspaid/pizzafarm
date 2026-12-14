from api import api_request


def submit_restaurant(restaurant):
    payload = {
        "phone_number": restaurant["phone_number"],
        "street": restaurant["street"],
        "city": restaurant["city"],
        "state": restaurant["state"],
        "postal_code": restaurant["postal_code"]
    }
    
    return api_request(
        "POST",
        "restaurants",
        payload=payload
    )

def check_existing_restaurants():
    return api_request(
    "GET",
    "restaurants/existing"
)