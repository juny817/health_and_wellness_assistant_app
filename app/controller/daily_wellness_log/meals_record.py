# Standard library imports
import tkinter as tk
from datetime import datetime as dt

# Local application imports
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from app.model.daily_wellness_log.meals_record import HydrationRecord
from config.settings import Color


def validate_input_data(entries: list[tk.Entry], label: tk.Label, button: tk.Button, event=None) -> bool:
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


def check_write_data(entries: list[tk.Entry]) -> HydrationRecord:

    if len(entries) != 5 or any(e is None for e in entries):
        log.ctrl_logger.debug(
            "Invalid or incomplete entries provided to write_in_file.")
        return

    date_entry, breakfast_entry, lunch_entry, dinner_entry, snack_entry = entries

    record = HydrationRecord(
        date=helper.normalize_date(date_entry.get()),
        breakfast=breakfast_entry.get().strip().capitalize(),
        lunch=lunch_entry.get().strip().capitalize(),
        dinner=dinner_entry.get().strip().capitalize(),
        snack=snack_entry.get().strip().capitalize()
    )
    return record
