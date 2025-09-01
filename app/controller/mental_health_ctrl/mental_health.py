# Standard library imports
import tkinter as tk
from datetime import datetime as dt
from datetime import date

# Local application imports
import utils.debug_tools as log
from app.model.mental_health_journal.mental_health_journal_class import mental_health_journal_Record

def return_class_data(stress_scale: tk.Scale, energy_scale: tk.Scale, reason: str) -> mental_health_journal_Record | None:
    """
    Collects user input from Tkinter widgets and returns a populated
    mental_health_journal_Record instance if valid input is provided.
    
    Args:
        stress_scale (tk.Scale): Tkinter Scale widget for stress level.
        energy_scale (tk.Scale): Tkinter Scale widget for energy level.
        reason (str): User input describing the reason for their mood.

    Returns:
        mental_health_journal_Record | None: A populated journal record or None if input is invalid.
    """

    # Validate widget types to ensure correct usage
    if not isinstance(stress_scale, tk.Scale) or not isinstance(energy_scale, tk.Scale):
        log.ctrl_logger.debug("Invalid widget types passed.")
        return None

    # Retrieve numeric values from the Scale widgets
    stress_num = stress_scale.get()
    energy_num = energy_scale.get()

    # Clean up the reason string by stripping leading/trailing whitespace
    reason_str = reason.strip()

    # Ensure the reason field is not empty
    if not reason_str:
        log.ctrl_logger.debug("Empty field.")
        return None

    # Create and return a new mental_health_journal_Record with today's date and user inputs
    record = mental_health_journal_Record(
        date=date.today().isoformat(),
        energy_level=energy_num,
        stress_level=stress_num,
        reason=reason_str
    )
    return record
