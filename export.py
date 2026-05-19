# This file exports the call records from the database to a CSV file for Lovable.

import pandas as pd
from database import SessionLocal
from models import CallRecord


def export_to_csv():
    # Open a database session and load all call records
    session = SessionLocal()
    all_calls = session.query(CallRecord).all()

    # Convert each call record into a dictionary so pandas can use it
    call_data = []
    for call in all_calls:
        row = {
            "id": call.id,
            "customer_name": call.customer_name,
            "call_timestamp": call.call_timestamp,
            "day_of_the_week": call.day_of_the_week,
            "hour_of_the_day": call.hour_of_the_day,
            "wait_time_minutes": call.wait_time_minutes,
            "issue_category": call.issue_category,
            "resolution_status": call.resolution_status,
        }
        call_data.append(row)

    session.close()

    # Build the dataframe and save it as a CSV file
    df = pd.DataFrame(call_data)
    df.to_csv("call_records.csv", index=False)

    print(f"Exported {len(df)} call records to call_records.csv")


if __name__ == "__main__":
    export_to_csv()