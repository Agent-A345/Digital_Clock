from tkinter import Tk, Label
import time

# create main window
root = Tk()
root.title("Digital Clock")

# function to update time
def present_time():
    current_time = time.strftime("%I:%M:%S %p")
    digi_clock.config(text=current_time)
    digi_clock.after(1000, present_time)

# clock display label
digi_clock = Label(
    root,
    font=("Arial", 120),
    bg="black",
    fg="lime"
)

digi_clock.pack()

# start clock
present_time()

# run window
root.mainloop()