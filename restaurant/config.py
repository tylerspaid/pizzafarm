import random

BASE_URL = "http://backend:3000"

RANDOM_SEED = 42

# SCHEDULER

SCHEDULER_MAX_WORKERS = 16

#RESTAURANT

CHAIN_NAME = "Pizza Farm"
BASE_RESTAURANTS_PER_MINUTE = .00001
RESTAURANT_CREATION_MULTIPLIER = 1.0
RESTAURANT_COUNT = 0
RESTAURANT_MAXIMUM = 1
FUND_RESTAURANT_VALUE = 1000000.00
FUND_RESTAURANT_MEMO = "Initial Funding"

# Feature switches
INITIALIZE_INVENTORY = False
INVENTORY_MAXIMUM = None

REQUEST_TIMEOUT = 10

rng = random.Random(RANDOM_SEED)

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