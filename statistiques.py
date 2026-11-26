import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path


def afficher_statistiques():

    # Chargement des resultats
    dossier = Path(__file__).parent / "tests"

    v1 = pd.read_csv(
        dossier / "resultats_evalues.csv",
        sep=";",
        encoding="utf-8-sig"
    )

    v2 = pd.read_csv(
        dossier / "resultats_v2_evalues.csv",
        sep=";",
        encoding="utf-8-sig"
    )

    categories = [
        "Correcte",
        "Partiellement correcte",
        "Incorrecte",
        "Sans réponse"
    ]

    couleurs = [
        "#A8D4B8",
        "#EBC8A8",
        "#E8A7BB",
        "#BCA4DC"
    ]

    # Normalisation des categories
    def compter(df):

        evaluations = (
            df["evaluation"]
            .fillna("")
            .astype(str)
            .str.strip()
            .str.lower()
        )

        return [
            int(evaluations.str.startswith(
                categorie.lower()
            ).sum())
            for categorie in categories
        ]

    valeurs_v1 = compter(v1)
    valeurs_v2 = compter(v2)

    total = len(v2)

    taux_correct = (
        valeurs_v2[0] / total * 100
        if total else 0
    )

    temps_moyen = v2["temps_secondes"].mean()

    # Banniere
    st.html("""
<div class="welcome-banner">
<div>
<div class="small-title">RAG PERFORMANCE</div>
<h1>Nos statistiques 📊</h1>
<p>Évaluation et optimisation de UniAssist AI.</p>
</div>
</div>
""")

    st.write("")

    # Cartes des indicateurs
    def carte(titre, valeur, couleur):

        st.html(f"""
<div style="
    background:{couleur};
    padding:22px;
    border-radius:20px;
    min-height:110px;
    color:#51396C;
">
<div style="font-size:30px;font-weight:bold;">
{valeur}
</div>
<div style="font-size:14px;">
{titre}
</div>
</div>
""")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        carte("Questions testées", total, "#F0E9F8")

    with col2:
        carte(
            "Réponses correctes",
            f"{taux_correct:.0f} %",
            "#E4F1EA"
        )

    with col3:
        carte(
            "Réponses incorrectes",
            valeurs_v2[2],
            "#FBE4EB"
        )

    with col4:
        carte(
            "Temps moyen",
            f"{temps_moyen:.2f} s",
            "#FBEBDD"
        )

    if sum(valeurs_v1) != len(v1) or sum(valeurs_v2) != len(v2):
        st.warning(
            "Certaines évaluations ne correspondent "
            "pas aux quatre catégories attendues."
        )

    st.write("")
    st.divider()

    # Graphique circulaire
    st.subheader("Qualité des réponses — Version 2")

    graphique = go.Figure(
        data=[
            go.Pie(
                labels=categories,
                values=valeurs_v2,
                hole=0.65,
                marker=dict(colors=couleurs),
                textinfo="percent"
            )
        ]
    )

    graphique.update_layout(
        paper_bgcolor="#FFFCFA",
        plot_bgcolor="#FFFCFA",
        font=dict(color="#51396C"),
        height=350,
        annotations=[
            dict(
                text=str(total),
                x=0.5,
                y=0.5,
                font_size=30,
                showarrow=False
            )
        ]
    )

    st.plotly_chart(
        graphique,
        use_container_width=True
    )

    st.divider()

    # Comparaison V1 et V2
    st.subheader("Comparaison avant / après optimisation")

    comparaison = go.Figure()

    comparaison.add_trace(
        go.Bar(
            name="Version 1",
            x=categories,
            y=valeurs_v1,
            marker_color="#DCCDEB",
            text=valeurs_v1,
            textposition="auto"
        )
    )

    comparaison.add_trace(
        go.Bar(
            name="Version 2",
            x=categories,
            y=valeurs_v2,
            marker_color="#9875C6",
            text=valeurs_v2,
            textposition="auto"
        )
    )

    comparaison.update_layout(
        barmode="group",
        paper_bgcolor="#FFFCFA",
        plot_bgcolor="#FFFCFA",
        font=dict(color="#51396C"),
        yaxis_title="Nombre de réponses",
        height=400
    )

    st.plotly_chart(
        comparaison,
        use_container_width=True
    )

    st.divider()

    # Comparaison des temps de reponse
    st.subheader("Temps moyen de réponse")

    temps = pd.DataFrame({
        "Version": ["Version 1", "Version 2"],
        "Temps": [
            v1["temps_secondes"].mean(),
            v2["temps_secondes"].mean()
        ]
    })

    graphique_temps = px.bar(
        temps,
        x="Version",
        y="Temps",
        color="Version",
        color_discrete_sequence=[
            "#DCCDEB",
            "#9875C6"
        ],
        text_auto=".2f"
    )

    graphique_temps.update_layout(
        paper_bgcolor="#FFFCFA",
        plot_bgcolor="#FFFCFA",
        font=dict(color="#51396C"),
        showlegend=False,
        yaxis_title="Temps en secondes"
    )

    st.plotly_chart(
        graphique_temps,
        use_container_width=True
    )

    st.divider()

    # Tableau detaille
    with st.expander("Consulter les résultats détaillés"):

        st.dataframe(
            v2,
            use_container_width=True,
            hide_index=True
        )

    st.download_button(
        label="📥 Télécharger les résultats",
        data=v2.to_csv(
            index=False,
            sep=";"
        ).encode("utf-8-sig"),
        file_name="resultats_uniassist.csv",
        mime="text/csv"
    )

    st.caption(
        "UniAssist AI · Évaluation expérimentale "
        "· Prototype pédagogique non officiel"
    )