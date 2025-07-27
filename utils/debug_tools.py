# Standard library imports
import logging
import os

# Local application imports
from logs.path import LOG_BASE_DIR


def init_logging():
    """
    Initializes the logging configuration:
    - Sets the log level based on the debug mode.
    - Formats the log output with timestamp, filename, line number, and message.
    - Optionally logs to a file if LOG_TO_FILE is enabled.
    - Ensures logging is only initialized once.
    """
    from config.settings import AppInfo
    root_logger = logging.getLogger()
    if root_logger.hasHandlers():
        # Logging is already configured; skip to prevent duplication.
        return

    log_config = {
        "level": logging.DEBUG if AppInfo.DEBUG else logging.INFO,
        "format": '[%(levelname)s] %(asctime)s - %(name)s - %(filename)s:%(lineno)d - %(message)s',
        "datefmt": '%H:%M:%S'
    }

    handlers = []

    # Terminal handler
    stream_handler = logging.StreamHandler()
    stream_handler.setFormatter(logging.Formatter(
        log_config["format"], datefmt=log_config["datefmt"]))
    handlers.append(stream_handler)

    # File handler
    if AppInfo.LOG_TO_FILE:
        from logging import FileHandler
        file_handler = FileHandler(os.path.join(
            LOG_BASE_DIR, "app.log"), mode='a')
        file_handler.setFormatter(logging.Formatter(
            log_config["format"], datefmt=log_config["datefmt"]))
        handlers.append(file_handler)

    logging.basicConfig(level=log_config["level"], handlers=handlers)
    app_logger.info("Logger initialized")


# Define separate loggers for different components/modules of the application
app_logger = logging.getLogger("AppLogger")
view_logger = logging.getLogger("ViewLogger")
model_logger = logging.getLogger("ModelLogger")
ctrl_logger = logging.getLogger("ControllerLogger")
setting_logger = logging.getLogger("SettingLogger")
gui_setting_logger = logging.getLogger("GUISettingLogger")
