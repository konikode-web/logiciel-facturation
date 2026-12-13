
import streamlit as st

st.set_page_config(page_title="Mon logiciel de facturation")

st.title("🧾 Mon logiciel de facturation")
st.write("Calcul automatique des factures d'achat et de vente")

# 1. Informations de la facture
type_facture = st.selectbox(
    "Type de facture",
    ["Achat", "Vente"]
)

montant_ht = st.number_input(
    "Montant HT initial (€)",
    min_value=0.0,
    value=2000.0
)

# 2. Réductions commerciales
st.subheader("Réductions commerciales")

reduction_commerciale = st.number_input(
    "Réduction commerciale (rabais, remise ou ristourne) (%)",
    min_value=0.0,
    max_value=100.0,
    value=0.0
)

# 3. Escompte et TVA
st.subheader("Escompte et TVA")

escompte = st.number_input("Escompte (%)", min_value=0.0, value=0.0)
taux_tva = st.number_input("Taux de TVA (%)", min_value=0.0, value=17.0)

# 4. Calculs
if st.button("Calculer la facture"):

  net_commercial = montant_ht * (1 - reduction_commerciale / 100)

    montant_escompte = net_commercial * escompte / 100
    net_financier = net_commercial - montant_escompte

    montant_tva = net_financier * taux_tva / 100
    total_facture = net_financier + montant_tva

    # 5. Affichage des résultats
    st.subheader("Résultat de la facture")

    st.write("Net commercial :", round(net_commercial, 2), "€")
    st.write("Montant de l'escompte :", round(montant_escompte, 2), "€")
    st.write("Net après escompte :", round(net_financier, 2), "€")
    st.write("Montant TVA :", round(montant_tva, 2), "€")

    st.success(f"Total de la facture : {total_facture:.2f} €")

    if type_facture == "Achat":
        st.info("Escompte obtenu sur achat")
    else:
        st.info("Escompte accordé sur vente")
