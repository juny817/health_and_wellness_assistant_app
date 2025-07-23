from tkinter import *
from tkinter import messagebox
from .settings import *


def on_close(root: Tk):
    if messagebox.askokcancel("Quit", "Confirm to quit?"):
        root.destroy()


def main_menu_gui_configure_root(root: Tk):

    # calculate screen center point
    centerX = int((root.winfo_screenwidth() / 2) - (WINDOW_WIDTH / 2))
    centerY = int((root.winfo_screenheight() / 2) - (WINDOW_HEIGHT / 2))

    # title and icon
    root.title(APP_NAME)
    root.iconphoto(True, PhotoImage(file=TASK_BAR_ICON_PATH))

    # window size and position
    root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}+{centerX}+{centerY}")

    # appearance
    root.configure(bg=LIGHT_GRAY,  highlightbackground=RED,
                   highlightcolor=GREEN, highlightthickness=2)

    # restriction
    root.resizable(False, False)
    root.attributes("-topmost", False)
    root.protocol("WM_DELETE_WINDOW", lambda: on_close(root))
