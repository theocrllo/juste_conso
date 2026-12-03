import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"


def train_ai(path="juste_conso/cars.csv"):
    cars = pd.read_csv(path)

    cars["weight"] = cars["weight"] * 0.453592
    cars["cylinders"] = cars["displacement"] * 16.387064
    cars["conso_l100km"] = 235.215 / cars["mpg"]

    cars = cars.rename(columns={
        "car_name": "name",
        "model_year": "year"
    })

    cars["horsepower"] = pd.to_numeric(
        cars["horsepower"], errors="coerce"
    )

    cars = cars.dropna(subset=VARIABLES + [TARGET])

    X = cars[VARIABLES]
    y = cars[TARGET]

    X_train, X_test, y_train, _ = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    modele = LinearRegression()
    modele.fit(X_train, y_train)

    test = cars.loc[X_test.index]

    return modele, test


def read_propositions(text):
    text = text.replace(",", ".")

    try:
        value = float(text)

        if 0 < value < float("inf"):
            return value

        return None

    except ValueError:
        return None


def compare(proposition_player, proposition_ai, real_value):
    error_player = abs(proposition_player - real_value)
    error_ai = abs(proposition_ai - real_value)

    if error_player < error_ai:
        return "player"

    elif error_player > error_ai:
        return "ai"

    else:
        return "draw"


def play_game(modele, test, nb_rounds=5):
    cars = test.sample(nb_rounds)

    score_player = 0
    score_ai = 0

    errors_player = []
    errors_ai = []

    for _, car in cars.iterrows():
        print("\nVoiture :", car["name"])
        print("Année :", car["year"])
        print("Poids :", round(car["weight"], 2), "kg")
        print("Puissance :", car["horsepower"], "ch")
        print("Cylindrée :", round(car["cylinders"], 2), "cm3")

        proposition_player = None

        while proposition_player is None:
            text = input("Votre estimation (L/100 km) : ")
            proposition_player = read_propositions(text)

            if proposition_player is None:
                print("Veuillez entrer une valeur valide.")

        car_data = pd.DataFrame([car[VARIABLES]])

        proposition_ai = modele.predict(car_data)[0]

        real_value = car[TARGET]

        winner = compare(
            proposition_player, proposition_ai, real_value
        )

        if winner == "player":
            score_player += 1
            winner = "Vous"

        elif winner == "ai":
            score_ai += 1
            winner = "IA"

        else:
            winner = "Égalité"

        errors_player.append(abs(proposition_player - real_value))
        errors_ai.append(abs(proposition_ai - real_value))

        print("Votre estimation :", proposition_player)
        print("Estimation IA :", round(proposition_ai, 2))
        print("Vraie consommation :", round(real_value, 2))
        print("Gagnant de la manche :", winner)
        print("Score : Vous", score_player, "- IA", score_ai)

    mean_player = sum(errors_player) / len(errors_player)
    mean_ai = sum(errors_ai) / len(errors_ai)

    print("\nPartie terminée !")
    print("Score final :", score_player, "-", score_ai)
    print("Votre erreur moyenne :", round(mean_player, 2))
    print("Erreur moyenne IA :", round(mean_ai, 2))

    if score_player > score_ai:
        print("Vous avez gagné la partie !")

    elif score_player < score_ai:
        print("L'IA a gagné la partie !")

    else:
        print("Égalité !")


if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)