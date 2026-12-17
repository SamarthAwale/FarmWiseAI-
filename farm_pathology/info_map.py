"""
farm_pathology/info_map.py

Rule-based disease knowledge base aligned with PlantVillage Dataset categories.
Each entry maps a detected crop/condition to actionable agronomic recommendations.
"""

DISEASE_INSIGHTS = {

    # ── TOMATO ────────────────────────────────────────────────────────────────
    "Tomato": {
        "disease": "Early Blight",
        "cause": "Fungus (Alternaria solani) — thrives in warm, humid conditions.",
        "risk": "Medium",
        "treatment": {
            "organic":   "Apply Serenade Garden bio-fungicide or copper-based spray weekly.",
            "chemical":  "Chlorothalonil (Daconil) or Mancozeb at label rate every 7–10 days.",
        },
        "fertilizer": "Balanced NPK (10-10-10); ensure adequate potassium to boost cell-wall strength.",
        "pesticide":  "Avoid broad-spectrum insecticides; target aphid vectors with neem oil.",
        "prevention": "Rotate crops every 3 years; mulch to prevent soil splash onto lower leaves.",
        "tip": "Remove and destroy infected leaves immediately to break the disease cycle.",
    },
    "Tomato___Early_blight": {
        "disease": "Early Blight",
        "cause": "Fungus (Alternaria solani)",
        "risk": "Medium",
        "treatment": {
            "organic":   "Copper-based fungicide or Bacillus subtilis spray.",
            "chemical":  "Chlorothalonil or Azoxystrobin.",
        },
        "fertilizer": "Calcium-enriched fertilizer to strengthen cell walls.",
        "pesticide":  "Neem oil to control whitefly vectors.",
        "prevention": "Stake plants for airflow; avoid overhead irrigation.",
        "tip": "Water at the base of the plant early in the morning.",
    },
    "Tomato___Late_blight": {
        "disease": "Late Blight",
        "cause": "Oomycete (Phytophthora infestans) — spreads rapidly in cool, wet weather.",
        "risk": "Severe",
        "treatment": {
            "organic":   "Copper hydroxide spray (Kocide 3000) every 5–7 days.",
            "chemical":  "Metalaxyl-M + Mancozeb (Ridomil Gold MZ) at first sign of infection.",
        },
        "fertilizer": "Phosphorus-rich feed (0-46-0) to strengthen root immunity.",
        "pesticide":  "None specific; focus on fungicidal control.",
        "prevention": "Plant resistant varieties (e.g., Mountain Magic); ensure wide plant spacing.",
        "tip": "Destroy all infected plant debris — do NOT compost it.",
    },
    "Tomato___Leaf_Miner": {
        "disease": "Leaf Miner Infestation",
        "cause": "Liriomyza spp. larvae tunnel through leaf tissue.",
        "risk": "Medium",
        "treatment": {
            "organic":   "Spinosad spray or release Diglyphus isaea parasitic wasps.",
            "chemical":  "Abamectin (Agri-Mek) applied as a foliar spray.",
        },
        "fertilizer": "Standard NPK; avoid excess nitrogen which attracts pests.",
        "pesticide":  "Abamectin or Cyromazine targeting larval stage.",
        "prevention": "Use yellow sticky traps; remove and destroy mined leaves.",
        "tip": "Avoid broad-spectrum insecticides that kill natural parasitoids.",
    },
    "Tomato___Septoria_leaf_spot": {
        "disease": "Septoria Leaf Spot",
        "cause": "Fungus (Septoria lycopersici) — spreads via water splash.",
        "risk": "Medium",
        "treatment": {
            "organic":   "Copper fungicide or Bacillus subtilis spray.",
            "chemical":  "Chlorothalonil or Propiconazole.",
        },
        "fertilizer": "Balanced NPK with added calcium.",
        "pesticide":  "Neem oil for associated pest control.",
        "prevention": "Stake plants, remove lower leaves, avoid overhead watering.",
        "tip": "Start fungicide applications before symptoms appear in wet seasons.",
    },
    "Tomato___Spider_mites": {
        "disease": "Two-Spotted Spider Mite",
        "cause": "Tetranychus urticae — severe in hot, dry conditions.",
        "risk": "High",
        "treatment": {
            "organic":   "Insecticidal soap spray or predatory mites (Phytoseiulus persimilis).",
            "chemical":  "Bifenazate (Acramite) or Abamectin.",
        },
        "fertilizer": "Ensure proper soil moisture; water-stressed plants are more susceptible.",
        "pesticide":  "Miticide — avoid pyrethroids which can worsen mite outbreaks.",
        "prevention": "Maintain adequate irrigation; avoid dusty field conditions.",
        "tip": "Spray the underside of leaves where mites congregate.",
    },
    "Tomato___Bacterial_spot": {
        "disease": "Bacterial Spot",
        "cause": "Xanthomonas spp. — common after heavy rain or hail damage.",
        "risk": "High",
        "treatment": {
            "organic":   "Copper bactericide spray at first sign of disease.",
            "chemical":  "Copper hydroxide + Mancozeb tank mix.",
        },
        "fertilizer": "Avoid excess nitrogen; use balanced fertilizer.",
        "pesticide":  "None specific for bacteria; focus on bactericide.",
        "prevention": "Use certified disease-free seed; avoid working in wet fields.",
        "tip": "Copper resistance can develop — rotate with alternative bactericides.",
    },
    "Tomato___healthy": {
        "disease": "No Disease Detected",
        "cause": "Plant appears healthy with no visible pathogen signs.",
        "risk": "Low",
        "treatment": {
            "organic":   "Continue regular neem oil spray as preventive measure.",
            "chemical":  "No treatment required.",
        },
        "fertilizer": "Regular balanced NPK feeding; monthly foliar micronutrient spray.",
        "pesticide":  "Preventive neem oil or insecticidal soap every 2 weeks.",
        "prevention": "Maintain crop rotation and field sanitation.",
        "tip": "Scout fields weekly to catch problems before they escalate.",
    },

    # ── POTATO ────────────────────────────────────────────────────────────────
    "Potato": {
        "disease": "Late Blight",
        "cause": "Oomycete (Phytophthora infestans)",
        "risk": "Severe",
        "treatment": {
            "organic":   "Bio-fungicides (Bacillus subtilis, e.g., Serenade).",
            "chemical":  "Mancozeb or Metalaxyl-M applied preventively.",
        },
        "fertilizer": "Potassium-rich fertilizer (0-0-60) to enhance disease tolerance.",
        "pesticide":  "None specific; prioritize fungicide schedule.",
        "prevention": "Use certified disease-free seed tubers; hill soil around plants.",
        "tip": "Destroy all volunteer potato plants from previous years.",
    },
    "Potato___Late_blight": {
        "disease": "Late Blight",
        "cause": "Phytophthora infestans — spreads rapidly in cool, humid weather.",
        "risk": "Severe",
        "treatment": {
            "organic":   "Copper hydroxide (Kocide) or Bacillus subtilis.",
            "chemical":  "Ridomil Gold MZ (Metalaxyl + Mancozeb).",
        },
        "fertilizer": "Phosphorus boost (MAP) to strengthen plant immunity.",
        "pesticide":  "None — fungicide is primary control.",
        "prevention": "Plant in well-drained soil; use resistant varieties like Sarpo Mira.",
        "tip": "Apply fungicide before infection during high-risk weather (cool + wet).",
    },
    "Potato___Early_blight": {
        "disease": "Early Blight",
        "cause": "Fungus (Alternaria solani)",
        "risk": "Medium",
        "treatment": {
            "organic":   "Copper-based fungicide spray every 7 days.",
            "chemical":  "Chlorothalonil or Azoxystrobin.",
        },
        "fertilizer": "Balanced NPK; avoid nitrogen excess.",
        "pesticide":  "Neem oil for secondary pest control.",
        "prevention": "Remove crop debris; avoid overhead irrigation.",
        "tip": "Maintain plant vigor with proper nutrition to reduce susceptibility.",
    },
    "Potato___healthy": {
        "disease": "No Disease Detected",
        "cause": "Potato plant appears healthy.",
        "risk": "Low",
        "treatment": {
            "organic":   "Preventive copper spray before rainy season.",
            "chemical":  "No treatment required.",
        },
        "fertilizer": "Apply NPK 12-12-17 at tuber initiation stage.",
        "pesticide":  "Monitor for Colorado potato beetle; use neem oil preventively.",
        "prevention": "Rotate with non-solanaceous crops every 3–4 years.",
        "tip": "Hill soil around plants to prevent tuber greening and blight entry.",
    },

    # ── CORN / MAIZE ──────────────────────────────────────────────────────────
    "Corn": {
        "disease": "Northern Leaf Blight",
        "cause": "Fungus (Setosphaeria turcica)",
        "risk": "High",
        "treatment": {
            "organic":   "Trichoderma-based bio-fungicide application.",
            "chemical":  "Propiconazole or Azoxystrobin at VT/R1 growth stage.",
        },
        "fertilizer": "Nitrogen top-dressing at V6 stage; balanced NPK base.",
        "pesticide":  "Target fall armyworm with Emamectin Benzoate.",
        "prevention": "Plant resistant hybrids; maintain proper plant density.",
        "tip": "Apply fungicide at silking stage for maximum ROI.",
    },
    "Corn___Common_rust": {
        "disease": "Common Rust",
        "cause": "Fungus (Puccinia sorghi) — wind-dispersed spores.",
        "risk": "Medium",
        "treatment": {
            "organic":   "Sulfur-based fungicide or neem oil spray.",
            "chemical":  "Triazole fungicides (Tebuconazole or Propiconazole).",
        },
        "fertilizer": "Adequate potassium (K) application reduces rust severity.",
        "pesticide":  "None specific for rust.",
        "prevention": "Plant rust-resistant hybrids; early planting avoids peak spore loads.",
        "tip": "Rust spreads fastest when night temperatures are 60–70°F with dew.",
    },
    "Corn___Northern_Leaf_Blight": {
        "disease": "Northern Corn Leaf Blight",
        "cause": "Fungus (Setosphaeria turcica) — favors cool, moist weather.",
        "risk": "High",
        "treatment": {
            "organic":   "Trichoderma viride bio-fungicide.",
            "chemical":  "Azoxystrobin + Propiconazole (Quilt Xcel).",
        },
        "fertilizer": "Ensure balanced N-P-K; avoid nitrogen deficiency.",
        "pesticide":  "Fall armyworm control with Chlorantraniliprole.",
        "prevention": "Rotate with soybean or wheat; till crop residue.",
        "tip": "Scout fields at V8 stage onward for early lesion detection.",
    },
    "Corn___healthy": {
        "disease": "No Disease Detected",
        "cause": "Maize plant appears healthy.",
        "risk": "Low",
        "treatment": {
            "organic":   "Preventive Trichoderma seed treatment.",
            "chemical":  "No treatment required.",
        },
        "fertilizer": "Apply urea top-dressing at knee-high stage (V6).",
        "pesticide":  "Yellow sticky traps for aphid monitoring.",
        "prevention": "Maintain proper plant spacing (20–25 cm) for airflow.",
        "tip": "Irrigate during silking and grain fill for maximum yield.",
    },

    # ── GRAPE ─────────────────────────────────────────────────────────────────
    "Grape": {
        "disease": "Black Rot",
        "cause": "Fungus (Guignardia bidwellii) — spreads during warm, wet weather.",
        "risk": "High",
        "treatment": {
            "organic":   "Sulfur dust or copper-based spray from bud break.",
            "chemical":  "Myclobutanil (Rally) or Mancozeb applied every 10–14 days.",
        },
        "fertilizer": "Balanced potassium and phosphorus; avoid excess nitrogen.",
        "pesticide":  "Insecticidal soap for leafhoppers.",
        "prevention": "Prune for canopy airflow; remove mummified berries from vines.",
        "tip": "Critical spray window: between bud break and berry touch.",
    },
    "Grape___Esca_(Black_Measles)": {
        "disease": "Esca (Black Measles)",
        "cause": "Wood-rotting fungi (Phaeoacremonium spp.) — enters through pruning wounds.",
        "risk": "Severe",
        "treatment": {
            "organic":   "Apply wound sealant after pruning; use Trichoderma paste.",
            "chemical":  "No fully effective chemical cure; prevention is critical.",
        },
        "fertilizer": "Maintain vine vigor with balanced NPK + micronutrients.",
        "pesticide":  "None applicable for wood fungi.",
        "prevention": "Prune during dry weather; seal all wounds; remove infected wood.",
        "tip": "Delay pruning until after frost risk to reduce infection window.",
    },
    "Grape___healthy": {
        "disease": "No Disease Detected",
        "cause": "Grapevine appears healthy.",
        "risk": "Low",
        "treatment": {
            "organic":   "Preventive sulfur spray during humid periods.",
            "chemical":  "No treatment required.",
        },
        "fertilizer": "Apply potassium sulfate (SOP) for berry quality.",
        "pesticide":  "Pheromone traps for grape berry moth monitoring.",
        "prevention": "Maintain open canopy through summer pruning.",
        "tip": "Monitor for powdery mildew on shoot tips during rapid growth.",
    },

    # ── APPLE ─────────────────────────────────────────────────────────────────
    "Apple": {
        "disease": "Apple Scab",
        "cause": "Fungus (Venturia inaequalis) — primary infection during spring rains.",
        "risk": "High",
        "treatment": {
            "organic":   "Copper or sulfur fungicide from green tip through petal fall.",
            "chemical":  "Captan or Myclobutanil applied on Mills Period infection days.",
        },
        "fertilizer": "Moderate nitrogen; calcium foliar spray for fruit finish.",
        "pesticide":  "Codling moth control with Kaolin clay or Cydia lure traps.",
        "prevention": "Rake and destroy fallen leaves in autumn; plant scab-resistant varieties.",
        "tip": "Use a disease-warning system (e.g., RIMpro) to optimize spray timing.",
    },
    "Apple___Black_rot": {
        "disease": "Black Rot",
        "cause": "Fungus (Botryosphaeria obtusa) — enters through wounds and lenticels.",
        "risk": "High",
        "treatment": {
            "organic":   "Copper fungicide; prune and destroy infected wood.",
            "chemical":  "Captan or Thiophanate-methyl.",
        },
        "fertilizer": "Avoid excess nitrogen; use balanced NPK.",
        "pesticide":  "None specifically; focus on sanitation.",
        "prevention": "Prune dead wood; remove mummified fruit; manage fire blight wounds.",
        "tip": "All Black Rot infections originate from infected wood or mummified fruit.",
    },
    "Apple___healthy": {
        "disease": "No Disease Detected",
        "cause": "Apple tree appears healthy.",
        "risk": "Low",
        "treatment": {
            "organic":   "Dormant copper spray before bud break.",
            "chemical":  "No treatment required.",
        },
        "fertilizer": "Apply calcium nitrate at petal fall for fruit quality.",
        "pesticide":  "Pheromone trap monitoring for codling moth.",
        "prevention": "Annual dormant pruning to maintain open canopy.",
        "tip": "Apply reflective mulch under trees to reduce scab spore buildup.",
    },

    # ── PEPPER ────────────────────────────────────────────────────────────────
    "Pepper": {
        "disease": "Bacterial Spot",
        "cause": "Xanthomonas campestris pv. vesicatoria — spread by rain splash.",
        "risk": "High",
        "treatment": {
            "organic":   "Copper bactericide (Kocide) applied weekly.",
            "chemical":  "Copper hydroxide + Mancozeb tank mix.",
        },
        "fertilizer": "Balanced NPK; avoid excess nitrogen which promotes lush, susceptible growth.",
        "pesticide":  "Control thrips (vector) with Spinosad.",
        "prevention": "Use disease-free transplants; avoid overhead irrigation.",
        "tip": "Copper resistance is common — alternate with different bactericides.",
    },
    "Pepper___healthy": {
        "disease": "No Disease Detected",
        "cause": "Pepper plant appears healthy.",
        "risk": "Low",
        "treatment": {
            "organic":   "Preventive copper spray during wet periods.",
            "chemical":  "No treatment required.",
        },
        "fertilizer": "High potassium feed during fruiting stage (0-0-50).",
        "pesticide":  "Yellow sticky traps for whitefly monitoring.",
        "prevention": "Maintain 45–60 cm spacing for good airflow.",
        "tip": "Foliar calcium spray prevents blossom end rot.",
    },

    # ── WHEAT / RICE ──────────────────────────────────────────────────────────
    "Wheat": {
        "disease": "Wheat Rust (Yellow/Stripe Rust)",
        "cause": "Fungus (Puccinia striiformis) — favors cool temperatures.",
        "risk": "Severe",
        "treatment": {
            "organic":   "Sulfur-based fungicide or biocontrol agents (Bacillus spp.).",
            "chemical":  "Propiconazole (Tilt) or Tebuconazole applied at flag leaf stage.",
        },
        "fertilizer": "Balanced NPK; avoid late high-N applications that increase susceptibility.",
        "pesticide":  "Aphicide (Imidacloprid or Dimethoate) for aphid vectors of BYDV.",
        "prevention": "Plant rust-resistant varieties; early sowing to escape peak rust season.",
        "tip": "Monitor flag leaf — protecting it preserves up to 30% of yield.",
    },
    "Rice": {
        "disease": "Rice Blast",
        "cause": "Fungus (Magnaporthe oryzae) — favors high humidity and excess nitrogen.",
        "risk": "Severe",
        "treatment": {
            "organic":   "Silicon-enriched fertilizer (potassium silicate) to harden cell walls.",
            "chemical":  "Tricyclazole or Isoprothiolane at panicle initiation.",
        },
        "fertilizer": "Split nitrogen applications; reduce N rate in blast-prone fields.",
        "pesticide":  "Brown planthopper control with Buprofezin or Imidacloprid.",
        "prevention": "Plant blast-resistant varieties (e.g., IR64); avoid excessive N.",
        "tip": "Drain fields for 3–5 days mid-tillering to reduce blast pressure.",
    },

    # ── MANGO ─────────────────────────────────────────────────────────────────
    "Mango": {
        "disease": "Anthracnose",
        "cause": "Fungus (Colletotrichum gloeosporioides) — post-harvest and on flowers.",
        "risk": "High",
        "treatment": {
            "organic":   "Neem oil or copper-based fungicide spray before flowering.",
            "chemical":  "Azoxystrobin or Carbendazim during flowering and fruit set.",
        },
        "fertilizer": "Potassium and phosphorus at fruit development stage.",
        "pesticide":  "Mango hopper control with Malathion or neem oil.",
        "prevention": "Prune for canopy airflow; remove fallen fruit promptly.",
        "tip": "Avoid overhead irrigation during flowering to reduce infection risk.",
    },

    # ── DEFAULT FALLBACK ──────────────────────────────────────────────────────
    "Default": {
        "disease": "Unspecified Crop Stress",
        "cause": "Could be environmental stress, nutrient deficiency, or an unrecognized pathogen.",
        "risk": "Unknown",
        "treatment": {
            "organic":   "Apply balanced organic compost; spray neem oil as broad-spectrum preventive.",
            "chemical":  "Conduct soil test; apply specific nutrient corrections (NPK balance).",
        },
        "fertilizer": "Perform soil test first; apply deficient nutrients (N, P, K, or micronutrients).",
        "pesticide":  "Broad-spectrum neem oil; identify pest before chemical application.",
        "prevention": "Regular field scouting, crop rotation, and soil health management.",
        "tip": "Consult a local agricultural extension officer for a precise diagnosis.",
    },
}
