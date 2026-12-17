"""
farm_pathology/predictor.py

Wraps the Pl@ntNet API for plant species identification, then maps the result
to a detailed agronomic report using the DISEASE_INSIGHTS knowledge base.
"""

import os
import re
import requests
import mimetypes
from django.conf import settings
from .info_map import DISEASE_INSIGHTS


# ── Keyword → DB key mapping ──────────────────────────────────────────────────
# Maps common name fragments (lower-case) to DISEASE_INSIGHTS keys.
# Extend this table as more crops are added.
_KEYWORD_MAP = {
    "tomato":   "Tomato",
    "potato":   "Potato",
    "corn":     "Corn",
    "maize":    "Corn",
    "grape":    "Grape",
    "grapevine":"Grape",
    "vitis":    "Grape",
    "apple":    "Apple",
    "pepper":   "Pepper",
    "capsicum": "Pepper",
    "wheat":    "Wheat",
    "triticum": "Wheat",
    "rice":     "Rice",
    "oryza":    "Rice",
    "paddy":    "Rice",
    "mango":    "Mango",
    "mangifera":"Mango",
}


def _map_name_to_key(name: str) -> str:
    """
    Given a common or scientific plant name returned by Pl@ntNet,
    return the best matching key in DISEASE_INSIGHTS.
    Falls back to 'Default'.
    """
    name_lower = name.lower()
    for keyword, key in _KEYWORD_MAP.items():
        if keyword in name_lower:
            return key
    # Direct exact match (e.g. "Mango")
    if name in DISEASE_INSIGHTS:
        return name
    return "Default"


class CropPredictor:
    def __init__(self):
        self.name = "FarmWise AI Vision (Pl@ntNet Engine)"
        self.api_key = getattr(settings, "PLANTNET_API_KEY", None)
        self.api_url = (
            f"https://my-api.plantnet.org/v2/identify/all"
            f"?api-key={self.api_key}&include-related-images=false"
        )
        print(f"[{self.name}] Initialized.")

    # ── Public API ────────────────────────────────────────────────────────────

    def predict(self, image_path: str) -> dict:
        """
        Run inference on *image_path* and return a structured report dict.

        Returns
        -------
        dict with keys:
            crop, condition, disease, cause, risk,
            symptoms, organic, chemical, fertilizer, pesticide,
            prevention, tip, confidence
        """
        if not self.api_key:
            return self._error_report("API key not configured in settings.py.")

        try:
            result = self._call_plantnet(image_path)
            if "error" in result:
                return self._error_report(result["error"])

            name  = result["name"]
            score = result["score"]
            key   = _map_name_to_key(name)
            return self._build_report(name, score, key)

        except requests.exceptions.Timeout:
            return self._error_report("Pl@ntNet API timed out. Please retry.")
        except requests.exceptions.ConnectionError:
            return self._error_report("Network error — check internet connection.")
        except Exception as exc:
            print(f"[{self.name}] Unexpected error: {exc}")
            return self._error_report(str(exc))

    # ── Private helpers ───────────────────────────────────────────────────────

    def _call_plantnet(self, image_path: str) -> dict:
        """POST image to Pl@ntNet and return {name, score} or {error}."""
        # Pl@ntNet strictly requires image/jpeg or image/png
        ext = os.path.splitext(image_path)[1].lower()
        if ext in ('.png',):
            mime_type = 'image/png'
        else:
            mime_type = 'image/jpeg'

        with open(image_path, "rb") as fh:
            # We must provide 'organs' parameter for the identify/all endpoint
            # or use the multipart 'images' field correctly.
            files = [('images', (os.path.basename(image_path), fh, mime_type))]
            data = {'organs': ['leaf']}
            
            resp = requests.post(
                self.api_url, 
                files=files, 
                data=data, 
                timeout=30
            )

        if resp.status_code == 404:
            return {"error": "No plant recognised in the image. Try a clearer, closer shot."}
        if resp.status_code != 200:
            return {"error": f"Pl@ntNet API error {resp.status_code}: {resp.text[:120]}"}

        data    = resp.json()
        results = data.get("results", [])
        if not results:
            return {"error": "No results returned by Pl@ntNet."}

        top     = results[0]
        species = top.get("species", {})
        score   = top.get("score", 0.0)
        common  = species.get("commonNames", [])
        name    = (
            common[0].capitalize()
            if common
            else species.get("scientificNameWithoutAuthor", "Unknown")
        )
        return {"name": name, "score": score}

    def _build_report(self, name: str, score: float, key: str) -> dict:
        """Construct the full report dict from the knowledge base."""
        insight = DISEASE_INSIGHTS.get(key, DISEASE_INSIGHTS["Default"])
        condition = "Healthy" if "healthy" in insight["disease"].lower() or "No Disease" in insight["disease"] else "Diseased"

        return {
            "crop":        name,
            "condition":   condition,
            "disease":     insight["disease"],
            "cause":       insight["cause"],
            "risk":        insight["risk"],
            "symptoms":    self._symptom_text(insight["disease"]),
            "organic":     insight["treatment"]["organic"],
            "chemical":    insight["treatment"]["chemical"],
            "fertilizer":  insight.get("fertilizer", "Apply balanced NPK fertilizer."),
            "pesticide":   insight.get("pesticide", "Consult local agronomist for pesticide advice."),
            "prevention":  insight["prevention"],
            "tip":         insight["tip"],
            "confidence":  f"{score * 100:.1f}",
        }

    def _error_report(self, message: str) -> dict:
        """Return a safe error report so the template always has valid keys."""
        fallback = DISEASE_INSIGHTS["Default"]
        return {
            "crop":        "Unknown",
            "condition":   "Error",
            "disease":     "Analysis Failed",
            "cause":       message,
            "risk":        "Unknown",
            "symptoms":    "Unable to analyse image — see error above.",
            "organic":     fallback["treatment"]["organic"],
            "chemical":    fallback["treatment"]["chemical"],
            "fertilizer":  fallback.get("fertilizer", "—"),
            "pesticide":   fallback.get("pesticide", "—"),
            "prevention":  fallback["prevention"],
            "tip":         fallback["tip"],
            "confidence":  "0.0",
        }

    @staticmethod
    def _symptom_text(disease: str) -> str:
        """Generate a brief symptom description from the disease name."""
        symptom_map = {
            "blight":       "Dark, water-soaked lesions expanding rapidly on leaves and stems.",
            "rust":         "Orange-yellow powdery pustules on leaf surfaces.",
            "spot":         "Circular or angular spots with yellow halos on foliage.",
            "miner":        "Winding pale tunnels visible on leaf surface.",
            "mite":         "Fine webbing, stippled yellowing on upper leaf surface.",
            "rot":          "Sunken, dark, decaying areas on fruit or stems.",
            "mildew":       "White powdery coating on young leaves and shoots.",
            "healthy":      "No visible disease symptoms — plant looks vigorous.",
            "no disease":   "No visible disease symptoms — plant looks vigorous.",
            "mosaic":       "Yellow-green mosaic pattern; leaves may be distorted.",
            "anthracnose":  "Sunken dark lesions on fruit; twig dieback.",
            "bacterial":    "Water-soaked angular lesions that turn necrotic.",
            "esca":         "Interveinal leaf scorch ('tiger stripe'); wood decay.",
        }
        disease_lower = disease.lower()
        for keyword, description in symptom_map.items():
            if keyword in disease_lower:
                return description
        return "Visual symptoms detected — refer to diagnosis for details."
