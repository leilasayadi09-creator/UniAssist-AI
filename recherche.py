import chromadb
from embeddings import modele


# Connexion a la base vectorielle
client = chromadb.PersistentClient(path="database")

collection = client.get_collection(
    name="documents_fst"
)


# Fonction de recherche semantique
def rechercher(question, nombre_resultats=5):

    if collection.count() == 0:
        return []

    # Transformer la question en vecteur
    vecteur_question = modele.encode(
        [question],
        normalize_embeddings=True
    )

    # Rechercher les passages les plus proches
    resultats = collection.query(
        query_embeddings=vecteur_question.tolist(),
        n_results=min(nombre_resultats, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    passages = []

    for i in range(len(resultats["documents"][0])):

        passages.append({
            "texte": resultats["documents"][0][i],
            "source": resultats["metadatas"][0][i]["source"],
            "page": resultats["metadatas"][0][i]["page"],
            "distance": resultats["distances"][0][i]
        })

    return passages


# Programme principal
if __name__ == "__main__":

    question = input("Posez votre question : ")

    passages = rechercher(question)

    print("\nPassages trouves :")

    for i, passage in enumerate(passages):

        print("\n------------------------------")
        print("Passage", i + 1)
        print("Source :", passage["source"])
        print("Page :", passage["page"])
        print("Distance :", round(passage["distance"], 4))
        print("Texte :", passage["texte"])