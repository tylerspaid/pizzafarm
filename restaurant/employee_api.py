from api import api_request


def submit_hire(
    restaurant_reference,
    employee,
    simulation_time
):
    # TODO: Determine route and payload.
    # return api_request("POST", ...)

    raise NotImplementedError("Employee hiring")


def get_termination_candidates(restaurant_reference):
    # TODO: Determine retrieval requirements.
    # return api_request("GET", ...)

    raise NotImplementedError("Termination candidates")


def submit_termination(employee_reference, simulation_time):
    # TODO: Determine route and payload.

    raise NotImplementedError("Employee termination")


def get_shift_participants(
    restaurant_reference,
    simulation_time,
    activity
):
    # TODO: Determine retrieval requirements.

    raise NotImplementedError("Shift participants")


def submit_clock_in(employee_reference, simulation_time):
    # TODO: Determine route and payload.

    raise NotImplementedError("Clock in")


def submit_clock_out(employee_reference, simulation_time):
    # TODO: Determine route and payload.

    raise NotImplementedError("Clock out")