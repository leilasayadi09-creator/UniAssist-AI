import streamlit as st
from statistiques import afficher_statistiques
# Configuration de la page
st.set_page_config(
    page_title="UniAssist AI",
    page_icon="🌷",
    layout="wide"
)


@st.cache_resource(show_spinner=False)
def charger_rag():
    from rag import generer_reponse
    return generer_reponse


# Personnalisation du design CSS
st.markdown("""
<style>

.stApp {
    background-color: #FFFCFA;
}

[data-testid="stSidebar"] {
    background-color: #F0E9F8;
}

.block-container {
    max-width: 1100px;
    padding-top: 2rem;
    padding-bottom: 2rem;
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

.stButton > button {
    border-radius: 14px;
    border: 1px solid #E1D3F3;
    background-color: #FFFFFF;
    color: #7652A6;
    width: 100%;
    text-align: left;
    padding: 12px;
}

.stButton > button:hover {
    background-color: #E1D3F3;
    border-color: #9875C6;
    color: #51396C;
}

.welcome-banner {
    background: linear-gradient(
        120deg, #F3E8F8, #FBE4EB
    );
    border-radius: 25px;
    padding: 30px 35px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 15px;
}

.welcome-banner h1 {
    color: #51396C;
    font-size: 36px;
    margin: 10px 0;
}

.welcome-banner p {
    color: #79658C;
    font-size: 17px;
    margin: 0;
}

.small-title {
    font-size: 11px;
    letter-spacing: 2px;
    color: #9875B7;
    font-weight: bold;
}

.center-text {
    text-align: center;
    padding: 85px 0;
}

.center-text h2 {
    color: #51396C;
    font-size: 30px;
}

.center-text p {
    color: #93839F;
    font-size: 16px;
}

[data-testid="stChatMessage"] {
    background-color: #FFFFFF;
    border: 1px solid #EDE4F3;
    border-radius: 20px;
    padding: 15px;
    margin-bottom: 12px;
}

[data-testid="stChatInput"] {
    border-radius: 20px;
}

.footer-text {
    text-align: center;
    color: #93839F;
    font-size: 12px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)


# Initialisation de la conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

# Initialisation de la navigation
if "page" not in st.session_state:
    st.session_state.page = "chat"

question_menu = None


# Menu lateral
with st.sidebar:

    st.markdown("""
    <h2 style="color:#51396C;">
        🎓 UniAssist AI
    </h2>
    """, unsafe_allow_html=True)

    if st.button("＋ Nouvelle discussion"):
        st.session_state.messages = []
        st.session_state.page = "chat"
        st.rerun()

    if st.button("💬 Accueil"):
        st.session_state.page = "chat"
        st.rerun()

    if st.button("📊 Statistiques"):
        st.session_state.page = "statistiques"
        st.rerun()

    st.divider()

    st.caption("THÉMATIQUES")

    if st.button("📖 Inscriptions"):
        question_menu = "Comment effectuer mon inscription universitaire ?"

    if st.button("📚 Examens"):
        question_menu = "Comment se déroulent les examens ?"

    if st.button("💼 Stages & PFE"):
        question_menu = "Comment obtenir une convention de stage ?"

    if st.button("📄 Attestations"):
        question_menu = "Comment obtenir une attestation ?"

    if st.button("🏫 Services étudiants"):
        question_menu = "Quels sont les services universitaires ?"

    st.divider()

    st.markdown("**🌷 Espace étudiant**")
    st.caption("FST · Math-Info · 3ème année")

# Navigation vers les statistiques
if question_menu:
    st.session_state.page = "chat"

if st.session_state.page == "statistiques":
    afficher_statistiques()
    st.stop()
# Banniere d'accueil
st.html("""
<div class="welcome-banner">
<div>
<div class="small-title">YOUR CAMPUS COMPANION</div>
<h1>Hello, étudiant !</h1>
<p>Ta vie universitaire,<br>simplifiée par l'IA.</p>
</div>

<div style="
    font-size: 90px;
    background: #E8D7F5;
    border-radius: 50%;
    width: 145px;
    height: 145px;
    display: flex;
    align-items: center;
    justify-content: center;
    flex-shrink: 0;
">
🤖
</div>

</div>
""")


# Zone centrale d'accueil
if not st.session_state.messages and not question_menu:
    st.html("""
<div class="center-text">
<h2>Comment puis-je t'aider ?</h2>
<p>Pose-moi toutes tes questions universitaires.</p>
</div>
""")


# Affichage de l'historique
for message in st.session_state.messages:

    avatar = (
        "🤖" if message["role"] == "assistant"
        else "🌷"
    )

    with st.chat_message(
        message["role"],
        avatar=avatar
    ):
        st.markdown(message["content"])


# Zone de saisie
question_saisie = st.chat_input(
    "Écris ta question ici..."
)

question = question_saisie or question_menu


# Traitement de la question
if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user", avatar="🌷"):
        st.markdown(question)

    with st.chat_message("assistant", avatar="🤖"):

        with st.spinner(
            "Recherche dans les documents..."
        ):

            try:
                generer_reponse = charger_rag()
                reponse = generer_reponse(question)

            except Exception:
                reponse = (
                    "Une erreur technique est survenue. "
                    "Veuillez réessayer."
                )

        st.markdown(reponse)

    st.session_state.messages.append({
        "role": "assistant",
        "content": reponse
    })

    st.rerun()


# Pied de page
st.markdown("""
<div class="footer-text">
    Powered by RAG & Gemini · Prototype pédagogique
    non officiel · Documents de démonstration possibles
</div>
""", unsafe_allow_html=True)