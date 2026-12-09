from config import rng

STREET_NAMES = [
    "Oak",
    "Maple",
    "Cedar",
    "Pine",
    "Elm",
    "Birch",
    "Willow",
    "Park",
    "Lake",
    "Hill",
    "Main",
    "Washington",
    "Lincoln"
]

STREET_TYPES = [
    "Street",
    "Avenue",
    "Drive",
    "Road",
    "Lane",
    "Court"
]

AREA_CODES = [
    "507",
    "612",
    "651",
    "763",
    "952",
    "320",
    "218"
]

FIRST_NAMES = [
    "James", "Michael", "Daniel", "David",
    "Matthew", "Ryan", "Alex", "Andrew",
    "Emma", "Olivia", "Sarah", "Emily",
    "Sophia", "Hannah", "Grace", "Abigail"
]

LAST_NAMES = [
    "Smith", "Johnson", "Williams",
    "Brown", "Jones", "Miller",
    "Davis", "Wilson", "Anderson",
    "Taylor", "Thomas", "Moore",
    "Martin", "Jackson", "White"
]


def generate_name():
    return (
        rng.choice(FIRST_NAMES),
        rng.choice(LAST_NAMES)
    )

def generate_phone_number():
    return (
        f"{rng.choice(AREA_CODES)}-"
        f"555-"
        f"{rng.randint(100, 199):04d}"
    )


def generate_address():
    number = rng.randint(1, 9999)
    name = rng.choice(STREET_NAMES)
    street_type = rng.choice(STREET_TYPES)

    return {
        "street": f"{number} {name} {street_type}",
        "city": "Example City",
        "region": "MN",
        "postal_code": "00000"
    }