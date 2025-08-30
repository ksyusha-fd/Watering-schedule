import tkinter as tk
from tkinter import Spinbox, ttk
from PIL import Image, ImageTk

# set tick for timers
TICK = 1
# smoothness of progress animation
SMOOTH = 10


class Timer:
    def __init__(self, parent_frame, label, section):  # Renamed root to parent_frame
        self.parent_frame = parent_frame  # This will be the plant_frame
        self.label = label
        self.section = section  # This is also the plant_frame in this setup

        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "Watering.Horizontal.TProgressbar",
            troughcolor="#e8eff5",
            background="#4caf50",
        )

        # Progress bar should be inside the section (plant_frame)
        self.progress = ttk.Progressbar(
            self.section,  # Parent is now self.section
            length=250,  # Adjusted length for better fit
            mode='determinate',
            style="Watering.Horizontal.TProgressbar"
        )
        self.progress.pack(pady=5)

        # Frame for spinboxes should be inside the section (plant_frame)
        frame = tk.Frame(self.section, bg="#e8eff5", pady=5, padx=5, relief="groove", bd=1)
        frame.pack(pady=5)

        # Organize spinboxes in a grid within their frame
        self.hours_var = tk.StringVar(value='0')
        tk.Label(frame, text="Hours:", bg="#e8eff5").grid(row=0, column=0, padx=2)
        self.h_spin = Spinbox(frame, from_=0, to=72, width=3, textvariable=self.hours_var)  # Adjusted width
        self.h_spin.grid(row=0, column=1, padx=2)

        self.minutes_var = tk.StringVar(value='0')
        tk.Label(frame, text="Minutes:", bg="#e8eff5").grid(row=0, column=2, padx=2)
        self.m_spin = Spinbox(frame, from_=0, to=59, width=3, textvariable=self.minutes_var)  # Adjusted width
        self.m_spin.grid(row=0, column=3, padx=2)

        self.seconds_var = tk.StringVar(value='0')
        tk.Label(frame, text="Seconds:", bg="#e8eff5").grid(row=0, column=4, padx=2)
        self.s_spin = Spinbox(frame, from_=0, to=59, width=3, textvariable=self.seconds_var)  # Adjusted width
        self.s_spin.grid(row=0, column=5, padx=2)

        self.running = False
        self.time_left = 0
        self.initial_time = 0

    def start(self):
        if not self.running:
            self.running = True
            self.time_left = self.initial_time
            self.tick()
            # self.update_bar() # We are using tick to update progress bar as well

    def stop(self):
        self.running = False

    def set(self):
        self.running = False
        if self.hours_var and self.minutes_var and self.seconds_var:
            secs = int(self.hours_var.get()) * 3600 + int(self.minutes_var.get()) * 60 + int(self.seconds_var.get())
            self.time_left = secs
            self.initial_time = secs
        mins, secs = divmod(self.time_left, 60)
        hours, mins = divmod(mins, 60)
        self.label.config(text=f"{hours:02}:{mins:02}:{secs:02}")
        self.progress['maximum'] = self.initial_time
        self.progress['value'] = self.initial_time

    def tick(self):
        if self.running and self.time_left > 0:
            self.time_left -= TICK
            self.progress['value'] = self.time_left  # Update progress bar here
            mins, secs = divmod(self.time_left, 60)
            hours, mins = divmod(mins, 60)
            self.label.config(text=f"{hours:02}:{mins:02}:{secs:02}")
            self.parent_frame.after(1000 * TICK, self.tick)  # Use parent_frame for after
        elif self.running and self.time_left <= 0:  # Timer finished
            self.running = False
            self.label.config(text="00:00:00")
            self.progress['value'] = 0

    # Removed update_bar as tick can handle progress bar updates

    def animate_drops(self, canvas, drops, drop_img):
        for drop in drops:
            canvas.itemconfigure(drop, state='normal')
        if self.running and self.time_left > 0:
            for drop in drops:
                canvas.move(drop, 0, 5)
                x, y = canvas.coords(drop)
                if y > 150:
                    canvas.coords(drop, x, 0)
            self.parent_frame.after(100,
                                    lambda: self.animate_drops(canvas, drops, drop_img))  # Use parent_frame for after
        if self.time_left <= 0:
            for i in range(5):
                canvas.itemconfigure(drops[i], state='hidden')
                canvas.coords(drops[i], 50 + 15 * i, 0)


class MainTimer(Timer):
    def __init__(self, parent_frame, label, minor):  # Renamed root to parent_frame
        super().__init__(parent_frame, label, minor.section)  # Pass parent_frame to super
        self.minor = minor

        # Canvas for flower and drops should be inside the minor.section (which is plant_frame)
        self.canvas = tk.Canvas(self.minor.section, width=150, height=120, bg="#f0f4f7", highlightthickness=0)
        self.canvas.pack(pady=5)

        # Load and resize images using PIL
        flower_img = Image.open("flower.png").resize((100, 100), Image.Resampling.LANCZOS)
        self.flower_img = ImageTk.PhotoImage(flower_img)
        self.flower = self.canvas.create_image(75, 75, image=self.flower_img)

        drop_img = Image.open("drop.png").resize((20, 20), Image.Resampling.LANCZOS)
        self.drop_img = ImageTk.PhotoImage(drop_img)

        self.drops = []
        for i in range(5):
            drop = self.canvas.create_image(50 + i * 15, 0, image=self.drop_img, state='hidden')
            self.drops.append(drop)

    def set(self):
        super().set()
        self.minor.set()

    def tick(self):
        if self.running and self.time_left > 0:
            super().tick()
        else:  # Main timer finished
            if self.running:  # Only trigger if it was actually running and just finished
                self.running = False
                self.minor.running = False  # Ensure minor is not running if it was

                # Start the minor timer and its animation
                self.minor.start()
                self.minor.animate_drops(self.canvas, self.drops, self.drop_img)

                # After minor timer finishes, start main timer again (if desired, or stop completely)
                # For now, let's assume it should loop back to the main timer after minor finishes
                # This part's logic might need more refinement depending on desired cycle.
                # For now, the animation is tied to minor.time_left.
                # To restart the MainTimer after minor is done, you'd need a callback from minor.
                # For simplicity, let's just make sure drops are hidden if main timer is off.
                for drop in self.drops:
                    self.canvas.itemconfigure(drop, state='hidden')  # Hide drops when main timer isn't running