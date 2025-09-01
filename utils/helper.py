"""
utils.helper.py

Helper library for general use

function include:
- Write in file
- Read from file
- Validate json format
- Handle error function
- Sort record by date descendingly
"""
# Standard library imports
import json
import os
import tkinter as tk
from datetime import datetime as dt

# Local application imports
import config.settings as setting
import utils.debug_tools as log
from config.settings import Color, Filename, Path


# Helper for daily_wellness_log module
def show_error(label: tk.Label, button: tk.Button, message: str) -> bool:
    """
    Shows an error message and disables the add button.

    Parameters:
        label (tk.Label): Label widget to display the message.
        button (tk.Button): Button to disable.
        message (str): Error message to display.

    Returns:
        bool: Always returns False.
    """
    label.config(text=message, fg=setting.color(Color.RED))
    update_add_button_status(button, False)
    return False


def update_add_button_status(button: tk.Button, is_valid: bool):
    """
    Enable or disable the given button based on the validation status.

    Parameters:
        button (tk.Button): The button to be enabled or disabled.
        is_valid (bool): If True, enable the button; otherwise, disable it.
    """
    if not button:
        log.app_logger.debug("Add button is None. Cannot proceed.")
        return  # Prevent possible NoneType errors

    current_state = button.cget("state")  # More explicit than button["state"]

    if is_valid and current_state == "disabled":
        button.config(state="normal")
    elif not is_valid and current_state == "normal":
        button.config(state="disabled")


def write_in_file(record, option: int) -> bool:
    """
    Writes the record to a JSON file.

    Parameters:
        record (Any Class): Any class parameter with attribute.
        option (int): Pass in option to select which file you want to write.

    Returns:
        bool: True if record is saved successfully, else False.
    """
    is_success = add_or_update_record(record, option)
    if is_success:
        match option:
            case 1:
                log.app_logger.info(f"Complete writing {Filename.SLEEP_DATA}")
            case 2:
                log.app_logger.info(f"Complete writing {Filename.MEALS_DATA}")
            case 3:
                log.app_logger.info(
                    f"Complete writing {Filename.HYDRATION_DATA}")
            case 4:
                log.app_logger.info(
                    f"Complete writing {Filename.MOOD_DATA}")
            case 5:
                log.app_logger.info(f"Complete writing {Filename.MENTAL_HEALTH_DATA}")
            case _:
                log.app_logger.debug("Invalid option")

    return is_success


def add_or_update_record(new_record, option: int):
    """
    Save or update a Class data into a JSON file.

    This function loads existing records from the JSON file, updates the record
    if the date already exists, or appends a new record otherwise. Then it writes
    the full list back to the file.

    Parameters:
        new_record (Any Class): Parameter form write_in_file(record).
        option (int): Parameter form write_in_file(option).

    Returns:
        bool: True if the operation is successful, False otherwise.
    """
    old_record = read_records(option)

    updated = False
    # loop file data and check have the same date with new record. if yes, update this day record
    for i, existing_record in enumerate(old_record):
        if existing_record.get("date") == new_record.date:
            old_record[i] = new_record.to_dict()
            updated = True
            break

    # no match date, then add new record
    if not updated:
        old_record.append(new_record.to_dict())

    return write_records(old_record, option)


def write_records(records: list[dict],  option: int) -> bool:
    """Writes the list of records back to the JSON file."""
    try:
        match option:
            case 1:
                filename = Path.join(2, Filename.SLEEP_DATA)
                # write_in_json(records, filename)
                log.app_logger.info(f"Write {Filename.SLEEP_DATA}")
            case 2:
                filename = Path.join(2, Filename.MEALS_DATA)
                # write_in_json(records, filename)
                log.app_logger.info(f"Write {Filename.MEALS_DATA}")
            case 3:
                filename = Path.join(2, Filename.HYDRATION_DATA)
                # write_in_json(records, filename)
                log.app_logger.info(f"Write {Filename.HYDRATION_DATA}")
            case 4:
                filename = Path.join(2, Filename.MOOD_DATA)
                # write_in_json(records, filename)
                log.app_logger.info(f"Write {Filename.MOOD_DATA}")
            case 5:
                filename = Path.join(2,Filename.MENTAL_HEALTH_DATA)
                log.app_logger.info(f"Write {Filename.MENTAL_HEALTH_DATA}")
            case _:
                log.app_logger.debug(f"Invalid option")
        write_in_json(records, filename)
        return True
    except Exception as e:
        write_records_error(e)
        return False


def write_in_json(records: list[dict], filename: str):
    # write data in JSON format into file
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=4)


def read_from_file(option: int) -> list[str]:
    """
    Loads, sorts, and returns sleep records from file.
    Handles file errors gracefully.
    """
    try:
        records = read_records(option)
        sorted_records = sort_records_by_date_desc(records)
        return format_records(sorted_records, option)
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as e:
        read_records_error(option, e)
        return []


def read_records(option: int) -> list[dict]:
    """
    Reads and returns the list of records from the JSON file.

    Parameters:
        option (int): Parameter from calling function

    Returns:
        list[dict]: Convert data to dict and combind it as a list
    """
    try:
        match option:
            case 1:
                # daily wellness log module
                filename = Path.join(2, Filename.SLEEP_DATA)
                log.model_logger.info(f"Read {Filename.SLEEP_DATA}")
            case 2:
                # daily wellness log module
                filename = Path.join(2, Filename.MEALS_DATA)
                log.model_logger.info(f"Read {Filename.MEALS_DATA}")
            case 3:
                # daily wellness log module
                filename = Path.join(2, Filename.HYDRATION_DATA)
                log.model_logger.info(f"Read {Filename.HYDRATION_DATA}")
            case 4:
                # daily wellness log module
                filename = Path.join(2, Filename.MOOD_DATA)
                log.model_logger.info(f"Read {Filename.MOOD_DATA}")
            case 5:
                filename = Path.join(2, Filename.MENTAL_HEALTH_DATA)
                log.model_logger.info(f"Read {Filename.MENTAL_HEALTH_DATA}")
            case _:
                log.app_logger.debug("Invalid option")
                return []
        records = load_json(filename)
        return records
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as e:
        load_json_error(option, e)
        return []


def load_json(filename: str):
    # if file not exist create a file
    if not os.path.exists(filename):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump([], f, indent=4)
        return []

    # load json format data from file
    with open(filename, "r", encoding="utf-8") as f:
        return json.load(f)


def sort_records_by_date_desc(records: list[dict]) -> list[dict]:
    """
    Sorts a list of dictionaries by date in descending order.

    Args:
        records (list[dict]): List of record each containing a 'date' key in "YYYY-MM-DD" format.

    Returns:
        list[dict]: A new list of records sorted from newest to oldest.
    """
    if not records:
        return []

    try:
        # Attempt to sort by converting 'date' string to datetime object
        return sorted(
            records,
            key=lambda r: dt.strptime(r["date"], "%Y-%m-%d"),
            reverse=True
        )
    except (KeyError, ValueError) as e:
        # If any record has missing or invalid 'date', log the error
        log.app_logger.error(f"Failed to sort records: {e}")
        return []


def format_records(records: list[dict], option: int) -> list[str]:
    """
    Formats a list of dictionaries into readable string descriptions.

    Args:
        records (list[dict]): List of records with keys.

    Returns:
        list[str]: A list of formatted strings for display.
    """
    if not records:
        return []

    result = []
    for r in records:
        try:
            # Construct a readable string using the record's values
            match option:
                case 1:
                    # daily wellness log module
                    result.append(
                        f"{r['date']}\n"
                        f"Bedtime: {r['bedtime']}, Wakeup: {r['wakeup_time']}, "
                        f"Total: {r['total_sleep_time']}, Quality: {r['quality']}"
                    )
                case 2:
                    # daily wellness log module
                    result.append(
                        f"{r['date']}\n"
                        f"Breakfast: {r['breakfast']}\nLunch: {r['lunch']}\n"
                        f"Dinner: {r['dinner']}\nSnack: {r['snack'] or '-'}"
                    )
                case 3:
                    # daily wellness log module
                    result.append(
                        f"{r['date']}\n"
                        f"Morning: {r['morning']}\nAfternoon: {r['afternoon']}\n"
                        f"Night: {r['night']}\nTotal Hydration: {r['ttl_hydration']} ({r['over_avg']})"
                    )
                case 4:
                    # daily wellness log module
                    result.append(
                        f"{r['date']}\n"
                        f"Mood: {r['mood']}ml\nTag: {r['tag']}"
                    )
                case 5:
                    result.append(
                        f"{r['date']}\n"
                        f"Energy Level:{r['energy_level']}\n"
                        f"Stress Level:{r['stress_level']}\n"
                        f"Notes: {r['reason']}"
                        )
                case _:
                    log.app_logger.error(f"Invalid option")
                    return []
        except KeyError as e:
            # If any expected key is missing, log a warning
            log.app_logger.warning(f"Missing key: {e} at {r}")
    return result


def normalize_date(date_str: str) -> str:
    """
    Validates and formats date string to 'YYYY-MM-DD'.
    Returns original string if invalid (with a warning log).
    """
    try:
        date_obj = dt.strptime(date_str.strip(), "%Y-%m-%d")
        return date_obj.strftime("%Y-%m-%d")
    except ValueError:
        log.app_logger.warning(f"Invalid date format: {date_str}")
        return date_str.strip()


def normalize_time(time_str: str) -> str:
    """
    Validates and formats time string to 'HH:MM'.
    Returns original string if invalid (with a warning log).
    """
    try:
        time_obj = dt.strptime(time_str.strip(), "%H:%M")
        return time_obj.strftime("%H:%M")
    except ValueError:
        log.app_logger.warning(f"Invalid time format: {time_str}")
        return time_str.strip()


def is_safe_for_json(s: str) -> bool:
    """
    Check the string is valid for store in json format

    Example error:
        is_safe_for_json(set([1, 2, 3]))
        is_safe_for_json(object())
        is_safe_for_json(lambda x: x + 1)  
    """
    try:
        json.dumps(s)
        return True
    except (ValueError, TypeError):
        log.app_logger.debug("Contains illegal characters")
        return False


def read_records_error(option: int, error: Exception):
    match option:
        case 1:
            # daily wellness log module
            log.app_logger.error(f"Error reading sleep records: {error}")
        case 2:
            # daily wellness log module
            log.app_logger.error(f"Error reading meals records: {error}")
        case 3:
            # daily wellness log module
            log.app_logger.error(f"Error reading hydration records: {error}")
        case 4:
            # daily wellness log module
            log.app_logger.error(f"Error reading mood records: {error}")
        case 5:
            log.app_logger.error(f"Error reading journal records: {error}")
        case _:
            log.app_logger.error(f"Error reading unknown records: {error}")


def write_records_error(option: int, error: Exception):
    match option:
        case 1:
            # daily wellness log module
            log.app_logger.error(
                f"Error writing to {Filename.SLEEP_DATA}: {error}")
        case 2:
            # daily wellness log module
            log.app_logger.error(
                f"Error writing to {Filename.MEALS_DATA}: {error}")
        case 3:
            # daily wellness log module
            log.app_logger.error(
                f"Error writing to {Filename.HYDRATION_DATA}: {error}")
        case 4:
            # daily wellness log module
            log.app_logger.error(
                f"Error writing to {Filename.MOOD_DATA}: {error}")
        case 5:
            log.app_logger.error(
                f"Error writing to {Filename.MENTAL_HEALTH_DATA}: {error}")
        case _:
            log.app_logger.error(f"Error writing unknown records: {error}")


def load_json_error(option: int, error: Exception):
    if isinstance(error, json.JSONDecodeError):
        log.app_logger.error(
            "Invalid JSON format. Starting with an empty list.")
    elif isinstance(error, FileNotFoundError):
        match option:
            case 1:
                # daily wellness log module
                log.app_logger.error(
                    f"{Filename.SLEEP_DATA} not found: {error}")
            case 2:
                # daily wellness log module
                log.app_logger.error(
                    f"{Filename.MEALS_DATA} not found: {error}")
            case 3:
                # daily wellness log module
                log.app_logger.error(
                    f"{Filename.HYDRATION_DATA} not found: {error}")
            case 4:
                # daily wellness log module
                log.app_logger.error(
                    f"{Filename.MOOD_DATA} not found: {error}")
            case 5:
                log.app_logger.error(
                    f"{Filename.MENTAL_HEALTH_DATA} not found: {error}")
            case _:
                log.app_logger.error(f"Unknown file not found: {error}")
    else:
        log.app_logger.error(f"Unexpected error: {error}")
