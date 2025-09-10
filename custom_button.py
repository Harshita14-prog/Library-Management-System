import tkinter as tk

class HoverButton(tk.Button):
    def __init__(self, master, **kw):
        tk.Button.__init__(self, master=master, **kw)
        self.defaultBackground = self["background"]
        self.bind("<Enter>", self.on_enter)
        self.bind("<Leave>", self.on_leave)

    def on_enter(self, e):
        self['background'] = '#1e90ff'   # Dodger Blue
        self['foreground'] = 'white'

    def on_leave(self, e):
        self['background'] = self.defaultBackground
        self['foreground'] = 'black'
