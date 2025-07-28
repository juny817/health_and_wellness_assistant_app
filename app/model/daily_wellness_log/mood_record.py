"""
model/mood_record.py

Defines the MoodRecord dataclass, representing a user's mood entry for a specific date.

Attributes:
    date (str): Date of the mood record in YYYY-MM-DD format.
    mood (str): The mood state or description (e.g., "happy", "anxious").
    tag (str): Additional keyword or category associated with the mood (e.g., "work", "exercise").

Methods:
    to_dict(): Converts the instance into a dictionary for serialization.
    get_date_obj(): Parses the `date` string into a `datetime.date` object.
"""
# Standard library imports
from dataclasses import asdict, dataclass
from datetime import datetime


@dataclass
class MoodRecord:
    """
    A data structure for storing mood-related information for a specific date.
    """
    date: str
    mood: str
    tag: str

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
