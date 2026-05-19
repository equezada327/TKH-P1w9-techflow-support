# This file generates fake customer support call data and saves it to the database.

import random
from datetime import datetime
import datetime as dt
from faker import Faker
from models import CallRecord
from database import SessionLocal

fake = Faker()

issue_categories = ["Billing", "Technical", "Service", "Account"]


def generate_wait_time(hour_of_the_day, day_of_the_week):
    # If the call happened during work hours (9 AM - 5 PM), wait times are long
    if hour_of_the_day >= 9 and hour_of_the_day < 17:
        wait_time = random.randint(10, 45)
    else:
        wait_time = random.randint(2, 15)

    # On Mondays and Fridays, add extra wait time to emulate peak days
    if day_of_the_week == "Monday" or day_of_the_week == "Friday":
        extra_wait = random.randint(5, 15)
        wait_time = wait_time + extra_wait

    return wait_time


def create_call_record():
    # Generate a random timestamp within the last 90 days
    call_timestamp = fake.date_time_between(start_date="-90d", end_date="now")

    # Pull out the day of the week and hour from the timestamp
    day_of_the_week = call_timestamp.strftime("%A")
    hour_of_the_day = call_timestamp.hour

    # Figure out the wait time based on the hour and day
    wait_time = generate_wait_time(hour_of_the_day, day_of_the_week)

    # Pick a random issue category
    random_category_idx = random.randint(0, len(issue_categories) - 1)
    issue_category = issue_categories[random_category_idx]

    # Randomly decide if the issue was resolved
    if random.random() > 0.3:
        resolution_status = True
    else:
        resolution_status = False

    # Build the new call record
    new_call = CallRecord()
    new_call.id = fake.uuid4()
    new_call.customer_name = fake.name()
    new_call.call_timestamp = call_timestamp
    new_call.day_of_the_week = day_of_the_week
    new_call.hour_of_the_day = hour_of_the_day
    new_call.wait_time_minutes = wait_time
    new_call.issue_category = issue_category
    new_call.resolution_status = resolution_status

    return new_call


def main():
    session = SessionLocal()

    # Generate 1,000 call records
    for i in range(1000):
        new_call = create_call_record()
        session.add(new_call)

    session.commit()
    print("Successfully generated 1,000 call records!")


if __name__ == "__main__":
    main()