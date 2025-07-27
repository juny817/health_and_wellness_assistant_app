# Standard library imports
from dataclasses import asdict, dataclass
from datetime import datetime


@dataclass
class HydrationRecord:
    date: str
    breakfast: str
    lunch: str
    dinner: str
    snack: str

    def to_dict(self):
        """Convert the MealsRecord instance to a dictionary."""
        return asdict(self)

    def get_date_obj(self):
        """
        Convert the `date` string into a datetime.date object.

        Returns:
            datetime.date: The parsed date object.
        """
        return datetime.strptime(self.date, "%Y-%m-%d").date()
