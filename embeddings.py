from sentence_transformers import SentenceTransformer
from indexation import lire_documents, segmenter_documents


# Chargement du modèle d'embeddings
modele = SentenceTransformer(
    "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
)


# Fonction de création des embeddings
def creer_embeddings(chunks):

    textes = [chunk["texte"] for chunk in chunks]

    vecteurs = modele.encode(
        textes,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    return vecteurs


# Programme principal
if __name__ == "__main__":

    documents = lire_documents()

    chunks = segmenter_documents(documents)

    if chunks:

        vecteurs = creer_embeddings(chunks)

        print("\nNombre de chunks :", len(chunks))
        print("Nombre de vecteurs :", len(vecteurs))
        print("Dimension des vecteurs :", vecteurs.shape[1])

        print("\nExemple de vecteur :")
        print(vecteurs[0][:10])

    else:
        print("Aucun chunk trouve.")