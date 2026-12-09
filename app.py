import streamlit as st
import pandas as pd
from datetime import date

NUMERO_MAMAN = "050223588"
NUMERO_JERED = "068038975"

st.set_page_config(page_title="Onha Style - Cabinet Maman", page_icon="🏥")
st.title("🏥 Onha Style - Cabinet de Maman")
st.write("Pointe-Noire | Mardi - Jeudi - Vendredi")

try:
    st.image("1000058076.jpg", use_container_width=True, caption="Bienvenue au Cabinet de Mamou")
except:
    st.info("📸 Pour ta photo de couverture : mets une photo nommée couverture.jpg dans le dossier appli_maman")

st.header("🔑 Accès à l'application")
st.write("**1. Paie d'abord** par Airtel Money ou Mobile Money au numéro : **" + NUMERO_JERED + "**")
st.write("**2. Envoie la preuve sur WhatsApp** pour recevoir ton code")
st.write(f"[📱 Envoyer preuve sur WhatsApp - Jered](https://wa.me/242{NUMERO_JERED})")

col1, col2 = st.columns(2)
with col1:
    st.subheader("Code 2000F")
    st.write("Accès Consultation Simple")
    st.write("- 1 consultation vidéo WhatsApp")
with col2:
    st.subheader("Code 5000F")
    st.write("Accès Consultation + Suivi")
    st.write("- 1 vidéo + 1 suivi WhatsApp pendant 1 mois")

code = st.text_input("Entre ton code d'accès secret")
CODES_2000 = ["MAMOU2000", "CLIENT2000", "JERED2026", "AWA-2026"]
CODES_5000 = ["MAMOU5000", "CLIENT5000", "JERED2026"]

acces = None
if code in CODES_2000:
    acces = "2000"
    st.success("✅ Accès Consultation Simple activé !")
elif code in CODES_5000:
    acces = "5000"
    st.success("✅ Accès Consultation + Suivi activé ! Bienvenue pendant 1 mois !")
elif code != "":
    st.error("❌ Code faux. Paie d'abord et demande ton code sur WhatsApp.")

if not acces:
    st.warning("👆 Paie 2000F ou 5000F pour débloquer la réservation et la boutique.")
    st.stop()
# --- PLANNING ---
st.header("📅 Planning de Mamou")
st.write("**Mardi :** 14h - 18h")
st.write("**Jeudi :** 14h - 18h")
st.write("**Vendredi :** 10h - 16h")
st.info("📍 Consultation SUR PLACE à Pointe-Noire")
st.info("💳 2000F = Accès à toute l'application. Tu peux ensuite choisir ce que tu veux.")

# --- RESERVATION ---
st.header("📝 Réserver ta consultation")
st.write("La consultation se fait **sur place** chez Mamou.")

nom = st.text_input("Ton nom")
telephone = st.text_input("Ton numéro WhatsApp")

choix = st.selectbox("Qu'est-ce que tu veux faire ?", [
    "Consultation",
    "Circoncision de l'enfant",
    "Piqûres / Injections",
    "Pansements",
    "Retrait des fils",
    "Paludisme / Fièvre",
    "Maux de ventre / Diarrhée",
    "Toux / Rhume / Grippe",
    "Plaie / Blessure",
    "Autre maladie"
])

jour = st.selectbox("Choisis le jour", ["Mardi", "Jeudi", "Vendredi"])
heure = st.selectbox("Choisis l'heure", ["10h", "14h", "15h", "16h", "17h"])

if st.button("Envoyer ma demande sur WhatsApp"):
    import urllib.parse
    message = f"Bonjour Mamou, je suis {nom}. Je veux réserver pour : {choix} le {jour} à {heure}. Mon numéro : {telephone}. Consultation sur place."
    lien = "https://wa.me/24268888979?text=" + urllib.parse.quote(message)
    st.success("Clique sur le lien pour envoyer à Mamou :")
    st.link_button("📲 Envoyer sur WhatsApp à Mamou", lien)

# --- BOUTIQUE ---
st.header("🛍️ Boutique Mamou")

with st.container(border=True):
    st.subheader("🌿 Huile Mamou - 5000F")
    st.write("**Pour quoi ?** Cheveux + Peau")
    st.write("**Comment l'utiliser ?** Appliquer matin et soir")
    st.write("**Quantité :** 1 flacon")
    st.write("**Livraison / Retrait :** Sur place à Pointe-Noire")
    if st.button("Commander l'Huile sur WhatsApp"):
        import urllib.parse
        msg = "Bonjour Mamou, je veux commander l'Huile Mamou - 5000F"
        st.link_button("📲 Envoyer", "https://wa.me/24268888979?text=" + urllib.parse.quote(msg))

with st.container(border=True):
    st.subheader("🧼 Savon Mamou - 3000F")
    st.write("**Pour quoi ?** Peau douce, naturel")
    st.write("**Comment l'utiliser ?** Chaque jour pour se laver")
    st.write("**Quantité :** 1 savon")
    st.write("**Livraison / Retrait :** Sur place à Pointe-Noire")
    if st.button("Commander le Savon sur WhatsApp"):
        import urllib.parse
        msg2 = "Bonjour Mamou, je veux commander le Savon Mamou - 3000F"
        st.link_button("📲 Envoyer", "https://wa.me/24268888979?text=" + urllib.parse.quote(msg2))
