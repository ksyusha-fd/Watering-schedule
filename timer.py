import tkinter as tk
from tkinter import ttk
from timer_class import Timer, MainTimer  # using your updated Timer class

root = tk.Tk()
root.title("Watering Timer")
root.geometry("1000x700")
root.configure(bg="#f0f4f7")

plants = []

for i in range(4):
    # Each plant section in a 2x2 grid
    plant_frame = tk.Frame(root, bg="#ffffff", relief="groove", bd=2, padx=10, pady=10)
    plant_frame.grid(row=i // 2, column=i % 2, sticky="nsew", padx=10, pady=10)

    # Left side for timers and labels
    timers_side = tk.Frame(plant_frame, bg="#ffffff")
    timers_side.pack(side="left", fill="y", padx=5)

    tk.Label(timers_side, text=f"Plant {i+1}", font=("Arial", 16, "bold"), bg="#ffffff").pack(pady=5)

    # Minor timer (duration)
    tk.Label(timers_side, text="Duration:", font=("Arial", 12), bg="#ffffff").pack()
    minor_label = tk.Label(timers_side, text="00:00:00", font=("Courier", 14, "bold"), fg="#006699", bg="#ffffff")
    minor_label.pack(pady=2)
    minor_timer = Timer(timers_side, minor_label, plant_frame)

    # Main timer (watering in)
    tk.Label(timers_side, text="Watering in:", font=("Arial", 12), bg="#ffffff").pack(pady=5)
    main_label = tk.Label(timers_side, text="00:00:00", font=("Courier", 16, "bold"), fg="#cc0000", bg="#ffffff")
    main_label.pack(pady=2)
    main_timer = MainTimer(timers_side, main_label, minor_timer)

    # Controls on the right side
    controls = tk.Frame(plant_frame, bg="#ffffff")
    controls.pack(side="right", fill="both", expand=True, padx=5)

    tk.Button(controls, text="Set", command=main_timer.set, width=8, bg="#e0e0e0").grid(row=0, column=0, padx=5, pady=5)
    tk.Button(controls, text="Start", command=main_timer.start, width=8, bg="#c7f0c7").grid(row=0, column=1, padx=5, pady=5)
    tk.Button(controls, text="Stop", command=main_timer.stop, width=8, bg="#f5a3a3").grid(row=0, column=2, padx=5, pady=5)

    plants.append((main_timer, minor_timer))

# Configure grid weights
for r in range(2):
    root.rowconfigure(r, weight=1)
for c in range(2):
    root.columnconfigure(c, weight=1)

root.mainloop()
