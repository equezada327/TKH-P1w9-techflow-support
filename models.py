# This file handles all the models in our database. Helps establish schema for our tables.

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.orm import declarative_base

DBModelBase = declarative_base()

class CallRecord(DBModelBase):
    __tablename__ = "call_records"

    id = Column(Text, primary_key=True, index=True)
    customer_name = Column(Text, nullable=False)
    call_timestamp = Column(DateTime, nullable=False)
    day_of_the_week = Column(Text, nullable=False)
    hour_of_the_day = Column(Integer, nullable=False)
    wait_time_minutes = Column(Integer, nullable=False)
    issue_category = Column(Text, nullable=False)
    resolution_status = Column(Boolean, nullable=False)