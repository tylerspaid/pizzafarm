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

    scheduler.add_activity(
        name="Restaurant creation",
        function=restaurant.restaurant_activity,
        interval=config.RESTAURANT_CREATION_INTERVAL,
        maximum=config.RESTAURANT_CREATION_MAX,
        args=(scheduler,)
    )

    scheduler.run()


if __name__ == "__main__":
    try:
        run()

    except KeyboardInterrupt:
        logging.info("Restaurant application stopped")