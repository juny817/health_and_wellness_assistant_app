# Standard library imports
import os
import tkinter as tk

# Local application imports
import app.view.menu as menu
import app.controller.bmi_and_calorie_cal.bmi_and_calorie_cal as bmi_ctrl
from app.model.bmi_and_calorie_cal.bmi_and_calorie_cal import BMI, Calorie
import config.gui_settings as gs
import config.settings as setting
import utils.debug_tools as log
from config.gui_settings import WidgetManager
from config.settings import Color, FontFamily, FontSize, FontStyle, Path


cal_outer_frame = None
bg_color = None

def cal_menu():
    global cal_outer_frame
    cal_outer_frame = tk.Frame(gs.ROOT,  bg=setting.color(Color.LIGHT_BLUE))

    WidgetManager.show_widget(
        cal_outer_frame, lambda w: w.pack(fill="both", expand=True))

    global bg_color
    bg_color = cal_outer_frame["bg"]

    title_frame = tk.Frame(cal_outer_frame)
    title_frame.pack()
    init_title(title_frame)

    desc_frame = tk.Frame(cal_outer_frame, bg=bg_color, width=50, height=1)
    desc_frame.pack(expand=False, fill="x")
    init_desc(desc_frame)

    content_frame = tk.Frame(
        cal_outer_frame, bg=bg_color)
    content_frame.pack(pady=10)
    init_content(content_frame)

def init_title(title_frame: tk.Frame):
    """
    Initializes the title section for the calculator.

    Adds title text and underline decoration.

    Args:
        title_frame (tk.Frame): Frame for title layout.
    """
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    label = tk.Label(title_frame, text="BMI and Calories Calculator Menu", font=title_font,
                     width=50, height=1)
    label.pack()

    underline = tk.Frame(title_frame, height=2,
                         width=label.winfo_reqwidth(), bg=setting.color(Color.BLACK))
    underline.pack()

def init_desc(desc_frame: tk.Frame):
    """
    Creates a description label and a back button (with icon support).

    Args:
        desc_frame (tk.Frame): The container for the description and back button.
    """
    def create_back_button() -> tk.Button:
        """
        Returns a back button. Uses an icon if available, otherwise falls back to text.
        """
        if os.path.exists(Path.BACK_ICON):
            back_img = tk.PhotoImage(file=Path.BACK_ICON).subsample(10, 10)
            button = tk.Button(
                desc_frame,
                image=back_img,
                bg=bg_color,
                bd=0,
                command=lambda: on_click_effect(desc_frame, button, 0)
            )
            # Store image reference to prevent garbage collection
            button.image = back_img
        else:
            button = tk.Button(
                desc_frame,
                text="Back",
                bg=setting.color(Color.GRAY),
                bd=1,
                height=2,
                width=5,
                font=setting.font(FontFamily.ARIAL,
                                  FontSize.H4, FontStyle.BOLD),
                command=lambda: on_click_effect(desc_frame, button, 0)
            )
        return button
    back_button = create_back_button()
    back_button.pack(side="left", padx=0)

    desc_font = setting.font(FontFamily.ARIAL, FontSize.H4, FontStyle.ITALIC)
    label = tk.Label(
        desc_frame,
        text="Calculate Your BMI and Calorie Needed",
        bg=bg_color,
        fg=setting.color(Color.RED),
        font=desc_font,
        width=40,
        height=1
    )
    label.pack(anchor="center", side="bottom", pady=(0, 10), padx=(0, 50))


def init_content(content_frame: tk.Frame):
    """
    Builds the main content section where users input weight, height, age, gender and Total Daily Energy Expemditure(TDEE).

    This includes:
    - Weight, Height and Age entry fields.
    - A TDEE radio button selection. (Sedenary , Lightly Active, Moderately Active, Very Active, Super Active)
    - A radio button group for gender selection.
    - Two label to show the BMI and Calorie results.
    - An 'Calculate' button to submit the data and calculate the results.

    Args:
        content_frame (tk.Frame): The container for the input widgets.
    """
    content_font = setting.font(FontFamily.ARIAL, FontSize.H3, FontStyle.BOLD)
    input_font = setting.font(FontFamily.ARIAL, FontSize.H4)

    black = setting.color(Color.BLACK)

    entries = []

    # Create labeled entries for weight, height, and age
    frame1 = tk.Frame(content_frame, bg=bg_color)
    frame1.pack(pady=(10, 0))
    weight_label = tk.Label(
            frame1, 
            text = "Weight (kg):",
            width=10,
            height=1,
            anchor="e",
            font=content_font,
            bg=bg_color)
    weight_label.grid(row=0, column=0, padx=(5,0), pady=(0, 50))

    weight_entry = tk.Entry(
            frame1,
            width=10,
            font=input_font,
            highlightbackground=black,
            highlightcolor=setting.color(Color.GREEN),
            highlightthickness=2
    )
    weight_entry.grid(row=0, column=1, padx=(5,0), pady=(0, 50))

    height_label = tk.Label(
            frame1, 
            text = "Height (m):",
            width=10,
            height=1,
            anchor="e",
            font=content_font,
            bg=bg_color)
    height_label.grid(row=0, column=3, padx=(5,0), pady=(0, 50))
    height_entry = tk.Entry(
            frame1,
            width=10,
            font=input_font,
            highlightbackground=black,
            highlightcolor=setting.color(Color.GREEN),
            highlightthickness=2
    )
    height_entry.grid(row=0, column=4, padx=(5,0), pady=(0, 50))

    age_label = tk.Label(
            frame1, 
            text = "Age (years):",
            width=10,
            height=1,
            anchor="e",
            font=content_font,
            bg=bg_color)
    age_label.grid(row=1, column=0, padx=(5,0), pady=(0, 50))
    age_entry = tk.Entry(
            frame1,
            width=10,
            font=input_font,
            highlightbackground=black,
            highlightcolor=setting.color(Color.GREEN),
            highlightthickness=2
    )
    age_entry.grid(row=1, column=1, padx=(5,0),pady=(0, 50))

    entries = [weight_entry, height_entry, age_entry]

    #gender radio button group
    gender_label = tk.Label(
            frame1, 
            text = "Gender:",
            width=10,
            height=1,
            anchor="e",
            font=content_font,
            bg=bg_color)
    gender_label.grid(row=1, column=3, padx=(10,0), pady=(0, 50))

    rbtn_male = tk.Radiobutton(
        frame1, text="Male", value=5, bg=bg_color, font=input_font)
    rbtn_female = tk.Radiobutton(
        frame1, text= "Female", value=-161, bg=bg_color, font=input_font)
    rbtn_male.grid(row=1, column=4, padx=(10,0), pady=(0, 50))
    rbtn_female.grid(row=1, column=5, padx=(10,0), pady=(0, 50))
    
    # Default gender
    gender_var = tk.IntVar(value=5)
    rbtn_male.config(variable=gender_var)
    rbtn_female.config(variable=gender_var)
    
    rbtn_male.select()
    rbtn_female.deselect()

    frame2 = tk.Frame(content_frame, bg=bg_color,  highlightthickness=2,
                         highlightbackground=setting.color(Color.BLACK))
    frame2.pack()
    # TDEE radio button group
    tdee_label = tk.Label(
            frame2, 
            text = "TDEE:",
            width=10,
            height=1,
            anchor="e",
            font=content_font,
            bg=bg_color)
    tdee_label.grid(row=0, column=0, padx=(10,0), pady=(0, 10))
    
    rbtn_sedentary = tk.Radiobutton(
        frame2, text="Sedentary", value=1.2, bg=bg_color, font=input_font)
    
    rbtn_lightly = tk.Radiobutton(
        frame2, text="Lightly Active", value=1.375, bg=bg_color, font=input_font)
    
    rbtn_moderately = tk.Radiobutton(  
        frame2, text="Moderately Active", value=1.55, bg=bg_color, font=input_font)
    
    rbtn_very = tk.Radiobutton(
        frame2, text="Very Active", value=1.725, bg=bg_color, font=input_font)
    
    rbtn_super = tk.Radiobutton(
        frame2, text="Super Active", value=1.9, bg=bg_color, font=input_font)
    
    rbtn_sedentary.grid(row=1, column=0, padx=(10,0), pady=(0, 10))
    rbtn_lightly.grid(row=1, column=1, padx=(10,0), pady=(0, 10)) 
    rbtn_moderately.grid(row=1, column=2, padx=(10,0), pady=(0, 10))
    rbtn_very.grid(row=1, column=3, padx=(10,0), pady=(0, 10))
    rbtn_super.grid(row=2, column=0, padx=(10,0), pady=(0, 10))
    
    # Default to Sedentary
    tdee_var = tk.DoubleVar(value=1.2)  
    rbtn_sedentary.config(variable=tdee_var)
    rbtn_lightly.config(variable=tdee_var)
    rbtn_moderately.config(variable=tdee_var)
    rbtn_very.config(variable=tdee_var)
    rbtn_super.config(variable=tdee_var)
    
    # Select default option
    rbtn_sedentary.select()  
    rbtn_lightly.deselect()
    rbtn_moderately.deselect()
    rbtn_very.deselect()
    rbtn_super.deselect()

    frame3 = tk.Frame(content_frame, bg=bg_color)
    frame3.pack()
    # Result label for displaying BMI and Calorie results
    global result_label
    result_label = tk.Label(
        frame3,
        text="Your BMI: 0.0 , Calorie Needed: 0 kcal",
        width=46,
        height=1,
        anchor="center",
        font=content_font,
        bg=setting.color(Color.LIGHT_GRAY),
        highlightbackground=black,
        highlightthickness=4
    )
    result_label.grid(row=0, column=0, columnspan=2, pady=(0, 20))

    # Calculate button
    calc_button = tk.Button(
        frame3,
        text="Calculate",
        width=10,
        height=1,
        font=setting.font(FontFamily.ARIAL, FontSize.H3, FontStyle.BOLD),
        bg=setting.color(Color.LIGHT_GREEN),
        state="disabled",
        command=lambda: calculate_bmi_and_calorie(
            weight_entry, height_entry, age_entry, tdee_var, gender_var)
    )
    calc_button.grid(row=7, column=0, columnspan=2, pady=(0, 20))

    # Bind entry fields to enable/disable calculate button based on input validity
    for entry in entries:
        entry.bind("<KeyRelease>", lambda e: bmi_ctrl.validate_input(
            [weight_entry, height_entry, age_entry], result_label, calc_button))
        # Bind Enter key to trigger calculation
        entry.bind("<Return>", lambda e: calculate_bmi_and_calorie(weight_entry, height_entry, age_entry, tdee_var, gender_var))
    
    # Reset form on double-clicking the result label
    result_label.bind("<Double-Button-1>", lambda e: reset_form(
        entries, result_label, calc_button))
    
    # Remove focus from entry fields when clicking outside
    gs.ROOT.bind_all(
        "<Button-1>", lambda e: remove_focus(entries, e))



def on_click_effect(widget: tk.Widget, button: tk.Widget, option: int):
    """
    Disables the clicked button temporarily, then handles navigation based on the selected option.

    Args:
        widget (tk.Widget): The parent widget where the after() method is scheduled.
        button (tk.Widget): The button that was clicked.
        option (int): An integer indicating the action to take:
            - 0: Navigate to the Main Menu.
    """
    gs.ROOT.unbind_all("<Button-1>")

    button.configure(state="disabled")

    widget.after(500, lambda: button.configure(
        bg="SystemButtonFace", state="normal"))

    WidgetManager.hide_widget(cal_outer_frame)

    match option:
        case 0:
            menu.main_menu()
        case _:
            log.view_logger.warning("Invalid option")


def remove_focus(entries: list[tk.Entry], event: tk.Event):
    """
    Removes focus from any active input field when clicking outside of it.

    Useful for dismissing entry field highlights when clicking on the background.

    Parameters:
        event: The event object from the mouse click or focus change.
    """
    if event.widget not in entries:
        gs.ROOT.focus_set()


def reset_form(
    entries: list[tk.Entry],
    result_label: tk.Label,
    action_button: tk.Button,
    default_label_text: str = "Your BMI: 0.0 , Calorie Needed: 0 kcal",
    default_label_color: str = "black"
):
    """
    Reset the form inputs to their default states.

    Args:
        entries (list[tk.Entry]): List of Entry widgets to be cleared.
        result_label (tk.Label): The Label to show default text.
        action_button (tk.Button): The button to be disabled after reset.
        default_label_text (str): Default text for the label.
        default_label_color (str): Default text color for the label.
    """
    for entry in entries:
        entry.delete(0, tk.END)
        
    result_label.config(text=default_label_text, fg=default_label_color)
    action_button.config(state="disabled")

def update_result_label(text: str, color: str = "black"):
    """Helper function to update the result label"""
    global result_label
    if result_label:
        result_label.config(text=text, fg=color)

def calculate_bmi_and_calorie(
    weight_entry: tk.Entry,
    height_entry: tk.Entry,
    age_entry: tk.Entry,
    tdee_var: tk.DoubleVar,
    gender_var: tk.IntVar
):
    """
    Calculate BMI and Calorie needs based on user inputs.
    Displays the results in the provided label.
    Args:
        weight_entry (tk.Entry): Entry widget for weight
        height_entry (tk.Entry): Entry widget for height
        age_entry (tk.Entry): Entry widget for age
        tdee_var (tk.DoubleVar): Variable representing the selected TDEE multiplier
        gender_var (tk.IntVar): Variable representing the selected gender value for BMR calculation
    """
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())
        age = int(age_entry.get())
        tdee = tdee_var.get()
        gender = gender_var.get()
        
        result = bmi_ctrl.calculate_bmi_and_calorie(
            weight, height, age, tdee, gender)
        
        if result is not None:
            bmi, calorie = result
            # Create Calorie instance to get comprehensive information
            calorie_instance = Calorie(age, weight, height, tdee, gender)
            bmi_category = calorie_instance.get_bmi_category()
            bmr = calorie_instance.calculate_bmr()
            activity_level = calorie_instance.get_activity_level_description()
            
            # Display comprehensive results
            result_text = f"Your BMI: {bmi:.2f} ({bmi_category}),Daily Calories: {calorie:.0f} kcal"
            
            update_result_label(result_text, "black")
            log.view_logger.info(f"Calculated BMI: {bmi:.2f} ({bmi_category}), Calorie Needed: {calorie:.0f} kcal")
        else:
            update_result_label("Error: Calculation failed. Please check inputs.", "red")
            
    except ValueError as ve:
        log.view_logger.error(f"Invalid input: {ve}")
        update_result_label("Error: Please enter valid numbers.", "red")
    except Exception as e:
        log.view_logger.error(f"Calculation error: {e}")
        update_result_label("Error: Calculation failed.", "red")
    