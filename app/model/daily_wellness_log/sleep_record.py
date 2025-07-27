"""
model/sleep_record.py

Defines the SleepRecord dataclass used to represent a single sleep log entry.

Attributes:
    - date (str): The date of the record, formatted as YYYY-MM-DD.
    - bedtime (str): Time the user went to bed, formatted as HH:MM.
    - wakeup_time (str): Time the user woke up, formatted as HH:MM.
    - total_sleep_time (str): Total duration of sleep, formatted as HH:MM or other string.
    - quality (int): Sleep quality on a scale (e.g., 1–5 or 1–10).

Methods:
    - to_dict(): Converts the record to a dictionary.
    - get_date_obj(): Returns the `date` field as a `datetime.date` object for sorting/comparison.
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
        """Convert the SleepRecord instance to a dictionary."""
        return asdict(self)

    def get_date_obj(self):
        """
        Convert the `date` string into a datetime.date object.

        Returns:
            datetime.date: The parsed date object.
        """
        return datetime.strptime(self.date, "%Y-%m-%d").date()
