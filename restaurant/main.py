import logging
import config
import restaurant

from scheduler import Scheduler


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run():
    scheduler = Scheduler(
        config.SCHEDULER_MAX_WORKERS
    )
    
    next_restaurant_delay, existing_restaurant_count = 
        restaurant.continue_restaurant_operations(scheduler)
    
    scheduler.add_activity(
        name="Restaurant creation",
        function=restaurant.create_restaurant,
        interval=config.RESTAURANT_CREATION_INTERVAL,
        maximum=max(0, (
            config.RESTAURANT_MAXIMUM - existing_restaurant_count
        )),
        args=(scheduler,),
        initial_delay=next_restaurant_delay
    )

    scheduler.run()


if __name__ == "__main__":
    try:
        run()

    except KeyboardInterrupt:
        logging.info("Restaurant application stopped")