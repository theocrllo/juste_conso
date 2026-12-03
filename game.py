import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

VARIABLES = ["weight", "horsepower", "cylinders"]
TARGET = "conso_l100km"


def train_ai(path="cars.csv"):
    cars = pd.read_csv(path)

    cars["conso_l100km"] = 235.215 / cars["mpg"]
    cars["weight"] = round(cars["weight"] * 0.453592)
    cars["displacement"] = cars["displacement"] * 16.387064
    cars["cylinders"] = round(cars["displacement"] * 16.387064)
    

    X = cars[VARIABLES]
    y = cars[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, random_state=42
    )

    modele = LinearRegression()
    modele.fit(X_train, y_train)

    test = cars.loc[X_test.index]

    return modele, test


def read_propositions(text):
    text = text.replace(",", ".")

    try:
        proposition = float(text)
    except ValueError:
        return None

    if proposition <= 0:
        return None

    return proposition


def compare(proposition_player, proposition_ai, real_value):
    distance_player = abs(proposition_player - real_value)
    distance_ai = abs(proposition_ai - real_value)

    if distance_player < distance_ai:
        return "player"

    elif distance_ai < distance_player:
        return "ai"

    else:
        return "égalité"


def play_game(modele, test, nb_rounds=5):
    cars = test.sample(nb_rounds)

    score_player = 0
    score_ai = 0

    errors_player = []
    errors_ai = []

    for index, car in cars.iterrows():
        print("\nVoiture :", car["car_name"])
        print("Année :", car["model_year"])
        print("Poids :", round(car["weight"], 2), "kg")
        print("Puissance :", car["horsepower"], "ch")
        print("Cylindrée :", round(car["cylinders"], 2), "cm3")

        proposition_player = read_propositions(input("\nEntrez votre réponse "))

        while proposition_player is None:
            print("\nErreur, réessayez !")
            proposition_player = read_propositions(input("\nEntrez votre réponse "))

        car_data = pd.DataFrame([car[VARIABLES]])

        proposition_ai = modele.predict(car_data)[0]

        real_value = car[TARGET]

        winner = compare(proposition_player, proposition_ai, real_value)

        if winner == "player":
            score_player = score_player + 1
        elif winner == "ai":
            score_ai = score_ai + 1

        error_player = abs(proposition_player - real_value)
        error_ai = abs(proposition_ai - real_value)

        errors_player.append(error_player)
        errors_ai.append(error_ai)

        print(f"\nPlayer: {proposition_player}")
        print(f"AI: {proposition_ai}")
        print(f"Real consumption: {real_value}")
        print(f"\nWinner: {winner}")

    print(f"Final player score: {score_player}")
    print(f"Final AI score: {score_ai}")

    mean_error_player = sum(errors_player) / len(errors_player)
    mean_error_ai = sum(errors_ai) / len(errors_ai)

    print(f"Player average error: {mean_error_player}")
    print(f"AI average error: {mean_error_ai}")


if __name__ == "__main__":
    modele, test = train_ai()
    play_game(modele, test)