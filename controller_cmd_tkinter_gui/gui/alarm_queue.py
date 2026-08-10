import tkinter as tk
from tkinter import ttk

from . import style

_COLUMN_WIDTHS = {
    'Delay': 60,
    'Duration': 60,
    'Enable': 60
}

_COLUMNS = ('Alarm', 'Delay', 'Duration', 'Enable')


class AlarmQueue(tk.Frame):

    def __init__(self, parent):
        super().__init__(parent)

        # widgets
        title_label = tk.Label(self, text='Queue')
        self._alarm_tree = ttk.Treeview(self, show='headings', columns=_COLUMNS)

        # create columns
        for column_name in _COLUMNS:
            self._alarm_tree.heading(column=column_name, text=column_name)

        # size columns
        self._alarm_tree.column('Alarm', stretch=True)
        for column_name in _COLUMNS[1:]:
            self._alarm_tree.column(column_name, width=60)

        # arrange
        title_label.grid(row=0, column=0)
        self._alarm_tree.grid(row=1, column=0)

        # expansion
        self._alarm_tree.grid_configure(sticky='nsew')
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)
