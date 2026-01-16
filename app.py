import streamlit as st
import pickle
import re
import string
import numpy as np

# --- CONFIGURATION DE LA PAGE ---
st.set_page_config(
    page_title="Mental Health AI",
    page_icon="🧠",
    layout="centered"
)

# --- CHARGEMENT DES MODÈLES ---
# On utilise @st.cache_resource pour ne charger les fichiers qu'une seule fois (gain de vitesse)
@st.cache_resource
def load_models():
    with open('model_mental.pkl', 'rb') as f:
        model = pickle.load(f)
    with open('vectorizer.pkl', 'rb') as f:
        vectorizer = pickle.load(f)
    return model, vectorizer

try:
    model, vectorizer = load_models()
except FileNotFoundError:
    st.error("❌ Erreur : Les fichiers .pkl sont introuvables. Lance d'abord 'train_model.ipynb'.")
    st.stop()

# --- FONCTION DE NETTOYAGE (DOIT ÊTRE IDENTIQUE À L'ENTRAÎNEMENT) ---
def nettoyer_texte(text):
    if not isinstance(text, str): return ""
    text = text.lower()
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'@\S+', '', text)
    text = text.translate(str.maketrans('', '', string.punctuation))
    text = re.sub(r'\d+', '', text)
    return text.strip()

# --- INTERFACE UTILISATEUR ---
st.title("🧠 Mental Health Monitor")
st.markdown("""
Cette IA analyse le **sentiment** d'un texte pour détecter des signes potentiels de détresse émotionnelle (Dépression/Anxiété).
*Ceci est un projet éducatif basé sur le Machine Learning, pas un diagnostic médical.*
""")

st.write("---")

# Zone de saisie
user_input = st.text_area("Exprimez-vous ou copiez un tweet ici :", height=100, placeholder="Ex: I feel empty inside and I don't know why...")

if st.button("🔍 Analyser l'émotion"):
    if user_input.strip() == "":
        st.warning("Veuillez entrer du texte.")
    else:
        # 1. Nettoyage
        text_clean = nettoyer_texte(user_input)
        
        # 2. Vectorisation
        vec_input = vectorizer.transform([text_clean])
        
        # 3. Prédiction
        pred = model.predict(vec_input)[0] # 0 ou 1
        prob = model.predict_proba(vec_input)[0] # [Prob_0, Prob_1]
        
        # 4. Affichage du résultat
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Résultat :")
            if pred == 1:
                st.error("⚠️ **Signes de Détresse Détectés**")
                confidence = prob[1]
            else:
                st.success("✅ **État Émotionnel Stable**")
                confidence = prob[0]
        
        with col2:
            st.subheader("Indice de Confiance :")
            st.metric(label="Fiabilité de l'IA", value=f"{confidence*100:.1f}%")
            st.progress(confidence)

        # Détails techniques (facultatif, pour montrer aux recruteurs)
        with st.expander("Voir les détails techniques (Debug)"):
            st.write(f"**Texte brut :** {user_input}")
            st.write(f"**Texte nettoyé :** {text_clean}")
            st.write(f"**Probabilités brutes :** Normal={prob[0]:.4f} | Détresse={prob[1]:.4f}")

st.write("---")
st.markdown("*Développé avec Python & Scikit-Learn.*")