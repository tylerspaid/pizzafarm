#create orders
#select existing customers or create new
#among existing customers, re-order or create new
#among existing orders, exact or minor changes
#among orders, delivery or pickup
#skew results among existing customers (preference)
#skew use of existing customers (loyalty, one and done, averages)



def schedule_customer_activity(operation, scheduler):
    scheduler.add_activity(**operation)

def initiate_customer_activity(customer_reference, scheduler):
    schedule_restaurant_activity(
        #inventory.inventory_operation_definition(
            customer_reference[0]["customer_id"]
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

def continue_customer_activity_delay(scheduler):
    #figure out activities and rates
    #continue correct rates after customer app restart
        last_created_time = datetime.fromisoformat(
            orders.get_last_order_created_time()
        ).timestamp()

        next_order_delay = max(
            0,
            last_created_time
            + config.ORDER_CREATION_INTERVAL
            - time.time()
        )

        return next_order_delay
    return 0
        
