"""
Comprehensive Botanical Pathology & Agronomic Precautions Knowledge Base
Grounded in ICAR (Indian Council of Agricultural Research) & FAO Standards.
Covers 60+ crop pathology entries across Vegetables, Fruits, and Foliar/Field Crops.
"""

DISEASES_KB_DATA = [
    # ==========================================
    # VEGETABLES: TOMATO
    # ==========================================
    {
        "id": "tomato_early_blight",
        "crop": "Tomato",
        "cropHi": "टमाटर",
        "category": "vegetables",
        "scientificName": "Solanum lycopersicum",
        "diseaseName": "Tomato - Early Blight",
        "diseaseNameHi": "टमाटर - अगेती झुलसा (Early Blight)",
        "pathogen": "Alternaria solani (Sorauer)",
        "pathogenType": "Fungal Pathogen (Pleosporaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक (प्लिओस्पोरेसी)",
        "confidence": 94.2,
        "severity": "severe",
        "spreadRisk": "High (Wind-borne conidia and rain-splash)",
        "spreadRiskHi": "उच्च (हवा और बारिश की बूंदों से तीव्र फैलाव)",
        "optimalConditions": "24°C - 29°C with prolonged foliar wetness (>85% RH)",
        "optimalConditionsHi": "24°C - 29°C तापमान और 85% से अधिक आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Dark brown to black necrotic spots with concentric target-board rings.",
            "Yellow chlorotic halo around leaf lesions.",
            "Lower and older leaves infected first, drying and defoliating upwards."
        ],
        "boundingBoxes": [
            {"x": 28.0, "y": 24.0, "w": 32.0, "h": 30.0, "label": "Concentric Target Spot (94% Conf)", "confidence": 94.0},
            {"x": 62.0, "y": 48.0, "w": 24.0, "h": 26.0, "label": "Marginal Chlorosis (89% Conf)", "confidence": 89.0}
        ],
        "remedies": {
            "organic": [
                "Apply Bio-Fungicide: Spray Bacillus subtilis (Serenade ASO) at 5ml/L every 7 days.",
                "Neem Seed Kernel Extract (NSKE 5%): Cold-pressed neem oil (3ml/L) with mild surfactant at dusk.",
                "Trichoderma viride foliar wash: 10g/L bio-inoculant to outcompete foliar spore germ tubes."
            ],
            "organicHi": [
                "जैव कवकनाशी: बैसिलस सबटिलिस (5 मिली/लीटर) का प्रत्येक 7 दिन पर छिड़काव करें।",
                "नीम तेल घोल: शुद्ध नीम तेल (3 मिली/लीटर) शाम के समय पत्तियों पर स्प्रे करें।",
                "ट्राइकोडर्मा विरिडी जैव-घोल (10 ग्राम/लीटर) से पत्तियों को धोएं।"
            ],
            "chemical": [
                "Curative Spray: Mancozeb 75% WP @ 2.0g/L or Chlorothalonil 75% WP @ 2.5g/L immediately.",
                "Systemic Rotation: Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L for lesion arrest.",
                "Copper Protectant: Copper Oxychloride 50% WP @ 2.5g/L on lower stems."
            ],
            "chemicalHi": [
                "सटीक कवकनाशी: मैंकोजेब 75% WP (2 ग्राम/लीटर) अथवा क्लोरोथैलोनिल का छिड़काव करें।",
                "प्रणालीगत उपचार: एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर)।",
                "कॉपर ऑक्सीक्लोराइड 50% WP (2.5 ग्राम/लीटर) का निचले तनों पर छिड़काव करें।"
            ],
            "prevention": [
                "Prune lower foliage: Remove any leaves within 15 cm of soil surface to break rain-splash inoculation.",
                "Apply organic straw mulch around root zones.",
                "Implement minimum 3-year crop rotation excluding Solanaceous plants."
            ],
            "preventionHi": [
                "निचली पत्तियों की छंटाई: जमीन से 15 सेमी ऊंचाई तक की सभी पत्तियां हटा दें।",
                "जड़ों के आसपास पुआल या काली प्लास्टिक मल्चिंग बिछाएं।",
                "कम से कम 3 साल तक टमाटर, आलू और बैंगन का चक्रीकरण अपनाएं।"
            ],
            "irrigation": [
                "Switch strictly to micro-drip fertigation. Never apply overhead sprinkler irrigation.",
                "Irrigate solely in early morning hours to allow rapid canopy drying before mid-day."
            ],
            "irrigationHi": [
                "केवल ड्रिप (टपक) सिंचाई अपनाएं, फव्वारा सिंचाई से पूरी तरह बचें।",
                "सुबह के समय ही सिंचाई करें ताकि दोपहर से पहले पत्तियां सूख जाएं।"
            ]
        },
        "keywords": ["tomato", "tamatar", "early blight", "target spot", "alternaria", "concentric"]
    },
    {
        "id": "tomato_late_blight",
        "crop": "Tomato",
        "cropHi": "टमाटर",
        "category": "vegetables",
        "scientificName": "Solanum lycopersicum",
        "diseaseName": "Tomato - Late Blight",
        "diseaseNameHi": "टमाटर - पछेती झुलसा (Late Blight)",
        "pathogen": "Phytophthora infestans (Mont.) de Bary",
        "pathogenType": "Oomycete Water Mold",
        "pathogenTypeHi": "ऊमाईसिट जल-फफूंद",
        "confidence": 96.0,
        "severity": "severe",
        "spreadRisk": "Critical (Destroys entire field within 72 hours under overcast moist skies)",
        "spreadRiskHi": "अत्यधिक गंभीर (बादल और नमी में 3 दिनों के भीतर पूरी फसल नष्ट कर देता है)",
        "optimalConditions": "15°C - 22°C with persistent cloud cover, cool nights, and relative humidity >90%",
        "optimalConditionsHi": "15°C - 22°C तापमान, लगातार बादल और 90% से अधिक नमी",
        "imageUrl": "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Irregular water-soaked greasy gray lesions on leaves and stems.",
            "White fungal downy mold on the undersides of leaves during humid mornings.",
            "Rapid dark brown rot of green and ripening fruit."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 30.0, "w": 38.0, "h": 32.0, "label": "Greasy Water-Soaked Lesion (96% Conf)", "confidence": 96.0},
            {"x": 58.0, "y": 22.0, "w": 30.0, "h": 28.0, "label": "Abaxial Sporulation (94% Conf)", "confidence": 94.0}
        ],
        "remedies": {
            "organic": [
                "Bordeaux Mixture (1%): 1kg Copper Sulfate + 1kg Slaked Lime in 100L water as preventive coat.",
                "Copper Soap (Copper Octanoate) @ 4ml/L every 5 days during overcast periods.",
                "Apply Equisetum (horsetail) extract rich in bio-silicon to harden leaf cuticle."
            ],
            "organicHi": [
                "बोर्डो मिश्रण (1% घोल) का तुरंत सुरक्षात्मक छिड़काव करें।",
                "कॉपर सोप (4 मिली/लीटर) का 5 दिन के अंतराल पर प्रयोग करें।",
                "सिलिकॉन युक्त जैविक घोल से पत्तियों की बाहरी परत मजबूत करें।"
            ],
            "chemical": [
                "Emergency Curative: Cymoxanil 8% + Mancozeb 64% WP @ 2.5g/L immediately.",
                "Translaminar: Dimethomorph 50% WP @ 1.0g/L tank-mixed with Mancozeb.",
                "Oomyceticide: Mandipropamid 23.4% SC @ 0.8ml/L."
            ],
            "chemicalHi": [
                "आपातकालीन कवकनाशी: साइमोक्सानिल 8% + मैंकोजेब 64% (2.5 ग्राम/लीटर) तुरंत छिड़कें।",
                "डाइमेथोमॉर्फ 50% WP (1 ग्राम/लीटर) का सुरक्षात्मक स्प्रे करें।",
                "मैंडिप्रोपामाइड 23.4% SC (0.8 मिली/लीटर) का प्रयोग करें।"
            ],
            "prevention": [
                "Destroy all volunteer potato and tomato cull piles before planting season.",
                "Ensure maximum row spacing (75 cm) for prompt canopy drying.",
                "Plant resistant hybrids like Mountain Magic or Legend."
            ],
            "preventionHi": [
                "खेत में पड़े पुराने सड़े आलू व टमाटर के अवशेषों को जलाकर नष्ट करें।",
                "पौधों के बीच 75 सेमी की दूरी रखें ताकि हवा का आवागमन बना रहे।"
            ],
            "irrigation": [
                "Never run overhead sprinklers in cloudy or rainy weather.",
                "Keep soil drainage trenches unclogged to avoid root saturation."
            ],
            "irrigationHi": [
                "बादल वाले मौसम में फव्वारा सिंचाई बिल्कुल न करें।",
                "जलभराव से बचने के लिए जल निकासी नालियां खुली रखें।"
            ]
        },
        "keywords": ["tomato", "late blight", "phytophthora", "greasy spot", "water soaked", "pacheti"]
    },
    {
        "id": "tomato_bacterial_spot",
        "crop": "Tomato",
        "cropHi": "टमाटर",
        "category": "vegetables",
        "scientificName": "Solanum lycopersicum",
        "diseaseName": "Tomato - Bacterial Spot",
        "diseaseNameHi": "टमाटर - जीवाणु पत्ती धब्बा (Bacterial Spot)",
        "pathogen": "Xanthomonas vesicatoria",
        "pathogenType": "Bacterial Pathogen",
        "pathogenTypeHi": "जीवाणु जनित रोगकारक",
        "confidence": 93.0,
        "severity": "moderate",
        "spreadRisk": "High (Splashing rain and mechanical equipment during wet field work)",
        "spreadRiskHi": "उच्च (बारिश की छींटों और औजारों से प्रसार)",
        "optimalConditions": "25°C - 30°C with high relative humidity and warm rainy days",
        "optimalConditionsHi": "25°C - 30°C तापमान और गर्म बारिश का मौसम",
        "imageUrl": "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Small, dark, greasy circular lesions (<3mm) surrounded by yellow chlorotic halo.",
            "Lesion centers dry up and tear, giving leaves a shot-hole appearance.",
            "Rough, raised scabby black pustules on green fruit."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 28.0, "h": 28.0, "label": "Greasy Angular Spot (93% Conf)", "confidence": 93.0}
        ],
        "remedies": {
            "organic": [
                "Copper Hydroxide organic suspension spray at 2g/L.",
                "Hot water seed treatment at 50°C for 25 minutes prior to nursery sowing."
            ],
            "organicHi": [
                "कॉपर हाइड्रोक्साइड (2 ग्राम/लीटर) का घोल स्प्रे करें।",
                "बुवाई से पहले बीजों को 50°C गर्म पानी में 25 मिनट उपचारित करें।"
            ],
            "chemical": [
                "Copper Oxychloride 50% WP (2.5g/L) mixed with Streptocycline (0.2g/L).",
                "Kasugamycin 3% SL @ 1.5ml/L foliar spray."
            ],
            "chemicalHi": [
                "कॉपर ऑक्सीक्लोराइड 50% WP (2.5 ग्राम/लीटर) के साथ स्ट्रेप्टोसाइक्लिन (0.2 ग्राम/लीटर) मिलाकर स्प्रे करें।"
            ],
            "prevention": [
                "Never work or prune in tomato plots when leaves are wet with dew.",
                "Rotate crops with corn, wheat or legumes for 2 years."
            ],
            "preventionHi": [
                "पत्तियां गीली होने पर कभी भी निराई-गुड़ाई या छंटाई न करें।"
            ],
            "irrigation": [
                "Strict sub-surface drip irrigation only."
            ],
            "irrigationHi": [
                "केवल भूमिगत ड्रिप सिंचाई अपनाएं।"
            ]
        },
        "keywords": ["tomato", "bacterial spot", "xanthomonas", "greasy", "blister", "shot hole"]
    },
    {
        "id": "tomato_leaf_mold",
        "crop": "Tomato",
        "cropHi": "टमाटर",
        "category": "vegetables",
        "scientificName": "Solanum lycopersicum",
        "diseaseName": "Tomato - Leaf Mold",
        "diseaseNameHi": "टमाटर - पत्ती का फफूंद रोग (Leaf Mold)",
        "pathogen": "Passalora fulva (Cladosporium fulvum)",
        "pathogenType": "Fungal Foliar Pathogen",
        "pathogenTypeHi": "पत्ती फफूंद रोगजनक",
        "confidence": 92.5,
        "severity": "moderate",
        "spreadRisk": "Moderate-High (Thrives in polyhouses and greenhouses)",
        "spreadRiskHi": "मध्यम से उच्च (पॉलीहाउस और ग्रीनहाउस में तेजी से फैलता है)",
        "optimalConditions": "22°C - 26°C with relative humidity >85% and stagnant air",
        "optimalConditionsHi": "22°C - 26°C तापमान और 85% से अधिक आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Pale yellow or chlorotic diffuse spots on the upper leaf surface.",
            "Dense olive-green to velvet brown mold layer on corresponding underside.",
            "Leaves curl, wither, and drop prematurely."
        ],
        "boundingBoxes": [
            {"x": 30.0, "y": 30.0, "w": 35.0, "h": 32.0, "label": "Olive Velvety Foliar Mold (93% Conf)", "confidence": 93.0}
        ],
        "remedies": {
            "organic": [
                "Bio-control: Trichoderma harzianum foliar spray @ 5g/L.",
                "Potassium Bicarbonate spray (3g/L) with sticker."
            ],
            "organicHi": [
                "ट्राइकोडर्मा हार्ज़ियानम (5 ग्राम/लीटर) का छिड़काव करें।",
                "पोटेशियम बाइकार्बोनेट (3 ग्राम/लीटर) स्प्रे करें।"
            ],
            "chemical": [
                "Difenoconazole 25% EC @ 0.5ml/L or Chlorothalonil 75% WP @ 2.0g/L.",
                "Boscalid + Pyraclostrobin @ 1.0g/L."
            ],
            "chemicalHi": [
                "डिफेनोकोनाज़ोल 25% EC (0.5 मिली/लीटर) अथवा क्लोरोथैलोनिल का स्प्रे करें।"
            ],
            "prevention": [
                "Increase greenhouse ventilation fans to keep humidity below 80%.",
                "Prune dense suckers and lower canopy leaves."
            ],
            "preventionHi": [
                "पॉलीहाउस में वेंटिलेशन बढ़ाएं ताकि नमी 80% से नीचे रहे।"
            ],
            "irrigation": [
                "Irrigate early in the morning so greenhouse drops dry out before night."
            ],
            "irrigationHi": [
                "सुबह के समय ही सिंचाई करें।"
            ]
        },
        "keywords": ["tomato", "leaf mold", "passalora", "cladosporium", "velvet", "polyhouse"]
    },
    {
        "id": "tomato_mosaic_virus",
        "crop": "Tomato",
        "cropHi": "टमाटर",
        "category": "vegetables",
        "scientificName": "Solanum lycopersicum",
        "diseaseName": "Tomato - Mosaic Virus",
        "diseaseNameHi": "टमाटर - मोजेक वायरस (Tomato Mosaic Virus)",
        "pathogen": "Tomato Mosaic Tobamovirus (ToMV)",
        "pathogenType": "Viral Pathogen",
        "pathogenTypeHi": "विषाणु (वायरस) जनित रोगकारक",
        "confidence": 94.0,
        "severity": "severe",
        "spreadRisk": "High (Mechanical contact, workers hands, pruning shears, infected seed)",
        "spreadRiskHi": "उच्च (हाथों, कैंची और औजारों के संपर्क से तीव्र प्रसार)",
        "optimalConditions": "26°C - 32°C, mechanically transmitted during staking and pruning",
        "optimalConditionsHi": "26°C - 32°C तापमान और पौधों की कटाई-छंटाई के दौरान",
        "imageUrl": "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Mottling of light and dark green patterns on distorted foliage.",
            "Fern-like strap-leaf distortion and stunted growth.",
            "Brown internal browning and uneven ripening of fruit."
        ],
        "boundingBoxes": [
            {"x": 22.0, "y": 28.0, "w": 40.0, "h": 36.0, "label": "Mosaic Chlorotic Mottling (94% Conf)", "confidence": 94.0}
        ],
        "remedies": {
            "organic": [
                "Wash hands and tools with 20% skimmed milk solution before handling plants (inactivates virus).",
                "Rogue out and incinerate infected plants immediately.",
                "Apply neem formulation to deter mechanical chewing insect vectors."
            ],
            "organicHi": [
                "पौधों को छूने से पहले हाथों और औजारों को 20% मलाई रहित दूध के घोल से धोएं।",
                "संक्रमित पौधों को उखाड़कर तुरंत जला दें।"
            ],
            "chemical": [
                "No synthetic chemical curative exists for plant viruses.",
                "Spray Imidacloprid 17.8% SL @ 0.5ml/L or Thiamethoxam 25% WG @ 0.3g/L to control insect vectors."
            ],
            "chemicalHi": [
                "वायरस की कोई रासायनिक दवा नहीं होती; वाहक कीटों की रोकथाम के लिए इमिडाक्लोप्रिड स्प्रे करें।"
            ],
            "prevention": [
                "Plant certified ToMV-resistant F1 seed cultivars.",
                "Do not smoke or use tobacco products near tomato crops."
            ],
            "preventionHi": [
                "हमेशा वायरस प्रतिरोधी प्रमाणित बीजों का ही प्रयोग करें।"
            ],
            "irrigation": [
                "Standard drip fertigation; avoid handling drippers around sick plants."
            ],
            "irrigationHi": [
                "नियमित ड्रिप सिंचाई अपनाएं।"
            ]
        },
        "keywords": ["tomato", "mosaic virus", "tomv", "mottle", "fern leaf", "virus"]
    },
    {
        "id": "tomato_healthy",
        "crop": "Tomato",
        "cropHi": "टमाटर",
        "category": "vegetables",
        "scientificName": "Solanum lycopersicum",
        "diseaseName": "Tomato - Healthy Specimen",
        "diseaseNameHi": "टमाटर - पूर्ण स्वस्थ पौधा (No Disease)",
        "pathogen": "None (Optimum Chlorophyll Balance)",
        "pathogenType": "Physiologically Balanced",
        "pathogenTypeHi": "शारीरिक रूप से पूर्ण स्वस्थ",
        "confidence": 98.8,
        "severity": "mild",
        "spreadRisk": "Zero (Intact Epicuticular Wax Layer)",
        "spreadRiskHi": "शून्य (मजबूत प्राकृतिक सुरक्षा परत)",
        "optimalConditions": "20°C - 28°C with balanced fertility and sunshine",
        "optimalConditionsHi": "20°C - 28°C तापमान, भरपूर धूप व संतुलित पोषण",
        "imageUrl": "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Vibrant deep green foliage with uniform chlorophyll distribution.",
            "No foliar necrotic spots, chlorosis, or curling.",
            "Healthy vigor and robust stems."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Vibrant Healthy Foliage (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": [
                "Prophylactic foliar spray with cold-pressed neem oil (2ml/L) every 14 days.",
                "Apply vermicompost tea as a root drench to sustain beneficial rhizosphere microorganisms."
            ],
            "organicHi": [
                "सुरक्षात्मक रूप से हर 14 दिन पर हल्का नीम तेल (2 मिली/लीटर) स्प्रे करें।",
                "जड़ों में वर्मीकम्पोस्ट टी दें ताकि मिट्टी के मित्र जीवाणु सक्रिय रहें।"
            ],
            "chemical": [
                "No chemical sprays necessary. Avoid prophylactic fungicide treatments."
            ],
            "chemicalHi": [
                "वर्तमान में किसी रासायनिक कवकनाशी की आवश्यकता नहीं है।"
            ],
            "prevention": [
                "Maintain twice-weekly scout monitoring for early pest detection.",
                "Ensure trellising stakes remain upright."
            ],
            "preventionHi": [
                "सप्ताह में दो बार खेत का नियमित निरीक्षण जारी रखें।"
            ],
            "irrigation": [
                "Maintain tensiometer soil moisture reading between 65-75% field capacity."
            ],
            "irrigationHi": [
                "मिट्टी में नमी 65-75% क्षमता पर बनाए रखें।"
            ]
        },
        "keywords": ["tomato", "healthy", "swasth", "vigorous", "clean"]
    },

    # ==========================================
    # VEGETABLES: POTATO
    # ==========================================
    {
        "id": "potato_late_blight",
        "crop": "Potato",
        "cropHi": "आलू",
        "category": "vegetables",
        "scientificName": "Solanum tuberosum",
        "diseaseName": "Potato - Late Blight",
        "diseaseNameHi": "आलू - पछेती झुलसा (Late Blight)",
        "pathogen": "Phytophthora infestans (Mont.) de Bary",
        "pathogenType": "Oomycete Water Mold",
        "pathogenTypeHi": "ऊमाईसिट जल-फफूंद",
        "confidence": 96.5,
        "severity": "severe",
        "spreadRisk": "Critical (Destructive epidemic under continuous cloud cover and fog)",
        "spreadRiskHi": "अत्यधिक गंभीर (कोहरा और बादल रहने पर 48 घंटे में पूरी फसल नष्ट करने की क्षमता)",
        "optimalConditions": "12°C - 18°C night temp with >90% RH and persistent morning fog",
        "optimalConditionsHi": "12°C - 18°C रात का तापमान और 90% से अधिक नमी व कोहरा",
        "imageUrl": "https://images.unsplash.com/photo-1518977676601-b53f82aba655?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Large, irregular water-soaked dark brown to purplish lesions on leaflets.",
            "White frost-like mildew on undersides of infected leaflets during damp mornings.",
            "Infected tubers exhibit dry brown necrotic granular rot under the skin."
        ],
        "boundingBoxes": [
            {"x": 22.0, "y": 30.0, "w": 36.0, "h": 34.0, "label": "Water-Soaked Necrotic Lesion (97% Conf)", "confidence": 97.0},
            {"x": 60.0, "y": 25.0, "w": 28.0, "h": 30.0, "label": "Abaxial White Sporangia (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Bordeaux Mixture (1%): 1kg Copper Sulfate + 1kg Slaked Lime in 100L water.",
                "Copper Soap (Copper Octanoate) foliar application @ 4ml/L.",
                "Seaweed extract + silicon foliar wash to strengthen epidermal cell walls."
            ],
            "organicHi": [
                "बोर्डो मिश्रण (1%): 1 किग्रा कॉपर सल्फेट + 1 किग्रा चूना 100 लीटर पानी में मिलाकर छिड़कें।",
                "कॉपर सॉप घोल (4 मिली/लीटर) पत्तियों पर स्प्रे करें।",
                "समुद्री शैवाल का अर्क छिड़कें जिससे पत्तियों की बाहरी परत मजबूत बने।"
            ],
            "chemical": [
                "Emergency Systemic: Cymoxanil 8% + Mancozeb 64% WP @ 2.5g/L immediately.",
                "Translaminar Oomyceticide: Dimethomorph 50% WP @ 1.0g/L.",
                "Anti-Sporulant: Metalaxyl 8% + Mancozeb 64% WP @ 2.5g/L."
            ],
            "chemicalHi": [
                "आपातकालीन स्प्रे: साइमोक्सानिल + मैंकोजेब (2.5 ग्राम/लीटर) तुरंत छिड़कें।",
                "डाइमेथोमॉर्फ 50% WP (1 ग्राम/लीटर) का सुरक्षात्मक छिड़काव करें।",
                "मेटालैक्सिल + मैंकोजेब (2.5 ग्राम/लीटर) कवक के फैलाव को रोकता है।"
            ],
            "prevention": [
                "Plant strictly certified disease-free tuber seed stocks with apical dominance.",
                "High earthing-up (minimum 15 cm ridge) to shield daughter tubers from washed sporangia.",
                "Destroy volunteer potato cull piles before planting season."
            ],
            "preventionHi": [
                "हमेशा प्रमाणित रोगमुक्त बीज का ही प्रयोग करें।",
                "पौधों पर 15 सेमी ऊंची मिट्टी चढ़ाएं ताकि कंदों तक पानी का बहाव न पहुंचे।",
                "खेत के आसपास पड़े पुराने सड़े आलू के ढेरों को तुरंत नष्ट करें।"
            ],
            "irrigation": [
                "Never run overhead irrigation when morning temperatures remain below 18°C.",
                "Allow soil ridges to drain freely; avoid standing water in furrows."
            ],
            "irrigationHi": [
                "जब तापमान 18°C से कम हो तो कभी भी फव्वारा सिंचाई न करें।",
                "नालियों में पानी जमा न होने दें, जल निकासी सुगम रखें।"
            ]
        },
        "keywords": ["potato", "aaloo", "late blight", "phytophthora", "pacheti", "tuber rot"]
    },
    {
        "id": "potato_early_blight",
        "crop": "Potato",
        "cropHi": "आलू",
        "category": "vegetables",
        "scientificName": "Solanum tuberosum",
        "diseaseName": "Potato - Early Blight",
        "diseaseNameHi": "आलू - अगेती झुलसा (Early Blight)",
        "pathogen": "Alternaria solani",
        "pathogenType": "Fungal Pathogen",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 93.8,
        "severity": "moderate",
        "spreadRisk": "Moderate-High (Warm dry periods alternating with heavy morning dew)",
        "spreadRiskHi": "मध्यम से उच्च (दिन में गर्मी और रात में ओस से फैलाव)",
        "optimalConditions": "24°C - 30°C with intermittent foliar wetting",
        "optimalConditionsHi": "24°C - 30°C तापमान और ओस",
        "imageUrl": "https://images.unsplash.com/photo-1518977676601-b53f82aba655?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Brown angular spots restricted by leaf veins exhibiting concentric target rings.",
            "Senescence and premature death of lower canopy foliage.",
            "Dark, sunken, leathery lesions on tuber flesh."
        ],
        "boundingBoxes": [
            {"x": 26.0, "y": 30.0, "w": 32.0, "h": 28.0, "label": "Concentric Foliar Rings (94% Conf)", "confidence": 94.0}
        ],
        "remedies": {
            "organic": [
                "Neem oil (5ml/L) spray tank-mixed with Bacillus subtilis (5ml/L).",
                "Potassium silicate foliar spray @ 2ml/L."
            ],
            "organicHi": [
                "नीम तेल (5 मिली/लीटर) और बैसिलस सबटिलिस का छिड़काव करें।"
            ],
            "chemical": [
                "Chlorothalonil 75% WP @ 2.0g/L or Mancozeb 75% WP @ 2.5g/L.",
                "Azoxystrobin 23% SC @ 1.0ml/L."
            ],
            "chemicalHi": [
                "क्लोरोथैलोनिल 75% WP (2 ग्राम/लीटर) या मैंकोजेब का छिड़काव करें।"
            ],
            "prevention": [
                "Maintain adequate nitrogen and potassium fertility; stressed crops are more susceptible.",
                "Harvest only after vines are completely dead and skins are set."
            ],
            "preventionHi": [
                "संतुलित नाइट्रोजन व पोटाश खाद दें; कमजोर पौधे जल्दी संक्रमित होते हैं।"
            ],
            "irrigation": [
                "Irrigate in morning hours so canopy dries quickly."
            ],
            "irrigationHi": [
                "सुबह के समय ही सिंचाई करें।"
            ]
        },
        "keywords": ["potato", "early blight", "alternaria", "target rings", "ageti"]
    },
    {
        "id": "potato_healthy",
        "crop": "Potato",
        "cropHi": "आलू",
        "category": "vegetables",
        "scientificName": "Solanum tuberosum",
        "diseaseName": "Potato - Healthy Specimen",
        "diseaseNameHi": "आलू - पूर्ण स्वस्थ पौधा (No Disease)",
        "pathogen": "None (Optimum Foliar Vigor)",
        "pathogenType": "Physiologically Balanced",
        "pathogenTypeHi": "शारीरिक रूप से पूर्ण स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "15°C - 22°C with well-drained fertile loam",
        "optimalConditionsHi": "15°C - 22°C तापमान और भुरभुरी उपजाऊ दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1518977676601-b53f82aba655?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Dense lush green canopy with broad leaflets.",
            "No foliar blemishes, marginal chlorosis, or tuber blight.",
            "Uniform root growth and tuber initiation."
        ],
        "boundingBoxes": [
            {"x": 10.0, "y": 10.0, "w": 80.0, "h": 80.0, "label": "Healthy Potato Foliage (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": [
                "Maintain periodic bio-stimulant foliar spray (Humic acid + Fulvic acid @ 2ml/L).",
                "Earth-up soil around stems to prevent greening of tubers."
            ],
            "organicHi": [
                "नियमित जैविक खाद व ह्यूमिक एसिड का स्प्रे करें।",
                "पौधों पर मिट्टी चढ़ाकर रखें।"
            ],
            "chemical": [
                "No chemical interventions needed."
            ],
            "chemicalHi": [
                "किसी रासायनिक छिड़काव की आवश्यकता नहीं है।"
            ],
            "prevention": [
                "Monitor soil moisture and maintain regular scouting."
            ],
            "preventionHi": [
                "खेत का नियमित निरीक्षण करते रहें।"
            ],
            "irrigation": [
                "Maintain uniform furrow or drip irrigation."
            ],
            "irrigationHi": [
                "संतुलित सिंचाई व्यवस्था रखें।"
            ]
        },
        "keywords": ["potato", "healthy", "lush", "vigorous", "aaloo"]
    },

    # ==========================================
    # VEGETABLES: BELL PEPPER / CHILLI
    # ==========================================
    {
        "id": "bell_pepper_bacterial_spot",
        "crop": "Bell Pepper",
        "cropHi": "शिमला मिर्च",
        "category": "vegetables",
        "scientificName": "Capsicum annuum",
        "diseaseName": "Bell Pepper - Bacterial Spot",
        "diseaseNameHi": "शिमला मिर्च - जीवाणु पत्ती धब्बा (Bacterial Spot)",
        "pathogen": "Xanthomonas campestris pv. vesicatoria",
        "pathogenType": "Bacterial Pathogen",
        "pathogenTypeHi": "जीवाणु रोगकारक",
        "confidence": 93.5,
        "severity": "severe",
        "spreadRisk": "High (Wind-driven rainstorms and contaminated seeds)",
        "spreadRiskHi": "उच्च (तेज आंधी-बारिश और संक्रमित बीज से प्रसार)",
        "optimalConditions": "24°C - 30°C with high humidity and leaf wetness",
        "optimalConditionsHi": "24°C - 30°C तापमान और पत्तियों पर नमी",
        "imageUrl": "https://images.unsplash.com/photo-1563565375-f3fdfdbefa83?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Small water-soaked angular foliar spots that turn dark brown with pale centers.",
            "Extensive lower leaf defoliation exposing peppers to sunscald.",
            "Warty circular rough pustules on fruit."
        ],
        "boundingBoxes": [
            {"x": 28.0, "y": 28.0, "w": 34.0, "h": 32.0, "label": "Angular Bacterial Spot (94% Conf)", "confidence": 94.0}
        ],
        "remedies": {
            "organic": [
                "Copper Octanoate (Soap) spray @ 3ml/L.",
                "Hot water seed soak (50°C for 25 mins) before nursery sowing."
            ],
            "organicHi": [
                "कॉपर अक्टोनोएट (3 मिली/लीटर) का छिड़काव।",
                "नर्सरी में बुवाई से पहले बीजों को 50°C गर्म पानी में 25 मिनट उपचारित करें।"
            ],
            "chemical": [
                "Copper Oxychloride 50% WP (2.5g/L) mixed with Streptomycin sulfate (0.2g/L).",
                "Bactericide: Kasugamycin 3% SL @ 1.5ml/L."
            ],
            "chemicalHi": [
                "कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) के साथ स्ट्रेप्टोमाइसिन सल्फेट मिलाकर स्प्रे करें।"
            ],
            "prevention": [
                "Plant certified race-resistant pepper hybrids.",
                "Rotate with non-Solanaceous crops like maize or beans."
            ],
            "preventionHi": [
                "प्रमाणित रोगमुक्त संकर बीजों का चयन करें।",
                "मक्का या दलहनी फसलों के साथ फसल चक्र अपनाएं।"
            ],
            "irrigation": [
                "Strict drip irrigation under plastic mulch."
            ],
            "irrigationHi": [
                "प्लास्टिक मल्चिंग के नीचे ड्रिप द्वारा ही पानी दें।"
            ]
        },
        "keywords": ["pepper", "chilli", "capsicum", "bacterial spot", "shimla mirch", "xanthomonas"]
    },
    {
        "id": "bell_pepper_anthracnose",
        "crop": "Bell Pepper",
        "cropHi": "शिमला मिर्च",
        "category": "vegetables",
        "scientificName": "Capsicum annuum",
        "diseaseName": "Bell Pepper - Anthracnose Fruit Rot",
        "diseaseNameHi": "शिमला मिर्च - एन्थ्रेक्नोज फल सड़न (Anthracnose)",
        "pathogen": "Colletotrichum capsici / gloeosporioides",
        "pathogenType": "Fungal Pathogen",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 94.2,
        "severity": "severe",
        "spreadRisk": "High (Splashing rain during fruit ripening phase)",
        "spreadRiskHi": "उच्च (बारिश की बूंदों से पकते फलों में संक्रमण)",
        "optimalConditions": "26°C - 30°C with prolonged rain and relative humidity >80%",
        "optimalConditionsHi": "26°C - 30°C तापमान और 80% से अधिक आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1563565375-f3fdfdbefa83?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Sunken, circular water-soaked lesions on green and red fruit.",
            "Concentric rings of salmon-pink or orange gelatinous spore masses inside fruit lesions.",
            "Premature rotting and drop of fruit."
        ],
        "boundingBoxes": [
            {"x": 32.0, "y": 30.0, "w": 38.0, "h": 36.0, "label": "Sunken Anthracnose Rot (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Foliar spray with Trichoderma viride @ 10g/L.",
                "Apply cold-pressed neem oil (5ml/L) with bio-surfactant."
            ],
            "organicHi": [
                "ट्राइकोडर्मा विरिडी (10 ग्राम/लीटर) का पत्तियों व फलों पर स्प्रे करें।",
                "नीम तेल (5 मिली/लीटर) का छिड़काव करें।"
            ],
            "chemical": [
                "Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L.",
                "Pyraclostrobin 20% WG @ 1.0g/L or Tebuconazole 25.9% EC @ 0.75ml/L."
            ],
            "chemicalHi": [
                "एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर) अथवा टेबुकोनाज़ोल का छिड़काव करें।"
            ],
            "prevention": [
                "Mulch beds with silver-black polyethylene mulch to prevent soil-splash onto fruits.",
                "Harvest ripe fruits promptly; do not let overripe peppers linger on plants."
            ],
            "preventionHi": [
                "मिट्टी की छींटों से बचाने के लिए प्लास्टिक मल्चिंग बिछाएं।",
                "पके फलों की समय पर तुड़ाई करें।"
            ],
            "irrigation": [
                "Drip irrigation only; keep water off the canopy."
            ],
            "irrigationHi": [
                "केवल ड्रिप सिंचाई करें।"
            ]
        },
        "keywords": ["pepper", "chilli", "anthracnose", "colletotrichum", "fruit rot", "sunken"]
    },
    {
        "id": "bell_pepper_healthy",
        "crop": "Bell Pepper",
        "cropHi": "शिमला मिर्च",
        "category": "vegetables",
        "scientificName": "Capsicum annuum",
        "diseaseName": "Bell Pepper - Healthy Specimen",
        "diseaseNameHi": "शिमला मिर्च - पूर्ण स्वस्थ पौधा (No Disease)",
        "pathogen": "None",
        "pathogenType": "Physiologically Balanced",
        "pathogenTypeHi": "शारीरिक रूप से पूर्ण स्वस्थ",
        "confidence": 98.9,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "21°C - 28°C with consistent soil moisture",
        "optimalConditionsHi": "21°C - 28°C तापमान और पर्याप्त धूप",
        "imageUrl": "https://images.unsplash.com/photo-1563565375-f3fdfdbefa83?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Glossy, uniform deep green leaves without mottling or spots.",
            "Strong central canopy with erect flowering nodes.",
            "Firm, blemish-free glossy peppers."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Pepper Specimen (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": [
                "Prophylactic neem oil spray (3ml/L) every 15 days.",
                "Apply seaweed bio-stimulant at bloom stage."
            ],
            "organicHi": [
                "हर 15 दिन में हल्का नीम तेल स्प्रे करें।"
            ],
            "chemical": [
                "No chemical sprays recommended."
            ],
            "chemicalHi": [
                "किसी रासायनिक छिड़काव की जरूरत नहीं है।"
            ],
            "prevention": [
                "Inspect lower leaves for thrips or mite vectors."
            ],
            "preventionHi": [
                "थ्रिप्स या माइट कीटों की जांच करते रहें।"
            ],
            "irrigation": [
                "Maintain drip irrigation schedule."
            ],
            "irrigationHi": [
                "नियमित ड्रिप सिंचाई जारी रखें।"
            ]
        },
        "keywords": ["pepper", "chilli", "healthy", "capsicum", "shimla mirch"]
    },

    # ==========================================
    # VEGETABLES: CUCUMBER & CUCURBITS
    # ==========================================
    {
        "id": "cucumber_downy_mildew",
        "crop": "Cucumber",
        "cropHi": "खीरा",
        "category": "vegetables",
        "scientificName": "Cucumis sativus",
        "diseaseName": "Cucumber - Downy Mildew",
        "diseaseNameHi": "खीरा - डाउनी मिल्ड्यू (Downy Mildew)",
        "pathogen": "Pseudoperonospora cubensis",
        "pathogenType": "Oomycete Pathogen",
        "pathogenTypeHi": "ऊमाईसिट फफूंद",
        "confidence": 95.0,
        "severity": "severe",
        "spreadRisk": "Critical (Wind-blown sporangia across entire river basins)",
        "spreadRiskHi": "गंभीर (हवा के झोंकों से पूरे इलाके में तीव्र फैलाव)",
        "optimalConditions": "15°C - 20°C with prolonged morning dew and humidity >90%",
        "optimalConditionsHi": "15°C - 20°C तापमान और अत्यधिक ओस",
        "imageUrl": "https://images.unsplash.com/photo-1590779033100-9f60a05a013d?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Bright angular yellow mosaic patches strictly bounded by foliar veins on upper leaf surface.",
            "Purplish-gray velvety downy spore felt on lower surface directly underneath spots.",
            "Rapid foliar browning, scorching, and death ('wildfire' effect)."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 40.0, "h": 35.0, "label": "Angular Yellow Vein-Bound Patch (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Copper octanoate foliar spray (3.5ml/L).",
                "Silicon bio-spray to fortify foliar trichomes."
            ],
            "organicHi": [
                "कॉपर अक्टोनोएट (3.5 मिली/लीटर) का पत्तियों पर छिड़काव करें।"
            ],
            "chemical": [
                "Mandipropamid 23.4% SC @ 0.8ml/L or Dimethomorph 50% WP @ 1.0g/L.",
                "Cymoxanil 8% + Mancozeb 64% WP @ 2.5g/L."
            ],
            "chemicalHi": [
                "मैंडिप्रोपामाइड (0.8 मिली/लीटर) अथवा डाइमेथोमॉर्फ 50% WP का तुरंत छिड़काव करें।"
            ],
            "prevention": [
                "Grow vines on vertical trellises to increase air circulation and reduce leaf wetness.",
                "Sow downy mildew-resistant hybrids."
            ],
            "preventionHi": [
                "बेलों को मचान या जाली पर चढ़ाएं ताकि हवा का संचार बना रहे।"
            ],
            "irrigation": [
                "Drip irrigation solely; never wet leaves in late afternoon."
            ],
            "irrigationHi": [
                "केवल ड्रिप सिंचाई करें; शाम को पत्तियां गीली न होने दें।"
            ]
        },
        "keywords": ["cucumber", "kheera", "downy mildew", "pseudoperonospora", "angular", "vein bounded"]
    },
    {
        "id": "cucumber_powdery_mildew",
        "crop": "Cucumber",
        "cropHi": "खीरा",
        "category": "vegetables",
        "scientificName": "Cucumis sativus",
        "diseaseName": "Cucumber - Powdery Mildew",
        "diseaseNameHi": "खीरा - पाउडरी मिल्ड्यू (चूर्णिल आसिता)",
        "pathogen": "Podosphaera xanthii (syn. Sphaerotheca fuliginea)",
        "pathogenType": "Fungal Foliar Pathogen",
        "pathogenTypeHi": "पत्ती फफूंद रोगजनक",
        "confidence": 94.6,
        "severity": "moderate",
        "spreadRisk": "High (Airborne conidia in shaded, warm, dry conditions)",
        "spreadRiskHi": "उच्च (हवा से उड़ने वाले सूखे बीजाणु)",
        "optimalConditions": "22°C - 28°C with moderate humidity and shaded dense canopies",
        "optimalConditionsHi": "22°C - 28°C तापमान और छायादार घनी बेलें",
        "imageUrl": "https://images.unsplash.com/photo-1590779033100-9f60a05a013d?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "White talcum-like powdery spots on both leaf surfaces and stems.",
            "Spots expand to cover entire leaves; foliage turns brown, brittle, and papery.",
            "Premature defoliation resulting in sunscald on fruits."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 40.0, "label": "White Powdery Foliar Coating (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Wettable Sulfur 80% WDG @ 2.5g/L (do not apply above 32°C to prevent phytotoxicity).",
                "Potassium Bicarbonate (3g/L) mixed with 0.5% horticultural oil.",
                "Dilute cow milk spray (1:9 with water) in direct sunlight."
            ],
            "organicHi": [
                "घुलनशील गंधक (सल्फर 80% WDG) 2.5 ग्राम/लीटर का छिड़काव करें।",
                "पोटेशियम बाइकार्बोनेट (3 ग्राम/लीटर) स्प्रे करें।"
            ],
            "chemical": [
                "Hexaconazole 5% EC @ 1.0ml/L or Difenoconazole 25% EC @ 0.5ml/L.",
                "Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L."
            ],
            "chemicalHi": [
                "हेक्साकोनाज़ोल 5% EC (1 मिली/लीटर) अथवा डिफेनोकोनाज़ोल का छिड़काव करें।"
            ],
            "prevention": [
                "Prune overcrowded older leaves to open canopy to direct sunlight.",
                "Choose powdery mildew resistant cultivars."
            ],
            "preventionHi": [
                "पुरानी घनी पत्तियों की छंटाई करें ताकि धूप अंदर तक पहुंचे।"
            ],
            "irrigation": [
                "Avoid moisture stress; drought-stressed cucurbits are more vulnerable."
            ],
            "irrigationHi": [
                "पौधों में पानी की कमी न होने दें।"
            ]
        },
        "keywords": ["cucumber", "powdery mildew", "white powder", "podosphaera", "kheera", "talcum"]
    },
    {
        "id": "cucumber_healthy",
        "crop": "Cucumber",
        "cropHi": "खीरा",
        "category": "vegetables",
        "scientificName": "Cucumis sativus",
        "diseaseName": "Cucumber - Healthy Specimen",
        "diseaseNameHi": "खीरा - पूर्ण स्वस्थ बेल व पत्तियां",
        "pathogen": "None",
        "pathogenType": "Physiologically Balanced",
        "pathogenTypeHi": "शारीरिक रूप से पूर्ण स्वस्थ",
        "confidence": 98.7,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "22°C - 30°C with trellis support and sunshine",
        "optimalConditionsHi": "22°C - 30°C तापमान और भरपूर धूप",
        "imageUrl": "https://images.unsplash.com/photo-1590779033100-9f60a05a013d?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Broad, dark green triangular leaves with crisp margins.",
            "Active tendril climbing and abundant yellow flowers.",
            "Straight, crisp green fruit free of lesions."
        ],
        "boundingBoxes": [
            {"x": 10.0, "y": 10.0, "w": 80.0, "h": 80.0, "label": "Healthy Cucumber Foliage (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": [
                "Periodic bio-control root drench with Trichoderma harzianum.",
                "Neem oil preventive wash every 14 days."
            ],
            "organicHi": [
                "ट्राइकोडर्मा से जड़ों का उपचार करें और हल्का नीम तेल स्प्रे करें।"
            ],
            "chemical": [
                "No chemical sprays necessary."
            ],
            "chemicalHi": [
                "किसी रासायनिक छिड़काव की जरूरत नहीं है।"
            ],
            "prevention": [
                "Maintain uniform trellising."
            ],
            "preventionHi": [
                "बेलों को मचान पर सहारा देकर रखें।"
            ],
            "irrigation": [
                "Daily morning drip fertigation."
            ],
            "irrigationHi": [
                "प्रतिदिन सुबह नियमित ड्रिप सिंचाई करें।"
            ]
        },
        "keywords": ["cucumber", "healthy", "kheera", "clean", "vigorous"]
    },

    # ==========================================
    # FRUITS: APPLE
    # ==========================================
    {
        "id": "apple_scab",
        "crop": "Apple",
        "cropHi": "सेब",
        "category": "fruits",
        "scientificName": "Malus domestica",
        "diseaseName": "Apple - Apple Scab",
        "diseaseNameHi": "सेब - स्कैब रोग (Apple Scab)",
        "pathogen": "Venturia inaequalis (Cooke)",
        "pathogenType": "Ascomycete Fungus",
        "pathogenTypeHi": "एस्कोमाइसिट कवक",
        "confidence": 95.8,
        "severity": "moderate",
        "spreadRisk": "Moderate-High (Ascospores ejecting during continuous spring rainy intervals)",
        "spreadRiskHi": "मध्यम से उच्च (बारिश में एस्कोस्पोर का तीव्र प्रसार)",
        "optimalConditions": "17°C - 24°C with minimum 9 hours leaf wetness duration",
        "optimalConditionsHi": "17°C - 24°C तापमान और 9 घंटे से अधिक पत्ती गीली रहना",
        "imageUrl": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Olive-green to velvety dark olive-brown circular lesions on leaves and young fruit.",
            "Leaf distortion, blistering, and early autumn defoliation.",
            "Corky, cracked scab patches on mature fruit skin."
        ],
        "boundingBoxes": [
            {"x": 35.0, "y": 28.0, "w": 28.0, "h": 25.0, "label": "Olive-Velvety Lesion (96% Conf)", "confidence": 96.0},
            {"x": 58.0, "y": 42.0, "w": 22.0, "h": 22.0, "label": "Corked Cuticle Necrosis (93% Conf)", "confidence": 93.0}
        ],
        "remedies": {
            "organic": [
                "Liquid Lime Sulfur (2-3% foliar dilution) at green-tip bud break.",
                "Potassium Bicarbonate foliar spray (3g/L) with horticultural mineral oil.",
                "Foliar compost tea spray during early bloom."
            ],
            "organicHi": [
                "तरल चूना-गंधक (2-3% घोल) का कली फूटने के समय छिड़काव करें।",
                "पोटेशियम बाइकार्बोनेट (3 ग्राम/लीटर) के साथ मिनरल ऑयल स्प्रे करें।",
                "फूल आने की प्रारंभिक अवस्था में कम्पोस्ट टी स्प्रे करें।"
            ],
            "chemical": [
                "Kickback Eradicant: Dodine 65% WP @ 1.0g/L within 48h of Mills infection period.",
                "Protective Barrier: Mancozeb 75% WP @ 2.5g/L or Captan 50% WP @ 2.5g/L.",
                "Strobilurin class: Kresoxim-methyl 44.3% SC @ 0.5ml/L."
            ],
            "chemicalHi": [
                "डोडिन 65% WP (1 ग्राम/लीटर) का संक्रमण के 48 घंटे के भीतर प्रयोग करें।",
                "सुरक्षात्मक स्प्रे: मैंकोजेब 75% WP या कैप्टन 50% WP (2.5 ग्राम/लीटर)।",
                "क्रेक्सोक्सिम-मिथाइल (0.5 मिली/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Post-harvest 5% urea foliar spray to accelerate autumn leaf decomposition.",
                "Flail-mow orchard floor leaf litter to destroy pseudothecia inoculum.",
                "Prune central leader canopy to ensure optimum sunlight penetration."
            ],
            "preventionHi": [
                "पतझड़ में गिरी पत्तियों पर 5% यूरिया घोल का छिड़काव करें ताकि पत्तियां जल्दी सड़ जाएं।",
                "पेड़ों के नीचे गिरी पत्तियों को काटकर नष्ट करें।",
                "कैनोपी की छंटाई करें ताकि धूप और हवा का आवागमन बना रहे।"
            ],
            "irrigation": [
                "Maintain dry canopy during twilight; avoid micro-jet sprinklers spraying above lower trunk.",
                "Calibrate soil moisture sensors between 65-75% field capacity."
            ],
            "irrigationHi": [
                "शाम के समय पत्तियों को गीला न होने दें।",
                "मिट्टी की नमी 65-75% क्षमता पर बनाए रखें।"
            ]
        },
        "keywords": ["apple", "seb", "apple scab", "venturia", "velvety", "corky spot"]
    },
    {
        "id": "apple_cedar_rust",
        "crop": "Apple",
        "cropHi": "सेब",
        "category": "fruits",
        "scientificName": "Malus domestica",
        "diseaseName": "Apple - Cedar Apple Rust",
        "diseaseNameHi": "सेब - सीडर एप्पल रस्ट (गेरुआ रोग)",
        "pathogen": "Gymnosporangium juniperi-virginianae",
        "pathogenType": "Heteroecious Rust Fungus",
        "pathogenTypeHi": "द्वि-पोषी रस्ट कवक",
        "confidence": 94.0,
        "severity": "moderate",
        "spreadRisk": "Moderate (Requires alternate host Juniper/Cedar trees within 1-2 miles)",
        "spreadRiskHi": "मध्यम (आसपास जुनिपर/सीडर के पेड़ होने पर प्रसार)",
        "optimalConditions": "13°C - 24°C during wet spring rains at blossom time",
        "optimalConditionsHi": "13°C - 24°C तापमान और वसंत ऋतु की बारिश",
        "imageUrl": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Bright orange-yellow circular spots on the upper leaf surface.",
            "Spots enlarge and develop black pycnial dots in the center.",
            "Tube-like aecia structures (finger-like projections) form on the leaf underside."
        ],
        "boundingBoxes": [
            {"x": 30.0, "y": 30.0, "w": 35.0, "h": 32.0, "label": "Bright Orange Rust Spot (94% Conf)", "confidence": 94.0}
        ],
        "remedies": {
            "organic": [
                "Sulfur spray applied at pink-bud and petal-fall stages.",
                "Bio-fungicide Bacillus amyloliquefaciens @ 5ml/L."
            ],
            "organicHi": [
                "फूल खिलने की अवस्था में सल्फर का छिड़काव करें।"
            ],
            "chemical": [
                "Myclobutanil 10% WP @ 1.0g/L or Tebuconazole @ 0.75ml/L.",
                "Mancozeb 75% WP @ 2.5g/L protective spray."
            ],
            "chemicalHi": [
                "माइक्लोबुटानिल 10% WP (1 ग्राम/लीटर) अथवा टेबुकोनाज़ोल का प्रयोग करें।"
            ],
            "prevention": [
                "Remove red cedar/juniper galls within 500 meters of the orchard.",
                "Plant rust-resistant cultivars like Enterprise, Liberty, or Freedom."
            ],
            "preventionHi": [
                "बाग के आसपास के जुनिपर पेड़ों की शाखाओं पर बनी गांठों को नष्ट करें।"
            ],
            "irrigation": [
                "Drip irrigation; avoid overhead watering."
            ],
            "irrigationHi": [
                "ड्रिप सिंचाई का उपयोग करें।"
            ]
        },
        "keywords": ["apple", "cedar rust", "rust", "orange spot", "gymnosporangium", "aecia"]
    },
    {
        "id": "apple_black_rot",
        "crop": "Apple",
        "cropHi": "सेब",
        "category": "fruits",
        "scientificName": "Malus domestica",
        "diseaseName": "Apple - Black Rot & Frogeye Leaf Spot",
        "diseaseNameHi": "सेब - काला सड़न व फ्रॉगआई धब्बा रोग (Black Rot)",
        "pathogen": "Botryosphaeria obtusa (Schwein.) Shoemaker",
        "pathogenType": "Fungal Pathogen (Botryosphaeriaceae)",
        "pathogenTypeHi": "फफूंद रोगजनक (बोट्रियोस्फेरियासी)",
        "confidence": 95.0,
        "severity": "severe",
        "spreadRisk": "High in warm wet orchards with mummified fruit",
        "spreadRiskHi": "उच्च (गर्म नम बगीचों में पुराने सड़े फलों से तेज फैलाव)",
        "optimalConditions": "20°C - 27°C with high humidity and warm showers",
        "optimalConditionsHi": "20°C - 27°C तापमान और उच्च आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Frogeye leaf spots: small purple specks enlarging into circular lesions with light brown centers and dark purple margins.",
            "Black rot on fruit: firm, brown decay turning jet-black with concentric rings of pycnidia.",
            "Cankers on branches and trunks with sunken, cracked bark."
        ],
        "boundingBoxes": [],
        "remedies": {
            "organic": [
                "Apply Liquid Lime Sulfur (2%) at dormant bud break.",
                "Spray Bacillus subtilis (Serenade ASO) @ 5ml/L every 7-10 days.",
                "Cold-pressed Neem Oil (1500 ppm) @ 4ml/L with mild surfactant."
            ],
            "organicHi": [
                "कली फूटने के समय तरल चूना-गंधक (2% घोल) का छिड़काव करें।",
                "बैसिलस सबटिलिस (5 मिली/लीटर) का 7-10 दिन के अंतराल पर स्प्रे करें।",
                "नीम तेल (4 मिली/लीटर) शाम के समय पत्तियों पर छिड़कें।"
            ],
            "chemical": [
                "Captan 50% WP @ 2.5g/L or Mancozeb 75% WP @ 2.5g/L from petal fall through cover sprays.",
                "Thiophanate-methyl 70% WP @ 1.0g/L for canker wound suppression.",
                "Trifloxystrobin 50% WG @ 0.3g/L or Pyraclostrobin for severe outbreaks."
            ],
            "chemicalHi": [
                "कैप्टन 50% WP (2.5 ग्राम/लीटर) या मैंकोजेब 75% WP (2.5 ग्राम/लीटर) का छिड़काव करें।",
                "थायोफैनेट-मिथाइल 70% WP (1 ग्राम/लीटर) से तनों के घावों का उपचार करें।",
                "ट्राइफ्लॉक्सीस्ट्रोबिन (0.3 ग्राम/लीटर) का प्रयोग करें।"
            ],
            "prevention": [
                "Prune out dead wood, fire blight strikes, and cankers at least 15 cm below infected margins.",
                "Remove and burn all mummified fruits clinging to trees or fallen on the ground.",
                "Ensure proper orchard air circulation through selective branch thinning."
            ],
            "preventionHi": [
                "पेड़ों पर लटके पुराने सूखे सड़े सेब (मम्मी फ्रूट्स) तोड़कर जलाएं।",
                "संक्रमित सूखी टहनियों को 15 सेमी नीचे से काटकर नष्ट करें।",
                "पेड़ों की छंटाई करें ताकि धूप और हवा का आवागमन बना रहे।"
            ],
            "irrigation": [
                "Drip irrigation only; prevent water splashing into tree canopies.",
                "Avoid late evening overhead irrigation."
            ],
            "irrigationHi": [
                "केवल ड्रिप सिंचाई का प्रयोग करें, पत्तियों पर पानी न पड़ने दें।"
            ]
        },
        "keywords": ["apple", "black rot", "frogeye", "botryosphaeria", "canker", "seb"]
    },
    {
        "id": "apple_powdery_mildew",
        "crop": "Apple",
        "cropHi": "सेब",
        "category": "fruits",
        "scientificName": "Malus domestica",
        "diseaseName": "Apple - Powdery Mildew",
        "diseaseNameHi": "सेब - चूर्णिल आसिता (Powdery Mildew)",
        "pathogen": "Podosphaera leucotricha (Ellis & Everh.) E.S. Salmon",
        "pathogenType": "Obligate Biotrophic Fungus",
        "pathogenTypeHi": "विकल्पी बायोमॉर्फिक कवक",
        "confidence": 94.5,
        "severity": "moderate",
        "spreadRisk": "Moderate-High (Wind-borne conidia spreading rapidly in warm dry weather with high RH)",
        "spreadRiskHi": "मध्यम से उच्च (हवा के माध्यम से तेजी से फैलाव)",
        "optimalConditions": "19°C - 25°C with high relative humidity (>70%) at night without free water",
        "optimalConditionsHi": "19°C - 25°C तापमान और रात में उच्च नमी",
        "imageUrl": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "White to light gray powdery fungal patches on new leaves, shoots, and blossoms.",
            "Infected leaves curl upward, become narrow, crinkled, and brittle.",
            "Russeting (web-like netting) on the surface of mature apples."
        ],
        "boundingBoxes": [],
        "remedies": {
            "organic": [
                "Wettable Sulfur 80% WDG @ 3.0g/L at tight cluster to petal fall.",
                "Potassium Bicarbonate @ 3g/L + Horticultural Mineral Oil @ 5ml/L.",
                "Ampelomyces quisqualis bio-fungicide @ 5ml/L."
            ],
            "organicHi": [
                "घुलनशील गंधक (Wettable Sulfur 80% WDG @ 3 ग्राम/लीटर) का छिड़काव करें।",
                "पोटेशियम बाइकार्बोनेट (3 ग्राम/लीटर) और मिनरल तेल का प्रयोग करें।"
            ],
            "chemical": [
                "Penconazole 10% EC @ 0.5ml/L or Myclobutanil 10% WP @ 1.0g/L.",
                "Hexaconazole 5% SC @ 1.0ml/L or Difenoconazole 25% EC @ 0.5ml/L.",
                "Kresoxim-methyl 44.3% SC @ 0.75ml/L."
            ],
            "chemicalHi": [
                "पेनकोनाज़ोल 10% EC (0.5 मिली/लीटर) या हेक्साकोनाज़ोल 5% SC (1 मिली/लीटर)।",
                "डिफेनोकोनाज़ोल 25% EC (0.5 मिली/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Prune out infected terminal shoots (white mildewed tips) during winter and spring.",
                "Plant mildew-tolerant varieties such as Gala, Enterprise, or Freedom.",
                "Avoid excessive high-nitrogen fertilizer that induces succulent late-season shoot growth."
            ],
            "preventionHi": [
                "सर्दियों और वसंत में सफेद फफूंद वाली टहनियों की छंटाई करके नष्ट करें।",
                "अधिक नाइट्रोजन युक्त खाद का प्रयोग न करें।"
            ],
            "irrigation": [
                "Maintain uniform soil moisture; water-stressed trees are more susceptible."
            ],
            "irrigationHi": [
                "मिट्टी में समान नमी बनाए रखें; सूखे से ग्रसित पेड़ों पर रोग तेजी से लगता है।"
            ]
        },
        "keywords": ["apple", "powdery mildew", "podosphaera", "white powder", "curling", "seb"]
    },
    {
        "id": "apple_fire_blight",
        "crop": "Apple",
        "cropHi": "सेब",
        "category": "fruits",
        "scientificName": "Malus domestica",
        "diseaseName": "Apple - Fire Blight",
        "diseaseNameHi": "सेब - फायर ब्लाइट / अग्निरंग झुलसा (Fire Blight)",
        "pathogen": "Erwinia amylovora (Burrill) Winslow et al.",
        "pathogenType": "Bacterial Pathogen (Enterobacteriaceae)",
        "pathogenTypeHi": "जीवाणु जनित रोगकारक (एंटेरोबैक्टीरियासी)",
        "confidence": 96.0,
        "severity": "critical",
        "spreadRisk": "Critical (Pollinating insects, rain-splash, and pruning tools spread bacteria rapidly)",
        "spreadRiskHi": "अत्यधिक गंभीर (मधुमक्खियों, बारिश और छंटाई के औजारों से तीव्र फैलाव)",
        "optimalConditions": "18°C - 29°C with high humidity, rain, or dew during full bloom",
        "optimalConditionsHi": "18°C - 29°C तापमान और फूल खिलने के समय बारिश या ओस",
        "imageUrl": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Blossoms and young shoots suddenly wilt, blacken, and shrivel as if scorched by fire.",
            "Shoot tips bend characteristically into an inverted hook shape ('shepherd's crook').",
            "Bacterial creamy amber ooze droplets exuding from infected twigs and fruit in humid mornings."
        ],
        "boundingBoxes": [],
        "remedies": {
            "organic": [
                "Bacillus amyloliquefaciens (Double Nickel 55) @ 2.5g/L at 20% bloom.",
                "Copper Hydroxide @ 1.5g/L early spring before green tip bud stage.",
                "Aureobasidium pullulans (Blossom Protect) competitive microbial spray."
            ],
            "organicHi": [
                "फूल खिलने पर बैसिलस बायो-एजेंट (2.5 ग्राम/लीटर) का छिड़काव करें।",
                "वसंत में कलियां फूटने से पहले कॉपर हाइड्रॉक्साइड (1.5 ग्राम/लीटर) लगाएं।"
            ],
            "chemical": [
                "Streptomycin Sulfate 9% + Tetracycline 1% (Plantomycin/Agrimycin) @ 0.5-1.0g/L during bloom.",
                "Kasugamycin 3% SL @ 2.0ml/L or Oxytetracycline hydrochloride @ 1.0g/L.",
                "Prohexadione-calcium (Apogee) @ 1.5g/L to harden shoot growth and arrest shoot blight."
            ],
            "chemicalHi": [
                "स्ट्रेप्टोमाइसिन सल्फेट + टेट्रासाइक्लिन (प्लान्टोमाइसिन) 0.5-1.0 ग्राम/लीटर फूल खिलने के समय।",
                "कासुगामाइसिन 3% SL (2 मिली/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Immediately prune infected branches 30-40 cm BELOW the visible blight margin.",
                "Disinfect pruning shears between EVERY cut using 70% isopropyl alcohol or 10% bleach.",
                "Burn or deeply bury all blighted cuttings immediately; never compost."
            ],
            "preventionHi": [
                "संक्रमित टहनी को बीमारी के निशान से 30-40 सेमी नीचे से काटें।",
                "हर कटाई के बाद कैंची/औजार को 70% अल्कोहल या डेटॉल से सैनिटाइज करें।",
                "काटी गई शाखाओं को तुरंत जला दें, कभी खाद में न डालें।"
            ],
            "irrigation": [
                "Strictly avoid any overhead sprinkling that splashes bacterial ooze."
            ],
            "irrigationHi": [
                "फव्वारा सिंचाई बिल्कुल बंद रखें।"
            ]
        },
        "keywords": ["apple", "fire blight", "erwinia", "shepherd crook", "scorched", "bacterial ooze", "seb"]
    },
    {
        "id": "apple_healthy",
        "crop": "Apple",
        "cropHi": "सेब",
        "category": "fruits",
        "scientificName": "Malus domestica",
        "diseaseName": "Apple - Healthy Specimen",
        "diseaseNameHi": "सेब - पूर्ण स्वस्थ पत्तियां व फल",
        "pathogen": "None",
        "pathogenType": "Physiologically Balanced",
        "pathogenTypeHi": "शारीरिक रूप से पूर्ण स्वस्थ",
        "confidence": 98.8,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "18°C - 24°C with open pruned orchard canopy",
        "optimalConditionsHi": "18°C - 24°C तापमान और खुला बागान",
        "imageUrl": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Crisp, vibrant green leaves with serrated margins and no scabs.",
            "Uniform fruit cluster development.",
            "Smooth blemish-free fruit skin."
        ],
        "boundingBoxes": [
            {"x": 12.0, "y": 12.0, "w": 75.0, "h": 75.0, "label": "Healthy Apple Specimen (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": [
                "Maintain prophylactic foliar wash with fish emulsion + seaweed extract.",
                "Dormant oil spray during winter bud swell to suppress overwintering scales."
            ],
            "organicHi": [
                "सर्दियों में कली फूटने से पहले हॉर्टिकल्चरल ऑयल का छिड़काव करें।"
            ],
            "chemical": [
                "No synthetic fungicides needed."
            ],
            "chemicalHi": [
                "किसी रासायनिक कवकनाशी की आवश्यकता नहीं है।"
            ],
            "prevention": [
                "Ensure proper summer pruning to admit sunlight to lower spurs."
            ],
            "preventionHi": [
                "गर्मियों में नियमित छंटाई करें ताकि धूप नीचे तक पहुंचे।"
            ],
            "irrigation": [
                "Micro-sprinkler or drip irrigation at tree base."
            ],
            "irrigationHi": [
                "तने के पास ड्रिप से पानी दें।"
            ]
        },
        "keywords": ["apple", "seb", "healthy", "clean", "orchard"]
    },

    # ==========================================
    # FRUITS: GRAPE
    # ==========================================
    {
        "id": "grape_black_rot",
        "crop": "Grape",
        "cropHi": "अंगूर",
        "category": "fruits",
        "scientificName": "Vitis vinifera",
        "diseaseName": "Grape - Black Rot",
        "diseaseNameHi": "अंगूर - ब्लैक रॉट रोग (Black Rot)",
        "pathogen": "Phyllosticta ampelicida",
        "pathogenType": "Fungal Pathogen (Botryosphaeriaceae)",
        "pathogenTypeHi": "फफूंद रोगजनक (बोट्रियोस्फेरियासी)",
        "confidence": 93.8,
        "severity": "severe",
        "spreadRisk": "High (Rain-splashed pycnidiospores infecting clusters)",
        "spreadRiskHi": "उच्च (बारिश की छींटों से गुच्छों में संक्रमण)",
        "optimalConditions": "21°C - 29°C with prolonged rain and wet foliage (>7 hours)",
        "optimalConditionsHi": "21°C - 29°C तापमान और 7 घंटे से अधिक पत्ती का गीला रहना",
        "imageUrl": "https://images.unsplash.com/photo-1596363505729-4190a9506133?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Circular reddish-brown spots on leaves surrounded by dark margins.",
            "Tiny black pycnidia pimples forming concentric rings inside leaf spots.",
            "Berries turn brown, soften, then shrivel into hard, black, raisin-like mummies."
        ],
        "boundingBoxes": [
            {"x": 26.0, "y": 30.0, "w": 30.0, "h": 28.0, "label": "Pycnidia Ring Spot (94% Conf)", "confidence": 94.0}
        ],
        "remedies": {
            "organic": [
                "Foliar Copper Octanoate (Soap) @ 4ml/L at early shoot flush.",
                "Liquid fermented sulfur wash during pre-bloom."
            ],
            "organicHi": [
                "कॉपर सोप (4 मिली/लीटर) का शुरुआती फुटाव पर छिड़काव।",
                "फूल आने से पहले गंधक के घोल का प्रयोग करें।"
            ],
            "chemical": [
                "Myclobutanil 10% WP @ 1.0g/L or Tebuconazole 25.9% EC @ 0.75ml/L.",
                "Mancozeb 75% WP @ 2.5g/L protective spray."
            ],
            "chemicalHi": [
                "माइक्लोबुटानिल 10% WP (1 ग्राम/लीटर) या टेबुकोनाज़ोल का छिड़काव करें।",
                "सुरक्षात्मक मैंकोजेब (2.5 ग्राम/लीटर) का प्रयोग करें।"
            ],
            "prevention": [
                "Prune out and destroy mummified berries hanging on vines during winter dormant season.",
                "Trellis vines to allow maximum airflow through cluster zone."
            ],
            "preventionHi": [
                "सर्दियों में बेल पर लटके सूखे काले अंगूरों को तोड़कर नष्ट कर दें।",
                "कैनोपी में हवा का संचार बनाए रखने के लिए उचित सधाई करें।"
            ],
            "irrigation": [
                "Drip irrigation only; avoid overhead sprinklers wetting grape clusters."
            ],
            "irrigationHi": [
                "केवल ड्रिप सिंचाई करें, गुच्छों पर पानी न पड़ने दें।"
            ]
        },
        "keywords": ["grape", "angoor", "black rot", "mummy", "pycnidia", "vitis"]
    },
    {
        "id": "grape_downy_mildew",
        "crop": "Grape",
        "cropHi": "अंगूर",
        "category": "fruits",
        "scientificName": "Vitis vinifera",
        "diseaseName": "Grape - Downy Mildew",
        "diseaseNameHi": "अंगूर - डाउनी मिल्ड्यू (Downy Mildew)",
        "pathogen": "Plasmopara viticola",
        "pathogenType": "Oomycete Pathogen",
        "pathogenTypeHi": "ऊमाईसिट रोगकारक",
        "confidence": 95.2,
        "severity": "severe",
        "spreadRisk": "Critical (Warm rain triggers massive zoospore splash infections)",
        "spreadRiskHi": "गंभीर (हल्की बारिश व ओस में गुच्छों का भारी नुकसान)",
        "optimalConditions": "20°C - 25°C with high relative humidity and free moisture on leaves",
        "optimalConditionsHi": "20°C - 25°C तापमान और पत्तियों पर नमी",
        "imageUrl": "https://images.unsplash.com/photo-1596363505729-4190a9506133?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Yellowish, translucent 'oil spots' on upper leaf surface.",
            "White cottony dense fungal down on the lower leaf surface corresponding to oil spots.",
            "Berries turn leathery grayish-brown, wither, and fail to mature."
        ],
        "boundingBoxes": [
            {"x": 22.0, "y": 25.0, "w": 38.0, "h": 32.0, "label": "Translucent Oil Spot (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Bordeaux Mixture (1%): 1kg Copper Sulfate + 1kg Slaked Lime in 100L water.",
                "Copper Oxychloride 50% WP @ 2.5g/L."
            ],
            "organicHi": [
                "बोर्डो मिश्रण (1%) अथवा कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "chemical": [
                "Dimethomorph 50% WP @ 1.0g/L + Mancozeb 75% WP @ 2.0g/L.",
                "Metalaxyl-M 4% + Mancozeb 64% WP @ 2.5g/L immediately."
            ],
            "chemicalHi": [
                "डाइमेथोमॉर्फ + मैंकोजेब अथवा मेटालैक्सिल-एम का आपातकालीन स्प्रे करें।"
            ],
            "prevention": [
                "Keep vine canopy open by desuckering and leaf thinning around grape clusters.",
                "Ensure good vineyard drainage to avoid standing water under vines."
            ],
            "preventionHi": [
                "गुच्छों के आसपास की अतिरिक्त पत्तियों को हटा दें ताकि धूप पहुंचे।"
            ],
            "irrigation": [
                "Strict drip irrigation under vine rows."
            ],
            "irrigationHi": [
                "पंक्तियों के नीचे ड्रिप द्वारा सिंचाई करें।"
            ]
        },
        "keywords": ["grape", "downy mildew", "plasmopara", "oil spot", "cottony", "angoor"]
    },
    {
        "id": "grape_healthy",
        "crop": "Grape",
        "cropHi": "अंगूर",
        "category": "fruits",
        "scientificName": "Vitis vinifera",
        "diseaseName": "Grape - Healthy Specimen",
        "diseaseNameHi": "अंगूर - पूर्ण स्वस्थ बेल व गुच्छे",
        "pathogen": "None",
        "pathogenType": "Physiologically Balanced",
        "pathogenTypeHi": "शारीरिक रूप से पूर्ण स्वस्थ",
        "confidence": 98.9,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "22°C - 30°C with ample sunlight and trellis support",
        "optimalConditionsHi": "22°C - 30°C तापमान और भरपूर धूप",
        "imageUrl": "https://images.unsplash.com/photo-1596363505729-4190a9506133?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Broad, deep green palmate leaves with clear prominent veins.",
            "Plump, firm berry clusters with natural bloom waxy coating.",
            "Uniform shoot lignification and strong canes."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Grape Specimen (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": [
                "Prophylactic wettable sulfur wash (2g/L) during active shoot elongation.",
                "Apply potassium silicate to fortify berry skins."
            ],
            "organicHi": [
                "हल्का गंधक का स्प्रे करें जिससे सुरक्षा बनी रहे।"
            ],
            "chemical": [
                "No chemical interventions required."
            ],
            "chemicalHi": [
                "वर्तमान में किसी रासायनिक छिड़काव की आवश्यकता नहीं है।"
            ],
            "prevention": [
                "Maintain canopy management and bird netting."
            ],
            "preventionHi": [
                "सधाई और पक्षी सुरक्षा जाली का उपयोग करें।"
            ],
            "irrigation": [
                "Regulated deficit irrigation (RDI) after veraison."
            ],
            "irrigationHi": [
                "फलों में रंग आने के बाद नियंत्रित ड्रिप सिंचाई करें।"
            ]
        },
        "keywords": ["grape", "healthy", "angoor", "clean", "plump", "vineyard"]
    },
    {
        "id": "grape_esca",
        "crop": "Grape",
        "cropHi": "अंगूर",
        "category": "fruits",
        "scientificName": "Vitis vinifera",
        "diseaseName": "Grape - Esca (Black Measles / Tiger Stripe)",
        "diseaseNameHi": "अंगूर - एस्का रोग (काला चित्ती / टाइगर स्ट्राइप)",
        "pathogen": "Phaeomoniella chlamydospora & Phaeoacremonium minimum",
        "pathogenType": "Fungal Trunk Vascular Complex",
        "pathogenTypeHi": "संवहनी तना फफूंद रोगकारक",
        "confidence": 99.0,
        "severity": "severe",
        "spreadRisk": "High via pruning wounds and infected propagation wood",
        "spreadRiskHi": "छंटाई के घावों और संक्रमित कलमों के माध्यम से उच्च फैलाव",
        "optimalConditions": "Hot dry mid-summer following wet spring pruning",
        "optimalConditionsHi": "वसंत में छंटाई के बाद गर्म व शुष्क मौसम",
        "imageUrl": "https://images.unsplash.com/photo-1596363505729-4190a9506133?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Interveinal tiger-stripe chlorotic and necrotic banding on leaves.",
            "Dark brown to black measles spotting on berry skin.",
            "Internal dark wood streaking and sudden vine apoplexy collapse."
        ],
        "boundingBoxes": [],
        "remedies": {
            "organic": [
                "Apply Trichoderma atroviride / viride paste onto fresh pruning wounds immediately after pruning.",
                "Prune vines late in dormancy during dry weather to minimize ascospore entry."
            ],
            "organicHi": [
                "छंटाई के तुरंत बाद कटे हुए सिरों पर ट्राइकोडर्मा का जैविक लेप लगाएं।",
                "शुष्क मौसम में देर से छंटाई करें ताकि फफूंद के बीजाणु प्रवेश न कर सकें।"
            ],
            "chemical": [
                "Seal large pruning cuts with Bordeaux paste (1:1:10) or Thiophanate-methyl wound protectant.",
                "Sanitize secateurs between vines using 70% ethanol or 2% sodium hypochlorite."
            ],
            "chemicalHi": [
                "बड़े कटे हुए तनों पर बोर्डो पेस्ट अथवा थायोफैनेट-मिथाइल का लेप लगाएं।",
                "प्रत्येक बेल की छंटाई के बाद कैंची को 70% अल्कोहल से कीटाणुरहित करें।"
            ],
            "prevention": [
                "Remove and burn dead cordons and severely affected trunks outside the vineyard.",
                "Practice remedial trunk renewal using healthy basal suckers."
            ],
            "preventionHi": [
                "सूखे और रोगग्रस्त तनों को काटकर बाग से बाहर जला दें।",
                "जड़ के पास से स्वस्थ कल्लों द्वारा नया तना विकसित करें।"
            ],
            "irrigation": [
                "Maintain steady drip irrigation during summer heatwaves to prevent sudden vine collapse."
            ],
            "irrigationHi": [
                "गर्मियों की लू में बेल को सूखने से बचाने के लिए नियमित ड्रिप सिंचाई जारी रखें।"
            ]
        },
        "keywords": ["grape", "esca", "black measles", "tiger stripe", "angoor"]
    },
    {
        "id": "grape_leaf_spot",
        "crop": "Grape",
        "cropHi": "अंगूर",
        "category": "fruits",
        "scientificName": "Vitis vinifera",
        "diseaseName": "Grape - Leaf Blight (Isariopsis Leaf Spot)",
        "diseaseNameHi": "अंगूर - पर्ण झुलसा (इसारियोप्सिस लीफ स्पॉट)",
        "pathogen": "Pseudocercospora cladosporioides (Sacc.) U. Braun",
        "pathogenType": "Fungal Pathogen (Mycosphaerellaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 99.0,
        "severity": "moderate",
        "spreadRisk": "Moderate to High via rain splash in warm late-season foliage",
        "spreadRiskHi": "गर्म और आर्द्र मौसम में बारिश की छींटों से फैलाव",
        "optimalConditions": "24°C - 30°C with high canopy humidity and wet leaves",
        "optimalConditionsHi": "24°C - 30°C तापमान और पत्तियों पर नमी",
        "imageUrl": "https://images.unsplash.com/photo-1596363505729-4190a9506133?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Irregular dark reddish-brown to black blotches along leaf margins and lamina.",
            "Dark olive-brown sporulation tufts visible on lower leaf surfaces.",
            "Premature defoliation weakening vine sugar accumulation."
        ],
        "boundingBoxes": [],
        "remedies": {
            "organic": [
                "Spray 1% Bordeaux mixture or Copper Hydroxide @ 2g/L at 10-14 day intervals.",
                "Apply Bacillus subtilis bio-fungicide @ 5ml/L during humid periods."
            ],
            "organicHi": [
                "1% बोर्डो मिश्रण अथवा कॉपर हाइड्रोक्साइड (2 ग्राम/लीटर) का 10-14 दिन के अंतराल पर स्प्रे करें।",
                "बैसिलस सबटिलिस जैव कवकनाशी (5 मिली/लीटर) का छिड़काव करें।"
            ],
            "chemical": [
                "Mancozeb 75% WP @ 2.0g/L or Carbendazim 50% WP @ 1.0g/L.",
                "Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L for severe leaf blight."
            ],
            "chemicalHi": [
                "मैंकोजेब 75% WP (2 ग्राम/लीटर) अथवा कार्बेंडाजिम (1 ग्राम/लीटर) का छिड़काव करें।",
                "गंभीर संक्रमण में एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर) स्प्रे करें।"
            ],
            "prevention": [
                "Collect and compost or burn fallen infected grape leaves after harvest.",
                "Open up trellis canopy for faster air movement and leaf drying."
            ],
            "preventionHi": [
                "तुड़ाई के बाद गिरी हुई संक्रमित पत्तियों को इकट्ठा कर नष्ट करें।",
                "बेलों की छंटाई कर हवा का आवागमन बढ़ाएं।"
            ],
            "irrigation": [
                "Irrigate via drip lines in morning hours only."
            ],
            "irrigationHi": [
                "सुबह के समय केवल ड्रिप सिंचाई करें।"
            ]
        },
        "keywords": ["grape", "leaf blight", "isariopsis", "leaf spot", "angoor"]
    },

    # ==========================================
    # FRUITS: CITRUS / ORANGE / LEMON
    # ==========================================
    {
        "id": "citrus_canker",
        "crop": "Citrus",
        "cropHi": "नींबू / संतरा",
        "category": "fruits",
        "scientificName": "Citrus sinensis",
        "diseaseName": "Citrus - Bacterial Canker",
        "diseaseNameHi": "नींबू - जीवाणु कैंकर (Citrus Canker)",
        "pathogen": "Xanthomonas citri subsp. citri",
        "pathogenType": "Bacterial Pathogen",
        "pathogenTypeHi": "जीवाणु जनित रोगकारक",
        "confidence": 95.1,
        "severity": "severe",
        "spreadRisk": "Critical (Wind-driven rain, leafminer insect vectors)",
        "spreadRiskHi": "गंभीर (तेज आंधी-बारिश और लीफमाइनर कीटों से फैलाव)",
        "optimalConditions": "26°C - 35°C accompanied by windstorms and wet weather",
        "optimalConditionsHi": "26°C - 35°C तापमान और आंधी-बारिश का मौसम",
        "imageUrl": "https://images.unsplash.com/photo-1582979512210-99b6a53386f9?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Raised, blister-like corky pustules with water-soaked margins and oily yellow halos.",
            "Lesions develop on both leaf surfaces, twigs, and fruit peel.",
            "Crater-like rough brown eruptions on fruit causing premature fruit drop."
        ],
        "boundingBoxes": [
            {"x": 32.0, "y": 32.0, "w": 34.0, "h": 32.0, "label": "Raised Corky Pustule with Yellow Halo (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Spray 1% Bordeaux mixture on all young flushes.",
                "Apply Neem Oil (5ml/L) to suppress citrus leafminer larvae."
            ],
            "organicHi": [
                "नई पत्तियों पर 1% बोर्डो मिश्रण का सुरक्षात्मक छिड़काव करें।",
                "लीफमाइनर कीटों की रोकथाम के लिए नीम तेल (5 मिली/लीटर) स्प्रे करें।"
            ],
            "chemical": [
                "Copper Hydroxide 53.8% WG @ 2.0g/L + Streptocycline (Streptomycin sulfate) @ 0.5g/L.",
                "Kasugamycin 3% SL @ 1.5ml/L."
            ],
            "chemicalHi": [
                "कॉपर हाइड्रोक्साइड (2 ग्राम/लीटर) के साथ स्ट्रेप्टोसाइक्लिन (0.5 ग्राम/लीटर) मिलाकर स्प्रे करें।",
                "कासुगामाइसिन (1.5 मिली/लीटर) का पर्णीय छिड़काव करें।"
            ],
            "prevention": [
                "Plant Casuarina or Bamboo windbreaks on orchard perimeter to reduce wind-driven rain velocity.",
                "Prune and incinerate all canker-infected twigs during dry season."
            ],
            "preventionHi": [
                "बाग के चारों ओर हवा रोधक पेड़ लगाएं ताकि तेज आंधी से चोट न पहुंचे।",
                "संक्रमित सूखी टहनियों को काटकर जला दें।"
            ],
            "irrigation": [
                "Avoid sprinkler systems touching the canopy."
            ],
            "irrigationHi": [
                "पेड़ की पत्तियों पर पानी की बौछार न पड़ने दें।"
            ]
        },
        "keywords": ["citrus", "orange", "lemon", "canker", "xanthomonas", "corky", "nimbu", "santara"]
    },
    {
        "id": "citrus_greening",
        "crop": "Citrus",
        "cropHi": "नींबू / संतरा",
        "category": "fruits",
        "scientificName": "Citrus sinensis",
        "diseaseName": "Citrus - Greening (Huanglongbing)",
        "diseaseNameHi": "नींबू - ग्रीनिंग / हुआंगलोंगबिंग (Citrus Greening)",
        "pathogen": "Candidatus Liberibacter asiaticus",
        "pathogenType": "Fastidious Phloem Bacterium",
        "pathogenTypeHi": "फ्लोएम जीवाणु (सिट्रस सिल्ला कीट द्वारा प्रसारित)",
        "confidence": 94.5,
        "severity": "severe",
        "spreadRisk": "Critical (Spread by Asian Citrus Psyllid vector Diaphorina citri)",
        "spreadRiskHi": "अत्यधिक गंभीर (सिट्रस सिल्ला कीट द्वारा तेजी से फैलाव)",
        "optimalConditions": "25°C - 32°C during active leaf flush cycles",
        "optimalConditionsHi": "25°C - 32°C तापमान और नई पत्तियों के फुटाव के समय",
        "imageUrl": "https://images.unsplash.com/photo-1582979512210-99b6a53386f9?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Asymmetrical blotchy mottle chlorosis across the leaf midvein (unlike zinc deficiency).",
            "Yellowing of shoot tips ('yellow dragon').",
            "Small, lopsided, bitter fruit that stays green at the stylar end."
        ],
        "boundingBoxes": [
            {"x": 28.0, "y": 28.0, "w": 40.0, "h": 36.0, "label": "Blotchy Mottle Chlorosis (94% Conf)", "confidence": 94.0}
        ],
        "remedies": {
            "organic": [
                "Apply micro-nutrient foliar spray (Zinc Sulfate 0.5% + Ferrous Sulfate 0.4% + Boric acid 0.2%).",
                "Spray Neem oil (5ml/L) to suppress Asian citrus psyllid nymphs."
            ],
            "organicHi": [
                "जिंक, फेरस और बोरॉन का सूक्ष्म पोषक स्प्रे करें।",
                "सिल्ला कीट को नियंत्रित करने के लिए नीम तेल (5 मिली/लीटर) स्प्रे करें।"
            ],
            "chemical": [
                "Control Psyllid Vector: Imidacloprid 17.8% SL @ 0.5ml/L or Thiamethoxam 25% WG @ 0.3g/L at new flushes.",
                "Trunk injection of oxytetracycline under strict agricultural specialist supervision."
            ],
            "chemicalHi": [
                "वाहक कीट नियंत्रण: इमिडाक्लोप्रिड (0.5 मिली/लीटर) अथवा थायमेथोक्सम का फुटाव पर स्प्रे करें।"
            ],
            "prevention": [
                "Plant only certified disease-free nursery stock from screenhouses.",
                "Rogue out severely debilitated declining trees."
            ],
            "preventionHi": [
                "प्रमाणित स्क्रीनहाउस से तैयार रोगमुक्त पौधे ही लगाएं।"
            ],
            "irrigation": [
                "Uniform drip irrigation to reduce tree physiological stress."
            ],
            "irrigationHi": [
                "पेड़ों को तनाव से बचाने के लिए नियमित ड्रिप सिंचाई दें।"
            ]
        },
        "keywords": ["citrus", "orange", "greening", "hlb", "huanglongbing", "blotchy mottle", "psyllid"]
    },
    {
        "id": "citrus_healthy",
        "crop": "Citrus",
        "cropHi": "नींबू / संतरा",
        "category": "fruits",
        "scientificName": "Citrus sinensis",
        "diseaseName": "Citrus - Healthy Specimen",
        "diseaseNameHi": "नींबू व संतरा - पूर्ण स्वस्थ पेड़ व फल",
        "pathogen": "None",
        "pathogenType": "Physiologically Balanced",
        "pathogenTypeHi": "शारीरिक रूप से पूर्ण स्वस्थ",
        "confidence": 98.7,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "22°C - 32°C with full sunlight and well-drained soil",
        "optimalConditionsHi": "22°C - 32°C तापमान, भरपूर धूप और अच्छी जल निकासी",
        "imageUrl": "https://images.unsplash.com/photo-1582979512210-99b6a53386f9?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Glossy dark green leaves with winged petioles.",
            "Uniform fruit set and healthy branch growth.",
            "Smooth rind on citrus fruit without corky pustules."
        ],
        "boundingBoxes": [
            {"x": 10.0, "y": 10.0, "w": 80.0, "h": 80.0, "label": "Healthy Citrus Foliage (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": [
                "Apply balanced organic compost and bone meal around dripline.",
                "Prophylactic neem oil application during flush."
            ],
            "organicHi": [
                "तने के चारों ओर जैविक खाद व कम्पोस्ट दें।"
            ],
            "chemical": [
                "No chemical sprays needed."
            ],
            "chemicalHi": [
                "किसी रासायनिक स्प्रे की जरूरत नहीं है।"
            ],
            "prevention": [
                "Maintain weed-free basin around trunk."
            ],
            "preventionHi": [
                "तने के आसपास खरपतवार न उगने दें।"
            ],
            "irrigation": [
                "Deep root drip irrigation avoiding water contacting tree trunk."
            ],
            "irrigationHi": [
                "तने से 30 सेमी दूर ड्रिप से पानी दें।"
            ]
        },
        "keywords": ["citrus", "orange", "lemon", "healthy", "nimbu", "santara"]
    },
    {
        "id": "citrus_greasy_spot",
        "crop": "Citrus",
        "cropHi": "नींबू / संतरा",
        "category": "fruits",
        "scientificName": "Citrus sinensis",
        "diseaseName": "Citrus - Greasy Spot (CGS)",
        "diseaseNameHi": "नींबू - ग्रीसी स्पॉट / तैलीय धब्बा रोग (CGS)",
        "pathogen": "Zasmidium citri-griseum (Mycosphaerella citri)",
        "pathogenType": "Fungal Pathogen (Mycosphaerellaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 95.0,
        "severity": "moderate",
        "spreadRisk": "High during warm humid summer nights from decomposing leaf litter",
        "spreadRiskHi": "गर्म और उमस भरी रातों में गिरी हुई पत्तियों से उच्च फैलाव",
        "optimalConditions": "25°C - 32°C with >90% relative humidity and heavy dew",
        "optimalConditionsHi": "25°C - 32°C तापमान और 90% से अधिक नमी",
        "imageUrl": "https://images.unsplash.com/photo-1582979512210-99b6a53386f9?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Yellowish-brown blisters on the underside of leaves developing a dark greasy appearance.",
            "Corresponding chlorotic yellow mottling on the upper leaf surface.",
            "Premature defoliation during winter stress and rind pink-spotting."
        ],
        "boundingBoxes": [],
        "remedies": {
            "organic": [
                "Spray horticultural mineral oil (1% emulsion) or Copper Hydroxide @ 2g/L on the underside of leaves.",
                "Apply urea or compost accelerator on orchard floor leaf litter to speed decomposition."
            ],
            "organicHi": [
                "पत्तियों की निचली सतह पर मिनरल ऑयल (1%) अथवा कॉपर हाइड्रोक्साइड (2 ग्राम/लीटर) का छिड़काव करें।",
                "जमीन पर गिरी पत्तियों को तेजी से सड़ाने के लिए जैविक खाद या यूरिया का प्रयोग करें।"
            ],
            "chemical": [
                "Copper Oxychloride 50% WP @ 2.5g/L during June–August flush protection.",
                "Azoxystrobin 23% SC @ 1.0ml/L or Pyraclostrobin for severe foliar lesions."
            ],
            "chemicalHi": [
                "कॉपर ऑक्सीक्लोराइड 50% WP (2.5 ग्राम/लीटर) का जून-अगस्त के दौरान छिड़काव करें।",
                "गंभीर स्थिति में एज़ोक्सीस्ट्रोबिन 23% SC (1 मिली/लीटर) का स्प्रे करें।"
            ],
            "prevention": [
                "Remove or incorporate fallen citrus leaves under trees before rainy season.",
                "Maintain balanced tree nutrition to avoid winter defoliation stress."
            ],
            "preventionHi": [
                "बारिश से पहले पेड़ के नीचे गिरी पत्तियों को साफ करें या मिट्टी में दबा दें।",
                "संतुलित पोषण और सिंचाई से पेड़ को मजबूत रखें।"
            ],
            "irrigation": [
                "Use under-canopy micro-sprinklers or drip irrigation without wetting foliage."
            ],
            "irrigationHi": [
                "पत्तियों को गीला किए बिना जड़ों के पास ड्रिप सिंचाई करें।"
            ]
        },
        "keywords": ["citrus", "greasy spot", "cgs", "orange", "lemon", "nimbu"]
    },
    {
        "id": "citrus_leaf_miner",
        "crop": "Citrus",
        "cropHi": "नींबू / संतरा",
        "category": "fruits",
        "scientificName": "Citrus sinensis",
        "diseaseName": "Citrus - Leaf Miner (CLM)",
        "diseaseNameHi": "नींबू - लीफ माइनर / पर्ण सुरंगक कीट (CLM)",
        "pathogen": "Phyllocnistis citrella Stainton (Lepidoptera: Gracillariidae)",
        "pathogenType": "Insect Pest Larval Infestation",
        "pathogenTypeHi": "लीफ माइनर कीट प्रकोप",
        "confidence": 95.0,
        "severity": "moderate",
        "spreadRisk": "High on tender new flushes; wounds facilitate Citrus Canker infection",
        "spreadRiskHi": "नई कोमल पत्तियों पर तीव्र प्रकोप (कैंकर रोग को भी बढ़ावा देता है)",
        "optimalConditions": "24°C - 34°C coinciding with new vegetative flush cycles",
        "optimalConditionsHi": "24°C - 34°C तापमान और नई पत्तियों के निकलने का समय",
        "imageUrl": "https://images.unsplash.com/photo-1582979512210-99b6a53386f9?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Silvery, serpentine winding tunnels (mines) beneath the leaf cuticle.",
            "Curling, distortion, and necrosis of young tender flush leaves.",
            "Increased secondary susceptibility to Bacterial Citrus Canker along larval mines."
        ],
        "boundingBoxes": [],
        "remedies": {
            "organic": [
                "Spray Azadirachtin (Neem Oil 1500 ppm) @ 4-5 ml/L at the very start of each new leaf flush.",
                "Install Citrus Leaf Miner pheromone traps (8-10/acre) and conserve parasitic wasps (Ageniaspis citricola)."
            ],
            "organicHi": [
                "नई पत्तियां निकलते ही नीम तेल (1500 ppm @ 4-5 मिली/लीटर) का छिड़काव करें।",
                "बाग में लीफ माइनर फेरोमोन ट्रैप लगाएं और मित्र कीटों का संरक्षण करें।"
            ],
            "chemical": [
                "Spinosad 45% SC @ 0.3 ml/L or Abamectin 1.9% EC @ 0.5 ml/L on young flush.",
                "Imidacloprid 17.8% SL @ 0.4 ml/L or Thiamethoxam 25% WG @ 0.3 g/L."
            ],
            "chemicalHi": [
                "नई कोपलों पर स्पिनोसैड 45% SC (0.3 मिली/लीटर) अथवा एबामेक्टिन (0.5 मिली/लीटर) का स्प्रे करें।",
                "इमिडाक्लोप्रिड (0.4 मिली/लीटर) या थायमेथोक्सम (0.3 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Avoid excessive nitrogen fertilization that triggers continuous out-of-season flushing.",
                "Synchronize pruning and irrigation so flushes mature uniformly."
            ],
            "preventionHi": [
                "अत्यधिक नाइट्रोजन खाद न दें ताकि बेमौसम नई पत्तियां न निकलें।",
                "कटाई-छंटाई एक साथ करें ताकि नई पत्तियों का समय नियंत्रित रहे।"
            ],
            "irrigation": [
                "Avoid heavy summer irrigation spikes that force tender off-season flushes."
            ],
            "irrigationHi": [
                "गर्मियों में अनियमित भारी सिंचाई से बचें।"
            ]
        },
        "keywords": ["citrus", "leaf miner", "clm", "phyllocnistis", "serpentine", "nimbu"]
    },

    # ==========================================
    # LEAVES & FIELD CROPS: CORN / MAIZE
    # ==========================================
    {
        "id": "corn_leaf_blight",
        "crop": "Corn",
        "cropHi": "मक्का",
        "category": "leaves",
        "scientificName": "Zea mays",
        "diseaseName": "Corn - Northern Leaf Blight",
        "diseaseNameHi": "मक्का - उत्तरी पत्ती झुलसा (NCLB)",
        "pathogen": "Exserohilum turcicum (Leonard & Suggs)",
        "pathogenType": "Fungal Foliar Pathogen",
        "pathogenTypeHi": "पत्ती फफूंद रोगजनक",
        "confidence": 91.4,
        "severity": "moderate",
        "spreadRisk": "Moderate-High (Wind-borne conidia across corn monocultures)",
        "spreadRiskHi": "मध्यम से उच्च (हवा से उड़ने वाले बीजाणु)",
        "optimalConditions": "18°C - 27°C with frequent dew and high relative humidity",
        "optimalConditionsHi": "18°C - 27°C तापमान और अत्यधिक ओस",
        "imageUrl": "https://images.unsplash.com/photo-1551754655-cd27e38d2076?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Long, elliptical, grayish-green to tan cigar-shaped foliar lesions (2.5 to 15 cm long).",
            "Lesions start on lower leaves and progress upwards to ear leaves.",
            "Dark olive-black fungal sporulation inside lesions under damp weather."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 35.0, "w": 45.0, "h": 20.0, "label": "Cigar-Shaped Foliar Necrosis (92% Conf)", "confidence": 92.0}
        ],
        "remedies": {
            "organic": [
                "Bio-protective foliar spray of Trichoderma harzianum @ 5g/L.",
                "Apply potassium silicate solution (2ml/L) to induce systemic acquired resistance."
            ],
            "organicHi": [
                "ट्राइकोडर्मा हार्ज़ियानम (5 ग्राम/लीटर) का पत्तियों पर छिड़काव करें।",
                "पोटेशियम सिलिकेट (2 मिली/लीटर) से पौधे की रोग प्रतिरोधक क्षमता बढ़ाएं।"
            ],
            "chemical": [
                "Pyraclostrobin 20% WG @ 1.0g/L or Azoxystrobin @ 1.0ml/L at tasseling stage.",
                "Propiconazole 25% EC @ 1.0ml/L."
            ],
            "chemicalHi": [
                "पायराक्लोस्ट्रोबिन 20% WG (1 ग्राम/लीटर) भुट्टे निकलने के समय स्प्रे करें।",
                "प्रोपिकोनाज़ोल 25% EC (1 मिली/लीटर)।"
            ],
            "prevention": [
                "Sow hybrid varieties containing Ht1, Ht2 or HtN multi-gene resistance.",
                "Deep-bury previous crop residue via moldboard plow to speed saprophytic decay."
            ],
            "preventionHi": [
                "रोग प्रतिरोधी संकर किस्मों का चयन करें।",
                "पिछली फसल के अवशेषों को गहरी जुताई करके जमीन में दबा दें।"
            ],
            "irrigation": [
                "Schedule center-pivot irrigation to shut off before sunset.",
                "Keep planting density within 65,000 plants/ha for canopy aeration."
            ],
            "irrigationHi": [
                "सूर्यास्त से पहले सिंचाई बंद करें ताकि रात में पत्तियां सूखी रहें।",
                "पौधों के बीच उचित दूरी रखें ताकि वायु संचार बेहतर रहे।"
            ]
        },
        "keywords": ["corn", "maize", "makka", "leaf blight", "nclb", "cigar shaped", "exserohilum"]
    },
    {
        "id": "corn_common_rust",
        "crop": "Corn",
        "cropHi": "मक्का",
        "category": "leaves",
        "scientificName": "Zea mays",
        "diseaseName": "Corn - Common Rust",
        "diseaseNameHi": "मक्का - रतुआ रोग (Common Rust)",
        "pathogen": "Puccinia sorghi",
        "pathogenType": "Rust Fungus",
        "pathogenTypeHi": "रतुआ कवक (रस्ट)",
        "confidence": 93.6,
        "severity": "moderate",
        "spreadRisk": "High (Wind-borne urediniospores across states)",
        "spreadRiskHi": "उच्च (हवा से सैकड़ों किलोमीटर तक फैलने वाले बीजाणु)",
        "optimalConditions": "16°C - 24°C with high relative humidity (>95%)",
        "optimalConditionsHi": "16°C - 24°C तापमान और 95% से अधिक आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1551754655-cd27e38d2076?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Small, oval to elongate cinnamon-brown pustules scattered across both leaf surfaces.",
            "Pustules rupture the leaf epidermis, releasing powdery rusty-brown spores.",
            "Pustules turn brownish-black late in the season as teliospores form."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 35.0, "h": 30.0, "label": "Rusty Powder Pustule (94% Conf)", "confidence": 94.0}
        ],
        "remedies": {
            "organic": [
                "Foliar spray with wettable sulfur @ 2.5g/L.",
                "Apply bio-fungicide Bacillus subtilis @ 5ml/L."
            ],
            "organicHi": [
                "घुलनशील गंधक (2.5 ग्राम/लीटर) अथवा बैसिलस सबटिलिस का स्प्रे करें।"
            ],
            "chemical": [
                "Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L.",
                "Tebuconazole 25.9% EC @ 1.0ml/L or Mancozeb 75% WP @ 2.5g/L."
            ],
            "chemicalHi": [
                "एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर) अथवा टेबुकोनाज़ोल का छिड़काव करें।"
            ],
            "prevention": [
                "Plant rust-resistant hybrids carrying Rp gene resistance.",
                "Early planting to avoid peak rust spore flights."
            ],
            "preventionHi": [
                "रोग प्रतिरोधी संकर बीज बोएं और समय पर बुवाई करें।"
            ],
            "irrigation": [
                "Avoid overhead irrigation during late afternoon."
            ],
            "irrigationHi": [
                "शाम के समय सिंचाई से बचें।"
            ]
        },
        "keywords": ["corn", "maize", "makka", "common rust", "puccinia", "pustule", "ratua"]
    },
    {
        "id": "corn_healthy",
        "crop": "Corn",
        "cropHi": "मक्का",
        "category": "leaves",
        "scientificName": "Zea mays",
        "diseaseName": "Corn - Healthy Specimen",
        "diseaseNameHi": "मक्का - पूर्ण स्वस्थ फसल (No Disease)",
        "pathogen": "None",
        "pathogenType": "Physiologically Balanced",
        "pathogenTypeHi": "शारीरिक रूप से पूर्ण स्वस्थ",
        "confidence": 98.7,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "21°C - 30°C with adequate nitrogen and rainfall",
        "optimalConditionsHi": "21°C - 30°C तापमान और संतुलित खाद",
        "imageUrl": "https://images.unsplash.com/photo-1551754655-cd27e38d2076?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Broad, deep green leaves with crisp margins and strong midribs.",
            "Uniform tassel and silk emergence.",
            "No rust pustules, blights, or nitrogen deficiency V-shaped yellowing."
        ],
        "boundingBoxes": [
            {"x": 10.0, "y": 10.0, "w": 80.0, "h": 80.0, "label": "Healthy Corn Foliage (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": [
                "Apply side-dressing of enriched compost or bio-fertilizer (Azospirillum).",
                "Maintain weed-free rows."
            ],
            "organicHi": [
                "नाइट्रोजन के लिए एजोस्पाइरिलम जैव-उर्वरक का प्रयोग करें।"
            ],
            "chemical": [
                "No chemical interventions required."
            ],
            "chemicalHi": [
                "किसी रासायनिक छिड़काव की जरूरत नहीं है।"
            ],
            "prevention": [
                "Regular field scouting for fall armyworm and rust."
            ],
            "preventionHi": [
                "फॉल आर्मीवर्म कीट की नियमित निगरानी करें।"
            ],
            "irrigation": [
                "Ensure adequate soil moisture at critical silking/tasseling stages."
            ],
            "irrigationHi": [
                "भुट्टे में दाना भरते समय पर्याप्त नमी रखें।"
            ]
        },
        "keywords": ["corn", "maize", "makka", "healthy", "vigorous", "broad leaves"]
    },

    # ==========================================
    # LEAVES & FIELD CROPS: RICE / PADDY
    # ==========================================
    {
        "id": "rice_bacterial_leaf_blight",
        "crop": "Rice",
        "cropHi": "धान / चावल",
        "category": "leaves",
        "scientificName": "Oryza sativa",
        "diseaseName": "Rice - Bacterial Leaf Blight",
        "diseaseNameHi": "धान - जीवाणु पत्ती झुलसा (Bacterial Leaf Blight)",
        "pathogen": "Xanthomonas oryzae pv. oryzae",
        "pathogenType": "Bacterial Pathogen",
        "pathogenTypeHi": "जीवाणु जनित रोगकारक",
        "confidence": 94.8,
        "severity": "severe",
        "spreadRisk": "Critical (Typhoons, monsoon rainstorms, irrigation water flow)",
        "spreadRiskHi": "गंभीर (तेज आंधी-तूफान और खेत के पानी के बहाव से तीव्र प्रसार)",
        "optimalConditions": "25°C - 34°C with relative humidity >85% and heavy monsoon rain",
        "optimalConditionsHi": "25°C - 34°C तापमान और मानसूनी बारिश",
        "imageUrl": "https://images.unsplash.com/photo-1536304993881-ff6e9eefa2a6?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Water-soaked stripes starting at leaf tips and margins, expanding into wavy, bleached lesions.",
            "Lesions turn straw-yellow to whitish-gray with bacterial oozing beads in humid mornings.",
            "Seedlings wilt completely ('kresek' phase)."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 40.0, "h": 35.0, "label": "Bleached Wavy Margin Lesion (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Apply fresh cow dung slurry supernatant (20%) foliar spray (traditional ICAR bio-protectant).",
                "Neem seed kernel extract (NSKE 5%) spray."
            ],
            "organicHi": [
                "गोबर के अर्क का 20% घोल या 5% नीम अर्क का छिड़काव करें।"
            ],
            "chemical": [
                "Copper Oxychloride 50% WP (2.5g/L) mixed with Streptocycline (0.25g/L).",
                "Plantomycin @ 1.0g/L."
            ],
            "chemicalHi": [
                "कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) के साथ स्ट्रेप्टोसाइक्लिन (0.25 ग्राम/लीटर) मिलाकर स्प्रे करें।"
            ],
            "prevention": [
                "Do not apply excessive nitrogen fertilizer; split urea into 3-4 doses with potash.",
                "Drain standing field water temporarily for 3-4 days to arrest bacterial spread.",
                "Sow BLB-resistant varieties carrying Xa21 or xa13 resistance."
            ],
            "preventionHi": [
                "यूरिया का अत्यधिक प्रयोग न करें; पोटाश की उचित मात्रा दें।",
                "खेत का पानी 3-4 दिन के लिए निकाल दें ताकि फैलाव रुके।"
            ],
            "irrigation": [
                "Avoid flooding water flowing from infected fields into healthy fields."
            ],
            "irrigationHi": [
                "संक्रमित खेत का पानी स्वस्थ खेत में न जाने दें।"
            ]
        },
        "keywords": ["rice", "dhan", "paddy", "bacterial blight", "xanthomonas", "kresek", "wavy margin"]
    },
    {
        "id": "rice_blast",
        "crop": "Rice",
        "cropHi": "धान / चावल",
        "category": "leaves",
        "scientificName": "Oryza sativa",
        "diseaseName": "Rice - Rice Blast",
        "diseaseNameHi": "धान - झोंका रोग (Rice Blast)",
        "pathogen": "Magnaporthe oryzae (Pyricularia oryzae)",
        "pathogenType": "Ascomycete Fungus",
        "pathogenTypeHi": "एस्कोमाइसिट कवक",
        "confidence": 95.6,
        "severity": "severe",
        "spreadRisk": "Critical (Airborne conidia causing complete panicle breakage)",
        "spreadRiskHi": "अत्यधिक गंभीर (हवा से फैलकर पूरी बाली तोड़ देता है)",
        "optimalConditions": "24°C - 28°C with high relative humidity (>90%) and prolonged dew",
        "optimalConditionsHi": "24°C - 28°C तापमान, 90% से अधिक नमी और ओस",
        "imageUrl": "https://images.unsplash.com/photo-1536304993881-ff6e9eefa2a6?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Spindle-shaped (diamond/eye-shaped) lesions with grayish-white centers and dark reddish-brown borders.",
            "Lesions coalesce and completely kill the leaf blade.",
            "Rotting and snapping of the panicle neck ('neck blast'), causing chaffy empty grains."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 30.0, "w": 38.0, "h": 26.0, "label": "Diamond-Eye Spindle Lesion (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Bio-fungicide: Pseudomonas fluorescens @ 10g/L foliar spray.",
                "Silicon fertilizer application (calcium silicate) to strengthen leaf silica cells."
            ],
            "organicHi": [
                "स्यूडोमोनास फ्लोरोसेंस (10 ग्राम/लीटर) का छिड़काव करें।",
                "सिलिकॉन खाद का प्रयोग करें।"
            ],
            "chemical": [
                "Tricyclazole 75% WP @ 0.6g/L (gold standard for blast prevention).",
                "Isoprothiolane 40% EC @ 1.5ml/L or Kasugamycin 3% SL @ 1.5ml/L."
            ],
            "chemicalHi": [
                "ट्राइसाइक्लाजोल 75% WP (0.6 ग्राम/लीटर) अथवा आइसोप्रोपथियोलेन का तुरंत छिड़काव करें।"
            ],
            "prevention": [
                "Avoid late transplanting and excessive top-dressing with nitrogenous fertilizers.",
                "Treat seed with Carbendazim 50% WP @ 2g/kg seed before nursery sowing."
            ],
            "preventionHi": [
                "देर से रोपाई न करें; बीजों को बुवाई से पहले उपचारित करें।"
            ],
            "irrigation": [
                "Maintain continuous shallow water layer (3-5 cm) to suppress blast development."
            ],
            "irrigationHi": [
                "खेत में 3-5 सेमी पानी भरकर रखें।"
            ]
        },
        "keywords": ["rice", "dhan", "paddy", "blast", "pyricularia", "diamond shaped", "spindle", "neck blast"]
    },
    {
        "id": "rice_healthy",
        "crop": "Rice",
        "cropHi": "धान / चावल",
        "category": "leaves",
        "scientificName": "Oryza sativa",
        "diseaseName": "Rice - Healthy Specimen",
        "diseaseNameHi": "धान - पूर्ण स्वस्थ फसल व बालियां",
        "pathogen": "None",
        "pathogenType": "Physiologically Balanced",
        "pathogenTypeHi": "शारीरिक रूप से पूर्ण स्वस्थ",
        "confidence": 98.8,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "25°C - 32°C with adequate water management",
        "optimalConditionsHi": "25°C - 32°C तापमान और उचित जल स्तर",
        "imageUrl": "https://images.unsplash.com/photo-1536304993881-ff6e9eefa2a6?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Erect, uniform green leaf blades with sturdy tillers.",
            "Golden-yellow filled grain panicles without neck rot or discoloration.",
            "Healthy white root crown without root knot or blackened roots."
        ],
        "boundingBoxes": [
            {"x": 10.0, "y": 10.0, "w": 80.0, "h": 80.0, "label": "Healthy Paddy Canopy (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": [
                "Apply blue-green algae (BGA) or Azolla bio-fertilizer.",
                "Periodic scouting for stem borer and plant hoppers."
            ],
            "organicHi": [
                "अजोला जैव-उर्वरक का प्रयोग करें और कीटों की निगरानी करें।"
            ],
            "chemical": [
                "No chemical applications required."
            ],
            "chemicalHi": [
                "किसी रासायनिक छिड़काव की जरूरत नहीं है।"
            ],
            "prevention": [
                "Maintain weed-free bunds."
            ],
            "preventionHi": [
                "मेड़ों को खरपतवार मुक्त रखें।"
            ],
            "irrigation": [
                "Alternate Wetting and Drying (AWD) water management."
            ],
            "irrigationHi": [
                "वैकल्पिक गीला और सूखा जल प्रबंधन अपनाएं।"
            ]
        },
        "keywords": ["rice", "dhan", "paddy", "healthy", "panicle", "clean"]
    },

    # ==========================================
    # LEAVES & FIELD CROPS: WHEAT
    # ==========================================
    {
        "id": "wheat_yellow_rust",
        "crop": "Wheat",
        "cropHi": "गेहूं",
        "category": "leaves",
        "scientificName": "Triticum aestivum",
        "diseaseName": "Wheat - Stripe / Yellow Rust",
        "diseaseNameHi": "गेहूं - पीला रतुआ (Yellow / Stripe Rust)",
        "pathogen": "Puccinia striiformis f. sp. tritici",
        "pathogenType": "Obligate Biotrophic Rust Fungus",
        "pathogenTypeHi": "परजीवी रतुआ कवक",
        "confidence": 95.8,
        "severity": "severe",
        "spreadRisk": "Critical (Wind-driven spore clouds devastating cooler northern plains)",
        "spreadRiskHi": "गंभीर (हवा से उड़ने वाले बीजाणु ठंडे इलाकों में भारी नुकसान करते हैं)",
        "optimalConditions": "10°C - 15°C with high humidity and morning dew",
        "optimalConditionsHi": "10°C - 15°C तापमान, कोहरा और नमी",
        "imageUrl": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Bright yellow pustules arranged in parallel linear stripes/lines along leaf veins.",
            "Yellow powdery dust rubs off easily on fingers or white paper.",
            "Premature drying of flag leaves causing shrivelled grains."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 25.0, "w": 40.0, "h": 30.0, "label": "Linear Yellow Rust Stripe (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Bio-agent: Trichoderma harzianum @ 10g/L.",
                "Foliar spray with aqueous neem extract (5%)."
            ],
            "organicHi": [
                "ट्राइकोडर्मा (10 ग्राम/लीटर) अथवा 5% नीम अर्क का छिड़काव करें।"
            ],
            "chemical": [
                "Propiconazole 25% EC @ 1.0ml/L (Tilt) immediately at first sign.",
                "Tebuconazole 25.9% EC @ 1.0ml/L or Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L."
            ],
            "chemicalHi": [
                "प्रोपिकोनाज़ोल 25% EC (1 मिली/लीटर) अथवा टेबुकोनाज़ोल का तुरंत छिड़काव करें।"
            ],
            "prevention": [
                "Sow recommended rust-resistant wheat varieties (e.g. HD 3086, DBW 187, DBW 222).",
                "Never delay sowing past mid-November in rust-prone zones."
            ],
            "preventionHi": [
                "रोग प्रतिरोधी किस्में ही बोएं और समय पर बुवाई पूरी करें।"
            ],
            "irrigation": [
                "Avoid excessive winter sprinkler irrigation during cloudy weather."
            ],
            "irrigationHi": [
                "बादल वाले मौसम में अत्यधिक सिंचाई से बचें।"
            ]
        },
        "keywords": ["wheat", "gehu", "yellow rust", "stripe rust", "puccinia striiformis", "peela ratua"]
    },
    {
        "id": "wheat_healthy",
        "crop": "Wheat",
        "cropHi": "गेहूं",
        "category": "leaves",
        "scientificName": "Triticum aestivum",
        "diseaseName": "Wheat - Healthy Specimen",
        "diseaseNameHi": "गेहूं - पूर्ण स्वस्थ फसल व बालियां",
        "pathogen": "None",
        "pathogenType": "Physiologically Balanced",
        "pathogenTypeHi": "शारीरिक रूप से पूर्ण स्वस्थ",
        "confidence": 98.9,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "15°C - 22°C with clear sunny days and cool nights",
        "optimalConditionsHi": "15°C - 22°C तापमान और खिली धूप",
        "imageUrl": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Erect green flag leaves free of yellow stripes, spots, or powdery mildew.",
            "Long, fully emerged spikelets with healthy awns.",
            "Uniform stand density."
        ],
        "boundingBoxes": [
            {"x": 10.0, "y": 10.0, "w": 80.0, "h": 80.0, "label": "Healthy Wheat Canopy (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": [
                "Maintain periodic foliar spray of vermiwash (5%) or sea-algae extract.",
                "Monitor for aphid colonies during heading stage."
            ],
            "organicHi": [
                "वर्मीवॉश का स्प्रे करें और माहू कीट की निगरानी करें।"
            ],
            "chemical": [
                "No chemical treatment required."
            ],
            "chemicalHi": [
                "किसी रासायनिक छिड़काव की जरूरत नहीं है।"
            ],
            "prevention": [
                "Inspect borders adjacent to foothills for early stripe rust incursions."
            ],
            "preventionHi": [
                "खेत की सीमाओं पर रतुआ की जांच करते रहें।"
            ],
            "irrigation": [
                "Ensure critical irrigation at CRI (Crown Root Initiation), flowering, and milking stages."
            ],
            "irrigationHi": [
                "ताज जड़ फुटाव (CRI) और दुग्धावस्था में समय पर पानी दें।"
            ]
        },
        "keywords": ["wheat", "gehu", "healthy", "spike", "clean", "canopy"]
    }
]

# Merge Extended Crops (Mango, Banana, Strawberry, Brinjal, Onion, Cotton)
try:
    from .kb_extended import EXTENDED_KB_DATA
    DISEASES_KB_DATA.extend(EXTENDED_KB_DATA)
except Exception as _e:
    pass

# Quick index by ID for O(1) retrieval
DISEASES_KB_MAP = {d["id"]: d for d in DISEASES_KB_DATA}
