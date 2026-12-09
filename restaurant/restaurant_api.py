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


def submit_menu(restaurant_reference, menu):

    # TODO: Construct payload
    # TODO: Determine route

    # return api_request(
    #     "POST",
    #     "YOUR_ROUTE",
    #     payload=payload
    # )

    raise NotImplementedError("Menu submission")


def submit_inventory(restaurant_reference, inventory):

    # TODO: Construct payload
    # TODO: Determine route

    # return api_request(
    #     "POST",
    #     "YOUR_ROUTE",
    #     payload=payload
    # )

    raise NotImplementedError("Inventory submission")