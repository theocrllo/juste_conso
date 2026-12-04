import tkinter as tk
from tkmacosx import Button
import pandas as pd
from PIL import Image, ImageTk

from game import train_ai, read_propositions, VARIABLES, TARGET

model, test = train_ai()

BACKGROUND = "#F8F0E3"
TEXT = "#504B46"
PEACH = "#EFD1BF"
RED = "#DA310A"
GREEN = "#205747"

score_player = 0
score_ai = 0
current_round = 1
nb_rounds = 5

selected_cars = test.sample(n=nb_rounds)
car = selected_cars.iloc[0]

root = tk.Tk()
root.title("Juste Conso")
root.geometry("900x750")
root.configure(bg=BACKGROUND)

title = tk.Label(
    root,
    text="JUSTE CONSO",
    font=("DIN Condensed", 50),
    fg=RED,
    bg=BACKGROUND
)
title.pack(pady=10)

score_frame = tk.Frame(root, bg=BACKGROUND)
score_frame.pack(pady=5)

player_score = tk.Label(
    score_frame,
    text="JOUEUR : 0",
    font=("DIN Condensed", 25),
    bg=GREEN,
    fg="white",
    width=15,
    height=2
)
player_score.pack(side="left", padx=20)

ai_score = tk.Label(
    score_frame,
    text="IA : 0",
    font=("DIN Condensed", 25),
    bg=GREEN,
    fg="white",
    width=15,
    height=2
)
ai_score.pack(side="right", padx=20)

round_label = tk.Label(
    root,
    text=f"MANCHE {current_round} / {nb_rounds}",
    font=("DIN Condensed", 20),
    bg=BACKGROUND,
    fg=TEXT
)
round_label.pack(pady=10)

car_frame = tk.Frame(
    root,
    bg=BACKGROUND
    )

car_frame.pack(pady=5)

image_frame = tk.Frame(
    car_frame, 
    bg=BACKGROUND
    )

image_frame.pack(side="left", padx=20)

stats_frame = tk.Frame(
    car_frame, 
    bg=BACKGROUND
    )

stats_frame.pack(side="right", padx=20)

car_image = Image.open("vintage-car.webp")
car_image.thumbnail((250, 150))
car_photo = ImageTk.PhotoImage(car_image)

image_label = tk.Label(
    image_frame,
    image=car_photo,
    bg=BACKGROUND
)
image_label.pack()

car_name_label = tk.Label(
    image_frame,
    text=car["car_name"],
    font=("DIN Condensed", 20),
    bg=BACKGROUND,
    fg=TEXT,
    wraplength=250
)
car_name_label.pack()

weight_label = tk.Label(
    stats_frame,
    text=f"POIDS : {car['weight']}",
    font=("DIN Condensed", 20),
    bg=PEACH,
    fg=TEXT,
    width=20
)
weight_label.pack(pady=5)

horsepower_label = tk.Label(
    stats_frame,
    text=f"PUISSANCE : {car['horsepower']} ch",
    font=("DIN Condensed", 20),
    bg=PEACH,
    fg=TEXT,
    width=20
)
horsepower_label.pack(pady=5)

cylinders_label = tk.Label(
    stats_frame,
    text=f"CYLINDRES : {car['cylinders']}",
    font=("DIN Condensed", 20),
    bg=PEACH,
    fg=TEXT,
    width=20
)
cylinders_label.pack(pady=5)

answer_question = tk.Label(
    root,
    text="ESTIME LA CONSOMMATION (L/100 km)",
    font=("DIN Condensed", 20),
    bg=BACKGROUND,
    fg=TEXT
)
answer_question.pack(pady=10)

answer_entry = tk.Entry(
    root,
    font=("Helvetica", 20),
    width=10,
    justify="center",
    bg="white",
    fg=TEXT,
    insertbackground=TEXT,
    disabledbackground="white",
    disabledforeground=TEXT
)
answer_entry.pack()

def validate_answer():
    global score_player, score_ai

    proposition_player = read_propositions(answer_entry.get())

    if proposition_player is None:
        result_label.configure(text="Réponse invalide !")
        return

    real_conso = car[TARGET]

    car_data = pd.DataFrame([car[VARIABLES]])
    proposition_ai = model.predict(car_data)[0]

    distance_player = abs(proposition_player - real_conso)
    distance_ai = abs(proposition_ai - real_conso)

    if distance_player < distance_ai:
        score_player += 1
        result = "TU GAGNES !"

    elif distance_ai < distance_player:
        score_ai += 1
        result = "L'IA GAGNE !"

    else:
        result = "ÉGALITÉ !"

    player_score.configure(
        text=f"JOUEUR : {score_player}"
        )
    ai_score.configure(
        text=f"IA : {score_ai}"
        )

    result_label.configure(
        text=f"{result}\n"
             f"Prédiction IA : {proposition_ai:.2f} L/100 km\n"
             f"Consommation réelle : {real_conso:.2f} L/100 km"
    )

    answer_entry.configure(state="disabled")

    if current_round == nb_rounds:
        if score_player > score_ai:
            final_result.configure(
                text="VICTOIRE DU JOUEUR !",
                fg=GREEN
            )

        elif score_ai > score_player:
            final_result.configure(
                text="VICTOIRE DE L'IA !", 
                fg=RED
            )

        else:
            final_result.configure(
                text="ÉGALITÉ !"
            )

        validate_button.configure(
            text="FIN DE PARTIE",
            state="disabled"
        )

    else:
        validate_button.configure(
            text="MANCHE SUIVANTE",
            command=next_round
        )


def next_round():
    global current_round, car

    current_round += 1
    car = selected_cars.iloc[current_round - 1]

    round_label.configure(
        text=f"MANCHE {current_round} / {nb_rounds}"
    )

    car_name_label.configure(
        text=car["car_name"]
        )
    weight_label.configure(
        text=f"POIDS : {car['weight']}"
        )
    horsepower_label.configure(
        text=f"PUISSANCE : {car['horsepower']} ch"
        )
    cylinders_label.configure(
        text=f"CYLINDRES : {car['cylinders']}"
        )

    answer_entry.configure(state="normal")
    answer_entry.delete(0, tk.END)

    result_label.configure(text="")
    validate_button.configure(
        text="VALIDER",
        command=validate_answer
    )

result_label = tk.Label(
    root,
    text="",
    font=("DIN Condensed", 18),
    bg=BACKGROUND,
    fg=TEXT,
    height=3
)

result_label.pack(pady=5)

validate_button = Button(
    root,
    text="VALIDER",
    font=("DIN Condensed", 20),
    bg=GREEN,
    fg="white",
    command=validate_answer
)
validate_button.pack(pady=5, ipadx=20)

final_result = tk.Label(
    root,
    text="",
    font=("DIN Condensed", 30),
    bg=BACKGROUND,
    fg=TEXT
)
final_result.pack(pady=5)

root.mainloop()