"""
Main menu UI module for the application.

This module creates the main menu interface with several options,
including navigating to the daily wellness log, and exiting the application.
It initializes the main frame, title, and buttons, and handles user interaction
through visual feedback and navigation.

Modules used:
- tkinter
- app.view.daily_wellness_log_view
- config.settings
- config.gui_settings
"""

import tkinter as tk
import config.gui_settings as gs
import config.settings as setting
import app.view.daily_wellness_log_view as wLog
from config.settings import Color, FontStyle, FontFamily, FontSize, AppInfo
from config.gui_settings import WidgetManager

# Global frame that contains all the widgets in the main menu
menu_outer_frame = None


def main_menu():
    """
    Initializes and displays the main menu frame.

    This includes:
    - Title bar with app name.
    - A content frame with navigation buttons.
    """

    global menu_outer_frame
    menu_outer_frame = tk.Frame(gs.ROOT, bg=setting.color(Color.LIGHT_BLUE))
    WidgetManager.show_widget(
        menu_outer_frame, lambda w: w.pack(fill="both", expand=True))

    title_frame = tk.Frame(menu_outer_frame)
    title_frame.pack()
    init_title(title_frame)

    content_frame = tk.Frame(
        menu_outer_frame, bg=menu_outer_frame["bg"])
    content_frame.pack(pady=50)
    init_content(content_frame)


def init_title(title_frame: tk.Frame):
    """
    Initializes the title section of the main menu.

    Args:
        title_frame (tk.Frame): The frame that holds the title label and underline.
    """
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    label = tk.Label(title_frame, text=AppInfo.NAME,
                     font=title_font, width=50, height=1)
    label.pack()

    canvas = tk.Canvas(title_frame, height=2, width=label.winfo_reqwidth(
    ), bg=setting.color(Color.BLACK), highlightthickness=0)
    canvas.pack()


def init_content(content_frame: tk.Frame):
    """
    Initializes the content section with buttons.

    Args:
        content_frame (tk.Frame): The frame that holds menu option buttons.
    """

    btn_font = setting.font(FontFamily.ARIAL, FontSize.TEXT, FontStyle.BOLD)

    button1 = create_button(content_frame, "Daily Wellness Log",
                            lambda: on_click_effect(content_frame, button1, 1))

    button2 = create_button(content_frame, "Option 2")

    button3 = create_button(content_frame, "Option 3")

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
    button.config(state="disabled")
    widget.after(500, lambda: button.config(
        bg="SystemButtonFace", state="normal"))
    WidgetManager.hide_widget(menu_outer_frame)
    match option:
        case 1:
            wLog.wellness_log_ui()
