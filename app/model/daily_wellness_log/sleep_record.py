"""
model/sleep_record.py

Defines the SleepRecord dataclass, representing a single sleep entry for the wellness log.

Attributes:
    date (str): Date of the record in YYYY-MM-DD format.
    bedtime (str): Time the user went to bed in HH:MM format.
    wakeup_time (str): Time the user woke up in HH:MM format.
    total_sleep_time (str): Total duration of sleep (e.g., "07:30").
    quality (int): User-rated sleep quality (e.g., scale of 1–5).

Methods:
    to_dict(): Converts the instance into a dictionary for serialization.
    get_date_obj(): Parses the `date` string into a `datetime.date` object.
"""

# Standard library imports
from dataclasses import asdict, dataclass
from datetime import datetime


@dataclass
class SleepRecord:
    date: str
    bedtime: str
    wakeup_time: str
    total_sleep_time: str
    quality: int

    def to_dict(self):
        """
        Convert the SleepRecord instance into a dictionary.

        Returns:
            dict: A dictionary representation of the sleep record.
        """
        return asdict(self)

    def get_date_obj(self):
        """
        Parse the `date` field into a datetime.date object.

        Returns:
            datetime.date: Parsed date object for comparison or sorting.
        """
        return datetime.strptime(self.date, "%Y-%m-%d").date()
