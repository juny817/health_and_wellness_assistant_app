import config.settings as setting
import tkinter as tk
from tkinter import messagebox
from .settings import AppInfo, Path, Window, Color


# Global variable to store the main Tk root instance
ROOT = None


def get_root():
    """
    Returns the singleton Tk root instance, creating and configuring it if necessary.

    Returns:
        Tk: The main Tkinter root window.
    """
    global ROOT
    if ROOT is None:
        ROOT = tk.Tk()
        AppRootConfigurator(ROOT).configure()
    return ROOT


def on_close(root: tk.Tk):
    """
    Handles the window close event, showing a confirmation dialog before exiting.

    Args:
        root (Tk): The Tkinter root window.
    """
    if messagebox.askokcancel("Exit", "Are you sure you want to exit?"):
        root.destroy()


class AppRootConfigurator:
    """
    Configures the root Tkinter window with title, icon, size, appearance, and close behavior.
    """

    def __init__(self, root: tk.Tk):
        """
        Initializes the configurator with the given Tk root.

        Args:
            root (Tk): The main application window to configure.
        """
        self.root = root

    def configure(self):
        """
        Applies all configuration settings to the root window.
        """
        self.set_title_and_icon()
        self.set_window_size_and_position()
        self.set_appearance()
        self.set_restrictions()

    def set_title_and_icon(self):
        """
        Sets the window title and icon.

        Args:
            root (Tk): The root window to apply settings to.
        """
        self.root.title(AppInfo.NAME)
        try:
            icon = tk.PhotoImage(file=Path.TASK_BAR_ICON, master=self.root)
            self.root.iconphoto(True, icon)
        except FileNotFoundError:
            print(f"[WARN] Icon file not found at: {Path.TASK_BAR_ICON}")
        except Exception as e:
            print(f"[ERROR] Failed to load icon: {e}")

    def set_window_size_and_position(self):
        """
        Sets the window size and centers it on the screen.
        """
        centerX = int((self.root.winfo_screenwidth() / 2) - (Window.WIDTH / 2))
        centerY = int((self.root.winfo_screenheight() / 2) -
                      (Window.HEIGHT / 2))
        self.root.geometry(
            f"{Window.WIDTH}x{Window.HEIGHT}+{centerX}+{centerY}")

    def set_appearance(self):
        """
        Configures the window background color and highlights.
        """
        self.root.configure(bg=Color.LIGHT_BLUE.value,
                            highlightbackground=setting.color(Color.RED),
                            highlightcolor=setting.color(Color.GREEN),
                            highlightthickness=2)

    def set_restrictions(self):
        """
        Sets window restrictions such as non-resizability and close protocol.
        """
        self.root.resizable(False, False)
        self.root.attributes("-topmost", False)
        self.root.protocol("WM_DELETE_WINDOW", lambda: on_close(self.root))


class WidgetManager:
    """
    A utility class for managing widget visibility.
    """
    @staticmethod
    def hide_widget(frame: tk.Widget):
        """
        Hides a widget from view, regardless of its layout method.

        Args:
            frame (Widget): The widget to hide.
        """
        frame.pack_forget()
        frame.grid_forget()
        frame.place_forget()

    @staticmethod
    def show_widget(widget: tk.Widget, layout=lambda w: w.pack()):
        """
        Shows a widget using the provided layout function (default: pack()).

        Args:
            widget (Widget): The widget to show (e.g., Frame, Button, Label, etc.).
            layout (function): A layout function that determines how the widget is displayed.
                            Defaults to widget.pack().
        """
        layout(widget)
