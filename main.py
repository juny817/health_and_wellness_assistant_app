"""
Main entry, run this file to start program
"""
# Local application imports
import app.view.menu as menu
import config.gui_settings as gs
import utils.debug_tools as log


def main():
    log.init_logging()
    root = gs.get_root()
    menu.main_menu()
    log.app_logger.info("Application start")
    root.mainloop()


if __name__ == "__main__":
    main()
