"""
Module: wellness_log_menu.py

Defines the main navigation menu for the Daily Wellness Log section.
Users can choose to log or review their wellness activities such as Sleep, Meals, Hydration, and Mood.

Features:
- Title and subtitle section
- Dynamic back button (with optional icon)
- Menu buttons for each wellness category
- Navigation logic to different tracking interfaces
"""
# Standard library imports
import os
import tkinter as tk

# Local application imports
import app.view.menu as menu
import app.view.daily_wellness_log.hydration_record as hr_view
import app.view.daily_wellness_log.meals_record as mr_view
import app.view.daily_wellness_log.mood_record as mood_view
import app.view.daily_wellness_log.sleep_record as sr_view
import config.gui_settings as gs
import config.settings as setting
import utils.debug_tools as log
from config.gui_settings import WidgetManager
from config.settings import Color, FontFamily, FontSize, FontStyle, Path


log_outer_frame = None
bg_color = None


def wellness_log_menu():
    """
    Initializes and displays the Daily Wellness Log menu page.

    Includes:
    - Title section
    - Description and back button
    - Buttons for each wellness tracking category
    """
    global log_outer_frame
    log_outer_frame = tk.Frame(gs.ROOT,  bg=setting.color(Color.LIGHT_BLUE))

    WidgetManager.show_widget(
        log_outer_frame, lambda w: w.pack(fill="both", expand=True))

    global bg_color
    bg_color = log_outer_frame["bg"]

    title_frame = tk.Frame(log_outer_frame)
    title_frame.pack()
    init_title(title_frame)

    desc_frame = tk.Frame(log_outer_frame, bg=bg_color, width=50, height=1)
    desc_frame.pack(expand=False, fill="x")
    init_desc(desc_frame)

    content_frame = tk.Frame(
        log_outer_frame, bg=bg_color)
    content_frame.pack(pady=10)
    init_content(content_frame)


def init_title(title_frame: tk.Frame):
    """
    Renders the title label and its underline within the given frame.

    Args:
        title_frame (tk.Frame): The container for the title.
    """
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    label = tk.Label(title_frame, text="Daily Wellness Log Menu", font=title_font,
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
        text="Track your daily wellness habits.",
        bg=bg_color,
        fg=setting.color(Color.RED),
        font=desc_font,
        width=30,
        height=1
    )
    label.pack(anchor="center", side="bottom", pady=(0, 10), padx=(0, 50))


def init_content(content_frame: tk.Frame):
    """
    Adds four main option buttons to the content area:
    - Sleep
    - Meals
    - Hydration
    - Mood

    Args:
        content_frame (tk.Frame): The container for menu buttons.
    """
    # Create buttons for each wellness category
    button1 = create_button(content_frame, "Sleep",
                            lambda: on_click_effect(content_frame, button1, 1))

    button2 = create_button(content_frame, "Meals",
                            lambda: on_click_effect(content_frame, button2, 2))

    button3 = create_button(content_frame, "Hydration",
                            lambda: on_click_effect(content_frame, button3, 3))

    button4 = create_button(content_frame, "Mood",
                            lambda: on_click_effect(content_frame, button4, 4))

    button1.grid(row=0, column=0, padx=10, pady=10)
    button2.grid(row=1, column=0, padx=10, pady=10)
    button3.grid(row=2, column=0, padx=10, pady=10)
    button4.grid(row=3, column=0, padx=10, pady=10)


def create_button(parent: tk.Frame, text: str, command=None):
    """
    Creates a styled button for wellness options.

    Args:
        parent (tk.Frame): The parent widget where the button is placed.
        text (str): The button label.
        command (Callable, optional): Function to invoke when the button is clicked.

    Returns:
        tk.Button: Configured Tkinter button widget.
    """
    return tk.Button(parent,
                     text=text,
                     width=40,
                     height=3,
                     font=setting.font(
                         FontFamily.ARIAL,
                         FontSize.TEXT,
                         FontStyle.BOLD
                     ),
                     command=command
                     )


def on_click_effect(widget: tk.Widget, button: tk.Widget, option: int):
    """
    Temporarily disables the clicked button, then navigates to the corresponding UI screen.

    Args:
        widget (tk.Widget): Used to schedule re-enabling of the button.
        button (tk.Widget): The clicked button.
        option (int): Navigation target:
            - 0: Return to main menu
            - 1: Sleep Record
            - 2: Meals Record
            - 3: Hydration Record
            - 4: Mood Record
    """
    button.configure(state="disabled")

    widget.after(500, lambda: button.configure(
        bg="SystemButtonFace", state="normal"))

    WidgetManager.hide_widget(log_outer_frame)

    match option:
        case 0:
            menu.main_menu()
        case 1:
            sr_view.sleep_record_ui()
        case 2:
            mr_view.meals_record_ui()
        case 3:
            hr_view.hydration_record_ui()
        case 4:
            mood_view.mood_record_ui()
        case _:
            log.view_logger.warning("Invalid option")
