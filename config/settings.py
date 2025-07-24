import os
from assets.path import BASE_DIR
from enum import Enum


class AppInfo:
    """Application information and configuration flags."""
    NAME = "Health and Wellness Assistant App"
    DEBUG = True


class Path:
    """Holds commonly used file paths."""
    TASK_BAR_ICON = os.path.join(BASE_DIR, "task_bar_32x32.png")


class Window:
    """Defines the default window dimensions."""
    WIDTH = 800
    HEIGHT = 600


class Color(Enum):
    """Color definitions for consistent UI theming."""
    LIGHT_GRAY = "lightgray"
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


def font(family: FontFamily = FontFamily.ARIAL, size: FontSize = FontSize.TEXT, *styles: FontStyle):
    """
    Returns a tuple representing a font specification.

    Args:
        family (FontFamily): The font family (e.g., Arial).
        size (FontSize): The font size (e.g., TEXT, H1).
        *styles (FontStyle): Optional styles (e.g., BOLD, ITALIC).

    Returns:
        tuple: A font tuple compatible with Tkinter, e.g. ('Arial', 14, 'bold italic').
    """
    style_str = " ".join(s.value for s in styles)
    return (family.value, size.value, style_str)


def color(c: Color) -> str:
    """
    Converts a Color enum to its string value.

    Args:
        c (Color): A color enum.

    Returns:
        str: The string representation of the color (e.g., "lightblue").
    """
    return c.value
