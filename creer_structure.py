from pathlib import Path

fichiers = {
    "src/__init__.py": "",
    "src/intent.py": '''def predict_intent(text):
    return "conversation", 1.0
''',
    "src/correction.py": '''def correct(text):
    return "Correction (test) : " + text
''',
    "src/translation.py": '''def translate(text, direction):
    return "Traduction (test) : " + text
''',
    "src/conversation.py": '''def reply(message, lang):
    return "Hello! (réponse de test)"
''',
    "src/quiz.py": '''def get_exercise(lang):
    return "She go to school.", "She goes to school."
''',
    "src/router.py": '''def answer(message, lang, mode="auto"):
    return "Réponse de test : " + message
''',
    "src/preprocess.py": "",
    "app.py": '''import streamlit as st
from src.router import answer

st.title("Coach de langues")
if msg := st.chat_input("Écrivez ici..."):
    st.chat_message("user").write(msg)
    st.chat_message("assistant").write(answer(msg, "English"))
''',
    "requirements.txt": "streamlit\ntransformers\ntorch\nsentencepiece\nsacremoses\npandas\nscikit-learn\n",
    ".gitignore": ".venv/\n__pycache__/\nmodels/\n.env\n.streamlit/secrets.toml\n",
    "README.md": "# Chatbot d'apprentissage des langues\n",
    "data/README.md": "# Sources des datasets\n",
    "data/intents/.gitkeep": "",
    "notebooks/.gitkeep": "",
    "report/.gitkeep": "",
    "slides/.gitkeep": "",
}

for chemin, contenu in fichiers.items():
    p = Path(chemin)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(contenu, encoding="utf-8")

print("Structure créée")