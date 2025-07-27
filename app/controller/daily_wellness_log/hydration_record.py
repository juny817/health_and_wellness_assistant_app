# Standard library imports
import tkinter as tk
from datetime import datetime as dt

# Local application imports
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from app.model.daily_wellness_log.hydration_record import MoodRecord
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
        if not values[i]:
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
    except ValueError:
        return helper.show_error(label, button, "Enter numbers only for hydration volume")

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


def check_write_data(entries: list[tk.Entry]) -> MoodRecord | None:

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

    record = MoodRecord(
        date=helper.normalize_date(date_str),
        morning=morning,
        afternoon=afternoon,
        night=night,
        ttl_hydration=ttl_hydration,
        over_avg="Above Average" if ttl_hydration >= 2500 else "Below Average"
    )
    return record
