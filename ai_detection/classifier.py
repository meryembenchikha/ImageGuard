from transformers import pipeline

# Modèle public indiqué comme Apache-2.0 sur sa fiche Hugging Face.
# Le modèle et ses dépendances sont téléchargés au premier lancement.
MODEL_ID = "capcheck/ai-human-generated-image-detection"
_classifier = None

def classify_ai_image(image_path):
    global _classifier
    if _classifier is None:
        _classifier = pipeline("image-classification", model=MODEL_ID)
    results = _classifier(image_path, top_k=None)
    results = sorted(results, key=lambda x: x["score"], reverse=True)
    best = results[0]
    label = best["label"]
    normalized = label.lower()
    if "ai" in normalized or "fake" in normalized or "generated" in normalized:
        friendly = "Probablement générée par IA"
    elif "human" in normalized or "real" in normalized:
        friendly = "Probablement réelle / humaine"
    else:
        friendly = label
    return friendly, float(best["score"]), results
