"""
This module provides utility functions for validating and writing mood tracking data
into a `MoodRecord` object in a Tkinter-based GUI application.

Functions:
- validate_input_data: Validates user input (date and mood selection) and updates UI status.
- check_write_data: Constructs and returns a MoodRecord from the current form inputs if valid.

Dependencies:
- config.settings: UI colors and settings.
- utils.debug_tools: Logging tools for debugging.
- utils.helper: Helper functions for UI interactions and normalization.
- app.model.daily_wellness_log.mood_record: Data model for mood records.
"""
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
    Validate user inputs for mood tracking and update the interface accordingly.

    Parameters:
        date_entry (tk.Entry): Entry widget for the date (expected format: YYYY-MM-DD).
        selected_mood (tk.StringVar): Selected mood from radio or dropdown.
        label (tk.Label): Label widget to display validation messages.
        button (tk.Button): "Add" button widget to be enabled/disabled based on validation.
        event (optional): Unused event object, for compatibility with Tkinter bindings.

    Returns:
        bool: True if inputs are valid; False otherwise.

    Behavior:
        - Checks for empty fields.
        - Validates date format and logical correctness (not in future or too old).
        - Displays helpful feedback messages.
        - Enables or disables the add button accordingly.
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


def return_class_data(date_entry: tk.Entry, selected_mood: tk.StringVar, tag_vars: dict[str, tk.BooleanVar]) -> MoodRecord | None:
    """
    Create a MoodRecord object from the form input fields.

    Parameters:
        date_entry (tk.Entry): Entry widget for date.
        selected_mood (tk.StringVar): Selected mood from radio/dropdown.
        tag_vars (dict[str, tk.BooleanVar]): Dictionary of mood tag checkboxes.

    Returns:
        MoodRecord | None: A populated MoodRecord instance if valid, otherwise None.

    Behavior:
        - Validates that required inputs are not empty.
        - Converts selected tags into comma-separated string.
        - Returns a MoodRecord if inputs are valid; logs debug messages otherwise.
    """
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
