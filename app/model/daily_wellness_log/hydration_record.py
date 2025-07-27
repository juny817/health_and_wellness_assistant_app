# Standard library imports
from dataclasses import asdict, dataclass
from datetime import datetime


@dataclass
class MoodRecord:
    date: str
    morning: str
    afternoon: str
    night: str
    ttl_hydration: str
    over_avg: str

    def to_dict(self):
        """Convert the HydrationRecord instance to a dictionary."""
        return asdict(self)

    def get_date_obj(self):
        """
        Convert the `date` string into a datetime.date object.

        Returns:
            datetime.date: The parsed date object.
        """
        return datetime.strptime(self.date, "%Y-%m-%d").date()
