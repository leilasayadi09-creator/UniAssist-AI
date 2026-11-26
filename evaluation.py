import pandas as pd
import time
from rag import generer_reponse

# Charger les questions de test
questions = pd.read_csv(
    "tests/questions.csv",
    sep=";",
    encoding="utf-8-sig"
)

resultats = []

# Tester chaque question
for index, ligne in questions.iterrows():

    question = ligne["question"]

    print("\n----------------------------")
    print(f"Test {index + 1}/{len(questions)}")
    print("Question :", question)

    debut = time.time()

    try:
        reponse = generer_reponse(question)
        statut = "OK"

    except Exception as erreur:
        reponse = str(erreur)
        statut = "Erreur technique"

    duree = round(time.time() - debut, 2)

    print("Reponse :", reponse)
    print("Temps de reponse :", duree, "secondes")

    resultats.append({
        "id": ligne["id"],
        "theme": ligne["theme"],
        "question": question,
        "reponse": reponse,
        "temps_secondes": duree,
        "statut": statut,
        "evaluation": ""
    })

    # Sauvegarde apres chaque test
    df = pd.DataFrame(resultats)

    df.to_csv(
        "tests/resultats_v2.csv",
        sep=";",
        index=False,
        encoding="utf-8-sig"
    )

    # Pause pour limiter les requetes API
    time.sleep(5)

print("\nTests termines !")
print("Resultats enregistres dans tests/resultats_v2.csv")