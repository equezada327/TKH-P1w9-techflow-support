# This file creates a Streamlit dashboard to view the call records data.

import streamlit as st
import pandas as pd
from database import SessionLocal
from models import CallRecord


def load_call_records():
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
    return pd.DataFrame(call_data)


# Set up the page
st.title("TechFlow Solutions - Customer Support Analysis")
st.write("Analysis of customer support call wait times to identify staffing needs.")

# Load the data
df = load_call_records()

# Show summary stats at the top
st.header("Summary Stats")
total_calls = len(df)
average_wait = df["wait_time_minutes"].mean()
resolved_count = df["resolution_status"].sum()
resolution_rate = (resolved_count / total_calls) * 100

st.write(f"**Total calls:** {total_calls}")
st.write(f"**Average wait time:** {average_wait:.1f} minutes")
st.write(f"**Resolution rate:** {resolution_rate:.1f}%")

# Show wait times by day of the week
st.header("Average Wait Time by Day of the Week")
day_averages = df.groupby("day_of_the_week")["wait_time_minutes"].mean()
st.bar_chart(day_averages)

# Show wait times by hour of the day
st.header("Average Wait Time by Hour of the Day")
hour_averages = df.groupby("hour_of_the_day")["wait_time_minutes"].mean()
st.bar_chart(hour_averages)

# Show count of calls by issue category
st.header("Calls by Issue Category")
category_counts = df["issue_category"].value_counts()
st.bar_chart(category_counts)

# Show the full data table at the bottom
st.header("Full Call Records")
st.dataframe(df)