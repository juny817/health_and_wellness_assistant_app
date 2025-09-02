# Standard Library Imports
import os
import tkinter as tk

# Local Application Imports
import app.view.menu as menu
import app.view.mental_health_journal.mh_history_record as hr_view
import app.controller.mental_health_ctrl.mental_health as mh_ctrl
import config.gui_settings as gs
import config.settings as setting
import utils.debug_tools as log
import utils.helper as helper
from config.gui_settings import WidgetManager
from config.settings import Color, FontFamily, FontSize, FontStyle, Path

# Globals for outer frame and background color
outer_frame = None
bg_color = None

def mental_health_journal_menu():
    """
    Initializes and displays the Mental Health Journal Menu UI.
    """
    global journal_outer_frame
    journal_outer_frame = tk.Frame(gs.ROOT, bg=setting.color(Color.LIGHT_BLUE))

    # Display the main outer frame
    WidgetManager.show_widget(
        journal_outer_frame, lambda w: w.pack(fill="both", expand=True)
    )

    global bg_color
    bg_color = journal_outer_frame["bg"]

    # Add title section
    title_frame = tk.Frame(journal_outer_frame)
    title_frame.pack()
    init_title(title_frame)

    # Add description section
    desc_frame = tk.Frame(journal_outer_frame, bg=bg_color, width=50, height=1)
    desc_frame.pack(expand=False, fill="x")
    init_desc(desc_frame)

    # Add main input form section
    content_frame = tk.Frame(journal_outer_frame, bg=bg_color)
    content_frame.pack(pady=10)
    init_content(content_frame)


def init_title(title_frame: tk.Frame):
    """
    Initializes and packs the title section of the UI.

    Args:
        title_frame (tk.Frame): The frame where the title is placed.
    """
    title_font = setting.font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD)

    # Title label
    label = tk.Label(title_frame, text="Mental Health Journal Menu", font=title_font,
                     width=50, height=1)
    label.pack()

    # Underline under the title
    underline = tk.Frame(title_frame, height=2,
                         width=label.winfo_reqwidth(), bg=setting.color(Color.BLACK))
    underline.pack()


def init_desc(desc_frame: tk.Frame):
    """
    Initializes the description section including navigation buttons and label.

    Args:
        desc_frame (tk.Frame): The frame for navigation and description.
    """

    def create_back_button() -> tk.Button:
        """
        Creates a back button, with an image if available, otherwise a text fallback.

        Returns:
            tk.Button: The back button widget.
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
            button.image = back_img  # Keep a reference to the image
        else:
            button = tk.Button(
                desc_frame,
                text="Back",
                bg=setting.color(Color.GRAY),
                bd=1,
                height=2,
                width=5,
                font=setting.font(FontFamily.ARIAL, FontSize.H4, FontStyle.BOLD),
                command=lambda: on_click_effect(desc_frame, button, 0)
            )
        return button

    # Create and display back button
    back_button = create_back_button()
    back_button.pack(side="left", padx=0)

    # Create and display History button
    btn_font = setting.font(FontFamily.ARIAL, FontSize.TEXT)
    history_btn = tk.Button(
        desc_frame,
        text="History Record",
        bg=setting.color(Color.GREEN),
        font=btn_font,
        fg=setting.color(Color.WHITE),
        command=lambda: on_click_effect(desc_frame, history_btn, 1)
    )
    history_btn.pack(side="right", padx=(0, 10))

    # Description label
    desc_font = setting.font(FontFamily.ARIAL, FontSize.TEXT, FontStyle.ITALIC)
    label = tk.Label(
        desc_frame,
        text="Record stress and energy level!",
        bg=bg_color,
        fg=setting.color(Color.RED),
        font=desc_font,
        width=30,
        height=1
    )
    label.pack(anchor="center", side="bottom", pady=(0, 10), padx=(0, 50))


def init_content(content_frame: tk.Frame):
    """
    Initializes the form where users input stress, energy, and reason.

    Args:
        content_frame (tk.Frame): The frame to hold the content UI.
    """

    # Callback to update energy prompt based on slider
    def change_energy_text(_):
        if value_energy.get() <= 3:
            energy_level_prompt.set("Cheer up, wonderful day ahead!")
        else:
            energy_level_prompt.set("You're feeling energized!")

    # Callback to update stress prompt based on slider
    def change_stress_text(_):
        if value_stress.get() <= 3:
            stress_level_prompt.set("Try to take a walk!")
        else:
            stress_level_prompt.set("Everything feels amazing today!")

    # Font setup
    label_font = setting.font(FontFamily.ARIAL, FontSize.H4, FontStyle.BOLD)
    prompt_font = setting.font(FontFamily.ARIAL, FontSize.TEXT, FontStyle.BOLD)

    # Energy level UI
    energy_level = "What is your energy scale? : "
    value_energy = tk.IntVar(value=1)
    energy_level_prompt = tk.StringVar()

    energy_level_label = tk.Label(content_frame, text=energy_level, bg=bg_color, font=label_font)
    energy_level_label.grid(row=0, column=0, padx=10, pady=10)

    energy_level_scale = tk.Scale(content_frame, variable=value_energy, from_=1, to=10,
                                  orient="horizontal", command=change_energy_text)
    energy_level_scale.grid(row=0, column=1, padx=10, pady=10)

    energy_level_prompt_label = tk.Label(content_frame, textvariable=energy_level_prompt,
                                         bg=bg_color, font=prompt_font, text="Hi!")
    energy_level_prompt_label.grid(row=2, column=1, padx=10, pady=10)

    # Stress level UI
    stress_level = "What is your stress scale? : "
    value_stress = tk.IntVar(value=1)
    stress_level_prompt = tk.StringVar()

    stress_level_label = tk.Label(content_frame, text=stress_level, bg=bg_color, font=label_font)
    stress_level_label.grid(row=3, column=0, padx=10, pady=10)

    stress_level_scale = tk.Scale(content_frame, variable=value_stress, from_=1, to=10,
                                  orient="horizontal", command=change_stress_text)
    stress_level_scale.grid(row=3, column=1, padx=10, pady=10)

    stress_level_prompt_label = tk.Label(content_frame, textvariable=stress_level_prompt,
                                         bg=bg_color, font=prompt_font, text="Hi!")
    stress_level_prompt_label.grid(row=4, column=1, padx=10, pady=10)

    # Reason input (Text Area)
    reason_label = tk.Label(content_frame, text="What Happened Today? :", bg=bg_color, font=label_font)
    reason_label.grid(row=5, column=0, padx=10, pady=10)

    reason_textarea = tk.Text(content_frame, width=40, height=5)
    reason_textarea.grid(row=5, column=1, padx=10, pady=10)

    # Submit Button
    entries = reason_textarea
    scales = [stress_level_scale, energy_level_scale]

    add_button = tk.Button(content_frame,
        text="Add Record",
        width=10,
        height=1,
        font=setting.font(FontFamily.ARIAL, FontSize.H4, FontStyle.BOLD),
        state="normal",
        command=lambda: add_record(entries, add_button, scales)
    )
    add_button.grid(row=6, columnspan=2, pady=20, padx=(100, 0))


def add_record(entry: tk.Text, add_button: tk.Button, scale: list[tk.Scale]):
    """
    Validates inputs, asks user for confirmation, saves the record, and shows result.

    Args:
        entry (tk.Text): The text widget containing the reason.
        scale (list[tk.Scale]): List containing stress and energy scale widgets.
        add_button (tk.Button): Button to disable upon success.
    """
    reason_text = entry.get("1.0", tk.END).strip()

    # Confirm before adding
    if not gs.confirm_msg("Add Record", "Confirm to add this record?"):
        return

    # Create record using controller
    record = mh_ctrl.return_class_data(
        stress_scale=scale[0],
        energy_scale=scale[1],
        reason=reason_text
    )
    if not record:
        return

    # Save record to file
    if helper.write_in_file(record, 5):
        gs.auto_close_popup("Successful", "Successfully added record!")
        reset_form(entry, scale, add_button)
    else:
        gs.auto_close_popup("Failed", "Failed to add record, please try again...")


def on_click_effect(widget: tk.Widget, button: tk.Widget, option: int):
    """
    Handles click effects and navigation from buttons.

    Args:
        widget (tk.Widget): Parent widget.
        button (tk.Widget): Clicked button.
        option (int): Navigation option.
            - 0: Back to main menu
            - 1: View history record
    """
    gs.ROOT.unbind_all("<Button-1>")  # Prevent multiple clicks
    button.configure(state="disabled")

    # Re-enable button after short delay
    widget.after(500, lambda: button.configure(bg="SystemButtonFace", state="normal"))

    # Hide current widget
    WidgetManager.hide_widget(journal_outer_frame)

    match option:
        case 0:
            menu.main_menu()
        case 1:
            hr_view.history_record_ui("Stress and Energy Level Record", "All of the records", 5)
        case _:
            log.view_logger.warning("Invalid option")


def reset_form(entries: tk.Text, scales: list[tk.Scale], action_button: tk.Button, default_scale_value: int = 1):
    """
    Resets the form inputs to default values.

    Args:
        entries (tk.Text): Text input to clear.
        scales (list[tk.Scale]): Scales to reset to default value.
        action_button (tk.Button): Button to disable.
        default_scale_value (int): Value to reset scales to. Default is 1.
    """
    entries.delete("1.0", tk.END)

    for scale in scales:
        scale.set(default_scale_value)

    action_button.config(state="disabled")
