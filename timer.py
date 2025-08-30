import tkinter as tk
from tkinter import ttk, Spinbox
from timer_class import Timer, MainTimer  # assuming your Timer/MainTimer are here

root = tk.Tk()
root.title('Watering Timer')
root.geometry('800x600')
root.configure(bg="#f0f4f7")

# Notebook for tabs
notebook = ttk.Notebook(root)
notebook.pack(fill='both', expand=True, pady=10, padx=10)

tabs = []
timers = []

for i in range(4):
    tab = tk.Frame(notebook, bg="#f0f4f7")
    notebook.add(tab, text=f"Plant {i+1}")
    tabs.append(tab)

    # Minor timer (duration)
    tk.Label(tab, text='Watering duration:', font=("Arial", 14), bg="#f0f4f7").pack()
    minor_label = tk.Label(tab, text="00:00:00", font=("Courier", 18, "bold"), fg="#006699", bg="#f0f4f7")
    minor_label.pack(pady=5)
    minor_timer = Timer(root, minor_label, tab)

    # Main timer (watering in)
    tk.Label(tab, text='Watering plants in:', font=("Arial", 14), bg="#f0f4f7").pack(pady=10)
    main_label = tk.Label(tab, text="00:00:00", font=("Courier", 22, "bold"), fg="#cc0000", bg="#f0f4f7")
    main_label.pack(pady=5)
    main_timer = MainTimer(root, main_label, minor_timer)

    # Controls
    controls = tk.Frame(tab, pady=10, bg="#f0f4f7")
    controls.pack()
    tk.Button(controls, text='Set', command=main_timer.set, width=10, bg="#e0e0e0").grid(row=0, column=0, padx=5)
    tk.Button(controls, text='Start', command=main_timer.start, width=10, bg="#c7f0c7").grid(row=0, column=1, padx=5)
    tk.Button(controls, text='Stop', command=main_timer.stop, width=10, bg="#f5a3a3").grid(row=0, column=2, padx=5)

    timers.append((main_timer, minor_timer))

root.mainloop()
