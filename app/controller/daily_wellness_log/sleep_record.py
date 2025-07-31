"""
sleep_record.py - Controller module for managing sleep record operations.

This module provides functions that coordinate sleep data input, validation, formatting, and persistence.
It acts as the controller between the UI (view) and the model layer.

Main responsibilities:
- Calculate total sleep time from user inputs.
- Validate date and time formats.
- Update UI elements such as labels and buttons based on input validity.
- Convert input into normalized formats.
- Create and return validated SleepRecord objects for storage.

Functions:
- calc_sleep_time(entries, label, button, event=None): Validate and calculate total sleep based on inputs.
- check_write_data(entries, quality_scale): Create and return a validated SleepRecord object.
"""

# Standard library imports
import tkinter as tk
from datetime import datetime as dt

# Local application imports
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from app.model.daily_wellness_log.sleep_record import SleepRecord
from config.settings import Color


ttl_sleep_time = ""


def calc_sleep_time(entries: list[tk.Entry], label: tk.Label, button: tk.Button, event=None) -> bool:
    """
    Calculates total sleep duration based on user input and updates the UI accordingly.

    Parameters:
    - entries (list[tk.Entry]): A list of three Tkinter Entry widgets:
        [0] Bedtime (HH:MM)
        [1] Wakeup time (HH:MM)
        [2] Date (YYYY-MM-DD)
    - label (tk.Label): Label to display feedback or results.
    - button (tk.Button): Button to be enabled/disabled depending on validation.
    - event (optional): Event object (e.g., from a <KeyRelease> binding); not used directly.

    Returns:
    - bool: True if sleep duration was successfully calculated and valid, False otherwise.

    Behavior:
    - Ensures all fields are filled and formatted properly.
    - Handles overnight sleep (e.g., bedtime before midnight, wakeup after).
    - Updates label and button based on outcome.
    - Saves result to the global variable `ttl_sleep_time`.
    """
    global ttl_sleep_time

    # Sanity check: button
    if button is None:
        log.ctrl_logger.debug("Add button is None. Cannot proceed.")
        return False

    # Sanity check: entries
    if len(entries) != 3 or not all(entries):
        log.ctrl_logger.debug("Invalid or missing entry widgets.")
        return False

    bed_entry, wake_entry, date_entry = entries

    # Fetch values
    bedtime = bed_entry.get().strip()
    wakeup = wake_entry.get().strip()
    date_str = date_entry.get().strip()

    # Check if all fields are filled
    if not bedtime or not wakeup or not date_str:
        return helper.show_error(label, button, "Please fill in all fields")

    # Validate date
    try:
        date_obj = dt.strptime(date_str, "%Y-%m-%d").date()
        if date_obj.year < 1900:
            return helper.show_error(label, button, "Year must be 1900 or later.")
        if date_obj > dt.today().date():
            return helper.show_error(label, button, "Date cannot be in the future!")
    except ValueError:
        return helper.show_error(label, button, "Invalid date! Use YYYY-MM-DD")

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
            text=f"Total Sleep: {ttl_sleep_time}", fg=setting.color(Color.BLACK))
        helper.update_add_button_status(button, True)
        return True
    except ValueError:
        return helper.show_error(label, button, "Invalid time! Please use HH:MM")


def return_class_data(entries: list[tk.Entry], quality_scale: tk.Scale) -> SleepRecord:
    """
    Creates and returns a validated SleepRecord object based on current UI input.

    Parameters:
    - entries (list[tk.Entry]): List of 3 Entry widgets for bedtime, wakeup time, and date.
    - quality_scale (tk.Scale): Tkinter Scale widget indicating sleep quality (e.g., 1–5).

    Returns:
    - SleepRecord: A fully populated and validated SleepRecord object.
                   Returns None if entries are invalid or incomplete.

    Notes:
    - Uses the globally calculated ttl_sleep_time string.
    - This function does not perform its own validation — it assumes prior validation.
    """
    global ttl_sleep_time

    if len(entries) != 3 or any(e is None for e in entries):
        log.ctrl_logger.debug(
            "Invalid or incomplete entries provided to write_in_file.")
        return

    bed_entry, wake_entry, date_entry = entries

    record = SleepRecord(
        date=helper.normalize_date(date_entry.get()),
        bedtime=helper.normalize_time(bed_entry.get()),
        wakeup_time=helper.normalize_time(wake_entry.get()),
        total_sleep_time=ttl_sleep_time,
        quality=quality_scale.get()
    )

    return record
