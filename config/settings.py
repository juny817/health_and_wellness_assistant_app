"""
config.settings

This module centralizes application-wide configuration constants, including:

- AppInfo: Global flags like debug mode and log settings.
- Path: Common file path definitions and path utilities.
- Window: Default UI window dimensions.
- Color, FontFamily, FontSize, FontStyle: Enumerations for consistent UI design.
- font(): Generates Tkinter-compatible font tuples.
- color(): Returns string values from Color enum.

It is intended to provide a single source of truth for styling, resource access, and app metadata,
helping to maintain consistency across the entire application.

Example usage:
    from config.settings import AppInfo, Path, font, color, Color
"""
# Standard library imports
import os
from enum import Enum

# Local application imports
import utils.debug_tools as log
from assets.path import BASE_DIR
from data.path import DATA_BASE_DIR


class AppInfo:
    """Application information and configuration flags."""
    NAME = "Health and Wellness Assistant App"
    DEBUG = True
    LOG_TO_FILE = True


class Path:
    """Holds commonly used file paths."""
    TASK_BAR_ICON = os.path.join(BASE_DIR, "task_bar_32x32.png")
    BACK_ICON = os.path.join(BASE_DIR, "back.png")

    @staticmethod
    def join(option: int, *paths):
        """
        Join one or more path components to a base directory.

        Args:
            choices (int or list[int]):
                Determines the base directory to join with.
                - 1: Use BASE_DIR
                - 2: Use DATA_BASE_DIR
            *paths (str):
                Additional path components to be joined.

        Returns:
            str: The final joined path string.

        Example:
            Path.join(1, "folder", "file.txt")
            → BASE_DIR/folder/file.txt
        """
        dir = ""
        match option:
            case 1:
                dir = BASE_DIR
            case 2:
                dir = DATA_BASE_DIR
            case _:
                log.app_logger.error("Invalid option")
        return os.path.join(dir, *paths)


class Filename:
    """Data filename with extension .json"""
    SLEEP_DATA = "sleep_data.json"
    MEALS_DATA = "meals_data.json"
    HYDRATION_DATA = "hydration_data.json"
    MOOD_DATA = "mood_data.json"
    MENTAL_HEALTH_DATA = "mh.json"


class Window:
    """Defines the default window dimensions."""
    WIDTH = 800
    HEIGHT = 600


class Color(Enum):
    """Color definitions for consistent UI theming."""
    LIGHT_GRAY = "lightgray",
    GRAY = "gray",
    GREEN = "green"
    LIGHT_GREEN = "lightgreen"
    DARK_GREEN = "darkgreen"
    RED = "red"
    WHITE = "white"
    LIGHT_BLUE = "lightblue"
    BLACK = "black"


class FontFamily(Enum):
    """Font family options for UI text."""
    ARIAL = "Arial"


class FontSize(Enum):
    """Standardized font sizes for headings and body text."""
    H1 = 32
    H2 = 24
    H3 = 20
    H4 = 16
    TEXT = 14


class FontStyle(Enum):
    """Font styles used for emphasis and decoration."""
    BOLD = "bold"
    ITALIC = "italic"


def font(family: FontFamily = FontFamily.ARIAL, size: FontSize = FontSize.TEXT, *styles: FontStyle) -> tuple[str, int, str]:
    """
    Generate a font specification tuple for use in Tkinter widgets.

    Args:
        family (FontFamily, optional):
            Font family to use (default is FontFamily.ARIAL).
        size (FontSize, optional):
            Font size, such as TEXT or H1 (default is FontSize.TEXT).
        *styles (FontStyle):
            Optional font styles, such as BOLD or ITALIC.

    Returns:
        tuple: A font tuple compatible with Tkinter, e.g., ('Arial', 14, 'bold italic').

    Example:
        font(FontFamily.ARIAL, FontSize.H1, FontStyle.BOLD, FontStyle.ITALIC)
        → ('Arial', 32, 'bold italic')
    """
    style_str = " ".join(s.value for s in styles)
    return (family.value, size.value, style_str)


def color(c: Color) -> str:
    """
    Convert a Color enum member to its string value.

    Args:
        c (Color):
            A member of the Color enum representing a UI color.

    Returns:
        str: The string representation of the color, e.g., "lightblue".

    Example:
        color(Color.LIGHT_BLUE) → "lightblue"
    """
    return c.value
