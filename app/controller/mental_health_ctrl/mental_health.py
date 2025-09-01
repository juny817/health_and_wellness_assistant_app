# Standard library imports
import tkinter as tk
from datetime import datetime as dt
from datetime import date

# Local application imports
import utils.debug_tools as log
from app.model.mental_health_journal.mental_health_journal_class import mental_health_journal_Record

def return_class_data(stress_scale: tk.Scale, energy_scale: tk.Scale, reason: str) -> mental_health_journal_Record | None:

    if not isinstance(stress_scale, tk.Scale) or not isinstance(energy_scale, tk.Scale):
        log.ctrl_logger.debug("Invalid widget types passed.")
        return None

    stress_num = stress_scale.get()
    energy_num = energy_scale.get()
    reason_str = reason.strip()

    if not reason_str:
        log.ctrl_logger.debug("Empty field.")
        return None

    record = mental_health_journal_Record(
        date=date.today().isoformat(),
        energy_level=energy_num,
        stress_level=stress_num,
        reason=reason_str
    )
    return record