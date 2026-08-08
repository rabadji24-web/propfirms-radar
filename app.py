import streamlit as str
import pandas as pd

# 1. Configuration de la page et du style visuel (Purple UI)
str.set_page_config(page_title="My Firme Radar", page_icon="🎯", layout="wide")

str.markdown("""
    <style>
    .main { background-color: #0e0b16; color: #e7dfdd; }
    h1, h2, h3 { color: #a239ca; }
    .stButton>button { background-color: #4717f6; color: white; border-radius: 8px; border: none; }
    .stButton>button:hover { background-color: #a239ca; color: white; }
    div[data-testid="stMetricValue"] { color: #a239ca; }
    .css-1r6il7b { background-color: #1e152a; }
    </style>
    """, unsafe_allow_html=True)

# 2. Gestion des Langues (Français, Anglais, Arabe)
if 'lang' not in str.session_state:
    str.session_state.lang = 'Français'

col_lang1, col_lang2, col_lang3 = str.columns([8, 1, 1])
with col_lang2:
    if str.button("🌐 FR"): str.session_state.lang = 'Français'
with col_lang3:
    if str.button("🌐 EN"): str.session_state.lang = 'English'

# Dictionnaire de traduction de base
trad = {
    'Français': {'title': "🎯 My Firme Radar", 'subtitle': "Trouvez la Prop Firm parfaite pour votre trading", 'tab1': "🏆 Comparateur", 'tab2': "🧠 Matchmaker", 'tab3': "📈 Outils & Graphiques"},
    'English': {'title': "🎯 My Firme Radar", 'subtitle': "Find the perfect Prop Firm for your trading", 'tab1': "🏆 Comparator", 'tab2': "🧠 Matchmaker", 'tab3': "📈 Tools & Charts"}
}
l = str.session_state.lang if str.session_state.lang in trad else 'Français'

str.title(trad[l]['title'])
str.write(trad[l]['subtitle'])

# 3. Base de données des Prop Firms (Simulée pour le code)
data = {
    'Firme': ['FundedNext', 'Earn2Trade', 'FTMO', 'Funding Pips'],
    'Marché': ['Forex / CFD', 'Futures', 'Forex / CFD', 'Forex / CFD'],
    'Type': ['Challenge', 'Challenge', 'Challenge', 'Challenge'],
    'Note Trustpilot': [4.7, 4.6, 4.8, 4.7],
    'Notre Note': [4.5, 4.4, 4.9, 4.6],
    'Validation 1 Jour': ['Oui', 'Non', 'Oui', 'Oui'],
    'Consistance Stricte': ['Non', 'Oui', 'Non', 'Non'],
    'Restriction USA': ['Oui', 'Non', 'Non', 'Oui']
}
df = pd.DataFrame(data)

# 4. Architecture des Écrans (Onglets)
tab1, tab2, tab3 = str.tabs([trad[l]['tab1'], trad[l]['tab2'], trad[l]['tab3']])

with tab1:
    str.subheader("Liste des Sociétés de Financement")
    # Choix du marché (Écran 1 du cahier des charges)
    marche_filtre = str.selectbox("Filtrer par Marché :", ['Tous', 'Forex / CFD', 'Futures'])
    df_filtre = df if marche_filtre == 'Tous' else df[df['Marché'] == marche_filtre]
    str.dataframe(df_filtre, use_container_width=True)

with tab2:
    str.subheader("Questionnaire Intelligent (Matchmaker)")
    str.write("Répondez aux questions pour trouver votre firme idéale :")
    
    q_marche = str.radio("Quel marché voulez-vous trader ?", ['Forex / CFD', 'Futures'])
    q_usa = str.radio("Résidez-vous aux USA ?", ['Non', 'Oui'])
    q_rapide = str.radio("Voulez-vous une validation rapide en 1 jour ?", ['Oui', 'Non'])
    
    if str.button("Lancer le Radar 🚀"):
        resultat = df[
            (df['Marché'] == q_marche) & 
            (df['Restriction USA'] == q_usa if q_usa == 'Oui' else True) &
            (df['Validation 1 Jour'] == q_rapide)
        ]
        if not resultat.empty:
            str.success("Voici les firmes qui vous correspondent :")
            str.dataframe(resultat)
        else:
            str.error("Aucune firme ne correspond exactement à tous ces critères combinés.")

with tab3:
    str.subheader("Ressources et Liens Utiles")
    col1, col2 = str.columns(2)
    with col1:
        str.info("📈 **TradingView**")
        str.write("[Ouvrir TradingView](https://tradingview.com)")
    with col2:
        str.info("⏱️ **Calendrier Économique (Forex Factory)**")
        str.write("[Ouvrir Forex Factory](https://forexfactory.com)")
        
    # Intégration d'un calculateur de risque basique
    str.markdown("---")
    str.subheader("🧮 Calculateur de Risque Express")
    capital = str.number_input("Capital du compte ($)", value=10000)
    risque_pct = str.number_input("Risque maximum par trade (%)", value=1.0, max_value=10.0)
    perte_max_dollar = capital * (risque_pct / 100)
    str.metric(label="Perte maximale autorisée par trade", value=f"{perte_max_dollar} $")
