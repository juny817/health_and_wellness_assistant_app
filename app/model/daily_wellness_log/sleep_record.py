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
import json
from dataclasses import asdict, dataclass
from datetime import datetime

# Local application imports
import utils.debug_tools as log
from config.settings import Path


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


def read_records(filename: str = Path.join(2, "sleep_data.json")) -> list[dict]:
    """Reads and returns the list of records from the JSON file."""
    try:
        with open(filename, "r", encoding="utf-8") as f:
            log.model_logger.info("Read sleep_data.json")
            return json.load(f)
    except FileNotFoundError:
        log.model_logger.error("sleep_data.json not found")
        return []
    except json.JSONDecodeError:
        log.model_logger.error(
            "Invalid JSON format. Starting with an empty list.")
        return []


def write_records(records: list[dict], filename: str = Path.join(2, "sleep_data.json")) -> bool:
    """Writes the list of records back to the JSON file."""
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=4)
            log.model_logger.info("Write sleep_data.json")
        return True
    except Exception as e:
        log.model_logger.error(f"Error writing to file: {e}")
        return False


def save_to_file(record: SleepRecord):
    """
    Save or update a SleepRecord into a JSON file.

    This function loads existing records from the JSON file, updates the record
    if the date already exists, or appends a new record otherwise. Then it writes
    the full list back to the file.

    Args:
        record (SleepRecord): The sleep record to save.
        filename (str): Path to the JSON file. Defaults to 'data/sleep_data.json'
                        under level-2 relative directory (via Path.join).

    Returns:
        bool: True if the operation is successful, False otherwise.
    """
    records = read_records()

    updated = False
    for i, existing_record in enumerate(records):
        if existing_record.get("date") == record.date:
            records[i] = record.to_dict()
            updated = True
            break

    if not updated:
        records.append(record.to_dict())

    return write_records(records)


def sort_records_by_date_desc(records: list[dict]) -> list[dict]:
    """
    Sorts a list of sleep record dictionaries by date in descending order.

    Args:
        records (list[dict]): List of sleep records, each containing a 'date' key in "YYYY-MM-DD" format.

    Returns:
        list[dict]: A new list of records sorted from newest to oldest.
    """
    if not records:
        return []

    try:
        # Attempt to sort by converting 'date' string to datetime object
        return sorted(
            records,
            key=lambda r: datetime.strptime(r["date"], "%Y-%m-%d"),
            reverse=True
        )
    except (KeyError, ValueError) as e:
        # If any record has missing or invalid 'date', log the error
        log.model_logger.error(f"Failed to sort records: {e}")
        print(f"[ERROR] Failed to sort records: {e}")
        return []


def format_records(records: list[dict]) -> list[str]:
    """
    Formats a list of sleep record dictionaries into readable string descriptions.

    Args:
        records (list[dict]): List of sleep records with keys: 'date', 'bedtime', 'wakeup_time',
                              'total_sleep_time', and 'quality'.

    Returns:
        list[str]: A list of formatted strings for display.
    """
    if not records:
        return []

    result = []
    for r in records:
        try:
            # Construct a readable string using the record's values
            result.append(
                f"{r['date']}\n"
                f"Bedtime: {r['bedtime']}, Wakeup: {r['wakeup_time']}, "
                f"Total: {r['total_sleep_time']}, Quality: {r['quality']}"
            )
        except KeyError as e:
            # If any expected key is missing, log a warning
            log.model_logger.warning(f"Missing key: {e}")
    return result
