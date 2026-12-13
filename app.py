
import streamlit as st

# Configuration de la page
st.set_page_config(
    page_title="Mon logiciel de facturation",
    page_icon="🧾"
)

# Titre
st.title("🧾 Mon logiciel de facturation")
st.write("Calcul automatique des factures d'achat et de vente")

# 1. Informations de la facture
st.subheader("Informations de la facture")

type_facture = st.selectbox(
    "Type de facture",
    ["Achat", "Vente"]
)

montant_ht = st.number_input(
    "Montant HT initial (€)",
    min_value=0.0,
    value=2000.0,
    step=100.0
)

# 2. Réduction commerciale
st.subheader("Réduction commerciale")

reduction_commerciale = st.number_input(
    "Rabais, remise ou ristourne (%)",
    min_value=0.0,
    max_value=100.0,
    value=0.0,
    step=0.5
)

# 3. Escompte et TVA
st.subheader("Escompte et TVA")

escompte = st.number_input(
    "Escompte (%)",
    min_value=0.0,
    max_value=100.0,
    value=0.0,
    step=0.5
)

taux_tva = st.number_input(
    "Taux de TVA (%)",
    min_value=0.0,
    value=17.0,
    step=1.0
)

# 4. Calcul de la facture
if st.button("Calculer la facture"):

    # Calcul de la réduction commerciale
    montant_reduction = montant_ht * reduction_commerciale / 100

    net_commercial = montant_ht - montant_reduction

    # Calcul de l'escompte
    montant_escompte = net_commercial * escompte / 100

    net_financier = net_commercial - montant_escompte

    # Calcul de la TVA
    montant_tva = net_financier * taux_tva / 100

    # Total à payer
    total_facture = net_financier + montant_tva

    # 5. Affichage des résultats
    st.subheader("Résultat de la facture")

    st.write("Type de facture :", type_facture)
    st.write("Montant HT initial :", f"{montant_ht:.2f} €")
    st.write("Montant de la réduction :", f"{montant_reduction:.2f} €")
    st.write("Net commercial :", f"{net_commercial:.2f} €")
    st.write("Montant de l'escompte :", f"{montant_escompte:.2f} €")
    st.write("Net après escompte :", f"{net_financier:.2f} €")
    st.write("Montant de la TVA :", f"{montant_tva:.2f} €")

    st.success(f"Net à payer : {total_facture:.2f} €")

    # 6. Information comptable
    if type_facture == "Achat":
        st.info("Facture d'achat : escompte obtenu")
    else:
        st.info("Facture de vente : escompte accordé")
