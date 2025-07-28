"""
model/hydration_record.py

Defines the HydrationRecord dataclass, representing a daily record of fluid intake 
across different meals/snacks.

Attributes:
    date (str): Date of the hydration record in YYYY-MM-DD format.
    breakfast (str): Amount of fluid intake during breakfast (e.g., in ml).
    lunch (str): Amount of fluid intake during lunch.
    dinner (str): Amount of fluid intake during dinner.
    snack (str): Amount of fluid intake during snacks or other times.

Methods:
    to_dict(): Converts the instance into a dictionary.
    get_date_obj(): Parses the `date` string into a `datetime.date` object.
"""

# Standard library imports
from dataclasses import asdict, dataclass
from datetime import datetime


@dataclass
class MealsRecord:
    """
    Represents a hydration log for a specific date, broken down by meal times.
    """
    date: str
    breakfast: str
    lunch: str
    dinner: str
    snack: str

    def to_dict(self):
        """
        Convert the HydrationRecord instance into a dictionary.

        Returns:
            dict: A dictionary representation of the hydration record.
        """
        return asdict(self)

    def get_date_obj(self):
        """
        Parse the `date` field into a datetime.date object.

        Returns:
            datetime.date: Parsed date object for comparison or sorting.
        """
        return datetime.strptime(self.date, "%Y-%m-%d").date()
