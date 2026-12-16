#create orders
#select existing customers or create new
#among existing customers, re-order or create new
#among existing orders, exact or minor changes
#among orders, delivery or pickup
#skew results among existing customers (preference)
#skew use of existing customers (loyalty, one and done, averages)

customers_exist = False


def schedule_customer_activity(operation, scheduler):
    scheduler.add_activity(**operation)

def initiate_customer_activity(customer_reference, scheduler):
    schedule_customer_activity(
        orders.order_operation_definition(
            
        ),
        scheduler
    )

def get_existing_customers():
    return customer_api.check_existing_customers()

#move to generators?
def generate_customer_info():
    return {
        "phone_number": generate_phone_number(),
        "street": generate_address()["street"],
        "city": generate_address()["city"],
        "state": generate_address()["state"],
        "postal_code": generate_address()["postal_code"],
    }

def create_customer(scheduler):
    customer_input = generate_customer_info()
    customer_reference = customer_api.submit_customer(
         customer_input
    )

    initiate_customer_activity(customer_reference, scheduler)

def reuse_existing_customer(existing_count):
    if len(existing_count) == 0:
        return False

    reuse_probability = max(0, min(1, config.CUSTOMER_REUSE_RATE))

    return config.rng.random() < reuse_probability
    
## from main, call continue customer activity delay to get delay
## and check if customers_exist. if not, call create customer and initialize
## if customers_exist, go straight to initializing activity


def continue_customer_activity_delay(scheduler):
    global customers_exist
    #figure out activities and rates
    #continue correct rates after customer app restart
        last_created_time = datetime.fromisoformat(
            orders.get_last_order_created_time()
        ).timestamp()
        customers_exist = True
        next_order_delay = max(
            0,
            last_created_time
            + config.ORDER_CREATION_INTERVAL
            - time.time()
        )

        return True, next_order_delay
    return False, 0

def create_customer_order(customers_exist, scheduler):
    if customers_exist && should_reuse_customer():
        customer = get_existing_customer()

    else:
        customer = create_customer()
