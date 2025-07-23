from tkinter import *
from config.gui_settings import *
from config.settings import *

root = Tk()
label = Label(root, text=f"Welcome to {APP_NAME}")


def main_menu():
    main_menu_gui_configure_root(root=root)
    label.pack(pady=10)

    btn = Button(root, text="Click here", command=say_hello)
    btn.pack(pady=5)
    root.mainloop()


def say_hello():
    label.config(text="Hi")
