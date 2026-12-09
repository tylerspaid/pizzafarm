from config import (
    rng,
    ROLE_HOURLY_PAY,
    ROLE_WEIGHTS,
    EMPLOYEE_HIRE_RATE,
    EMPLOYEE_FIRE_RATE,
    HIRING_MULTIPLIER,
    TERMINATION_MULTIPLIER,
    WAGE_MULTIPLIER
)

from generators import (
    generate_name,
    generate_phone_number
)

import employee_api


def select_role():
    return rng.choices(
        list(ROLE_WEIGHTS.keys()),
        weights=list(ROLE_WEIGHTS.values()),
        k=1
    )[0]


def get_pay_rate(role):
    return round(
        ROLE_HOURLY_PAY[role] * WAGE_MULTIPLIER,
        2
    )


def generate_employee():
    first_name, last_name = generate_name()
    role = select_role()

    return {
        "first_name": first_name,
        "last_name": last_name,
        "phone": generate_phone_number(),
        "role": role,
        "hourly_pay": get_pay_rate(role)
    }

def hire_employee(restaurant_reference, simulation_time):
    employee = generate_employee()

    return employee_api.submit_hire(
        restaurant_reference,
        employee,
        simulation_time
    )

def fire_employee(restaurant_reference, simulation_time):
    employees = employee_api.get_termination_candidates(
        restaurant_reference
    )

    if not employees:
        return None

    employee = rng.choice(employees)

    return employee_api.submit_termination(
        employee,
        simulation_time
    )

def staffing_activity(restaurant_reference, simulation_time):
    hire_rate = (
        EMPLOYEE_HIRE_RATE * HIRING_MULTIPLIER
    )

    fire_rate = (
        EMPLOYEE_FIRE_RATE * TERMINATION_MULTIPLIER
    )

    if rng.random() < hire_rate:
        hire_employee(
            restaurant_reference,
            simulation_time
        )

    if rng.random() < fire_rate:
        fire_employee(
            restaurant_reference,
            simulation_time
        )

def clock_in(employee_reference, simulation_time):
    return employee_api.submit_clock_in(
        employee_reference,
        simulation_time
    )


def clock_out(employee_reference, simulation_time):
    return employee_api.submit_clock_out(
        employee_reference,
        simulation_time
    )

def start_shift(restaurant_reference, simulation_time):
    employees = employee_api.get_shift_participants(
        restaurant_reference,
        simulation_time,
        "start"
    )

    for employee in employees:
        clock_in(employee, simulation_time)


def end_shift(restaurant_reference, simulation_time):
    employees = employee_api.get_shift_participants(
        restaurant_reference,
        simulation_time,
        "end"
    )

    for employee in employees:
        clock_out(employee, simulation_time)