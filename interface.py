import tkinter as tk
import pandas as pd

from game import train_ai, read_propositions, compare, VARIABLES, TARGET

modele, test = train_ai()

window = tk.Tk()
window.title("Juste Conso AI")
window.geometry("900x700")
window.configure(bg="#0d1017")

title = tk.Label(
    window,
    text="JUSTE CONSO.AI",
    font=("Helvetica", 32, "bold"),
    bg="#0d1017",
    fg="#b9f45c"
)

title.pack(pady=25)

subtitle = tk.Label(
    window,
    text="L'humain contre la machine",
    font=("Helvetica", 16),
    bg="#0d1017",
    fg="#94a3b8"
)
subtitle.pack()

car_frame = tk.Frame(
    window,
    bg="#181d27",
    padx=30,
  
    pady=25
)

car_frame.pack(
    pady=25, padx=40, fill="x") 

car = test.sample(1).iloc[0]

car_label = tk.Label(
    car_frame, 
    text=car["name"].title(),
    font=("Helvetica", 25, "bold"), 
    bg="#181d27", 
    fg="#ffffff")
car_label.pack()

car_subtitle = tk.Label(
    car_frame,
    text=(f"{car["year"]} - {car["horsepower"]}ch - {round(car["weight"])}kg - {round(car["cylinders"])} cylindres"),
    font=("Helvetica", 18),
    bg="#181d27",
    fg="#94a3b8"
)
car_subtitle.pack()

entry = tk.Entry(
    window,
    font=("Helvetica", 24),
    justify="center",
    bg="#181d27",
    fg="white",
    insertbackground="white",
    relief="flat",
    highlightcolor="#b9f45c"
)

entry.pack(pady=15, ipady=10)
text = entry.get()

window.mainloop()
