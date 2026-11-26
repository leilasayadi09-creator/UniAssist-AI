import chromadb

from indexation import lire_documents, segmenter_documents
from embeddings import creer_embeddings


# Connexion a la base vectorielle
client = chromadb.PersistentClient(path="database")


# Creation de la collection
collection = client.get_or_create_collection(
    name="documents_fst",
    metadata={"hnsw:space": "cosine"}
)


def construire_base():

    # Lecture des documents
    documents = lire_documents()

    # Segmentation des documents
    chunks = segmenter_documents(documents)

    if not chunks:
        print("Aucun passage trouve.")
        return

    # Creation des embeddings
    vecteurs = creer_embeddings(chunks)

    # Preparation des donnees
    ids = []
    textes = []
    metadonnees = []

    for i, chunk in enumerate(chunks):

        ids.append(str(i))

        textes.append(chunk["texte"])

        metadonnees.append({
            "source": chunk["source"],
            "page": chunk["page"]
        })

    # Enregistrement dans ChromaDB
    collection.upsert(
        ids=ids,
        documents=textes,
        embeddings=vecteurs.tolist(),
        metadatas=metadonnees
    )

    print("\nBase vectorielle creee avec succes !")
    print("Nombre de passages enregistres :",
          collection.count())


if __name__ == "__main__":
    construire_base()