"""
Mood Record UI Module

This module defines the user interface for logging mood records within the Daily Wellness Log system.
It provides functionality for:
- Displaying a form for mood input and associated health tags.
- Validating user input.
- Saving the data to file.
- Navigating to related screens (main menu, history record).

Module Structure:
- mood_record_ui(): Entry point for displaying the mood record interface.
- init_title(): Initializes the title bar.
- init_desc(): Sets up description and navigation controls.
- init_content(): Builds the form for user input.
- add_record(): Handles validation, confirmation, and saving logic.
- reset_form(): Clears the input form after successful submission.
- on_click_effect(): Manages button click effects and screen navigation.
"""
# Standard library imports
import os
import tkinter as tk
from tkinter import ttk

# Local application imports
import app.controller.daily_wellness_log.mood_record as mood_ctrl
import app.view.daily_wellness_log.daily_wellness_log_menu as dwlMenu
import app.view.daily_wellness_log.history_record as history_view
import config.gui_settings as gs
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from config.gui_settings import WidgetManager
from config.settings import Color, FontFamily, FontSize, FontStyle, Path

# Global variables for the outer frame and background color
mood_outer_frame = None
bg_color = None


def mood_record_ui():
    """
    Initializes and displays the Mood Record UI.

    This sets up the entire screen layout including title, description,
    and the main mood recording form, and attaches it to the root window.
    """
    global mood_outer_frame
    mood_outer_frame = tk.Frame(gs.ROOT,  bg=setting.color(Color.LIGHT_BLUE))

    WidgetManager.show_widget(
        mood_outer_frame, lambda w: w.pack(fill="both", expand=True))

    global bg_color
    bg_color = mood_outer_frame["bg"]

    title_frame = tk.Frame(mood_outer_frame)
    title_frame.pack()
    init_title(title_frame)

    desc_frame = tk.Frame(mood_outer_frame, bg=bg_color, width=50, height=1)
    desc_frame.pack(expand=False, fill="x")
    init_desc(desc_frame)

    content_frame = tk.Frame(
        mood_outer_frame, bg=bg_color)
    content_frame.pack(pady=0, padx=(0, 100))
    init_content(content_frame)


def init_title(title_frame: tk.Frame):
    """
    Initializes the title section of the Hydration Record UI.

    Adds the main title label and a visual underline, and creates a back
    button that navigates to the daily wellness log menu when clicked.

    Args:
        title_frame (tk.Frame): The frame in which to place the title components.
    """
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    label = tk.Label(title_frame, text="Record Mood", font=title_font,
                     width=50, height=1)
    label.pack()

    underline = tk.Frame(title_frame, height=2,
                         width=label.winfo_reqwidth(), bg=setting.color(Color.BLACK))
    underline.pack()


def init_desc(desc_frame: tk.Frame):
    """
    Sets up the description section, including the back button and history button.

    Args:
        desc_frame (tk.Frame): The frame for description and navigation controls.
    """
    def create_back_button() -> tk.Button:
        """
        Creates a back button with optional icon.

        Returns:
            tk.Button: A button that navigates back to the main menu.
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
        text="Record your mood",
        bg=bg_color,
        fg=setting.color(Color.RED),
        font=desc_font,
        width=30,
        height=1)
    label.pack(anchor="center", side="left", pady=(0, 0), padx=(150, 0))

    btn_font = setting.font(FontFamily.ARIAL, FontSize.TEXT)
    history_btn = tk.Button(
        desc_frame,
        text="History Record",
        bg=setting.color(Color.GREEN),
        font=btn_font,
        fg=setting.color(Color.WHITE),
        command=lambda: on_click_effect(desc_frame, history_btn, 1))
    history_btn.pack(side="right", padx=(0, 10))


def init_content(content_frame: tk.Frame):
    """
    Builds the main form where the user selects a date, mood, and health tags.

    Args:
        content_frame (tk.Frame): The container for all mood input widgets.
    """
    content_font = setting.font(FontFamily.ARIAL, FontSize.H3, FontStyle.BOLD)
    input_font = setting.font(FontFamily.ARIAL, FontSize.TEXT)

    black = setting.color(Color.BLACK)

    entries = []

    def create_label(row: int, text: str, pady: tuple, fg_color: str = "black", padx: tuple = (0, 10), anchor: str = "e"):
        """Helper to create a styled label on the grid."""
        tk.Label(
            content_frame,
            text=text,
            width=20,
            height=1,
            anchor=anchor,
            font=content_font,
            bg=bg_color,
            fg=fg_color
        ).grid(row=row, column=0, padx=padx, pady=pady)

    def create_entry(row: int, pady: tuple):
        """Helper to create a styled entry on the grid."""
        entry = tk.Entry(
            content_frame,
            width=20,
            font=input_font,
            highlightbackground=black,
            highlightcolor=setting.color(Color.GREEN),
            highlightthickness=2
        )
        entry.grid(row=row, column=1, pady=pady)
        return entry

    # Create labeled entries for date, bedtime, and wake-up time
    create_label(0, "Date (yyyy-mm-dd):", (0, 30))
    date_entry = create_entry(0, (0, 30))

    create_label(1, "Mood :", (0, 30))
    health_tags = [
        "Exercise", "Healthy Eating", "Meditation", "Sleep", "Hydration",
        "Yoga", "Walking", "Stretching", "Reading", "Journaling"
    ]

    mood_tags = [
        "Happy", "Sad", "Angry", "Excited", "Calm", "Anxious",
        "Stressed", "Tired", "Motivated", "Lonely", "Grateful", "Bored"
    ]
    selected_mood = tk.StringVar()
    mood_dropdown = ttk.Combobox(
        content_frame, textvariable=selected_mood, font=input_font)
    mood_dropdown['values'] = mood_tags
    mood_dropdown['state'] = 'readonly'
    mood_dropdown.grid(row=1, column=1, pady=(0, 30))

    create_label(2, "Tag", pady=(0, 0), padx=(50, 0), anchor="w",
                 fg_color=setting.color(Color.RED))
    tag_frame = tk.Frame(content_frame, bg=setting.color(Color.LIGHT_BLUE),  highlightthickness=2,
                         highlightbackground=setting.color(Color.BLACK))
    tag_frame.grid(row=3, columnspan=2, padx=(25, 0))
    tag_vars = {}

    for idx, tag in enumerate(health_tags):
        row = idx // 4
        col = idx % 4

        var = tk.BooleanVar()
        cb = tk.Checkbutton(tag_frame, text=tag, variable=var,
                            bg=setting.color(Color.LIGHT_BLUE), font=input_font, anchor="center")
        cb.grid(row=row, column=col, sticky="w", padx=10, pady=5)
        tag_vars[tag] = var
    entries = [date_entry]

    # # Display label for provide feedback to user
    result_label = tk.Label(
        content_frame,
        text="Wait for input...",
        width=35,
        height=1,
        anchor="center",
        font=content_font,
        bg=setting.color(Color.LIGHT_GRAY),
        highlightbackground=black,
        highlightthickness=5
    )
    result_label.grid(columnspan=2, row=4, padx=(50, 0), pady=(20, 0))

    # # Add Record button (disabled initially)
    add_button = tk.Button(
        content_frame,
        text="Add Record",
        width=10,
        height=1,
        font=setting.font(FontFamily.ARIAL, FontSize.H4, FontStyle.BOLD),
        state="disabled",
        command=lambda: add_record(
            date_entry,
            selected_mood,
            tag_vars,
            result_label,
            add_button
        )
    )
    add_button.grid(row=5, columnspan=2, pady=20, padx=(100, 0))

    date_entry.bind("<KeyRelease>", lambda e: mood_ctrl.validate_input_data(
        date_entry, mood_dropdown, result_label, add_button))

    mood_dropdown.bind("<<ComboboxSelected>>", lambda e: mood_ctrl.validate_input_data(
        date_entry, mood_dropdown, result_label, add_button))


def add_record(
    date_entry: tk.Entry,
    selected_mood: tk.StringVar,
    tag_vars: dict[str, tk.BooleanVar],
    label: tk.Label,
    add_button: tk.Button,
):
    """
    Handles validation, confirmation, saving, and form reset for mood input.

    Args:
        date_entry (tk.Entry): Date entry widget.
        selected_mood (tk.StringVar): The selected mood value.
        tag_vars (dict): Dictionary of tag BooleanVars.
        label (tk.Label): Result/feedback label.
        add_button (tk.Button): Add button to be disabled/enabled.
    """
    # Step 1: Check if sleep time calculation is successful
    if not mood_ctrl.validate_input_data(date_entry, selected_mood, label, add_button):
        return

    selected_tags = [tag for tag, var in tag_vars.items() if var.get()]
    print(selected_tags)

    # Step 2: Ask for user confirmation
    if not gs.confirm_msg("Add Record", "Confirm to add this record?"):
        return

    record = mood_ctrl.return_class_data(date_entry, selected_mood, tag_vars)
    if not record:
        return

    # Step 3: Try to write record
    if helper.write_in_file(record, 4):
        gs.auto_close_popup("Successful", "Successfully added record!")
        # Step 4: Reset form on success
        reset_form(date_entry, selected_mood, tag_vars,
                   label, add_button)
    else:
        gs.auto_close_popup(
            "Failed", "Failed to add record, please try again...")


def reset_form(
    date_entry: tk.Entry,
    selected_mood: tk.StringVar,
    tag_vars: dict[str, tk.BooleanVar],
    result_label: tk.Label,
    action_button: tk.Button,
    default_label_text: str = "Waiting for input...",
    default_label_color: str = "black"
):
    """
    Resets all form fields to default states.

    Args:
        date_entry (tk.Entry): The date input field to clear.
        selected_mood (tk.StringVar): The mood selection to reset.
        tag_vars (dict): The tag selections to reset.
        result_label (tk.Label): The label for status messages.
        action_button (tk.Button): The action button to disable.
        default_label_text (str): Default status message.
        default_label_color (str): Default status color.
    """
    date_entry.delete(0, tk.END)
    selected_mood.set("")
    for var in tag_vars.values():
        var.set(False)

    result_label.config(text=default_label_text, fg=default_label_color)
    action_button.config(state="disabled")


def on_click_effect(widget: tk.Widget, button: tk.Widget, option: int):
    """
    Handles button click effects and navigates to other views.

    Args:
        widget (tk.Widget): Parent widget to delay UI update.
        button (tk.Widget): Clicked button to temporarily disable.
        option (int): Target screen:
            0 - Daily Wellness Log menu
            1 - Mood history screen
    """
    button.configure(state="disabled")

    widget.after(500, lambda: button.configure(
        bg="SystemButtonFace", state="normal"))

    WidgetManager.hide_widget(mood_outer_frame)

    match option:
        case 0:
            dwlMenu.wellness_log_menu()
        case 1:
            history_view.history_record_ui(
                "Mood History Record", "Track how you've been feeling lately", 4)
        case _:
            log.view_logger.warning("Invalid option")
