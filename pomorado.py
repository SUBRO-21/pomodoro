import tkinter as tk
import time
import threading
import sounddevice as sd
import numpy as np
import os
import platform

# Cross-platform beep
def beep():
    if platform.system() == "Windows":
        import winsound
        winsound.Beep(1000, 500)
    else:
        os.system('play -nq -t alsa synth 0.3 sine 1000')

# Noise checker
def is_noisy(threshold=0.02):
    sample = sd.rec(int(0.5 * 44100), samplerate=44100, channels=1)
    sd.wait()
    return np.linalg.norm(sample) > threshold

class Pomodoro:
    def __init__(self, root):
        self.root = root
        self.root.title("Pomodoro with Noise Alert")

        # Default values
        self.focus_duration = 25 * 60
        self.break_duration = 5 * 60
        self.time_left = self.focus_duration
        self.running = False
        self.paused = False
        self.break_mode = False
        self.distract = 0

        # Timer display
        self.timer = tk.Label(root, text="25:00", font=("Helvetica", 48))
        self.timer.pack()

        # Status
        self.status = tk.Label(root, text="Focus Time", font=("Helvetica", 16))
        self.status.pack()

        # Distraction counter
        self.distractions = tk.Label(root, text="Distractions: 0")
        self.distractions.pack()

        # Buttons
        button_frame = tk.Frame(root)
        button_frame.pack(pady=10)
        tk.Button(button_frame, text="Start", command=self.start).grid(row=0, column=0, padx=5)
        tk.Button(button_frame, text="Pause/Resume", command=self.toggle_pause).grid(row=0, column=1, padx=5)
        tk.Button(button_frame, text="Reset", command=self.reset).grid(row=0, column=2, padx=5)
        tk.Button(button_frame, text="Restart", command=self.restart).grid(row=0, column=3, padx=5)

        # Entry fields for focus/break time
        entry_frame = tk.Frame(root)
        entry_frame.pack(pady=5)

        tk.Label(entry_frame, text="Focus (min):").grid(row=0, column=0)
        self.focus_entry = tk.Entry(entry_frame, width=5)
        self.focus_entry.insert(0, "25")
        self.focus_entry.grid(row=0, column=1)

        tk.Label(entry_frame, text="Break (min):").grid(row=0, column=2)
        self.break_entry = tk.Entry(entry_frame, width=5)
        self.break_entry.insert(0, "5")
        self.break_entry.grid(row=0, column=3)

        self.update_time()

    def update_time(self):
        mins = self.time_left // 60
        secs = self.time_left % 60
        self.timer.config(text=f"{mins:02}:{secs:02}")
        self.distractions.config(text=f"Distractions: {self.distract}")

    def run_timer(self):
        while self.running and self.time_left > 0:
            if not self.paused:
                time.sleep(1)
                self.time_left -= 1
                self.root.after(0, self.update_time)

        if self.running and self.time_left <= 0:
            self.break_mode = not self.break_mode
            self.status.config(text="Break Time" if self.break_mode else "Focus Time")
            self.time_left = self.break_duration if self.break_mode else self.focus_duration
            self.distract = 0
            self.update_time()
            self.run_threads()

    def noise_check(self):
        while self.running and not self.break_mode:
            if not self.paused and is_noisy():
                beep()
                self.distract += 1
                self.root.after(0, self.update_time)
                time.sleep(1)

    def run_threads(self):
        threading.Thread(target=self.run_timer, daemon=True).start()
        threading.Thread(target=self.noise_check, daemon=True).start()

    def start(self):
        if not self.running:
            try:
                focus_minutes = int(self.focus_entry.get())
                break_minutes = int(self.break_entry.get())
            except ValueError:
                return  # Handle invalid input silently
            self.focus_duration = focus_minutes * 60
            self.break_duration = break_minutes * 60
            self.time_left = self.focus_duration
            self.status.config(text="Focus Time")
            self.distract = 0
            self.running = True
            self.paused = False
            self.run_threads()

    def toggle_pause(self):
        if self.running:
            self.paused = not self.paused

    def reset(self):
        self.running = False
        self.paused = False
        self.break_mode = False
        self.distract = 0
        try:
            self.focus_duration = int(self.focus_entry.get()) * 60
            self.break_duration = int(self.break_entry.get()) * 60
        except ValueError:
            self.focus_duration = 25 * 60
            self.break_duration = 5 * 60
        self.time_left = self.focus_duration
        self.status.config(text="Focus Time")
        self.update_time()

    def restart(self):
        self.running = False
        self.paused = False
        self.break_mode = False
        self.distract = 0
        try:
            self.focus_duration = int(self.focus_entry.get()) * 60
            self.break_duration = int(self.break_entry.get()) * 60
        except ValueError:
            self.focus_duration = 25 * 60
            self.break_duration = 5 * 60
        self.time_left = self.focus_duration
        self.status.config(text="Focus Time")
        self.update_time()
        self.running = True
        self.run_threads()

# Run the app
root = tk.Tk()
Pomodoro(root)
root.mainloop()