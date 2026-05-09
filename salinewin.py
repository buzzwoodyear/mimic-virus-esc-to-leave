import tkinter as tk
import random
import threading
import os
import keyboard
import time

running = True

def stop():
    global running
    running = False
    os._exit(0)

keyboard.add_hotkey("esc", stop)

messages = [
    "SYSTEM ERROR",
    "GLITCH DETECTED",
    "MEMORY FAULT",
    "GRAPHICS CORRUPTION",
    "WARNING"
]

screen_w = 1920
screen_h = 1080

# --- popup spam thread ---
def spawn_windows():
    while running:
        for _ in range(random.randint(3, 7)):
            threading.Thread(target=create_popup, daemon=True).start()
        time.sleep(random.uniform(0.6, 1.5))

def create_popup():
    win = tk.Tk()
    win.overrideredirect(True)  # removes borders
    win.attributes("-topmost", True)

    x = random.randint(0, screen_w - 200)
    y = random.randint(0, screen_h - 80)

    win.geometry(f"200x80+{x}+{y}")

    label = tk.Label(
        win,
        text=random.choice(messages),
        fg="red",
        font=("Consolas", 12),
        bg="white"
    )
    label.pack(expand=True, fill="both")

    win.after(1500, win.destroy)
    win.mainloop()

threading.Thread(target=spawn_windows, daemon=True).start()

# --- invisible base window (no black background) ---
root = tk.Tk()
root.attributes("-fullscreen", True)
root.attributes("-topmost", True)

# THIS makes background transparent (Windows only)
root.attributes("-transparentcolor", "black")

canvas = tk.Canvas(root, bg="black", highlightthickness=0)
canvas.pack(fill="both", expand=True)

def animate():
    if not running:
        return

    canvas.delete("all")

    # floating glitch dots (no visible background)
    for _ in range(5):
        x = random.randint(0, screen_w)
        y = random.randint(0, screen_h)

        canvas.create_oval(x, y, x+8, y+8, fill="red", outline="")

    root.after(50, animate)

animate()
root.mainloop()