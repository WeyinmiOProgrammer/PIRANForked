import tkinter as tk

# basic window setup
window = tk.Tk()
window.title("Particles In ResonANce")
window.geometry("640x360")

# page content
title = tk.Label(window, text="Particles In ResonANce")
title.pack()

options = tk.Listbox(window)
options.pack()

options.insert(tk.END, "Local diffusion coefficient - Glauert and Horne")
options.insert(tk.END, "Local diffusion coefficient - Cunningham")
options.insert(tk.END, "Bounce averaged diffusion coefficient - Glauert and Horne")
options.insert(tk.END, "Bounce averaged diffusion coefficient - Cunningham")

# def selection():


confirm = tk.Button(window, text="Select")
confirm.pack()

window.mainloop()
