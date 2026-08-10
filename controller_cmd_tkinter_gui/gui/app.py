import tkinter as tk
from tkinter import ttk

from .alarm_selector import AlarmSelector
from .alarm_options import AlarmOptions
from .alarm_queue import AlarmQueue
from .output_console import OutputConsole
from . import style
from .debug import set_gui_debug_mode

_TITLE = 'Alarm GUI'
_DIMENSIONS = '900x400'


class App(tk.Tk):

    def __init__(self, conf: dict, debug=False):
        if debug:
            set_gui_debug_mode()

        super().__init__()

        # style
        self.title(_TITLE)
        self.geometry(_DIMENSIONS)

        # create sub-components
        alarm_selector = AlarmSelector(self, conf)
        alarm_options = AlarmOptions(self, conf)
        alarm_queue = AlarmQueue(self)
        output_console = OutputConsole(self)

        # arrange sub-components
        alarm_selector.grid(row=0, column=0, rowspan=2)
        alarm_options.grid(row=0, column=1)
        alarm_queue.grid(row=1, column=1)
        output_console.grid(row=0, rowspan=3, column=3)

        # expand
        alarm_selector.grid(sticky='nsew')
        alarm_queue.grid_configure(sticky='nsew')
        output_console.grid_configure(sticky='nsew')

        # pad components
        alarm_selector.grid_configure(pady=style.PADY, padx=style.PADX)
        output_console.grid_configure(pady=style.PADY, padx=style.PADX)

        self.columnconfigure(3, weight=1)


'''
# Create the main window


# add listbox
alarm_selector = tk.Frame(root)
alarm_selector_title = tk.Label(alarm_selector, text="Select Alarm")
alarm_selector_title.pack()
alarm_selector_box = tk.Listbox(alarm_selector, height=15)
alarm_selector_box.pack()
alarm_names = ['Pump Speed Error', 'Communication Error', 'High Power Error', 'Low Flow Error']
for alarm_name in alarm_names:
    alarm_selector_box.insert(tk.END, alarm_name)
alarm_selector.grid(row=0, rowspan=2, column=0, padx=10, pady=10)


# add alarm display
col_names = {
    'Alarm': 110,
    'Delay': 60,
    'Duration': 60,
    'Enable': 60
}
alarm_display = ttk.Treeview(root,show='headings', columns=list(col_names))
for col_name, width in col_names.items():
    alarm_display.heading(column=col_name, text=col_name)
    alarm_display.column(col_name, width=width)
alarm_display.grid(row=1, column=1, sticky='ew')

alarm_display.insert(parent='',index=tk.END, values=('Pump Speed Error', '15', '60', 'X'))
alarm_display.insert(parent='',index=tk.END, values=('Low Flow Error', '15', '60', 'X'))

# add alarm options
alarm_options = tk.Frame(root)

alarm_options_delay = tk.Frame(alarm_options)
tk.Label(alarm_options_delay, text='Delay').pack()
tk.Entry(alarm_options_delay, width=8).pack()
alarm_options_delay.pack(side=tk.LEFT, padx = 10, pady=10)

alarm_options_duration = tk.Frame(alarm_options)
tk.Label(alarm_options_duration, text='Duration').pack()
tk.Entry(alarm_options_duration, width=8).pack()
alarm_options_duration.pack(side=tk.LEFT, padx=10, pady=10)

alarm_enabled = tk.Frame(alarm_options)
tk.Checkbutton(alarm_enabled, text='Enable').pack()
alarm_enabled.pack(side=tk.LEFT, padx=10, pady=10)

alarm_add = tk.Button(alarm_options, text='Add', width=15).pack(side=tk.LEFT, padx=10, pady=10)


alarm_options.grid(row=0, column=1, padx=10, pady=10)



# port interface
port_interface = tk.Frame(root)


picker = tk.Frame(port_interface)
tk.Label(picker,text= 'Port').pack()
cb = ttk.Combobox(picker, width=10)
cb.insert(tk.END,string='COM3')
cb.pack()
picker.pack(side=tk.LEFT, pady=10, padx=10)

tk.Button(port_interface, text='UPLOAD', width=50, height=3).pack(side=tk.LEFT, pady=10, padx=10)

port_interface.grid(row=2, column=0, columnspan=2, padx=10, pady=10)


# add text
console = tk.Frame(root)
tk.Label(console,text='History').pack()
tk.Text(console, width=40).pack()
console.grid(row=0, rowspan=3, column=3, padx=10, pady=10)

'''
