import tkinter as tk
from tkinter import ttk, Spinbox
from timer_class import Timer, MainTimer  # assuming your Timer/MainTimer are here

root = tk.Tk()
root.title('Watering Timer')
root.geometry('1000x800')
root.configure(bg="#f0f4f7")

timers = []

main_frame = tk.Frame(root, bg="#f0f4f7")
main_frame.pack(fill='both', expand=True, padx=10, pady=10)

main_frame.grid_rowconfigure(0, weight=1)
main_frame.grid_rowconfigure(1, weight=1)
main_frame.grid_columnconfigure(0, weight=1)
main_frame.grid_columnconfigure(1, weight=1)

# Configure custom button styles
style = ttk.Style()
style.configure('TButton', font=('Arial', 10), borderwidth='1')
style.map('TButton',
          foreground=[('active', 'black')],
          background=[('!active', '#e0e0e0'), ('active', '#c0c0c0')])

# Custom styles for Start, Stop, Set buttons
style.configure('Start.TButton', background='#c7f0c7', foreground='darkgreen')
style.map('Start.TButton', background=[('active', '#a7d0a7')])

style.configure('Stop.TButton', background='#f5a3a3', foreground='darkred')
style.map('Stop.TButton', background=[('active', '#d58383')])

style.configure('Set.TButton', background='#e0e0e0', foreground='black')
style.map('Set.TButton', background=[('active', '#c0c0c0')])

for i in range(4):
    plant_frame = tk.Frame(main_frame, bg="#e8eff5", bd=2, relief="groove", padx=10, pady=10)

    row = i // 2
    col = i % 2
    plant_frame.grid(row=row, column=col, sticky="nsew", padx=5, pady=5)

    tk.Label(plant_frame, text=f'Plant {i + 1}', font=("Arial", 16, "bold"), bg="#e8eff5", fg="#333333").pack(pady=5)

    # --- Minor Timer Section ---
    minor_section_frame = tk.Frame(plant_frame, bg="#e8eff5")
    minor_section_frame.pack(fill='x', pady=5)

    tk.Label(minor_section_frame, text='Watering duration:', font=("Arial", 12), bg="#e8eff5").pack(side='left',
                                                                                                    padx=(0, 10))
    minor_label = tk.Label(minor_section_frame, text="00:00:00", font=("Courier", 16, "bold"), fg="#006699",
                           bg="#e8eff5")
    minor_label.pack(side='left')
    minor_timer = Timer(plant_frame, minor_label, plant_frame)  # Pass plant_frame for parent_frame and section

    # The spinbox frame from minor_timer needs to be explicitly moved or repacked.
    # To place it correctly, we need to ensure the Timer class itself creates its spinbox frame inside `self.section`.
    # (This has been addressed in the updated Timer class above)

    # --- Main Timer Section ---
    main_section_frame = tk.Frame(plant_frame, bg="#e8eff5")
    main_section_frame.pack(fill='x', pady=5)

    tk.Label(main_section_frame, text='Watering plants in:', font=("Arial", 12), bg="#e8eff5").pack(side='left',
                                                                                                    padx=(0, 10))
    main_label = tk.Label(main_section_frame, text="00:00:00", font=("Courier", 20, "bold"), fg="#cc0000", bg="#e8eff5")
    main_label.pack(side='left')
    main_timer = MainTimer(plant_frame, main_label, minor_timer)  # Pass plant_frame for parent_frame

    # Controls
    controls = tk.Frame(plant_frame, pady=5, bg="#e8eff5")
    controls.pack(pady=5)
    ttk.Button(controls, text='Set', command=main_timer.set, width=8, style='Set.TButton').grid(row=0, column=0, padx=3)
    ttk.Button(controls, text='Start', command=main_timer.start, width=8, style='Start.TButton').grid(row=0, column=1,
                                                                                                      padx=3)
    ttk.Button(controls, text='Stop', command=main_timer.stop, width=8, style='Stop.TButton').grid(row=0, column=2,
                                                                                                   padx=3)

    timers.append((main_timer, minor_timer))

root.mainloop()