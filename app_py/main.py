import multiprocessing as mp
import tkinter as tk
from gui import App


def main():
    root = tk.Tk()
    app = App(root)
    root.mainloop()


if __name__ == "__main__":
    mp.freeze_support()
    main()