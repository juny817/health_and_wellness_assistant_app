"""
meals_record.py

This module provides validation and data handling for meals records
in a Tkinter-based wellness logging application.

Functions included:
- validate_input_data: Validates user input and updates UI components.
- check_write_data: Converts validated input into a MealsRecord object.

Dependencies:
- config.settings
- utils.debug_tools
- utils.helper
- app.model.daily_wellness_log.meals_record
"""
# Standard library imports
import tkinter as tk
from datetime import datetime as dt

# Local application imports
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from app.model.daily_wellness_log.meals_record import MealsRecord
from config.settings import Color


def validate_input_data(entries: list[tk.Entry], label: tk.Label, button: tk.Button, event=None) -> bool:
    """
    Validates the input data from meal-related Tkinter Entry widgets and updates UI components.

    Parameters:
    - entries (list[tk.Entry]): A list of 5 Entry widgets:
        [0] Date (YYYY-MM-DD)
        [1] Breakfast
        [2] Lunch
        [3] Dinner
        [4] Snack
    - label (tk.Label): Label widget used to show validation or success messages.
    - button (tk.Button): "Add" button widget; enabled only if validation passes.
    - event (optional): Optional event argument for binding (e.g., <KeyRelease>); not directly used.

    Returns:
    - bool: True if input is valid, otherwise False.

    Behavior:
    - Checks if required fields (first 4) are filled.
    - Ensures inputs are safe for JSON.
    - Validates the date format and ensures it's not in the future.
    - Displays error or success messages.
    - Enables or disables the add button accordingly.
    """

    # Sanity check: button
    if button is None:
        log.ctrl_logger.debug("Add button is None. Cannot proceed.")
        return False

    # Sanity check: entries
    if len(entries) != 5:
        log.ctrl_logger.debug("Missing entry widgets.")
        return False

    # Step 1: Get and strip values
    values = [e.get().strip() for e in entries]
    field_labels = ["Date", "Breakfast", "Lunch", "Dinner", "Snack"]

    # Step 2: Required fields check (first 4)
    for field_name, value in zip(field_labels[:4], values[:4]):
        if value == "":
            return helper.show_error(label, button, f"Please fill in the {field_name} field")

    # Step 3: JSON-safe character check (all fields)
    for field_name, value in zip(field_labels, values):
        if not helper.is_safe_for_json(value):
            return helper.show_error(label, button, f"{field_name} fields contains illegal characters")

    date_entry, breakfast_entry, lunch_entry, dinner_entry, snack_entry = entries
    # Fetch values
    date_str = date_entry.get().strip()
    breakfast_entry = breakfast_entry.get().strip()
    lunch_entry = lunch_entry.get().strip()
    dinner_entry = dinner_entry.get().strip()
    snack_entry = snack_entry.get().strip()

    # Validate date
    try:
        date_obj = dt.strptime(date_str, "%Y-%m-%d").date()
        if date_obj.year < 1900:
            return helper.show_error(label, button, "Year must be 1900 or later.")
        if date_obj > dt.today().date():
            return helper.show_error(label, button, "Date cannot be in the future!")
    except ValueError:
        return helper.show_error(label, button, "Invalid date! Use YYYY-MM-DD")

    label.config(
        text=f"Valid input, ready for add record", fg=setting.color(Color.BLACK))
    helper.update_add_button_status(button, True)
    return True


def return_class_data(entries: list[tk.Entry]) -> MealsRecord:
    """
    Converts validated Tkinter Entry widgets into a MealsRecord instance.

    Parameters:
    - entries (list[tk.Entry]): A list of 5 Entry widgets:
        [0] Date
        [1] Breakfast
        [2] Lunch
        [3] Dinner
        [4] Snack

    Returns:
    - MealsRecord: A data object representing the meal record for the given date.
    - None: If the entries are invalid or incomplete.
    """
    if len(entries) != 5 or any(e is None for e in entries):
        log.ctrl_logger.debug(
            "Invalid or incomplete entries provided to write_in_file.")
        return

    date_entry, breakfast_entry, lunch_entry, dinner_entry, snack_entry = entries

    record = MealsRecord(
        date=helper.normalize_date(date_entry.get()),
        breakfast=breakfast_entry.get().strip().capitalize(),
        lunch=lunch_entry.get().strip().capitalize(),
        dinner=dinner_entry.get().strip().capitalize(),
        snack=snack_entry.get().strip().capitalize()
    )
    return record
