
import streamlit as st

st.set_page_config(page_title="Mon logiciel de facturation")

st.title("🧾 Mon logiciel de facturation")

st.write("Bienvenue dans mon application !")

type_facture = st.selectbox(
    "Type de facture",
    ["Achat", "Vente"]
)

montant_ht = st.number_input(
    "Montant HT (€)",
    min_value=0.0,
    value=1000.0
)

taux_tva = st.number_input(
    "Taux de TVA (%)",
    min_value=0.0,
    value=17.0
)

if st.button("Calculer"):
    montant_tva = montant_ht * taux_tva / 100
    net_a_payer = montant_ht + montant_tva

    st.write("Type de facture :", type_facture)
    st.write("Montant TVA :", round(montant_tva, 2), "€")
    st.success(f"Net à payer : {net_a_payer:.2f} €")
