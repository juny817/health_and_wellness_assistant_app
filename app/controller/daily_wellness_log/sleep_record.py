"""
sleep_record.py - Controller for managing sleep record operations.

This module handles the core logic related to sleep record data, including:
- Calculate total sleep time based on user input.
- Update UI elements such as labels and buttons based on input validity.
- Normalizing user input for dates and times.
- Writing validated records to persistent storage.
- Reading, sorting, and printing saved sleep records.

Functions:
- calc_sleep_time(entries, label, button, event=None): Calculates the total sleep duration from user input (bedtime, wakeup time, date), validates it, updates the UI, and stores the result in a global variable.
- normalize_date(date_str): Normalize a date string to YYYY-MM-DD format.
- normalize_time(time_str): Normalize a time string to HH:MM format.
- read_from_file(): Load, sort, and return sleep records from file.

This module communicates with the sleep record model (sr_model) and expects
input from view/sleep_record.py
"""
# Standard library imports
import tkinter as tk
from datetime import datetime as dt

# Local application imports
import app.model.daily_wellness_log.sleep_record as sr_model
import utils.debug_tools as log
from app.model.daily_wellness_log.sleep_record import SleepRecord
from config.settings import Color


ttl_sleep_time = ""


def calc_sleep_time(entries: list[tk.Entry], label: tk.Label, button: tk.Button, event=None) -> bool:
    """
    Calculates total sleep duration based on user input and updates the UI accordingly.

    Parameters:
    - entries (list[tk.Entry]): A list containing three Tkinter Entry widgets:
        [0] Bedtime (HH:MM format)
        [1] Wakeup time (HH:MM format)
        [2] Date (YYYY-MM-DD format)
    - label (tk.Label): A Label widget used to display validation or result messages.
    - button (tk.Button): A Button widget (e.g., "Add" button) to be enabled/disabled based on validation.
    - event (optional): Event object (if triggered from a binding like <KeyRelease>); not used directly.

    Returns:
    - bool: True if sleep time was successfully calculated and valid; False otherwise.

    Behavior:
    - Validates that all entry fields are filled and properly formatted.
    - Calculates total sleep duration even if bedtime is before midnight and wakeup is after.
    - Displays result or error messages in the label.
    - Enables or disables the add button accordingly.
    - Updates the global variable `ttl_sleep_time` with the calculated value.
    """
    global ttl_sleep_time

    # Sanity check: button
    if button is None:
        log.ctrl_logger.error("Add button is None. Cannot proceed.")
        return False

    # Sanity check: entries
    if len(entries) != 3 or not all(entries):
        log.ctrl_logger.error("Invalid or missing entry widgets.")
        return False

    bed_entry, wake_entry, date_entry = entries

    # Fetch values
    bedtime = bed_entry.get().strip()
    wakeup = wake_entry.get().strip()
    date_str = date_entry.get().strip()

    # Check if all fields are filled
    if not bedtime or not wakeup or not date_str:
        return _show_error(label, button, "Please fill in all fields")

    # Validate date
    try:
        date_obj = dt.strptime(date_str, "%Y-%m-%d").date()
        if date_obj.year < 1900:
            return _show_error(label, button, "Year must be 1900 or later.")
        if date_obj > dt.today().date():
            return _show_error(label, button, "Date cannot be in the future!")
    except ValueError:
        return _show_error(label, button, "Invalid date! Use YYYY-MM-DD")

    # Validate time and calculate duration
    try:
        bt = dt.strptime(bedtime, "%H:%M")
        wu = dt.strptime(wakeup, "%H:%M")
        if wu < bt:
            wu = wu.replace(day=bt.day + 1)
        duration = wu - bt
        hours = duration.seconds // 3600
        minutes = (duration.seconds % 3600) // 60
        ttl_sleep_time = f"{hours}h {minutes}m"
        label.config(
            text=f"Total Sleep: {ttl_sleep_time}", fg=Color.BLACK.value)
        update_add_button_status(button, True)
        return True
    except ValueError:
        return _show_error(label, button, "Invalid time! Please use HH:MM")


def _show_error(label: tk.Label, button: tk.Button, message: str) -> bool:
    """
    Shows an error message and disables the add button.

    Parameters:
        label (tk.Label): Label widget to display the message.
        button (tk.Button): Button to disable.
        message (str): Error message to display.

    Returns:
        bool: Always returns False.
    """
    label.config(text=message, fg=Color.RED.value)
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
        log.ctrl_logger.error("Add button is None. Cannot proceed.")
        return  # Prevent possible NoneType errors

    current_state = button.cget("state")  # More explicit than button["state"]

    if is_valid and current_state == "disabled":
        button.config(state="normal")
    elif not is_valid and current_state == "normal":
        button.config(state="disabled")


def write_in_file(entries: list[tk.Entry], quality_scale: tk.Scale) -> bool:
    """
    Writes the sleep record to a file if valid.

    Parameters:
        entries (list[tk.Entry]): List containing date, bedtime, and wakeup entries.
        quality_scale (tk.Scale): Scale widget to get sleep quality.

    Returns:
        bool: True if record is saved successfully, else False.
    """
    global ttl_sleep_time

    if len(entries) != 3 or any(e is None for e in entries):
        log.ctrl_logger.error(
            "Invalid or incomplete entries provided to write_in_file.")
        return False

    bed_entry, wake_entry, date_entry = entries

    record = SleepRecord(
        date=normalize_date(date_entry.get()),
        bedtime=normalize_time(bed_entry.get()),
        wakeup_time=normalize_time(wake_entry.get()),
        total_sleep_time=ttl_sleep_time,
        quality=quality_scale.get()
    )

    if sr_model.save_to_file(record):
        log.model_logger.info("Complete writing sleep_data.json")
        ttl_sleep_time = ""  # Reset global after successful write
        return True
    else:
        return False


def normalize_date(date_str: str) -> str:
    """
    Validates and formats date string to 'YYYY-MM-DD'.
    Returns original string if invalid (with a warning log).
    """
    try:
        date_obj = dt.strptime(date_str.strip(), "%Y-%m-%d")
        return date_obj.strftime("%Y-%m-%d")
    except ValueError:
        log.ctrl_logger.warning(f"Invalid date format: {date_str}")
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
        log.ctrl_logger.warning(f"Invalid time format: {time_str}")
        return time_str.strip()


def read_from_file() -> list[str]:
    """
    Loads, sorts, and returns sleep records from file.
    Handles file errors gracefully.
    """
    try:
        records = sr_model.read_records()
        if not records:
            log.ctrl_logger.info("No sleep records found.")
            return []
        sorted_records = sr_model.sort_records_by_date_desc(records)
        return sr_model.format_records(sorted_records)
    except Exception as e:
        log.ctrl_logger.error(f"Error reading sleep records: {e}")
        return []
