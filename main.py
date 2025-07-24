import config.gui_settings as gs
import app.view.menu as m


def main():
    root = gs.get_root()
    m.main_menu()
    root.mainloop()


if __name__ == "__main__":
    main()
