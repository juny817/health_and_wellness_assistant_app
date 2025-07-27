# Standard library imports
import tkinter as tk
from datetime import datetime as dt
from tkinter import ttk

# Local application imports
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from app.model.daily_wellness_log.mood_record import MoodRecord
from config.settings import Color


def validate_input_data(date_entry: tk.Entry, selected_mood: tk.StringVar, label: tk.Label, button: tk.Button, event=None) -> bool:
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
    if date_entry is None or selected_mood is None:
        log.ctrl_logger.debug("One or more required widgets are None.")
        return False

    date_str = date_entry.get().strip()

    # Validate date
    try:
        date_obj = dt.strptime(date_str, "%Y-%m-%d").date()
        if date_obj.year < 1900:
            return helper.show_error(label, button, "Year must be 1900 or later.")
        if date_obj > dt.today().date():
            return helper.show_error(label, button, "Date cannot be in the future!")
    except ValueError:
        return helper.show_error(label, button, "Invalid date! Use YYYY-MM-DD")

    selected = selected_mood.get().strip()
    if not selected:
        helper.show_error(label, button, "Mood not selected.")
        return False

    # Update status label
    label.config(
        text=f"Valid input, ready for add record", fg=setting.color(Color.BLACK))

    # Enable the add button
    helper.update_add_button_status(button, True)
    return True


def check_write_data(date_entry: tk.Entry, selected_mood: tk.StringVar, tag_vars: dict[str, tk.BooleanVar]) -> MoodRecord | None:

    if not date_entry or not selected_mood or not tag_vars:
        log.ctrl_logger.debug("Invalid or incomplete widgets provided.")
        return None

    date_str = date_entry.get().strip()
    mood_str = selected_mood.get().strip()
    selected_tags = [tag for tag, var in tag_vars.items() if var.get()]
    selected_tags_str = ", ".join(selected_tags) if selected_tags else "-"

    if not date_str:
        log.ctrl_logger.debug("Date entry is empty.")
        return None

    if not mood_str:
        log.ctrl_logger.debug("Mood not selected.")
        return None

    record = MoodRecord(
        date=helper.normalize_date(date_str),
        mood=mood_str,
        tag=selected_tags_str,
    )
    return record
