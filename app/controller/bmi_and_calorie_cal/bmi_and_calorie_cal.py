# Standard library imports
import tkinter as tk
from datetime import datetime as dt

# Local application imports
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from app.model.bmi_and_calorie_cal.bmi_and_calorie_cal import BMI
from app.model.bmi_and_calorie_cal.bmi_and_calorie_cal import Calorie
from config.settings import Color

def validate_input(entries: list[tk.Entry], result_label: tk.Label, button: tk.Button, event=None) -> bool:
    """
    Validates user input for BMI and calorie calculation.

    Parameters:
    - entries (list[tk.Entry]): A list of Tkinter Entry widgets for weight, height, and age.
    - result_label (tk.Label): Label to display feedback or results.
    - button (tk.Button): Button to be enabled/disabled depending on validation.
    - event (optional): Event object (e.g., from a <KeyRelease> binding); not used directly.

    Returns:
    - bool: True if all inputs are valid, False otherwise.

    Behavior:
    - Ensures all fields are filled and formatted properly.
    - Updates label and button based on validation outcome.
    """
    # Sanity check: button
    if button is None:
        log.ctrl_logger.debug("Calculate button is None. Cannot proceed.")
        return False

    # Sanity check: entries - we expect 3 entries: weight, height, age
    if len(entries) != 3 or not all(entries):
        log.ctrl_logger.debug("Invalid or missing entry widgets.")
        return False

    weight_entry, height_entry, age_entry = entries

    # Fetch values
    weight_str = weight_entry.get().strip()
    height_str = height_entry.get().strip()
    age_str = age_entry.get().strip()

    # Check if all fields are filled
    if not weight_str or not height_str or not age_str:
        result_label.config(text="All fields are required.", fg=setting.color(Color.RED))
        button.config(state="disabled")
        return False

    # Validate numeric fields
    try:
        weight = float(weight_str)
        height = float(height_str)
        age = int(age_str)
        
        # Validate reasonable ranges
        if weight <= 20 or weight > 500:  # 20kg to 500kg
            raise ValueError("Weight must be between 20 and 500 kg")
        if height <= 0.5 or height > 3.0:  # 0.5m to 3.0m
            raise ValueError("Height must be between 0.5 and 3.0 meters")
        if age <= 10 or age > 120:  # 10 to 120 years
            raise ValueError("Age must be between 10 and 120 years")
            
    except ValueError as e:
        # Check for specific validation errors first
        if "should be numeric input" in str(e):
            result_label.config(text=str(e), fg=setting.color(Color.RED))
        elif "seems unrealistic" in str(e):
            result_label.config(text=str(e), fg=setting.color(Color.RED))
        else:
            # Handle conversion errors with specific messages
            if not weight_str.replace('.', '', 1).isdigit():
                result_label.config(text="Weight should be numeric input", fg=setting.color(Color.RED))
            elif not height_str.replace('.', '', 1).isdigit():
                result_label.config(text="Height should be numeric input", fg=setting.color(Color.RED))
            elif not age_str.isdigit():
                result_label.config(text="Age should be numeric input", fg=setting.color(Color.RED))
            else:
                result_label.config(text=str(e), fg=setting.color(Color.RED))
        
        button.config(state="disabled")
        return False

    # If all validations pass
    result_label.config(text="All inputs are valid. Ready to calculate.", fg=setting.color(Color.GREEN))
    button.config(state="normal")
    return True

def calculate_bmi_and_calorie(weight: float, height: float, age: int, tdee: float, gender: int) -> tuple:
    """
    Calculates BMI and daily calorie needs based on user input and updates the UI accordingly.

    Parameters:
    - weight (float): Weight in kilograms.
    - height (float): Height in meters.
    - age (int): Age in years.
    - tdee (float): Total Daily Energy Expenditure (TDEE) multiplier.
    - gender (int): Gender value for BMR calculation (5 for male, -161 for female).

    Returns:
    - tuple: The calculated (BMI, calorie_needs) if successful, None otherwise.
    """
    # Validate reasonable ranges
    try:
        if weight <= 20 or weight > 500:  # 20kg to 500kg
            raise ValueError("Weight must be between 20 and 500 kg")
        if height <= 0.5 or height > 3.0:  # 0.5m to 3.0m
            raise ValueError("Height must be between 0.5 and 3.0 meters")
        if age <= 10 or age > 120:  # 10 to 120 years
            raise ValueError("Age must be between 10 and 120 years")
        if tdee <= 0:
            raise ValueError("Invalid TDEE value")
        if gender not in [5, -161]:  # Valid gender values: 5 for male, -161 for female
            raise ValueError("Invalid gender value")
            
    except ValueError as e:
        log.ctrl_logger.debug(f"Input validation error: {e}")
        return None
        
    try:
        # Create Calorie instance (which inherits from BMI)
        calorie_instance = Calorie(age, weight, height, tdee, gender)
        
        # Get BMI and calorie information
        bmi_value = calorie_instance.get_bmi_value()
        bmi_category = calorie_instance.get_bmi_category()
        calorie_needs = calorie_instance.calculate_daily_calories()
        
        return (bmi_value, calorie_needs)
        
    except Exception as e:
        log.ctrl_logger.debug(f"Calculation error: {e}")
        return None
    
