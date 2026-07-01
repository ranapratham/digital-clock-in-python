import tkinter as tk
import time

def update_clock():
    # 12-hour format with AM/PM
    current_time = time.strftime("%I:%M:%S %p")
    clock_label.config(text=current_time)
    clock_label.after(1000, update_clock)

root = tk.Tk()
root.title("Digital Clock")
root.geometry("400x120")
root.configure(bg="black")

clock_label = tk.Label(
    root,
    font=("Courier", 35, "bold"),
    bg="black",
    fg="lime"
)
clock_label.pack(expand=True)

update_clock()
root.mainloop()