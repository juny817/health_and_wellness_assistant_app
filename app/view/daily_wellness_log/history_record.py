"""
history_record.py

Provides the UI layout and logic for displaying history records of various daily wellness logs
(e.g., sleep, meals, hydration, mood). Includes a scrollable view, back navigation, and dynamic record count.

Features:
- Title and description area.
- Dynamic back button (with icon support).
- Scrollable list of user records.
- Real-time scroll binding and record count updates.
"""
# Standard library imports
import os
import tkinter as tk

# Local application imports
import app.view.daily_wellness_log.hydration_record as hr_view
import app.view.daily_wellness_log.meals_record as mr_view
import app.view.daily_wellness_log.mood_record as mood_view
import app.view.daily_wellness_log.sleep_record as sr_view
import utils.debug_tools as log
import utils.helper as helper
import config.gui_settings as gs
import config.settings as setting
from config.gui_settings import WidgetManager
from config.settings import Color, FontFamily, FontSize, FontStyle, Path

# Outer frame for the history UI screen
history_outer_frame = None

# Background color of the current screen
bg_color = None

# Total number of sleep records, updated dynamically
ttl_record = 0


def history_record_ui(title_content: str, desc_content: str, option: int):
    """
    Initializes the full History UI page, including:
    - Title section
    - Description with record count and back button
    - Scrollable content listing all saved records

    Args:
        title_content (str): Title text to display at the top.
        desc_content (str): Descriptive text under the title.
        option (int): Determines which type of record to load (1=sleep, 2=meals, etc.).
    """
    global history_outer_frame
    history_outer_frame = tk.Frame(
        gs.ROOT,  bg=setting.color(Color.LIGHT_BLUE))

    WidgetManager.show_widget(
        history_outer_frame, lambda w: w.pack(fill="both", expand=True))

    global bg_color
    bg_color = history_outer_frame["bg"]

    # StringVar to display total record count dynamically
    record_count_var = tk.StringVar()
    record_count_var.set(f"Total Record: {ttl_record}")

    title_frame = tk.Frame(history_outer_frame)
    title_frame.pack()
    init_title(title_frame, title_content)

    desc_frame = tk.Frame(history_outer_frame, bg=bg_color, width=50, height=1)
    desc_frame.pack(expand=False, fill="x")
    init_desc(desc_frame, record_count_var, desc_content, option)

    content_frame = tk.Frame(history_outer_frame, bg=bg_color)
    content_frame.pack(fill="both", expand=True)
    init_content(content_frame, record_count_var, option)


def init_title(title_frame: tk.Frame, title_content: str):
    """
    Sets the title label and its underline within the given frame.

    Args:
        title_frame (tk.Frame): Frame to contain the title.
        title_content (str): Title text to display.
    """
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    label = tk.Label(title_frame, text=title_content, font=title_font,
                     width=50, height=1)
    label.pack()

    underline = tk.Frame(title_frame, height=2,
                         width=label.winfo_reqwidth(), bg=setting.color(Color.BLACK))
    underline.pack()


def init_desc(desc_frame: tk.Frame, var: tk.StringVar, desc_content: str, option: int):
    """
    Sets up the description section including:
    - A back button (with icon fallback)
    - Description label
    - Dynamic total record count label

    Args:
        desc_frame (tk.Frame): Parent frame for the description section.
        var (tk.StringVar): Tkinter variable to bind record count updates.
        desc_content (str): Description message to display.
        option (int): Determines the back-navigation destination.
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
                command=lambda: on_click_effect(desc_frame, button, option)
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
                command=lambda: on_click_effect(desc_frame, button, option)
            )
        return button
    back_button = create_back_button()
    back_button.pack(side="left", padx=0)

    desc_font = setting.font(FontFamily.ARIAL, FontSize.H4, FontStyle.ITALIC)
    label = tk.Label(
        desc_frame,
        text=desc_content,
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


def init_content(content_frame: tk.Frame, var: tk.StringVar, option: int):
    """
    Initializes the scrollable content area and populates it with user records.

    - Binds vertical scrolling based on content height.
    - Dynamically updates total record count.
    - Displays a placeholder message if no records are available.

    Args:
        content_frame (tk.Frame): Frame where the scrollable canvas is created.
        var (tk.StringVar): Bound to record count label for dynamic updates.
        option (int): Record type identifier for reading correct file.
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
    records = helper.read_from_file(option)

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
                             font=record_font,
                             bg=light_gray,
                             anchor="w",
                             justify="left",
                             fg=black,
                             wraplength=750
                             )
            label.pack(pady=5)

    # Update the StringVar with total record count
    var.set(f"Total Record: {ttl_record}")


def on_click_effect(widget: tk.Widget, button: tk.Widget, option: int):
    """
    Handles the back button click with visual feedback, then navigates to the corresponding UI.

    Args:
        widget (tk.Widget): Widget to schedule delayed button re-enable.
        button (tk.Widget): The clicked back button.
        option (int): Identifier to choose the destination UI:
            - 1: Sleep Record
            - 2: Meals Record
            - 3: Hydration Record
            - 4: Mood Record
    """
    button.configure(state="disabled")
    widget.after(500, lambda: button.configure(
        bg="SystemButtonFace", state="normal"))
    WidgetManager.hide_widget(history_outer_frame)
    match option:
        case 1:
            sr_view.sleep_record_ui()
        case 2:
            mr_view.meals_record_ui()
        case 3:
            hr_view.hydration_record_ui()
        case 4:
            mood_view.mood_record_ui()
        case _:
            log.view_logger.debug("Invalid option")
