"""
model/mood_record.py

Defines the MoodRecord dataclass, representing a daily mood and hydration summary.

Attributes:
    date (str): Date of the mood record in YYYY-MM-DD format.
    morning (str): Mood description or score for the morning.
    afternoon (str): Mood description or score for the afternoon.
    night (str): Mood description or score for the night.
    ttl_hydration (str): Total fluid intake for the day (e.g., in ml).
    over_avg (str): Indicator of whether hydration is above average (e.g., "Yes"/"No").

Methods:
    to_dict(): Converts the instance into a dictionary.
    get_date_obj(): Parses the `date` string into a `datetime.date` object.
"""

# Standard library imports
from dataclasses import asdict, dataclass
from datetime import datetime


@dataclass
class HydrationRecord:
    """
    Represents a mood log for a specific date, including moods during different times of day
    and hydration-related summary data.
    """
    date: str
    morning: str
    afternoon: str
    night: str
    ttl_hydration: str
    over_avg: str

    def to_dict(self):
        """
        Convert the MoodRecord instance into a dictionary.

        Returns:
            dict: A dictionary representation of the mood record.
        """
        return asdict(self)

    def get_date_obj(self):
        """
        Parse the `date` field into a datetime.date object.

        Returns:
            datetime.date: Parsed date object for comparison or sorting.
        """
        return datetime.strptime(self.date, "%Y-%m-%d").date()
