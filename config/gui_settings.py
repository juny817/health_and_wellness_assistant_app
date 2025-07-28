"""
config.gui_settings.py

This module provides configuration and utility functions for initializing and managing 
the main Tkinter root window and its appearance.

Components:
-----------
1. `get_root()` - Returns the global singleton `tk.Tk` instance, initializing it if necessary.
2. `AppRootConfigurator` - Class for setting up the main window's title, icon, size, appearance, and restrictions.
3. `on_close(root)` - Handles the event when the window is requested to close, with confirmation dialog and logging.
4. `WidgetManager` - Utility class for showing and hiding Tkinter widgets across different layout managers.
"""
# Standard library imports
import tkinter as tk
from tkinter import messagebox

# Local application imports
import config.settings as setting
import utils.debug_tools as log
from .settings import AppInfo, Color, FontFamily, FontSize, FontStyle, Path, Window


# Global variable to store the main Tk root instance
ROOT = None


def on_close(root: tk.Tk):
    """
    Handle the window close event by prompting for confirmation.

    If the user confirms, the application will exit by destroying the root window.

    Args:
        root (tk.Tk): The main Tkinter root window to be closed.
    """
    if messagebox.askokcancel("Exit", "Are you sure you want to exit?"):
        root.destroy()
        log.app_logger.info("Tk instance destroyed")
        log.app_logger.info("Application closed")


def auto_close_popup(title: str, msg: str, delay: int = 3000):
    """
    Displays a temporary popup window with a message and auto-closes it after a delay.

    Args:
        title (str): The title of the popup window.
        msg (str): The message to display.
        delay (int, optional): Time in milliseconds before the popup closes automatically. Default is 3000.
    """
    pop_font = setting.font(FontFamily.ARIAL, FontSize.H4, FontStyle.BOLD)

    # Create the popup window
    popup = tk.Toplevel()
    popup.title(title)

    # Add message label
    tk.Label(popup, text=msg, padx=20, pady=10, font=pop_font).pack()

    # Ensure geometry is updated before measuring
    popup.update_idletasks()

    # Center the popup on screen with a vertical offset
    width, height = popup.winfo_width(), popup.winfo_height()
    screen_width, screen_height = ROOT.winfo_screenwidth(), ROOT.winfo_screenheight()
    x = int((screen_width / 2) - (setting.Window.WIDTH / 2))
    y = int((screen_height / 2) - (setting.Window.HEIGHT / 2)) - 100
    popup.geometry(f"{width}x{height}+{x}+{y}")

    # Auto-close after delay
    popup.after(delay, popup.destroy)


def confirm_msg(title: str, msg: str) -> bool:
    """
    Display a Yes/No confirmation dialog with a custom title and message.

    Args:
        title (str): The title of the popup window.
        msg (str): The message displayed in the dialog.

    Returns:
        bool: True if the user clicks 'Yes', False otherwise.
    """
    result = messagebox.askyesno(title, msg)
    return result


def get_root():
    """
    Get or create the singleton Tk root instance.

    If the root window has not been created yet, this function initializes it 
    and applies configuration using AppRootConfigurator.

    Returns:
        tk.Tk: The main Tkinter root window instance.
    """
    global ROOT
    if ROOT is None:
        ROOT = tk.Tk()
        AppRootConfigurator(ROOT).configure()
    return ROOT


class AppRootConfigurator:
    """
    A utility class for configuring the main Tkinter root window.

    Applies application-level settings including title, icon, window size,
    appearance (e.g. background color), and behavior (e.g. close protocol).
    """

    def __init__(self, root: tk.Tk):
        """
        Initialize the configurator with the given Tk root window.

        Args:
            root (tk.Tk): The main application window to configure.
        """
        self.root = root

    def configure(self):
        """
        Apply all configuration settings to the root window.
        This includes title, icon, size, position, appearance, and restrictions.
        """
        self.set_title_and_icon()
        self.set_window_size_and_position()
        self.set_appearance()
        self.set_restrictions()
        log.app_logger.info("Window initialized")

    def set_title_and_icon(self):
        """
        Set the window title and application icon.

        Tries to load the icon from Path.TASK_BAR_ICON. 
        Logs warnings if the icon file is missing or cannot be loaded.
        """
        self.root.title(AppInfo.NAME)
        try:
            icon = tk.PhotoImage(file=Path.TASK_BAR_ICON, master=self.root)
            self.root.iconphoto(True, icon)
        except FileNotFoundError:
            log.app_logger.error("Image icon file not found")
        except Exception:
            log.app_logger.error("Failed to load icon")

    def set_window_size_and_position(self):
        """
        Set the initial size of the window and center it on the screen.
        """
        centerX = int((self.root.winfo_screenwidth() / 2) - (Window.WIDTH / 2))
        centerY = int((self.root.winfo_screenheight() / 2) -
                      (Window.HEIGHT / 2))
        self.root.geometry(
            f"{Window.WIDTH}x{Window.HEIGHT}+{centerX}+{centerY}")

    def set_appearance(self):
        """
        Configure the background color and visual highlights of the window.
        """
        self.root.configure(bg=Color.LIGHT_BLUE.value,
                            highlightbackground=setting.color(Color.RED),
                            highlightcolor=setting.color(Color.GREEN),
                            highlightthickness=2)

    def set_restrictions(self):
        """
        Apply window restrictions such as disabling resizing 
        and binding the close button to a custom exit handler.
        """
        self.root.resizable(False, False)
        self.root.attributes("-topmost", False)
        self.root.protocol("WM_DELETE_WINDOW", lambda: on_close(self.root))


class WidgetManager:
    """
    A utility class for managing the visibility of Tkinter widgets.

    Provides methods to hide or show widgets, regardless of their layout manager.
    """
    @staticmethod
    def hide_widget(widget: tk.Widget):
        """
        Hide a widget from the GUI, regardless of the layout method used.

        This method calls pack_forget(), grid_forget(), and place_forget()
        to ensure the widget is removed from view, regardless of which geometry
        manager (pack, grid, or place) was used.

        Args:
            widget (tk.Widget): The widget to hide.
        """
        widget.pack_forget()
        widget.grid_forget()
        widget.place_forget()

    @staticmethod
    def show_widget(widget: tk.Widget, layout=lambda w: w.pack()):
        """
        Show a widget using the specified layout function.

        The default layout method is pack(), but a custom layout function 
        (e.g., lambda w: w.grid(row=0, column=0)) can be provided to control 
        how the widget appears in the GUI.

        Args:
            widget (tk.Widget): The widget to show (e.g., Frame, Button, Label).
            layout (callable, optional): A layout function that positions the widget.
                                         Defaults to lambda w: w.pack().
        """
        layout(widget)
