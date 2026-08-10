import tkinter as tk


def set_gui_debug_mode():
    original_frame_init = tk.Frame.__init__

    def debug_frame_init(self, *args, **kwargs):
        kwargs.setdefault('bd', 3)
        kwargs.setdefault('relief', 'groove')

        original_frame_init(self, *args, **kwargs)

    tk.Frame.__init__ = debug_frame_init
