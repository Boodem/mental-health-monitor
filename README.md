# 🧠 Mental Health Monitor AI

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-App-red)
![Scikit-Learn](https://img.shields.io/badge/ML-Logistic%20Regression-orange)
![Status](https://img.shields.io/badge/Status-MVP%20Ready-green)

Une application d'Intelligence Artificielle capable d'analyser le sentiment de textes (tweets, messages) pour détecter des signes potentiels de détresse émotionnelle (Dépression/Anxiété) ou un état stable.

> **Note :** Ce projet a atteint une précision de **92.9%** sur le jeu de test.

---

## 📸 Aperçu & Démonstration

Voici le modèle en action. Il distingue le vocabulaire "Business/Positif" du vocabulaire de "Détresse".

| ✅ État Stable (Business/Normal) | ⚠️ Signes de Détresse (Dépression) |
| :---: | :---: |
| ![Stable](img/greatResult.png) | ![Détresse](img/badResult.png) |
| *Détection de contenu positif ou neutre* | *Détection de vocabulaire émotionnel lourd* |



## ⚠️ Avertissement Important (Disclaimer)

**Ce projet est un exercice de Data Science à but éducatif.**

🚨 **Il ne s'agit PAS d'un outil de diagnostic médical.**
Les résultats fournis par l'IA sont basés sur des probabilités mathématiques et ne remplacent en aucun cas l'avis d'un professionnel de santé.

**Besoin d'aide ?**
Si vous ou un proche êtes en détresse, n'attendez pas :
* 🇫🇷 **France :** 3114 (Numéro national de prévention du suicide)
* 🆘 **SOS Amitié :** 09 72 39 40 50
* 🌍 **Urgence :** 112

---

## 📂 Structure du Projet

L'architecture des fichiers est organisée comme suit :

```bash
📦 Mental-Health-Project
 ┣ 📜 app.py                # L'application web (Interface Streamlit)
 ┣ 📜 cleaning.ipynb        # Notebook de nettoyage et d'exploration
 ┣ 🧠 model_mental.pkl      # Le modèle entraîné (Cerveau)
 ┣ 🔢 vectorizer.pkl        # Le vectoriseur TF-IDF (Traducteur)
 ┣ 📂 data/                 # Dossier des données brutes & scripts
 ┃ ┣ 📜 dataset_final.csv   # Dataset fusionné et nettoyé
 ┃ ┣ 📜 fusion.py           # Script de fusion des datasets
 ┃ ┣ 📜 depressif.csv       # Source : Tweets dépressifs
 ┃ ┗ 📜 normal.csv          # Source : Tweets standards
 ┗ 📜 README.md             # Documentation

```
 ## 🚀 Installation & Lancement

Pour tester le projet sur votre machine locale :

1. *Cloner le projet*  :

```bash
git clone [https://github.com/Boodem/mental-health-monitor.git](https://github.com/Boodem/mental-health-monitor.git)
cd mental-health-monitor 
```

2. *Installer les dépendances*, le projet nécessite des librairies spécifiques listées dans requirements.txt :

```bash
pip install -r requirements.txt
```

3. *Lancer l'application*

```bash
streamlit run app.py
```

Une fenêtre s'ouvrira automatiquement dans votre navigateur (généralement sur http://localhost:8501).

 ## 🧪 Comment tester l'IA ?

Une fois l'interface lancée, essayez ces phrases (en anglais, car le modèle a été entraîné sur des données anglophones) :

1. Test "Normal" :

    "I just invested in a new startup, feeling great about the future!" 🟢 Résultat attendu : Stable

2.  Test "Détresse" :

    "I feel empty and alone, nobody cares about me." 🔴 Résultat attendu : Signes de Détresse

## 👤 Auteur

Ailyas Filali - IT/Data Science Student

*Projet réalisé dans le cadre de mon apprentissage en Data Science*