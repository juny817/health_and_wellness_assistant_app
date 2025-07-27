"""
Module: sleep_history.py
Description: Provides the UI for displaying a user's sleep history records.

This module includes:
- The main layout for the Sleep History page.
- Title and description sections.
- A scrollable content area that lists all past sleep records.
- Dynamic handling of scrollbar visibility and mouse wheel binding.
"""
# Standard library imports
import os
import tkinter as tk

# Local application imports
import app.controller.daily_wellness_log.sleep_record as sr_ctrl
import app.view.daily_wellness_log.sleep_record as sr_view
import config.gui_settings as gs
import config.settings as setting
from config.gui_settings import WidgetManager
from config.settings import Color, FontFamily, FontSize, FontStyle, Path

# Outer frame for the sleep history UI screen
sh_outer_frame = None

# Background color of the current screen
bg_color = None

# Total number of sleep records, updated dynamically
ttl_record = 0


def sleep_history_ui():
    """
    Initializes the Sleep History UI screen.
    This includes the title, description, and scrollable content area.
    """
    global sh_outer_frame
    sh_outer_frame = tk.Frame(gs.ROOT,  bg=setting.color(Color.LIGHT_BLUE))

    WidgetManager.show_widget(
        sh_outer_frame, lambda w: w.pack(fill="both", expand=True))

    global bg_color
    bg_color = sh_outer_frame["bg"]

    # StringVar to display total record count dynamically
    record_count_var = tk.StringVar()
    record_count_var.set(f"Total Record: {ttl_record}")

    title_frame = tk.Frame(sh_outer_frame)
    title_frame.pack()
    init_title(title_frame)

    desc_frame = tk.Frame(sh_outer_frame, bg=bg_color, width=50, height=1)
    desc_frame.pack(expand=False, fill="x")
    init_desc(desc_frame, record_count_var)

    content_frame = tk.Frame(sh_outer_frame, bg=bg_color)
    content_frame.pack(fill="both", expand=True)
    init_content(content_frame, record_count_var)


def init_title(title_frame: tk.Frame):
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    label = tk.Label(title_frame, text="Sleep History", font=title_font,
                     width=50, height=1)
    label.pack()

    underline = tk.Frame(title_frame, height=2,
                         width=label.winfo_reqwidth(), bg=setting.color(Color.BLACK))
    underline.pack()


def init_desc(desc_frame: tk.Frame, var: tk.StringVar):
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
        text="Here is your history sleep record",
        bg=bg_color,
        fg=setting.color(Color.RED),
        font=desc_font,
        width=30,
        height=1)
    label.pack(anchor="center", side="left", pady=(0, 0), padx=(150, 0))

    # Dynamic label showing the total number of sleep records on the righ
    count_font = setting.font(FontFamily.ARIAL, FontSize.TEXT, FontStyle.BOLD)
    count_label = tk.Label(
        desc_frame,
        textvariable=var,  # Bound to StringVar, updates automatically
        font=count_font,
        bg=bg_color)
    count_label.pack(padx=(0, 10), side="right")


def init_content(content_frame: tk.Frame, var: tk.StringVar):
    """
    Initializes the scrollable content area within the given frame.
    Displays sleep records from file, and enables vertical scrolling when needed.
    Updates the `var` StringVar to show the total number of records.

    Args:
        content_frame (tk.Frame): The parent frame to place the scrollable content.
        var (tk.StringVar): A tkinter variable to update with total record count.
    """
    # Create canvas to allow scrolling of child widgets
    canvas = tk.Canvas(content_frame, bg=bg_color)
    canvas.pack(side="left", fill="both", expand=True)

    # Vertical scrollbar for the canvas
    scrollbar = tk.Scrollbar(
        content_frame,
        orient="vertical",
        command=canvas.yview
    )
    scrollbar.pack(side="right", fill="y")

    # Link scrollbar to canvas
    canvas.configure(yscrollcommand=scrollbar.set)

    # Frame inside the canvas which holds actual widgets (records)
    scrollable_frame = tk.Frame(canvas)

    # Add the internal frame into the canvas
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")

    # Configure scrollregion and mousewheel binding based on content size
    def on_configure(event):
        canvas_height = canvas.winfo_height()
        # bounding box of everything in canvas
        content_bbox = canvas.bbox("all")

        if content_bbox:
            content_height = content_bbox[3] - content_bbox[1]
            if content_height > canvas_height:
                # Bind/unbind mousewheel depending on overflow
                canvas.bind_all("<MouseWheel>", _on_mousewheel)
            else:
                canvas.unbind_all("<MouseWheel>")
        # Update scrollregion so canvas knows the full scrollable area
        canvas.configure(scrollregion=content_bbox)

    # Mousewheel scroll handler
    def _on_mousewheel(event):
        canvas.yview_scroll(-1 * int(event.delta / 120), "units")

    # Bind configuration changes (resizing, content changes) to scroll update
    scrollable_frame.bind("<Configure>", on_configure)

    # Read sleep records from file (list of strings)
    records = sr_ctrl.read_from_file()
    record_font = setting.font(FontFamily.ARIAL, FontSize.H4)

    light_gray = setting.color(Color.LIGHT_GRAY)
    black = setting.color(Color.BLACK)

    global ttl_record

    # If no records exist, show a message
    if not records:
        ttl_record = 0
        label = tk.Label(scrollable_frame,
                         text=f"You haven't add any record!",
                         width=32,
                         height=1,
                         font=setting.font(FontFamily.ARIAL, FontSize.H1),
                         bg=light_gray,
                         fg=black
                         )
        label.pack(pady=5, anchor="center")
    else:
        # Otherwise, display each record with numbering
        ttl_record = len(records)
        for index, r in enumerate(records, start=1):
            label = tk.Label(scrollable_frame,
                             text=f"{index}. {r}",
                             width=70,
                             height=2,
                             font=record_font,
                             bg=light_gray,
                             anchor="w",
                             justify="left",
                             fg=black
                             )
            label.pack(pady=5)

    # Update the StringVar with total record count
    var.set(f"Total Record: {ttl_record}")


def on_click_effect(widget: tk.Widget, button: tk.Widget, option: int):
    """
    Disables the clicked button temporarily, then handles navigation based on the selected option.

    Args:
        widget (tk.Widget): The parent widget where the after() method is scheduled.
        button (tk.Widget): The button that was clicked.
        option (int): An integer indicating the action to take:
            - 0: Navigate to the Sleep Record UI.
    """
    button.config(state="disabled")
    widget.after(500, lambda: button.config(
        bg="SystemButtonFace", state="normal"))
    WidgetManager.hide_widget(sh_outer_frame)
    match option:
        case 0:
            sr_view.sleep_record_ui()
