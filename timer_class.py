import tkinter as tk
from tkinter import Spinbox, ttk
from PIL import Image, ImageTk

#set tick for timers
TICK = 1
#smoothness of progress animation
SMOOTH = 10

class Timer:
    def __init__(self, root, label, section):
        self.root = root
        self.label = label
        self.section = section

        style = ttk.Style()
        style.theme_use('clam')
        style.configure(
            "Watering.Horizontal.TProgressbar",
            troughcolor="#e8eff5",
            background="#4caf50",
        )

        self.progress = ttk.Progressbar(
            root,
            length=400,
            mode='determinate',
            style="Watering.Horizontal.TProgressbar"
        )
        self.progress.pack(pady=5)

        frame = tk.Frame(self.root, bg="#e8eff5", pady=10, padx=10, relief="groove", bd=2)
        frame.pack(pady=10)

        self.hours_var = tk.StringVar(value='0')
        tk.Label(frame, text="Hours:").grid(row=0, column=0, padx=5)
        self.h_spin = Spinbox(frame, from_=0, to=72, width=5, textvariable=self.hours_var)
        self.h_spin.grid(row=0, column=1, padx=5)

        self.minutes_var = tk.StringVar(value='0')
        tk.Label(frame, text="Minutes:").grid(row=0, column=2, padx=5)
        self.m_spin = Spinbox(frame, from_=0, to=59, width=5, textvariable=self.minutes_var)
        self.m_spin.grid(row=0, column=3, padx=5)

        self.seconds_var = tk.StringVar(value='0')
        tk.Label(frame, text="Seconds:").grid(row=0, column=4, padx=5)
        self.s_spin = Spinbox(frame, from_=0, to=59, width=5, textvariable=self.seconds_var)
        self.s_spin.grid(row=0, column=5, padx=5)

        self.running = False
        self.time_left = 0
        self.initial_time = 0

    def start(self):
        if not self.running:
            self.running = True
            self.time_left = self.initial_time
            self.tick()
            self.update_bar()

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
            self.progress['value'] = self.time_left
            mins, secs = divmod(self.time_left, 60)
            hours, mins = divmod(mins, 60)
            self.label.config(text=f"{hours:02}:{mins:02}:{secs:02}")
            self.root.after(1000*TICK, self.tick)

    def update_bar(self):
        if self.running and self.progress['value'] > 0:
            step = self.progress['maximum'] / (self.initial_time * SMOOTH)
            self.progress['value'] = max(0, self.progress['value'] - step)
            self.root.after(100, self.update_bar)

    def animate_drops(self, canvas, drops, drop_img):
        for drop in drops:
            canvas.itemconfigure(drop, state='normal')
        if self.running and self.time_left > 0:
            for drop in drops:
                canvas.move(drop, 0, 5)
                x, y = canvas.coords(drop)
                if y > 150:
                    canvas.coords(drop, x, 0)
            self.root.after(100, lambda: self.animate_drops(canvas, drops, drop_img))
        if self.time_left <= 0:
            for i in range(5):
                canvas.itemconfigure(drops[i], state='hidden')
                canvas.coords(drops[i], 50+15*i, 0)

class MainTimer(Timer):
    def __init__(self, root, label, minor):
        super().__init__(root, label, minor.section)
        self.minor = minor

        # Canvas for flower and drops
        self.canvas = tk.Canvas(minor.section, width=150, height=120, bg="#f0f4f7", highlightthickness=0)
        self.canvas.pack(pady=5)

        # Load and resize images using PIL
        flower_img = Image.open("flower.png").resize((100, 100), Image.Resampling.LANCZOS)
        self.flower_img = ImageTk.PhotoImage(flower_img)
        self.flower = self.canvas.create_image(75, 75, image=self.flower_img)

        drop_img = Image.open("drop.png").resize((20, 20), Image.Resampling.LANCZOS)
        self.drop_img = ImageTk.PhotoImage(drop_img)

        self.drops = []
        for i in range(5):
            drop = self.canvas.create_image(50 + i*15, 0, image=self.drop_img, state='hidden')
            self.drops.append(drop)

    def set(self):
        super().set()
        self.minor.set()

    def tick(self):
        if self.running and self.time_left > 0:
            super().tick()
        else:
            if self.running:
                self.running = False
                self.minor.running = False
                self.minor.start()
                self.minor.animate_drops(self.canvas, self.drops, self.drop_img)
                self.start()

    def stop(self):
        super().stop()
        self.minor.stop()
