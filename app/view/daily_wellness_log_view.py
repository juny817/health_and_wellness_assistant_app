import tkinter as tk
import config.gui_settings as gs
import app.view.menu as m
import config.settings as setting
from config.gui_settings import WidgetManager
from config.settings import Color, FontFamily, FontSize, FontStyle

log_outer_frame = None


def wellness_log_ui():

    global log_outer_frame
    log_outer_frame = tk.Frame(gs.ROOT,  bg=setting.color(Color.LIGHT_BLUE))
    WidgetManager.show_widget(
        log_outer_frame, lambda w: w.pack(fill="both", expand=True))

    title_frame = tk.Frame(log_outer_frame)
    title_frame.pack()
    init_title(title_frame)

    content_frame = tk.Frame(
        log_outer_frame, bg=log_outer_frame["bg"])
    content_frame.pack(pady=50)
    init_content(content_frame)


def init_title(title_frame: tk.Frame):
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    label = tk.Label(title_frame, text="Daily Wellness Log", font=title_font,
                     width=50, height=1)
    label.pack()

    underline = tk.Frame(title_frame, height=2,
                         width=label.winfo_reqwidth(), bg=setting.color(Color.BLACK))
    underline.pack()


def init_content(content_frame: tk.Frame):
    """
    Initializes the content section with buttons.

    Args:
        content_frame (tk.Frame): The frame that holds menu option buttons.
    """
    button1 = create_button(content_frame, "Main Menu",
                            lambda: on_click_effect(content_frame, button1, 1))

    button1.grid(row=0, column=0, padx=10, pady=10)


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
    WidgetManager.hide_widget(log_outer_frame)
    match option:
        case 1:
            m.main_menu()
