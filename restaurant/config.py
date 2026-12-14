import random

BASE_URL = "http://backend:3000"

RANDOM_SEED = 42
rng = random.Random(RANDOM_SEED)
REQUEST_TIMEOUT = 10
# SCHEDULER

SCHEDULER_MAX_WORKERS = 16

#RESTAURANT

CHAIN_NAME = "Pizza Farm"
RESTAURANT_CREATION_INTERVAL = 10000
RESTAURANT_CREATION_MULTIPLIER = 1.0
RESTAURANT_COUNT = 0
RESTAURANT_MAXIMUM = 1
FUND_RESTAURANT_VALUE = 1000000.00
FUND_RESTAURANT_MEMO = "Initial Funding"

# Inventory
INVENTORY_CHECK_INTERVAL = 60
INVENTORY_CHECK_MAXIMUM = None

INVENTORY_TARGETS = {
    # Base ingredients
    1:  {"name": "Flour",          "target": 60000, "unit": "g"},
    2:  {"name": "Yeast",          "target": 1500,  "unit": "g"},
    3:  {"name": "Salt",           "target": 3000,  "unit": "g"},
    4:  {"name": "Sugar",          "target": 3000,  "unit": "g"},
    5:  {"name": "Olive Oil",      "target": 5000,  "unit": "ml"},
    6:  {"name": "Pizza Sauce",    "target": 25000, "unit": "g"},

    # Cheese
    7:  {"name": "Mozzarella",     "target": 50000, "unit": "g"},
    8:  {"name": "Parmesan",       "target": 5000,  "unit": "g"},
    9:  {"name": "Cheddar",        "target": 8000,  "unit": "g"},

    # Meat
    10: {"name": "Pepperoni",      "target": 15000, "unit": "g"},
    11: {"name": "Italian Sausage","target": 10000, "unit": "g"},
    12: {"name": "Bacon",          "target": 6000,  "unit": "g"},
    13: {"name": "Ham",            "target": 6000,  "unit": "g"},
    14: {"name": "Chicken",        "target": 10000, "unit": "g"},
    15: {"name": "Ground Beef",    "target": 8000,  "unit": "g"},

    # Vegetables and toppings
    16: {"name": "Mushrooms",      "target": 6000,  "unit": "g"},
    17: {"name": "Red Onions",     "target": 5000,  "unit": "g"},
    18: {"name": "White Onions",   "target": 5000,  "unit": "g"},
    19: {"name": "Green Peppers",  "target": 5000,  "unit": "g"},
    20: {"name": "Red Peppers",    "target": 4000,  "unit": "g"},
    21: {"name": "Black Olives",   "target": 4000,  "unit": "g"},
    22: {"name": "Green Olives",   "target": 3000,  "unit": "g"},
    23: {"name": "Jalapenos",      "target": 3000,  "unit": "g"},
    24: {"name": "Pineapple",      "target": 5000,  "unit": "g"},
    25: {"name": "Spinach",        "target": 3000,  "unit": "g"},
    26: {"name": "Tomatoes",       "target": 6000,  "unit": "g"},

    # Seasonings and additional sauces
    27: {"name": "Garlic",         "target": 1500,  "unit": "g"},
    28: {"name": "Basil",          "target": 500,   "unit": "g"},
    29: {"name": "Oregano",        "target": 500,   "unit": "g"},
    30: {"name": "BBQ Sauce",      "target": 8000,  "unit": "g"},

    # Secondary products
    31: {"name": "Cola",           "target": 120,   "unit": "each"},
    32: {"name": "Diet Cola",      "target": 72,    "unit": "each"},
    33: {"name": "Root Beer",      "target": 48,    "unit": "each"},
    34: {"name": "Lemon Lime Soda","target": 72,    "unit": "each"},
    35: {"name": "Orange Soda",    "target": 48,    "unit": "each"},
    36: {"name": "Ginger Ale",     "target": 24,    "unit": "each"},
    37: {"name": "Lemonade",       "target": 48,    "unit": "each"},
    38: {"name": "Iced Tea",       "target": 48,    "unit": "each"},
    39: {"name": "Bottled Water",  "target": 96,    "unit": "each"},
    40: {"name": "Sparkling Water","target": 24,    "unit": "each"},
}


# Employee compensation
ROLE_HOURLY_PAY = {
    "General Manager": 30.00,
    "Assistant Manager": 24.00,
    "Shift Supervisor": 21.00,
    "Cook": 18.00,
    "Cashier": 16.00,
    "Delivery Driver": 15.00,
    "Dishwasher": 15.00
}

ROLE_WEIGHTS = {
    "General Manager": 1,
    "Assistant Manager": 2,
    "Shift Supervisor": 3,
    "Cook": 12,
    "Cashier": 6,
    "Delivery Driver": 8,
    "Dishwasher": 3
}

# Activity probabilities per staffing evaluation
EMPLOYEE_HIRE_RATE = 0.10
EMPLOYEE_FIRE_RATE = 0.03

# Activity multipliers
HIRING_MULTIPLIER = 1.0
TERMINATION_MULTIPLIER = 1.0
WAGE_MULTIPLIER = 1.0

# Scheduling
SHIFT_LENGTH_HOURS = 8
STAFFING_EVALUATION_INTERVAL_HOURS = 24
PAYROLL_INTERVAL_DAYS = 14