import tkinter as tk
import time
import threading

def countdown():
    global timer
    for i in range(10, 0, -1):
        label.config(text=f"⚠ System Hacked!\nDeleting all files in {i} seconds...")
        time.sleep(1)
    label.config(text="😂 Relax! Maja le raha tha...\nKuch delete nahi hua!")
    btn.config(state="normal")  # Enable close button

def disable_event():
    pass  # Disable window close (X) button

def close_window():
    root.destroy()

root = tk.Tk()
root.title("⚠ WARNING!")
root.geometry("400x200")
root.protocol("WM_DELETE_WINDOW", disable_event)  # Disable close button

label = tk.Label(root, text="Starting prank...", font=("Arial", 14), fg="red")
label.pack(expand=True)

btn = tk.Button(root, text="Close", state="disabled", command=close_window)
btn.pack(pady=10)

threading.Thread(target=countdown, daemon=True).start()

root.mainloop()
