"""
app.view.menu.py

Main menu UI module for the application.

This module creates the main menu interface with several options,
including navigating to the daily wellness log, and exiting the application.
It initializes the main frame, title, and buttons, and handles user interaction
through visual feedback and navigation.
"""
# Standard library imports
import tkinter as tk

# Local application imports
import app.view.daily_wellness_log.daily_wellness_log_menu as dwlMenu
import app.view.bmi_and_calorie_cal.bmi_and_calorie_cal_menu as calMenu
import app.view.mental_health_journal.mental_health_journal_menu as mtpMenu
import config.gui_settings as gs
import config.settings as setting
import utils.debug_tools as log
from config.gui_settings import WidgetManager
from config.settings import Color, FontStyle, FontFamily, FontSize

# Global frame that contains all the widgets in the main menu
menu_outer_frame = None  # Stores the main container frame for later use
bg_color = None  # Background color shared among frames for visual consistency


def main_menu():
    """
    Initializes and displays the main menu frame.

    This includes:
    - Title bar with app name.
    - A description greeting text.
    - A content frame with navigation buttons.
    """

    global menu_outer_frame
    menu_outer_frame = tk.Frame(gs.ROOT, bg=setting.color(Color.LIGHT_BLUE))

    # Display the outer frame using a custom widget manager
    WidgetManager.show_widget(
        menu_outer_frame, lambda w: w.pack(fill="both", expand=True))

    global bg_color
    bg_color = menu_outer_frame["bg"]  # Cache background color for reuse

    # Initialize title section (Main Menu title text and underline)
    title_frame = tk.Frame(menu_outer_frame)
    title_frame.pack()
    init_title(title_frame)

    # Initialize description section (greeting text)
    desc_frame = tk.Frame(menu_outer_frame, bg=bg_color, width=50, height=1)
    desc_frame.pack(expand=False, fill="x")
    init_desc(desc_frame)

    # Initialize content section (buttons)
    content_frame = tk.Frame(
        menu_outer_frame, bg=bg_color)
    content_frame.pack(pady=10)
    init_content(content_frame)


def init_title(title_frame: tk.Frame):
    """
    Initializes the title section of the main menu.

    Args:
        title_frame (tk.Frame): The frame that holds the title label and underline.
    """
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    label = tk.Label(title_frame, text="Main Menu",
                     font=title_font, width=50, height=1)
    label.pack()

    canvas = tk.Canvas(title_frame, height=2, width=label.winfo_reqwidth(
    ), bg=setting.color(Color.BLACK), highlightthickness=0)
    canvas.pack()


def init_desc(desc_frame: tk.Frame):
    """
    Initializes the description section below the title.

    Args:
        desc_frame (tk.Frame): The frame to hold the greeting label.
    """
    desc_font = setting.font(FontFamily.ARIAL, FontSize.H4, FontStyle.ITALIC)
    label = tk.Label(
        desc_frame, text="Hi user, Welcome to use our app.", bg=bg_color, fg=setting.color(Color.RED), font=desc_font, width=30, height=1)
    label.pack(anchor="center", side="bottom", pady=(15, 10))


def init_content(content_frame: tk.Frame):
    """
    Initializes the content section with buttons.

    Args:
        content_frame (tk.Frame): The frame that holds menu option buttons.
    """
    button1 = create_button(content_frame, "Daily Wellness Log",
                            lambda: on_click_effect(content_frame, button1, 1))

    button2 = create_button(content_frame, "BMI & Calories Calculator",
                            lambda: on_click_effect(content_frame, button2, 2))

    button3 = create_button(content_frame, "Mental Health Journal",
                            lambda:on_click_effect(content_frame,button3,3))

    button4 = create_button(content_frame, "Exit",
                            lambda: gs.on_close(gs.ROOT))

    button1.grid(row=0, column=0, padx=10, pady=10)
    button2.grid(row=1, column=0, padx=10, pady=10)
    button3.grid(row=2, column=0, padx=10, pady=10)
    button4.grid(row=3, column=0, padx=10, pady=10)


def create_button(parent: tk.Frame, text: str, command=None):
    """
    Creates a styled Tkinter button with default font settings.

    Args:
        parent (tk.Frame): The parent frame to attach the button to.
        text (str): The text to display on the button.
        command (function, optional): Callback function to execute on click.

    Returns:
        tk.Button: The created button widget.
    """
    return tk.Button(parent, text=text,
                     width=40, height=3, font=setting.font(FontFamily.ARIAL, FontSize.TEXT, FontStyle.BOLD),
                     command=command)


def on_click_effect(widget: tk.Widget, button: tk.Widget, option: int):
    """
    Disables the clicked button temporarily, then handles navigation based on the selected option.

    Args:
        widget (tk.Widget): The parent widget where the after() method is scheduled.
        button (tk.Widget): The button that was clicked.
        option (int): An integer indicating the action to take:
            - 1: Navigate to the Daily Wellness Log view.
    """
    button.configure(state="disabled")

    # Re-enable the button after 500ms (visual feedback)
    widget.after(500, lambda: button.configure(
        bg="SystemButtonFace", state="normal"))

    # Hide current view before navigation
    WidgetManager.hide_widget(menu_outer_frame)

    match option:
        case 1:
            dwlMenu.wellness_log_menu()
        case 2:
            calMenu.cal_menu()
        case 3:
            mtpMenu.mental_health_journal_menu()
        case _:
            log.view_logger.error("Invalid option")
