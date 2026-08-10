import tkinter as tk
from tkinter import ttk

from . import style


class OutputConsole(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        # widgets
        title_label = tk.Label(self, text='History')
        self._text = tk.Text(self, wrap='word', width=1, height=1)

        # arrange
        title_label.grid(row=0, column=0)
        self._text.grid(row=1, column=0)

        # configure expansion to make text fill available space
        title_label.grid_configure(sticky='s')
        self._text.grid_configure(sticky='nsew')
        self.rowconfigure(1, weight=1)
        self.columnconfigure(0, weight=1)
