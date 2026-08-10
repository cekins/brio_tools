import tkinter as tk

from . import style


class _NumericalEntry(tk.Frame):

    def __init__(self, parent, conf: dict, field_name: str):
        super().__init__(parent)

        # create variable to hold value
        self.value = tk.IntVar(value=conf['defaults'][field_name])

        title = tk.Label(self, text=field_name.capitalize())
        self._entry = tk.Spinbox(self, width=8,
                                 from_=conf['limits'][field_name]['min'],
                                 to=conf['limits'][field_name]['max'],
                                 textvariable=self.value)

        # arrange
        title.pack()
        self._entry.pack()


class AlarmOptions(tk.Frame):

    def __init__(self, parent, conf):

        default_duration = conf['defaults']['duration']
        default_enable = conf['defaults']['enable']

        super().__init__(parent)

        # widgets
        delay_entry = _NumericalEntry(self, conf, 'delay')
        duration_entry = _NumericalEntry(self, conf, 'duration')
        enable_checkbox = tk.Checkbutton(self, text='Enable')
        add_button = tk.Button(self, text='Add', width=20)

        # set defaults
        if default_enable:
            enable_checkbox.select()
        else:
            enable_checkbox.deselect()

        # arrange
        delay_entry.grid(row=0, column=0)
        duration_entry.grid(row=0, column=1)
        enable_checkbox.grid(row=0, column=2)
        add_button.grid(row=0, column=3)

        # expand
        enable_checkbox.grid_configure(sticky='s')
        add_button.grid_configure(sticky='s')

        # pad
        for child_widget in self.winfo_children():
            child_widget.grid_configure(padx=style.PADX, pady=style.PADY)
