"""
app.view.

hydration_record_ui.py

This module implements the user interface for recording hydration data
as part of a daily wellness log system.

Key features:
- Provides input fields for recording water intake across different times of the day.
- Validates user input and writes data to file upon confirmation.
- Includes navigation to related modules such as history and main menu.

Dependencies:
- Tkinter for GUI components.
- Project-specific controllers and config utilities for styling, data handling, and logging.
"""
# Standard library imports
import os
import tkinter as tk

# Local application imports
import app.controller.daily_wellness_log.hydration_record as hr_ctrl
import app.view.daily_wellness_log.daily_wellness_log_menu as dwlMenu
import app.view.daily_wellness_log.history_record as history_view
import config.gui_settings as gs
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from config.gui_settings import WidgetManager
from config.settings import Color, FontFamily, FontSize, FontStyle, Path

# Global variables for the outer frame and background color
hr_outer_frame = None
bg_color = None


def hydration_record_ui():
    """
    Initializes and displays the Hydration Record UI.

    Sets up the outer frame and its contents: title, description,
    and main form where users input hydration data.
    """
    global hr_outer_frame
    hr_outer_frame = tk.Frame(gs.ROOT,  bg=setting.color(Color.LIGHT_BLUE))

    WidgetManager.show_widget(
        hr_outer_frame, lambda w: w.pack(fill="both", expand=True))

    global bg_color
    bg_color = hr_outer_frame["bg"]

    title_frame = tk.Frame(hr_outer_frame)
    title_frame.pack()
    init_title(title_frame)

    desc_frame = tk.Frame(hr_outer_frame, bg=bg_color, width=50, height=1)
    desc_frame.pack(expand=False, fill="x")
    init_desc(desc_frame)

    content_frame = tk.Frame(
        hr_outer_frame, bg=bg_color)
    content_frame.pack(pady=0, padx=(0, 100))
    init_content(content_frame)


def init_title(title_frame: tk.Frame):
    """
    Initializes the title section for the hydration screen.

    Adds title text and underline decoration.

    Args:
        title_frame (tk.Frame): Frame for title layout.
    """
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    label = tk.Label(title_frame, text="Record Hydration", font=title_font,
                     width=50, height=1)
    label.pack()

    underline = tk.Frame(title_frame, height=2,
                         width=label.winfo_reqwidth(), bg=setting.color(Color.BLACK))
    underline.pack()


def init_desc(desc_frame: tk.Frame):
    """
    Adds a description with a back button and history navigation.

    Args:
        desc_frame (tk.Frame): Frame to insert navigation and description.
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
        text="Record your hydration",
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
    Initializes the form for hydration input.

    Creates labeled entry fields and submit button with live validation.

    Args:
        content_frame (tk.Frame): Container frame for input elements.
    """
    content_font = setting.font(FontFamily.ARIAL, FontSize.H3, FontStyle.BOLD)
    input_font = setting.font(FontFamily.ARIAL, FontSize.H4)

    black = setting.color(Color.BLACK)

    entries = []

    def create_label(row: int, text: str, pady: tuple):
        """Helper to create a styled label on the grid."""
        tk.Label(
            content_frame,
            text=text,
            width=20,
            height=1,
            anchor="e",
            font=content_font,
            bg=bg_color
        ).grid(row=row, column=0, padx=(0, 10), pady=pady)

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

    create_label(1, "Morning (ml):", (0, 30))
    morning_entry = create_entry(1, (0, 30))

    create_label(2, "Afternoon (ml):", (0, 30))
    afternoon_entry = create_entry(2, (0, 30))

    create_label(3, "Night (ml):", (0, 30))
    night_entry = create_entry(3, (0, 30))

    entries = [date_entry, morning_entry,
               afternoon_entry, night_entry]

    # Display label for provide feedback to user
    remind_label = tk.Label(
        content_frame,
        text="Recommended daily water intake is 2500 ml. Let's stay hydrated!",
        height=1,
        anchor="center",
        font=setting.font(FontFamily.ARIAL, FontSize.TEXT, FontStyle.ITALIC),
        fg=setting.color(Color.RED),
        bg=bg_color
    )
    remind_label.grid(columnspan=2, row=4, padx=(50, 0), pady=(0, 30))

    # Display label for provide feedback to user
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
    result_label.grid(columnspan=2, row=5, padx=(50, 0))

    # Add Record button (disabled initially)
    add_button = tk.Button(
        content_frame,
        text="Add Record",
        width=10,
        height=1,
        font=setting.font(FontFamily.ARIAL, FontSize.H4, FontStyle.BOLD),
        state="disabled",
        command=lambda: add_record(
            entries,
            result_label,
            add_button
        )
    )
    add_button.grid(row=6, columnspan=2, pady=20, padx=(100, 0))

    # Auto-calculate total sleep when any input field changes
    for entry in entries:
        entry.bind("<KeyRelease>", lambda e: hr_ctrl.validate_input_data(
            entries, result_label, add_button))

    gs.ROOT.bind_all(
        "<Button-1>", lambda e: remove_focus(entries, e))


def add_record(
    entries: list[tk.Entry],
    label: tk.Label,
    add_button: tk.Button,
):
    """
    Validates inputs, confirms with user, saves record, and shows result.

    Args:
        entries (list[tk.Entry]): Input fields for date and hydration.
        label (tk.Label): Label used for user feedback.
        add_button (tk.Button): Submit button, disabled after success.
    """
    # Step 1: Check if sleep time calculation is successful
    if not hr_ctrl.validate_input_data(entries, label, add_button):
        return

    # Step 2: Ask for user confirmation
    if not gs.confirm_msg("Add Record", "Confirm to add this record?"):
        return

    record = hr_ctrl.return_class_data(entries)
    if not record:
        return

    # Step 3: Try to write record
    if helper.write_in_file(record, 3):
        gs.auto_close_popup("Successful", "Successfully added record!")
        # Step 4: Reset form on success
        reset_form(entries,
                   label, add_button)
    else:
        gs.auto_close_popup(
            "Failed", "Failed to add record, please try again...")


def reset_form(
    entries: list[tk.Entry],
    result_label: tk.Label,
    action_button: tk.Button,
    default_label_text: str = "Waiting for input...",
    default_label_color: str = "black"
):
    """
    Resets entry fields and feedback label to default states.

    Args:
        entries (list[tk.Entry]): Form fields to clear.
        result_label (tk.Label): Status label to reset.
        action_button (tk.Button): Button to disable again.
        default_label_text (str): Label default text.
        default_label_color (str): Label text color.
    """
    for entry in entries:
        entry.delete(0, tk.END)

    result_label.config(text=default_label_text, fg=default_label_color)
    action_button.config(state="disabled")


def remove_focus(entries: list[tk.Entry], event: tk.Event):
    """
    Removes focus from input fields when user clicks elsewhere.

    Args:
        entries (list[tk.Entry]): Entry widgets to compare.
        event (tk.Event): Mouse click event object.
    """
    if event.widget not in entries:
        gs.ROOT.focus_set()


def on_click_effect(widget: tk.Widget, button: tk.Widget, option: int):
    """
    Triggers button press effect and handles navigation by option.

    Args:
        widget (tk.Widget): Frame or container widget.
        button (tk.Widget): Button clicked by user.
        option (int): Navigation flag: 0=menu, 1=hydration history.
    """
    gs.ROOT.unbind_all("<Button-1>")

    button.configure(state="disabled")

    widget.after(500, lambda: button.configure(
        bg="SystemButtonFace", state="normal"))

    WidgetManager.hide_widget(hr_outer_frame)

    match option:
        case 0:
            dwlMenu.wellness_log_menu()
        case 1:
            history_view.history_record_ui(
                "Hydration History Record", "Here's your hydration log", 3)
        case _:
            log.view_logger.warning("Invalid option")
