"""
Module: hydration_validator.py

This module provides validation and data processing functions for hydration records
in a daily wellness tracking application using Tkinter.

Main Functionalities:
- Validates hydration input data from GUI widgets (Entry, Label, Button).
- Calculates total hydration volume and updates the UI based on goals.
- Converts validated input into a HydrationRecord instance for saving.

Dependencies:
- tkinter: UI components.
- datetime: For date validation.
- config.settings: Application-level settings and color constants.
- utils.debug_tools: For logging and debugging.
- utils.helper: Utility functions for UI feedback and normalization.
- app.model.daily_wellness_log.hydration_record: Data model for hydration records.
"""
# Standard library imports
import tkinter as tk
from datetime import datetime as dt

# Local application imports
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from app.model.daily_wellness_log.hydration_record import HydrationRecord
from config.settings import Color


def validate_input_data(entries: list[tk.Entry], label: tk.Label, button: tk.Button, event=None) -> bool:
    """
    Validates user input from hydration entry fields and updates the UI.

    Parameters:
    - entries (list[tk.Entry]): A list of 4 Entry widgets in the order:
        [0] date (YYYY-MM-DD), [1] morning volume, [2] afternoon volume, [3] night volume.
    - label (tk.Label): Label used to display total hydration or error messages.
    - button (tk.Button): The "Add" button which will be enabled only if validation passes.
    - event (optional): Optional event parameter (e.g., from <KeyRelease> binding), unused directly.

    Returns:
    - bool: True if input is valid and hydration total is updated; False otherwise.

    Side Effects:
    - Automatically fills empty hydration fields with "0".
    - Validates the date format and ensures it's not in the future.
    - Ensures all hydration inputs are numeric and within acceptable limits.
    - Updates the label text with total hydration and color-coded feedback.
    - Enables the Add button if validation is successful.
    - Logs debug information when invalid states are detected.
    """
    # Sanity check: button
    if button is None:
        log.ctrl_logger.debug("Add button is None. Cannot proceed.")
        return False

    # Sanity check: entries
    if len(entries) != 4:
        log.ctrl_logger.debug("Missing entry widgets.")
        return False

    # Step 1: Get and strip values

    # date_entry, morning_entry, afternoon_entry, night_entry
    values = [e.get().strip() for e in entries]

    if not values[0]:
        return helper.show_error(label, button, f"Please fill in the date field")

    # Set empty hydration fields (morning, afternoon, night) to "0"
    for i in range(1, 4):  # index 1 to 3
        if not values[i] or values[i].find("-") != -1:
            entries[i].delete(0, tk.END)
            entries[i].insert(0, "0")

    date_str = entries[0].get().strip()
    morning_entry = entries[1].get().strip()
    afternoon_entry = entries[2].get().strip()
    night_entry = entries[3].get().strip()

    # Validate date
    try:
        date_obj = dt.strptime(date_str, "%Y-%m-%d").date()
        if date_obj.year < 1900:
            return helper.show_error(label, button, "Year must be 1900 or later.")
        if date_obj > dt.today().date():
            return helper.show_error(label, button, "Date cannot be in the future!")
    except ValueError:
        return helper.show_error(label, button, "Invalid date! Use YYYY-MM-DD")

    try:
        morning_entry = int(morning_entry)
        afternoon_entry = int(afternoon_entry)
        night_entry = int(night_entry)
        if morning_entry < 0 or afternoon_entry < 0 or night_entry < 0:
            raise ValueError
    except ValueError:
        return helper.show_error(label, button, "Volume only accept positive integer")

    # Calculate total daily hydration
    ttl_hydration = morning_entry + afternoon_entry + night_entry

    if ttl_hydration > 1000000:
        return helper.show_error(label, button, "Maximum hydration volume is 1000000")

    # Set feedback color based on hydration goal (2500ml)
    color = setting.color(
        Color.RED) if ttl_hydration < 2500 else setting.color(Color.GREEN)

    # Update status label
    label.config(
        text=f"Total hydration: {ttl_hydration}ml", fg=color)

    # Enable the add button
    helper.update_add_button_status(button, True)
    return True


def return_class_data(entries: list[tk.Entry]) -> HydrationRecord | None:
    """
    Extracts and constructs a HydrationRecord object from validated Entry widgets.

    Parameters:
    - entries (list[tk.Entry]): A list of 4 Entry widgets:
        [0] date, [1] morning volume, [2] afternoon volume, [3] night volume.

    Returns:
    - HydrationRecord | None: Returns a HydrationRecord instance if all values are valid;
      returns None if data is missing or contains invalid values.

    Behavior:
    - Normalizes the date string.
    - Converts hydration fields to integers (treats empty as 0).
    - Calculates total hydration and determines if it exceeds the daily average (2500ml).
    - Returns a complete record ready for storage or saving.
    - Logs debug messages if inputs are incomplete or not integers.
    """
    if len(entries) != 4 or any(e is None for e in entries):
        log.ctrl_logger.debug(
            "Invalid or incomplete entries provided to write_in_file.")
        return

    try:
        date_str = helper.normalize_date(entries[0].get().strip())
        morning = int(entries[1].get().strip() or 0)
        afternoon = int(entries[2].get().strip() or 0)
        night = int(entries[3].get().strip() or 0)
    except ValueError:
        log.ctrl_logger.debug("One or more hydration values are not integers.")
        return None

    ttl_hydration = morning + afternoon + night

    record = HydrationRecord(
        date=helper.normalize_date(date_str),
        morning=morning,
        afternoon=afternoon,
        night=night,
        ttl_hydration=ttl_hydration,
        over_avg="Above Average" if ttl_hydration >= 2500 else "Below Average"
    )
    return record
