from config import (
    INITIALIZE_MENU,
    INITIALIZE_INVENTORY
)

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
        "postal_code": generate_address()["postal_code"]
    }


def generate_menu():
    return {
        "pizzas": PIZZA_PRODUCTS.copy(),
        "secondary_products": SECONDARY_PRODUCTS.copy()
    }


def generate_inventory():
    return {
        "ingredients": PIZZA_INGREDIENTS.copy(),
        "secondary_products": SECONDARY_PRODUCTS.copy()
    }


def restaurant_activity():
    restaurant = generate_restaurant()

    restaurant_reference = restaurant_api.submit_restaurant(
        restaurant
    )

    if INITIALIZE_MENU:
        menu = generate_menu()

        restaurant_api.submit_menu(
            restaurant_reference,
            menu
        )

    if INITIALIZE_INVENTORY:
        inventory = generate_inventory()

        restaurant_api.submit_inventory(
            restaurant_reference,
            inventory
        )

    return restaurant_reference