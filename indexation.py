import os
import re
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter

DOSSIER = "documents"


# Nettoyage du texte
def nettoyer_texte(texte):
    texte = re.sub(r"\s+", " ", texte)
    return texte.strip()


# Lecture des documents PDF
def lire_documents():
    documents = []

    for fichier in os.listdir(DOSSIER):
        if fichier.lower().endswith(".pdf"):

            chemin = os.path.join(DOSSIER, fichier)
            lecteur = PdfReader(chemin)

            for numero, page in enumerate(lecteur.pages):
                texte = page.extract_text() or ""
                texte = nettoyer_texte(texte)

                if texte:
                    documents.append({
                        "source": fichier,
                        "page": numero + 1,
                        "texte": texte
                    })

            print(f"Document chargé : {fichier}")

    return documents


# Segmentation des documents
def segmenter_documents(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150
    )

    chunks = []

    for document in documents:

        passages = splitter.split_text(document["texte"])

        for passage in passages:
            chunks.append({
                "source": document["source"],
                "page": document["page"],
                "texte": passage
            })

    return chunks


# Programme principal
if __name__ == "__main__":

    documents = lire_documents()

    print("\nNombre de pages :", len(documents))

    chunks = segmenter_documents(documents)

    print("Nombre de chunks :", len(chunks))

    if chunks:
        print("\nExemple de chunk :")
        print(chunks[0]["texte"])
        print("Source :", chunks[0]["source"])
        print("Page :", chunks[0]["page"])