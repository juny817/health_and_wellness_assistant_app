"""
view/sleep_record.py

This module defines the UI for recording daily sleep data as part of the
Daily Wellness Log feature in the wellness tracking application.

Main Responsibilities:
- Renders the 'Sleep Record' screen including title, description, and input content.
- Handles user interaction and validation of input (date, bedtime, wake-up time, sleep quality).
- Submits validated sleep records to the backend controller.
- Supports navigation back to the main wellness log menu or to sleep history records.
"""
# Standard library imports
import os
import tkinter as tk


# Local application imports
import app.controller.daily_wellness_log.sleep_record as sr_ctrl
import app.view.daily_wellness_log.daily_wellness_log_menu as dwlMenu
import app.view.daily_wellness_log.history_record as history_view
import config.gui_settings as gs
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from config.gui_settings import WidgetManager
from config.settings import Color, FontFamily, FontSize, FontStyle, Path

# Global variables for the outer frame and background color
sr_outer_frame = None
bg_color = None


def sleep_record_ui():
    """
    Initializes and displays the Sleep Record UI.

    This function creates and lays out all the components required
    for the sleep record screen, including the title, description,
    and main content frames. It also configures the background color
    and integrates the frame into the main application window.
    """
    global sr_outer_frame
    sr_outer_frame = tk.Frame(gs.ROOT,  bg=setting.color(Color.LIGHT_BLUE))

    WidgetManager.show_widget(
        sr_outer_frame, lambda w: w.pack(fill="both", expand=True))

    global bg_color
    bg_color = sr_outer_frame["bg"]

    title_frame = tk.Frame(sr_outer_frame)
    title_frame.pack()
    init_title(title_frame)

    desc_frame = tk.Frame(sr_outer_frame, bg=bg_color, width=50, height=1)
    desc_frame.pack(expand=False, fill="x")
    init_desc(desc_frame)

    content_frame = tk.Frame(
        sr_outer_frame, bg=bg_color)
    content_frame.pack(pady=0, padx=(0, 100))
    init_content(content_frame)


def init_title(title_frame: tk.Frame):
    """
    Initializes the title section of the Sleep Record UI.

    Adds the main title label and a visual underline, and creates a back
    button that navigates to the daily wellness log menu when clicked.

    Args:
        title_frame (tk.Frame): The frame in which to place the title components.
    """
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    label = tk.Label(title_frame, text="Sleep Record", font=title_font,
                     width=50, height=1)
    label.pack()

    underline = tk.Frame(title_frame, height=2,
                         width=label.winfo_reqwidth(), bg=setting.color(Color.BLACK))
    underline.pack()


def init_desc(desc_frame: tk.Frame):
    """
    Sets up the description section of the Sleep Record UI.

    Includes a brief instruction for the user and a link-style button to view
    their sleep history.

    Args:
        desc_frame (tk.Frame): The frame in which to place the description text.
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
        text="Enter your sleep details",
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
    Builds the main content section where users input sleep data.

    This includes:
    - Date, bedtime, and wake-up time entry fields.
    - A quality scale (e.g., 1 to 5).
    - A label to show the total calculated sleep.
    - An 'Add Record' button to submit the data.

    Args:
        content_frame (tk.Frame): The container for the input widgets.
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

    def create_entry(row: int):
        """Helper to create a styled entry on the grid."""
        entry = tk.Entry(
            content_frame,
            width=20,
            font=input_font,
            highlightbackground=black,
            highlightcolor=setting.color(Color.GREEN),
            highlightthickness=2
        )
        entry.grid(row=row, column=1, pady=(0, 50))
        return entry

    # Create labeled entries for date, bedtime, and wake-up time
    create_label(0, "Date (yyyy-mm-dd):", (0, 50))
    date_entry = create_entry(0)

    create_label(1, "Bedtime (HH:MM):", (0, 50))
    bedtime_entry = create_entry(1)

    create_label(2, "Wake-up Time (HH:MM):", (0, 50))
    wake_entry = create_entry(2)

    entries = [bedtime_entry, wake_entry, date_entry]

    # Sleep quality scale input
    create_label(3, "Sleep Quality (1-5):", (0, 30))
    quality_scale = tk.Scale(
        content_frame,
        from_=1,
        to=5,
        orient="horizontal",
        length=240,
        bg=setting.color(Color.WHITE),
        fg=black,
        font=input_font,
        sliderrelief="ridge"
    )
    quality_scale.grid(row=3, column=1, pady=(0, 30))

    # Result display label for total sleep time
    result_label = tk.Label(
        content_frame,
        text="Total Sleep: 0h 0m",
        width=35,
        height=1,
        anchor="center",
        font=content_font,
        bg=setting.color(Color.LIGHT_GRAY),
        highlightbackground=black,
        highlightthickness=5
    )
    result_label.grid(columnspan=2, row=4, padx=(50, 0))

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
            add_button,
            quality_scale
        )
    )
    add_button.grid(row=5, columnspan=2, pady=20, padx=(100, 0))

    # Auto-calculate total sleep when any input field changes
    for entry in entries:
        entry.bind("<KeyRelease>", lambda e: sr_ctrl.calc_sleep_time(
            entries, result_label, add_button))

    gs.ROOT.bind_all(
        "<Button-1>", lambda e: remove_focus(entries, e))


def on_click_effect(widget: tk.Widget, button: tk.Widget, option: int):
    """
    Disables the clicked button temporarily, then handles navigation based on the selected option.

    Args:
        widget (tk.Widget): The parent widget where the after() method is scheduled.
        button (tk.Widget): The button that was clicked.
        option (int): An integer indicating the action to take:
            - 0: Navigate to the Daily Wellness Log Menu.
            - 1: Navigate to the History Sleep Record.
    """
    gs.ROOT.unbind_all("<Button-1>")

    button.configure(state="disabled")

    widget.after(500, lambda: button.configure(
        bg="SystemButtonFace", state="normal"))

    WidgetManager.hide_widget(sr_outer_frame)

    match option:
        case 0:
            dwlMenu.wellness_log_menu()
        case 1:
            history_view.history_record_ui(
                "Sleep History", "Here is your sleep log", 1)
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


def add_record(
    entries: list[tk.Entry],
    label: tk.Label,
    add_button: tk.Button,
    quality_scale: tk.Scale
):
    """
    Validates the user input and performs the following steps:
    1. Calculates sleep time.
    2. Prompts the user for confirmation.
    3. Writes the record to file if confirmed.
    4. Shows appropriate success or failure message.
    5. Resets the form if successful.

    Args:
        entries list[tk.Entry]: List of Entry widget for bedtime, wake-up time, and the date
        label (tk.Label): Label widget used to display messages.
        add_button (tk.Button): Button widget to add the record.
        quality_scale (tk.Scale): Scale widget representing sleep quality.
    """
    # Step 1: Check if sleep time calculation is successful
    if not sr_ctrl.calc_sleep_time(entries, label, add_button):
        return

    # Step 2: Ask for user confirmation
    if not gs.confirm_msg("Add Record", "Confirm to add this record?"):
        return

    record = sr_ctrl.check_write_data(entries, quality_scale)
    if not record:
        return

    # Step 3: Try to write record
    if helper.write_in_file(record, 1):
        gs.auto_close_popup("Successful", "Successfully added record!")
        # Step 4: Reset form on success
        reset_form(entries,
                   quality_scale, label, add_button)
    else:
        gs.auto_close_popup(
            "Failed", "Failed to add record, please try again...")


def reset_form(
    entries: list[tk.Entry],
    scale: tk.Scale,
    result_label: tk.Label,
    action_button: tk.Button,
    default_label_text: str = "Total Sleep: 0h 0m",
    default_label_color: str = "black",
    default_scale_value: int = 1
):
    """
    Reset the form inputs to their default states.

    Args:
        entries (list[tk.Entry]): List of Entry widgets to be cleared.
        scale (tk.Scale): The Scale widget to be reset.
        result_label (tk.Label): The Label to show default text.
        action_button (tk.Button): The button to be disabled after reset.
        default_label_text (str): Default text for the label.
        default_label_color (str): Default text color for the label.
        default_scale_value (int): Default value for the scale.
    """
    for entry in entries:
        entry.delete(0, tk.END)

    scale.set(default_scale_value)
    result_label.config(text=default_label_text, fg=default_label_color)
    action_button.config(state="disabled")
