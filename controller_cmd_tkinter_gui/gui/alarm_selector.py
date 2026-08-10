import tkinter as tk

from . import style

_LABEL = 'Select Alarm'


class AlarmSelector(tk.Frame):

    def __init__(self, parent, conf: dict):
        alarms = conf['alarms']


        super().__init__(parent)

        # create sub-widgets
        label = tk.Label(self, text=_LABEL)
        self._list_box = tk.Listbox(self, width=20)

        # initialize data
        for alarm_name in alarms:
            self._list_box.insert(tk.END, alarm_name)

        # arrange
        label.grid(row=0, column=0)
        self._list_box.grid(row=1, column=0)

        # expand
        self._list_box.grid_configure(sticky='ns')
        self.rowconfigure(1, weight=1)
