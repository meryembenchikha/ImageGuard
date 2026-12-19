import streamlit as st
from PIL import Image
from pathlib import Path
import tempfile
from plagiarism.phash_detector import find_similar
from ai_detection.classifier import classify_ai_image
import os
st.set_page_config(page_title="ImageGuard", page_icon="🖼️", layout="wide")
st.title("ImageGuard")
st.caption("Analyse de similarité d'images et détection probabiliste d'images générées par IA")

st.info("Prototype académique : la détection de similarité compare uniquement avec les images placées dans database/images. La détection IA fournit une estimation, pas une preuve.")

uploaded = st.file_uploader("Importer une image", type=["png", "jpg", "jpeg", "webp"])

if uploaded:
    image = Image.open(uploaded).convert("RGB")
    st.image(image, caption="Image à analyser", width=420)

    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tmp:
        image.save(tmp.name)
        query_path = tmp.name

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("1. Détection de similarité / plagiat")
        threshold = st.slider("Seuil de distance pHash (plus petit = plus similaire)", 0, 20, 8)
        if st.button("Comparer avec la base d'images", use_container_width=True):
            matches = find_similar(query_path, Path("database/images"), threshold)
            if not matches:
                st.warning("Aucune image suffisamment similaire trouvée dans la base locale.")
            else:
                st.success(f"{len(matches)} image(s) similaire(s) trouvée(s).")
                for path, distance, similarity in matches:
                    st.write(f"**{path.name}** — distance : {distance} — similarité indicative : {similarity:.1f}%")
                    st.image(str(path), width=220)

    with col2:
        st.subheader("2. Détection d'image générée par IA")
        st.warning("Au premier lancement, le modèle pré-entraîné est téléchargé depuis Hugging Face. Une connexion Internet est nécessaire.")
        if st.button("Analyser : réelle ou générée par IA", use_container_width=True):
            with st.spinner("Chargement du modèle et analyse en cours..."):
                try:
                    label, score, details = classify_ai_image(query_path)
                    st.metric("Classe prédite", label, f"Confiance : {score:.1%}")
                    st.write("Détails :")
                    for item in details:
                        st.write(f"- {item['label']} : {item['score']:.1%}")
                except Exception as exc:
                    st.error("Impossible de charger ou d'exécuter le modèle.")
                    st.exception(exc)

    try:
        os.unlink(query_path)
    except OSError:
        pass

st.divider()
st.subheader("Ajouter des images à la base de comparaison")
st.write("Copiez vos images de référence dans le dossier `database/images`, puis relancez la comparaison.")
st.code("ImageGuard/database/images/")
