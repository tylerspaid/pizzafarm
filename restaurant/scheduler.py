import logging
import threading
import time

from concurrent.futures import ThreadPoolExecutor


class Scheduler:

    def __init__(self, max_workers):
        self.max_workers = max_workers
        self.activities = {}
        self.condition = threading.Condition()
        self.running_count = 0
        self.stopping = False


    def add_activity(
        self,
        name,
        function,
        interval,
        maximum=None,
        args=(),
        initial_delay=0
    ):
        if interval < 0 or (
            maximum is not None and maximum < 0
        ):
            raise ValueError(
                "Interval and maximum cannot be negative"
            )

        if maximum == 0:
            return

        with self.condition:

            if self.stopping:
                return

            if name in self.activities:
                raise ValueError(
                    f"Activity already registered: {name}"
                )

            self.activities[name] = {
                "name": name,
                "function": function,
                "args": args,
                "interval": interval,
                "maximum": maximum,
                "count": 0,
                "next_run": time.monotonic() + initial_delay,
                "running": False
            }

            self.condition.notify_all()


    def execute_activity(self, activity):
        started_at = time.monotonic()
        result = None

        try:
            result = activity["function"](
                *activity["args"]
            )

        except Exception:
            logging.exception(
                "%s failed", activity["name"]
            )

        finally:
            with self.condition:

                if result is True:
                    activity["count"] += 1

                maximum = activity["maximum"]

                if (
                    maximum is not None
                    and activity["count"] >= maximum
                ):
                    del self.activities[activity["name"]]

                else:
                    activity["next_run"] = (
                        started_at + activity["interval"]
                    )

                    activity["running"] = False

                self.running_count -= 1
                self.condition.notify_all()


    def run(self):
        with ThreadPoolExecutor(
            max_workers=self.max_workers
        ) as executor:

            try:
                with self.condition:

                    while not self.stopping:

                        available = [
                            activity
                            for activity in self.activities.values()
                            if not activity["running"]
                        ]

                        if (
                            not available
                            or self.running_count >= self.max_workers
                        ):
                            self.condition.wait()
                            continue

                        activity = min(
                            available,
                            key=lambda item: item["next_run"]
                        )

                        delay = (
                            activity["next_run"]
                            - time.monotonic()
                        )

                        if delay > 0:
                            self.condition.wait(delay)
                            continue

                        activity["running"] = True
                        self.running_count += 1

                        executor.submit(
                            self.execute_activity,
                            activity
                        )

            finally:
                self.stop()


    def stop(self):
        with self.condition:
            self.stopping = True
            self.condition.notify_all()