"""
Extended Botanical Pathology Knowledge Base (ICAR & FAO Standards)
Covers expanded Fruits, Vegetables, and Foliar Cash Crops:
- Fruits: Mango, Banana, Strawberry, Peach, Cherry, Blueberry, Raspberry
- Vegetables: Brinjal / Eggplant, Onion & Garlic, Squash / Cucurbit
- Leaves / Field Crops: Cotton, Soybean, Sugarcane
"""

EXTENDED_KB_DATA = [
    # ==========================================
    # FRUITS: MANGO (Mangifera indica)
    # ==========================================
    {
        "id": "mango_anthracnose",
        "crop": "Mango",
        "cropHi": "आम",
        "category": "fruits",
        "scientificName": "Mangifera indica",
        "diseaseName": "Mango - Anthracnose (Blossom Blight & Fruit Tear-Staining)",
        "diseaseNameHi": "आम - एन्थ्रेक्नोज / फल व बौर झुलसा",
        "pathogen": "Colletotrichum gloeosporioides (Penz.) Penz. & Sacc.",
        "pathogenType": "Fungal Pathogen (Glomerellaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 95.0,
        "severity": "severe",
        "spreadRisk": "Critical during monsoon showers and humid flowering flushes",
        "spreadRiskHi": "बरसात और बौर खिलने के समय अत्यधिक फैलाव",
        "optimalConditions": "25°C - 30°C with high relative humidity (>90%) and rain splash",
        "optimalConditionsHi": "25°C - 30°C तापमान और 90% से अधिक आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1553279768-865429fa0078?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Sunken, dark brown to black necrotic spots on young foliage and emerging inflorescences.",
            "Tear-staining streaks running vertically down the fruit rind from stems.",
            "Premature blossom drop and post-harvest anthracnose rotting during ripening."
        ],
        "boundingBoxes": [
            {"x": 28.0, "y": 32.0, "w": 38.0, "h": 36.0, "label": "Anthracnose Tear Spot (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Spray 1% Bordeaux mixture before panicle emergence and immediately after fruit set.",
                "Apply Pseudomonas fluorescens (5g/L) bio-fungicide during vegetative flushes."
            ],
            "organicHi": [
                "बौर निकलने से पहले 1% बोर्डो मिश्रण का छिड़काव करें।",
                "स्यूडोमोनास फ्लोरेसेन्स (5 ग्राम/लीटर) का पत्तियों पर स्प्रे करें।"
            ],
            "chemical": [
                "Foliar Spray: Carbendazim 50% WP @ 1.0g/L or Azoxystrobin 23% SC @ 1.0ml/L at pea-stage.",
                "Hot Water Dip: Post-harvest fruit treatment in water at 52°C for 5 minutes."
            ],
            "chemicalHi": [
                "कार्बेंडाजिम 50% WP (1 ग्राम/लीटर) अथवा एज़ोक्सीस्ट्रोबिन (1 मिली/लीटर) का छिड़काव करें।",
                "तुड़ाई के बाद 52°C गर्म पानी में 5 मिनट के लिए फलों को डुबोएं।"
            ],
            "prevention": [
                "Prune overcrowded center branches to permit direct sunlight into the tree canopy.",
                "Collect and incinerate all fallen mummified leaves and dried panicles."
            ],
            "preventionHi": [
                "पेड़ के बीच की सूखी टहनियां काटें ताकि धूप और हवा भीतर तक पहुंच सके।",
                "नीचे गिरी हुई सड़ी पत्तियों और बौर को इकट्ठा करके जला दें।"
            ],
            "irrigation": [
                "Halt irrigation 2-3 months prior to flowering to encourage flowering bud differentiation."
            ],
            "irrigationHi": [
                "फूल आने से 2 महीने पहले सिंचाई रोकें ताकि वानस्पतिक वृद्धि की जगह बौर आए।"
            ]
        },
        "keywords": ["mango", "aam", "anthracnose", "tear stain", "blossom", "colletotrichum"]
    },
    {
        "id": "mango_healthy",
        "crop": "Mango",
        "cropHi": "आम",
        "category": "fruits",
        "scientificName": "Mangifera indica",
        "diseaseName": "Mango - Healthy Tree & Leaves",
        "diseaseNameHi": "आम - रोगमुक्त स्वस्थ वृक्ष व पत्तियां",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.5,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Warm tropical climate with full sun exposure",
        "optimalConditionsHi": "उष्णकटिबंधीय धूप व स्वस्थ वातावरण",
        "imageUrl": "https://images.unsplash.com/photo-1601493700631-2b16ec4b4716?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Glossy dark green lanceolate leaves with intact smooth margins.",
            "Clean terminal growth flushes without sooty mold or galling."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Foliage Canopy (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply balanced organic manure and micronutrient spray zinc sulphate 0.5%."],
            "organicHi": ["संतुलित जैविक खाद और जिंक सल्फेट का स्प्रे करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Regular orchard weeding and canopy aeration."],
            "preventionHi": ["नियमित निराई-गुड़ाई व साफ-सफाई रखें।"],
            "irrigation": ["Deep ring basin irrigation once every 10-15 days during fruit development."],
            "irrigationHi": ["फल बनने के समय थाला विधि से 10-15 दिन में पानी दें।"]
        },
        "keywords": ["mango", "aam", "healthy", "clean", "canopy"]
    },
    {
        "id": "mango_malformation",
        "crop": "Mango",
        "cropHi": "आम",
        "category": "fruits",
        "scientificName": "Mangifera indica",
        "diseaseName": "Mango - Malformation (Floral & Vegetative Malformation / Guchha Rog)",
        "diseaseNameHi": "आम - गुच्छा रोग / बौर विकृति (Mango Malformation)",
        "pathogen": "Fusarium mangiferae Britz, M.J. Wingf. & Marasas",
        "pathogenType": "Fungal Pathogen (Nectriaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 96.2,
        "severity": "severe",
        "spreadRisk": "High in North & Central India; causes 60-80% yield loss due to sterile bunched panicles",
        "spreadRiskHi": "उत्तर व मध्य भारत में गंभीर (बौर गुच्छेदार होकर नपुंसक हो जाता है, फल नहीं बनते)",
        "optimalConditions": "15°C - 25°C in late winter and spring with mango bud mite (Aceria mangiferae) infestation",
        "optimalConditionsHi": "15°C - 25°C तापमान और बड माइट (मकड़ी कीट) का प्रकोप",
        "imageUrl": "https://images.unsplash.com/photo-1553279768-865429fa0078?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Floral panicles become highly condensed, compact, and pyramid-like masses of hypertrophied flowers without fruit set.",
            "Inflorescences turn dark brown, dry up, and remain hanging on branches for months as ugly bunched brooms.",
            "Vegetative shoots produce bunchy top with tight clusters of miniature leaves."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 40.0, "label": "Malformed Condensed Panicle (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Prune malformed panicles 15 cm below infected point and burn them.",
                "Spray 1500ppm Cold-Pressed Neem oil @ 5ml/L to deter bud mites."
            ],
            "organicHi": [
                "गुच्छेदार बौर को 15 सेमी नीचे से काटकर तुरंत जला दें।",
                "मकड़ी कीटों की रोकथाम हेतु नीम तेल (5 मिली/लीटर) का छिड़काव करें।"
            ],
            "chemical": [
                "Spray Planofix (NAA 200 ppm @ 4.5ml/10L) in October to induce normal flowering.",
                "Apply Propargite 57% EC @ 2.0ml/L or Fenpyroximate 5% EC @ 1.0ml/L for mite vector control."
            ],
            "chemicalHi": [
                "अक्टूबर में प्लानोफिक्स (NAA 200 ppm) का छिड़काव करें ताकि सामान्य बौर आए।",
                "माइट्स नियंत्रण हेतु प्रोपरगाइट (2 मिली/लीटर) अथवा फेनपायरोक्सिमेट का छिड़काव करें।"
            ],
            "prevention": [
                "Collect and incinerate all malformed panicles immediately upon appearance.",
                "Sterilize pruning shears with 70% alcohol between cuts."
            ],
            "preventionHi": [
                "विकृत बौर को देखते ही तुरंत तोड़कर जलाएं।",
                "छंटाई करने वाले औजारों को सैनिटाइज करें।"
            ],
            "irrigation": [
                "Avoid excessive nitrogen fertilization that triggers vegetative malformation."
            ],
            "irrigationHi": [
                "अत्यधिक यूरिया न दें जिससे वानस्पतिक गुच्छा न बने।"
            ]
        },
        "keywords": ["mango", "aam", "malformation", "guchha", "fusarium", "bunchy top", "panicle"]
    },
    {
        "id": "mango_bacterial_canker",
        "crop": "Mango",
        "cropHi": "आम",
        "category": "fruits",
        "scientificName": "Mangifera indica",
        "diseaseName": "Mango - Bacterial Canker (Black Spot & Fruit Cracking)",
        "diseaseNameHi": "आम - जीवाणु कैंकर / काला धब्बा रोग (Bacterial Canker)",
        "pathogen": "Xanthomonas citri pv. mangiferaeindicae",
        "pathogenType": "Bacterial Pathogen (Xanthomonadaceae)",
        "pathogenTypeHi": "जीवाणु रोगकारक (जैंथोमोनास)",
        "confidence": 95.8,
        "severity": "severe",
        "spreadRisk": "High in windy rainy season causing up to 70% unmarketable cracked fruits",
        "spreadRiskHi": "बरसात में हवा और बारिश से तेज फैलाव, फल चटक कर काले पड़ जाते हैं",
        "optimalConditions": "25°C - 35°C with heavy monsoon rains and wind-driven rain droplets",
        "optimalConditionsHi": "25°C - 35°C तापमान, आंधी और मानसूनी बारिश",
        "imageUrl": "https://images.unsplash.com/photo-1553279768-865429fa0078?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Angular, water-soaked, dark brown to black raised necrotic spots on leaves surrounded by yellow chlorotic halos.",
            "Deep, star-shaped cracking and gum exudation on mature green fruit rind with raised brown cankers.",
            "Severe twig cankers leading to branch dieback and premature fruit drop."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 40.0, "h": 35.0, "label": "Bacterial Canker Spot (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Spray 1% Bordeaux mixture before monsoon onset.",
                "Apply Bacillus subtilis bio-agent (5ml/L) on developing fruits."
            ],
            "organicHi": [
                "मानसून शुरू होने से पहले 1% बोर्डो मिश्रण का छिड़काव करें।",
                "फलों पर बैसिलस सबटिलिस (5 मिली/लीटर) का स्प्रे करें।"
            ],
            "chemical": [
                "Streptocycline @ 0.5g/L + Copper Oxychloride 50% WP @ 2.5g/L foliar spray at 15-day intervals.",
                "2-Bromo-2-nitropropane-1,3-diol (Bronopol) @ 0.5g/L."
            ],
            "chemicalHi": [
                "स्ट्रेप्टोसाइक्लिन (0.5 ग्राम/लीटर) + कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) का 15 दिन के अंतर पर छिड़काव करें।",
                "ब्रोनोपोल (0.5 ग्राम/लीटर) का स्प्रे करें।"
            ],
            "prevention": [
                "Establish windbreak trees around mango orchards to reduce wind-borne bacterial spread.",
                "Prune and destroy infected cankered twigs in winter."
            ],
            "preventionHi": [
                "बगीचे के चारों ओर पवन-अवरोधक पेड़ लगाएं ताकि आंधी से बैक्टीरिया न फैले।",
                "संक्रमित टहनियों को काटकर नष्ट करें।"
            ],
            "irrigation": [
                "Avoid high-pressure overhead irrigation that splashes bacterial ooze across tree canopy."
            ],
            "irrigationHi": [
                "पत्तियों पर तेज फव्वारा सिंचाई से बचें।"
            ]
        },
        "keywords": ["mango", "aam", "bacterial canker", "canker", "black spot", "xanthomonas", "fruit cracking"]
    },

    # ==========================================
    # FRUITS: BANANA (Musa acuminata)
    # ==========================================
    {
        "id": "banana_sigatoka",
        "crop": "Banana",
        "cropHi": "केला",
        "category": "fruits",
        "scientificName": "Musa acuminata",
        "diseaseName": "Banana - Black Sigatoka Leaf Spot",
        "diseaseNameHi": "केला - सिगाटोका पर्ण धब्बा रोग",
        "pathogen": "Pseudocercospora fijiensis (Morelet) Deighton",
        "pathogenType": "Fungal Pathogen (Mycosphaerellaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 96.0,
        "severity": "severe",
        "spreadRisk": "High foliar damage, causes up to 50% yield loss and premature bunch ripening",
        "spreadRiskHi": "उच्च फैलाव (50% तक उपज हानि और असमय फल पकना)",
        "optimalConditions": "26°C - 32°C with high relative humidity and warm rainy nights",
        "optimalConditionsHi": "26°C - 32°C और उच्च सापेक्ष आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Narrow reddish-brown streaks parallel to leaf veins on the underside of leaves.",
            "Streaks expand into spindle-shaped dark brown spots with sunken gray centers and yellow halos.",
            "Extensive foliar blighting and premature death of leaves, leaving bunches unshaded."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 25.0, "w": 45.0, "h": 40.0, "label": "Sigatoka Streak Lesion (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "De-leafing: Cut and destroy leaves with more than 50% necrotic spot coverage.",
                "Mineral Oil Spray: Agricultural mineral paraffinic oil @ 5ml/L to inhibit ascospore germination."
            ],
            "organicHi": [
                "संक्रमित पत्तियों की छंटाई करके उन्हें खेत से बाहर नष्ट करें।",
                "कृषि खनिज तेल (5 मिली/लीटर) का पत्तियों पर छिड़काव करें।"
            ],
            "chemical": [
                "Propiconazole 25% EC @ 1.0ml/L emulsified with mineral oil (10ml/L) in water.",
                "Tridemorph 80% EC @ 1.0ml/L rotated with Difenoconazole 25% EC @ 0.5ml/L."
            ],
            "chemicalHi": [
                "प्रोपिकोनाज़ोल 25% EC (1 मिली/लीटर) खनिज तेल के साथ मिलाकर स्प्रे करें।",
                "ट्राइडेमोर्फ (1 मिली/लीटर) अथवा डिफेनोकोनाज़ोल का छिड़काव करें।"
            ],
            "prevention": [
                "Maintain optimum planting spacing (1.8m x 1.8m) to facilitate intra-canopy air drainage.",
                "Ensure robust field drainage channels to prevent standing water accumulation."
            ],
            "preventionHi": [
                "पौधों के बीच उचित दूरी (1.8m x 1.8m) रखें ताकि हवा का संचार बना रहे।",
                "खेत में जल निकासी की पुख्ता व्यवस्था करें ताकि पानी न ठहरे।"
            ],
            "irrigation": [
                "Use under-canopy micro-sprinklers or drip; never use overhead boom cannons."
            ],
            "irrigationHi": [
                "ड्रिप अथवा मिनी स्प्रिंकलर से जड़ों के पास पानी दें; ऊपर से पानी न डालें।"
            ]
        },
        "keywords": ["banana", "kela", "sigatoka", "black sigatoka", "leaf spot", "pseudocercospora"]
    },
    {
        "id": "banana_healthy",
        "crop": "Banana",
        "cropHi": "केला",
        "category": "fruits",
        "scientificName": "Musa acuminata",
        "diseaseName": "Banana - Healthy Vigorous Plantation",
        "diseaseNameHi": "केला - रोगमुक्त स्वस्थ फसल",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.0,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Tropical warm humid environment with regular fertigation",
        "optimalConditionsHi": "उष्णकटिबंधीय नमी व नियमित उर्वरक",
        "imageUrl": "https://images.unsplash.com/photo-1528825871115-3581a5387919?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Broad, deep green leaves with intact midrib and lush lamina.",
            "Strong pseudostem support with healthy emerging cigar leaves."
        ],
        "boundingBoxes": [
            {"x": 10.0, "y": 10.0, "w": 80.0, "h": 80.0, "label": "Healthy Banana Leaf (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply 20kg FYM + 1kg neem cake per plant at planting and de-sucker regularly."],
            "organicHi": ["प्रति पौधा 20 किलो गोबर खाद और 1 किलो नीम खली डालें।"],
            "chemical": ["Balanced NPK fertigation according to tissue culture growth stages."],
            "chemicalHi": ["संतुलित NPK ड्रिप द्वारा समय पर दें।"],
            "prevention": ["Remove unwanted side suckers leaving only 1 follower sucker."],
            "preventionHi": ["अनावश्यक सकर्स (पुत्तियों) को समय-समय पर काटते रहें।"],
            "irrigation": ["Drip irrigation delivering 15-20 liters/plant/day depending on temperature."],
            "irrigationHi": ["गर्मी के अनुसार 15-20 लीटर पानी प्रति पौधा प्रतिदिन ड्रिप से दें।"]
        },
        "keywords": ["banana", "kela", "healthy", "green", "plantation"]
    },

    # ==========================================
    # FRUITS: STRAWBERRY (Fragaria × ananassa)
    # ==========================================
    {
        "id": "strawberry_leaf_scorch",
        "crop": "Strawberry",
        "cropHi": "स्ट्रॉबेरी",
        "category": "fruits",
        "scientificName": "Fragaria × ananassa",
        "diseaseName": "Strawberry - Leaf Scorch",
        "diseaseNameHi": "स्ट्रॉबेरी - लीफ स्कॉर्च (पर्ण झुलसन)",
        "pathogen": "Diplocarpon earlianum (Ellis & Everh.) F.A. Wolf",
        "pathogenType": "Fungal Pathogen (Dermateaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 94.5,
        "severity": "moderate",
        "spreadRisk": "Moderate foliar necrosis; causes calyx blighting and unmarketable fruit",
        "spreadRiskHi": "मध्यम फैलाव (पत्तियों का सूखना और फल की गुणवत्ता घटना)",
        "optimalConditions": "18°C - 25°C with frequent sprinkler irrigation or driving rain",
        "optimalConditionsHi": "18°C - 25°C और पत्तियों पर लगातार पानी पड़ना",
        "imageUrl": "https://images.unsplash.com/photo-1464965911861-746a04b4bca6?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Numerous small, irregular, purplish to dark-brown blotches on upper leaf surfaces.",
            "As lesions enlarge, the whole leaf dries up, curling upwards and appearing scorched.",
            "Infections on fruit sepals (caps) cause brown dead fruit caps."
        ],
        "boundingBoxes": [
            {"x": 22.0, "y": 28.0, "w": 40.0, "h": 35.0, "label": "Purplish Scorch Patch (94% Conf)", "confidence": 94.0}
        ],
        "remedies": {
            "organic": [
                "Copper Soap Fungicide (Copper octanoate @ 4ml/L) applied early at bloom.",
                "Remove and burn old, diseased leaves immediately after post-harvest renovation."
            ],
            "organicHi": [
                "कॉपर सोप (4 मिली/लीटर) का फूल आने से पहले छिड़काव करें।",
                "फसल कटाई के बाद पुरानी सूखी पत्तियों को काटकर जला दें।"
            ],
            "chemical": [
                "Captan 50% WP @ 2.5g/L or Pyraclostrobin + Boscalid (Pristine) @ 1.0g/L.",
                "Thiram 75% WP @ 2.0g/L pre-bloom spray."
            ],
            "chemicalHi": [
                "कैप्टन 50% WP (2.5 ग्राम/लीटर) अथवा पाइराक्लोस्ट्रोबिन का छिड़काव करें।",
                "थीरम (2 ग्राम/लीटर) का फूल आने से पहले स्प्रे करें।"
            ],
            "prevention": [
                "Plant on raised beds covered with straw mulch or UV plastic to shield leaves from soil splash.",
                "Maintain narrow matted rows (30 cm wide) for good air movement."
            ],
            "preventionHi": [
                "उठी हुई क्यारियों पर प्लास्टिक मल्चिंग लगाकर पौधे लगाएं।",
                "पंक्तियों को हवादार रखें ताकि पत्तियां जल्दी सूखें।"
            ],
            "irrigation": [
                "Strictly use drip tape beneath plastic mulch; avoid overhead sprinkling."
            ],
            "irrigationHi": [
                "मल्चिंग के नीचे ड्रिप पाइप से ही सिंचाई करें; ऊपर से फव्वारा न चलाएं।"
            ]
        },
        "keywords": ["strawberry", "scorch", "leaf scorch", "diplocarpon", "purple spot"]
    },
    {
        "id": "strawberry_healthy",
        "crop": "Strawberry",
        "cropHi": "स्ट्रॉबेरी",
        "category": "fruits",
        "scientificName": "Fragaria × ananassa",
        "diseaseName": "Strawberry - Healthy Foliage & Berries",
        "diseaseNameHi": "स्ट्रॉबेरी - रोगमुक्त स्वस्थ पौधा",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.0,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Cool sunny days (15°C - 24°C) with sandy loam soil",
        "optimalConditionsHi": "15°C - 24°C ठंडा धूपदार मौसम",
        "imageUrl": "https://images.unsplash.com/photo-1543158266-0066955047b1?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Trifoliate leaves with vibrant green color and clean serrated margins.",
            "Healthy white flowers with bright yellow centers and plump developing berries."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Strawberry Foliage (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply vermicompost and neem cake at bed preparation."],
            "organicHi": ["क्यारी बनाते समय वर्मीकम्पोस्ट और नीम खली मिलाएं।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी रासायनिक उपचार की जरूरत नहीं है।"],
            "prevention": ["Mulch with straw or black plastic."],
            "preventionHi": ["पुआल अथवा काली प्लास्टिक से मल्चिंग करें।"],
            "irrigation": ["Drip irrigation maintaining moist but not waterlogged root zone."],
            "irrigationHi": ["ड्रिप सिंचाई से मिट्टी में संतुलित नमी बनाए रखें।"]
        },
        "keywords": ["strawberry", "healthy", "clean", "berries"]
    },

    # ==========================================
    # VEGETABLES: BRINJAL / EGGPLANT (Solanum melongena)
    # ==========================================
    {
        "id": "brinjal_little_leaf",
        "crop": "Brinjal (Eggplant)",
        "cropHi": "बैंगन",
        "category": "vegetables",
        "scientificName": "Solanum melongena",
        "diseaseName": "Brinjal - Little Leaf Disease",
        "diseaseNameHi": "बैंगन - छोटी पत्ती रोग (Little Leaf)",
        "pathogen": "Phytoplasma (Candidatus Phytoplasma asteris)",
        "pathogenType": "Phytoplasma Vector-Borne Pathogen (Hishimonus phycitis leafhopper)",
        "pathogenTypeHi": "फाइटोप्लाज्मा (पत्ती फुदका कीट द्वारा प्रसारित)",
        "confidence": 95.5,
        "severity": "severe",
        "spreadRisk": "Critical - complete cessation of fruiting; leaves become miniature bushy rosette",
        "spreadRiskHi": "अत्यधिक गंभीर (पौधा झाड़ी जैसा हो जाता है और फल नहीं लगते)",
        "optimalConditions": "26°C - 33°C favoring leafhopper vector reproduction",
        "optimalConditionsHi": "26°C - 33°C तापमान और फुदका कीट की सक्रियता",
        "imageUrl": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Extreme reduction in leaf size; petioles shorten and leaves form dense clusters/rosettes.",
            "Phyllody of floral parts (flowers turn into green leafy structures, sterile).",
            "Plant becomes completely stunted and bushy with no fruit formation."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 45.0, "h": 45.0, "label": "Little Leaf Rosette Cluster (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Roughing: Uproot and burn all infected bushy plants immediately upon detection.",
                "Spray Neem Seed Kernel Extract (NSKE 5%) or 3000ppm Neem Oil (3ml/L) to deter leafhoppers."
            ],
            "organicHi": [
                "संक्रमित झाड़ीनुमा पौधों को तुरंत उखाड़कर जला दें।",
                "नीम बीज का अर्क (NSKE 5%) अथवा नीम तेल (3 मिली/लीटर) स्प्रे करें।"
            ],
            "chemical": [
                "Control Leafhopper Vector: Dimethoate 30% EC @ 1.7ml/L or Imidacloprid 17.8% SL @ 0.5ml/L.",
                "Tetracycline Hydrochloride 500ppm (0.5g/L) foliar spray to suppress phytoplasma progression."
            ],
            "chemicalHi": [
                "कीट नियंत्रण: इमिडाक्लोप्रिड 17.8% SL (0.5 मिली/लीटर) अथवा डाइमेथोएट का छिड़काव करें।",
                "टेट्रासाइक्लिन (0.5 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Erect yellow sticky traps (15-20 traps/hectare) to trap jassid/leafhopper vectors.",
                "Dip seedlings in tetracycline solution (500ppm) for 15 minutes before transplanting."
            ],
            "preventionHi": [
                "खेत में पीले चिपचिपे कार्ड (15-20 प्रति हेक्टेयर) लगाएं।",
                "रोपाई से पहले पौध की जड़ों को दवा घोल में 15 मिनट डुबोएं।"
            ],
            "irrigation": [
                "Drip fertigation with balanced nitrogen; excess succulent growth attracts leafhoppers."
            ],
            "irrigationHi": [
                "संतुलित ड्रिप सिंचाई रखें; अत्यधिक यूरिया न दें जिससे कीट आकर्षित न हों।"
            ]
        },
        "keywords": ["brinjal", "baingan", "eggplant", "little leaf", "phytoplasma", "leafhopper"]
    },
    {
        "id": "brinjal_healthy",
        "crop": "Brinjal (Eggplant)",
        "cropHi": "बैंगन",
        "category": "vegetables",
        "scientificName": "Solanum melongena",
        "diseaseName": "Brinjal - Healthy Plant & Foliage",
        "diseaseNameHi": "बैंगन - रोगमुक्त स्वस्थ पौधा",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.0,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "21°C - 30°C warm sunny climate",
        "optimalConditionsHi": "21°C - 30°C धूपदार अनुकूल मौसम",
        "imageUrl": "https://images.unsplash.com/photo-1590165482129-1b8b27698780?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Broad, lobed green leaves with fine star-shaped trichome hairs and robust stems.",
            "Vibrant purple flowers setting plump glossy eggplants."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Brinjal Foliage (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply compost enriched with Trichoderma harzianum at planting."],
            "organicHi": ["ट्राइकोडर्मा मिश्रित कम्पोस्ट खाद रोपाई के समय दें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Intercrop with marigold or coriander to repel pests."],
            "preventionHi": ["गेंदे के फूल की सह-फसली खेती करें ताकि कीट दूर रहें।"],
            "irrigation": ["Regular drip irrigation ensuring even soil moisture."],
            "irrigationHi": ["नियमित ड्रिप सिंचाई से समान नमी बनाए रखें।"]
        },
        "keywords": ["brinjal", "baingan", "eggplant", "healthy", "clean"]
    },

    # ==========================================
    # VEGETABLES: ONION & GARLIC (Allium cepa)
    # ==========================================
    {
        "id": "onion_purple_blotch",
        "crop": "Onion & Garlic",
        "cropHi": "प्याज व लहसुन",
        "category": "vegetables",
        "scientificName": "Allium cepa",
        "diseaseName": "Onion - Purple Blotch",
        "diseaseNameHi": "प्याज - बैंगनी धब्बा रोग (Purple Blotch)",
        "pathogen": "Alternaria porri (Ellis) Cif.",
        "pathogenType": "Fungal Pathogen (Pleosporaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 95.0,
        "severity": "severe",
        "spreadRisk": "High in humid warm spells, causes neck rot in storage and bulb yield collapse",
        "spreadRiskHi": "उच्च फैलाव (कंद सड़न और पैदावार में 40% तक गिरावट)",
        "optimalConditions": "22°C - 30°C with prolonged leaf wetness (>90% RH) and thrips feeding injury",
        "optimalConditionsHi": "22°C - 30°C तापमान और 90% से अधिक आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1508747703725-719777637510?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Small water-soaked sunken lesions on leaves, rapidly developing distinctive purplish centers.",
            "Yellow halo encircling purple lesions, which girdle the cylindrical hollow tubular leaf.",
            "Leaves snap over and dry up prematurely from tips downwards."
        ],
        "boundingBoxes": [
            {"x": 30.0, "y": 25.0, "w": 35.0, "h": 40.0, "label": "Purple Blotch Girdling Lesion (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Seedling Dip: Dip root zone in Trichoderma viride (10g/L) for 30 minutes before transplanting.",
                "Foliar bio-wash: Spray Bacillus subtilis (5ml/L) with sticker (Sandovit 0.5ml/L) at first symptom."
            ],
            "organicHi": [
                "ट्राइकोडर्मा विरिडी (10 ग्राम/लीटर) के घोल में 30 मिनट पौध की जड़ें डुबोएं।",
                "बैसिलस सबटिलिस (5 मिली/लीटर) स्टीकर के साथ मिलाकर पत्तियों पर छिड़कें।"
            ],
            "chemical": [
                "Curative Spray: Mancozeb 75% WP @ 2.5g/L + sticker or Chlorothalonil 75% WP @ 2.0g/L.",
                "Systemic: Tebuconazole 25.9% EC @ 1.0ml/L or Difenoconazole 25% EC @ 1.0ml/L."
            ],
            "chemicalHi": [
                "कवकनाशी: मैंकोजेब 75% WP (2.5 ग्राम/लीटर) स्टीकर के साथ मिलाकर स्प्रे करें।",
                "प्रणालीगत उपचार: टेबुकोनाज़ोल (1 मिली/लीटर) अथवा डिफेनोकोनाज़ोल का छिड़काव करें।"
            ],
            "prevention": [
                "Control Onion Thrips (Thrips tabaci) strictly using blue sticky traps and Fipronil @ 1.5ml/L.",
                "Maintain 3-year crop rotation excluding all Allium crops."
            ],
            "preventionHi": [
                "थ्रिप्स कीट का नियंत्रण करें क्योंकि घावों से ही फफूंद प्रवेश करती है।",
                "कम से कम 3 साल तक खेत में प्याज-लहसुन का चक्रीकरण न करें।"
            ],
            "irrigation": [
                "Cease irrigation 15 days prior to harvest to enable neck closure and prevent storage rotting."
            ],
            "irrigationHi": [
                "खुदाई से 15 दिन पहले सिंचाई पूरी तरह बंद कर दें ताकि गर्दन सूख जाए।"
            ]
        },
        "keywords": ["onion", "pyaz", "garlic", "lahsun", "purple blotch", "alternaria porri"]
    },
    {
        "id": "onion_healthy",
        "crop": "Onion & Garlic",
        "cropHi": "प्याज व लहसुन",
        "category": "vegetables",
        "scientificName": "Allium cepa",
        "diseaseName": "Onion - Healthy Specimen & Clean Foliage",
        "diseaseNameHi": "प्याज - रोगमुक्त स्वस्थ फसल",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.5,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "18°C - 26°C with good solar exposure and light soil",
        "optimalConditionsHi": "18°C - 26°C खिली धूप और भुरभुरी मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1518977956812-cd3dbadaaf31?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Erect cylindrical bluish-green tubular leaves with intact waxy bloom.",
            "Tight healthy neck and uniform bulb enlargement."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Onion Foliage (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply neem cake and mycorrhiza bio-fertilizer."],
            "organicHi": ["नीम खली और माइकोराइजा जैव-उर्वरक का उपयोग करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Keep field weed-free during early growth."],
            "preventionHi": ["शुरुआती 45 दिनों तक खेत को खरपतवार मुक्त रखें।"],
            "irrigation": ["Light frequent irrigations avoiding pooling."],
            "irrigationHi": ["हल्की और नियमित सिंचाई करें; पानी रुकने न दें।"]
        },
        "keywords": ["onion", "pyaz", "garlic", "healthy", "clean"]
    },

    # ==========================================
    # CASH CROPS / FOLIAGE: COTTON (Gossypium hirsutum)
    # ==========================================
    {
        "id": "cotton_leaf_curl",
        "crop": "Cotton",
        "cropHi": "कपास",
        "category": "leaves",
        "scientificName": "Gossypium hirsutum",
        "diseaseName": "Cotton - Leaf Curl Virus (CLCuV)",
        "diseaseNameHi": "कपास - पर्ण कुंचन वायरस (Cotton Leaf Curl Virus)",
        "pathogen": "Cotton Leaf Curl Begomovirus (CLCuV)",
        "pathogenType": "Viral Pathogen (transmitted by Bemisia tabaci whiteflies)",
        "pathogenTypeHi": "विषाणु (सफेद मक्खी द्वारा प्रसारित)",
        "confidence": 96.5,
        "severity": "critical",
        "spreadRisk": "Critical - causes complete squaring abortion and up to 80% boll loss",
        "spreadRiskHi": "अत्यधिक गंभीर (80% तक कपास की पैदावार नष्ट हो सकती है)",
        "optimalConditions": "30°C - 40°C with dry sunny weather triggering massive whitefly proliferation",
        "optimalConditionsHi": "30°C - 40°C गर्म मौसम में सफेद मक्खी का भारी प्रकोप",
        "imageUrl": "https://images.unsplash.com/photo-1606041008023-472dfb5e530f?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Upward or downward cupping and curling of leaf margins.",
            "Thickening of veins with characteristic small leaf-like outgrowths (enations) under leaves.",
            "Severe stunting of plants and dropping of floral squares and young bolls."
        ],
        "boundingBoxes": [
            {"x": 22.0, "y": 20.0, "w": 50.0, "h": 50.0, "label": "Leaf Curl Cupping & Enation (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Erect Yellow Sticky Traps @ 25 traps/hectare across cotton borders.",
                "Spray 5% NSKE (Neem Seed Kernel Extract) or 10,000ppm Neem Oil @ 2.5ml/L at nymph stage."
            ],
            "organicHi": [
                "खेत की सीमाओं पर 25 पीले चिपचिपे ट्रैप प्रति हेक्टेयर लगाएं।",
                "नीम का काढ़ा (NSKE 5%) या नीम तेल (2.5 मिली/लीटर) शाम को छिड़कें।"
            ],
            "chemical": [
                "Whitefly Vector Control: Afidopyropen 50g/L @ 2.0ml/L or Pyriproxyfen 10% EC @ 2.0ml/L.",
                "Diafenthiuron 50% WP @ 1.2g/L or Dinotefuran 20% SG @ 0.5g/L."
            ],
            "chemicalHi": [
                "सफेद मक्खी नियंत्रण: एफिडोपाइरोपेन (2 मिली/लीटर) अथवा पाइरीप्रॉक्सीफेन का छिड़काव करें।",
                "डायफेनथियुरॉन 50% WP (1.2 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Sow only certified CLCuV-resistant or tolerant Bt cotton hybrids.",
                "Eradicate weed hosts like Kanghi (Abutilon indicum) and Peeli Buti from bunds."
            ],
            "preventionHi": [
                "केवल रोग प्रतिरोधी कपास हाइब्रिड बीजों की ही बुवाई करें।",
                "खेत की मेड़ों से कंघी व पीली बूटी जैसे खरपतवार उखाड़कर नष्ट करें।"
            ],
            "irrigation": [
                "Adopt alternate furrow irrigation or drip to maintain moderate vegetative canopy."
            ],
            "irrigationHi": [
                "एक छोड़कर एक नाली सिंचाई या ड्रिप अपनाएं ताकि पौधा बहुत रसीला न हो।"
            ]
        },
        "keywords": ["cotton", "kapas", "leaf curl", "clcuv", "whitefly", "enation"]
    },
    {
        "id": "cotton_healthy",
        "crop": "Cotton",
        "cropHi": "कपास",
        "category": "leaves",
        "scientificName": "Gossypium hirsutum",
        "diseaseName": "Cotton - Healthy Specimen & Vigorous Bolls",
        "diseaseNameHi": "कपास - रोगमुक्त स्वस्थ पौधा",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.5,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Warm sunny days with deep black cotton soils",
        "optimalConditionsHi": "गर्म धूपदार मौसम और काली कपासी मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1594489428504-5c0c480a15fd?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Palmate 3-5 lobed flat vibrant green leaves free of curling.",
            "Healthy squaring and heavy setting of large bolls."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Cotton Canopy (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Spray 2% DAP + 1% Potassium chloride at flowering and boll setting."],
            "organicHi": ["फूल व टिंडा बनते समय 2% डीएपी और पोटेशियम क्लोराइड का स्प्रे करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Maintain weed-free field and balanced fertilization."],
            "preventionHi": ["संतुलित खाद दें और मेड़ों को साफ रखें।"],
            "irrigation": ["Critical irrigation at flowering and boll development stages."],
            "irrigationHi": ["फूल खिलते समय और टिंडा बनते समय पानी की कमी न होने दें।"]
        },
        "keywords": ["cotton", "kapas", "healthy", "boll", "clean"]
    },

    # ==========================================
    # FRUITS: MANGO (Powdery Mildew)
    # ==========================================
    {
        "id": "mango_powdery_mildew",
        "crop": "Mango",
        "cropHi": "आम",
        "category": "fruits",
        "scientificName": "Mangifera indica",
        "diseaseName": "Mango - Powdery Mildew",
        "diseaseNameHi": "आम - चूर्णी फफूंद (Powdery Mildew)",
        "pathogen": "Oidium mangiferae Berthet",
        "pathogenType": "Fungal Pathogen (Erysiphaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 95.5,
        "severity": "severe",
        "spreadRisk": "Critical during flowering flushes (can cause 70-80% fruit drop)",
        "spreadRiskHi": "बौर खिलते समय 70-80% तक फल गिरने का भारी खतरा",
        "optimalConditions": "22°C - 30°C with dry sunny days following humid foggy mornings",
        "optimalConditionsHi": "22°C - 30°C तापमान, सुबह कोहरा और दोपहर खिली धूप",
        "imageUrl": "https://images.unsplash.com/photo-1553279768-865429fa0078?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "White powdery superficial fungal mycelium coating inflorescence panicles and young leaves.",
            "Infected floral buds fail to open and drop prematurely, leaving bare panicle axes.",
            "Young developing pea-sized fruits turn dark brown, crack, and shed heavily."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 20.0, "w": 40.0, "h": 35.0, "label": "Powdery Mildew Mycelium (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Spray Wettable Sulfur 80% WP @ 3.0g/L at panicle emergence.",
                "Apply Ampelomyces quisqualis bio-parasitic fungus wash (5g/L)."
            ],
            "organicHi": [
                "घुलनशील गंधक (3 ग्राम/लीटर) का बौर निकलने पर छिड़काव करें।",
                "एम्पेलोमाइसेस क्विसक्वैलिस जैविक घोल का छिड़काव करें।"
            ],
            "chemical": [
                "Hexaconazole 5% EC @ 1.0ml/L or Dinocap 48% EC @ 1.0ml/L at full bloom.",
                "Azoxystrobin 23% SC @ 1.0ml/L for systemic eradicant control."
            ],
            "chemicalHi": [
                "हेक्साकोनाज़ोल 5% EC (1 मिली/लीटर) का बौर खिलने पर छिड़काव करें।",
                "एज़ोक्सीस्ट्रोबिन 23% SC (1 मिली/लीटर) का व्यवस्थित छिड़काव करें।"
            ],
            "prevention": [
                "Prune malformed branches and dense inner canopy for sunlight penetration.",
                "Collect and burn infected shed flowers and dry twigs."
            ],
            "preventionHi": [
                "पेड़ की आंतरिक सघन शाखाओं की छंटाई करें ताकि धूप पहुंच सके।",
                "नीचे गिरे सूखे बौर को इकट्ठा करके जला दें।"
            ],
            "irrigation": [
                "Avoid overhead irrigation during flowering."
            ],
            "irrigationHi": [
                "बौर आने के समय फव्वारा सिंचाई न करें।"
            ]
        },
        "keywords": ["mango", "aam", "powdery mildew", "churna", "flower drop", "oidium"]
    },

    # ==========================================
    # FRUITS: PAPAYA (Carica papaya)
    # ==========================================
    {
        "id": "papaya_ringspot_virus",
        "crop": "Papaya",
        "cropHi": "पपीता",
        "category": "fruits",
        "scientificName": "Carica papaya",
        "diseaseName": "Papaya - Ringspot Virus (PRSV)",
        "diseaseNameHi": "पपीता - रिंगस्पॉट विषाणु रोग (PRSV)",
        "pathogen": "Papaya Ringspot Potyvirus (PRSV)",
        "pathogenType": "Viral Pathogen (Potyviridae)",
        "pathogenTypeHi": "विषाणु रोगकारक (पॉटीविरीडी)",
        "confidence": 96.5,
        "severity": "severe",
        "spreadRisk": "Critical - Transmitted non-persistently by aphids (Myzus persicae, Aphis gossypii)",
        "spreadRiskHi": "अत्यधिक गंभीर (माहू कीटों द्वारा तेज फैलाव, फलों पर छल्ले बनना)",
        "optimalConditions": "26°C - 32°C with high aphid vector activity and dry weather",
        "optimalConditionsHi": "26°C - 32°C तापमान और माहू कीटों का प्रकोप",
        "imageUrl": "https://images.unsplash.com/photo-1517282009859-f000ec3b26fe?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Yellow mosaic mottling and vein clearing on younger developing crown leaves.",
            "Severe leaf distortion, blistering, and shoe-stringing leaving only leaf veins.",
            "Concentric dark green water-soaked oily rings on fruit surfaces and oily streaks on petioles."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 25.0, "w": 45.0, "h": 40.0, "label": "PRSV Concentric Ring (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Spray Cold-Pressed Neem Oil (1500ppm) @ 3-5ml/L weekly to repel aphid vectors.",
                "Erect border barrier crops of Maize or Sorghum (3 rows) around papaya plantation."
            ],
            "organicHi": [
                "माहू कीटों को दूर रखने हेतु नीम तेल (3-5 मिली/लीटर) का साप्ताहिक छिड़काव करें।",
                "पपीते के खेत के चारों ओर मक्का या ज्वार की 3 कतारों की बाड़ लगाएं।"
            ],
            "chemical": [
                "Aphid Vector Control: Imidacloprid 17.8% SL @ 0.3ml/L or Thiamethoxam 25% WG @ 0.3g/L.",
                "Acetamiprid 20% SP @ 0.2g/L alternate spray to break vector resistance."
            ],
            "chemicalHi": [
                "माहू नियंत्रण: इमिडाक्लोप्रिड 17.8% SL (0.3 मिली/लीटर) का छिड़काव करें।",
                "एसिटामिप्रिड 20% SP (0.2 ग्राम/लीटर) का बदल-बदल कर छिड़काव करें।"
            ],
            "prevention": [
                "Rogue out and bury or burn infected plants immediately upon early symptom detection.",
                "Plant PRSV-tolerant papaya hybrids like Red Lady 786 or Pusa Nanha."
            ],
            "preventionHi": [
                "संक्रमित पौधों को देखते ही तुरंत उखाड़कर गहरे गड्ढे में दबाएं या जला दें।",
                "रेड लेडी 786 जैसी सहनशील किस्मों का चयन करें।"
            ],
            "irrigation": [
                "Adopt drip irrigation with plastic mulch to keep orchard free of weed hosts."
            ],
            "irrigationHi": [
                "ड्रिप सिंचाई और प्लास्टिक मल्चिंग अपनाएं ताकि खरपतवार न पनपें।"
            ]
        },
        "keywords": ["papaya", "papita", "ringspot", "prsv", "mosaic", "aphid", "shoestring"]
    },
    {
        "id": "papaya_anthracnose",
        "crop": "Papaya",
        "cropHi": "पपीता",
        "category": "fruits",
        "scientificName": "Carica papaya",
        "diseaseName": "Papaya - Anthracnose & Fruit Rot",
        "diseaseNameHi": "पपीता - एन्थ्रेक्नोज / फल सड़न रोग",
        "pathogen": "Colletotrichum gloeosporioides (Penz.)",
        "pathogenType": "Fungal Pathogen (Glomerellaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 95.0,
        "severity": "moderate",
        "spreadRisk": "High in warm humid weather and during fruit post-harvest storage",
        "spreadRiskHi": "गर्म आर्द्र मौसम और फल भंडारण में तेज फैलाव",
        "optimalConditions": "25°C - 30°C with prolonged rain and relative humidity >85%",
        "optimalConditionsHi": "25°C - 30°C तापमान और 85% से अधिक नमी",
        "imageUrl": "https://images.unsplash.com/photo-1517282009859-f000ec3b26fe?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Small round water-soaked circular sunken spots on developing and ripe fruits.",
            "Spots enlarge up to 5 cm with dark centers and salmon-pink gelatinous spore masses in moist air.",
            "Fruit flesh beneath lesions becomes soft, watery, and rapidly rots."
        ],
        "boundingBoxes": [
            {"x": 30.0, "y": 30.0, "w": 35.0, "h": 35.0, "label": "Sunken Anthracnose Lesion (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Foliar spray with Trichoderma harzianum (5g/L) during fruit development.",
                "Hot water treatment of harvested fruits at 48°C for 20 minutes."
            ],
            "organicHi": [
                "फल बनने के समय ट्राइकोडर्मा (5 ग्राम/लीटर) का स्प्रे करें।",
                "तुड़ाई के बाद फलों को 48°C गर्म पानी में 20 मिनट उपचारित करें।"
            ],
            "chemical": [
                "Copper Oxychloride 50% WP @ 2.5g/L or Mancozeb 75% WP @ 2.0g/L.",
                "Carbendazim 50% WP @ 1.0g/L or Azoxystrobin @ 1.0ml/L."
            ],
            "chemicalHi": [
                "कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) अथवा मैंकोजेब (2 ग्राम/लीटर) छिड़कें।",
                "कार्बेंडाजिम 50% WP (1 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Harvest fruits with pruning shears; avoid bruising fruit rind.",
                "Remove and bury infected mummified fruits from orchard floor."
            ],
            "preventionHi": [
                "फलों को चोट से बचाएं और सावधानी से तुड़ाई करें।",
                "खेत में गिरे सड़े फलों को इकट्ठा करके नष्ट करें।"
            ],
            "irrigation": [
                "Avoid splashing water on fruit bunches; use sub-canopy drip."
            ],
            "irrigationHi": [
                "फलों पर पानी के छींटे न पड़ने दें, ड्रिप सिंचाई ही अपनाएं।"
            ]
        },
        "keywords": ["papaya", "papita", "anthracnose", "fruit rot", "colletotrichum"]
    },
    {
        "id": "papaya_healthy",
        "crop": "Papaya",
        "cropHi": "पपीता",
        "category": "fruits",
        "scientificName": "Carica papaya",
        "diseaseName": "Papaya - Healthy Tree & Fruits",
        "diseaseNameHi": "पपीता - रोगमुक्त स्वस्थ वृक्ष व फल",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Warm tropical climate with rich well-drained loamy soil",
        "optimalConditionsHi": "उष्णकटिबंधीय धूप और उत्तम जल निकासी वाली मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1517282009859-f000ec3b26fe?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Dense crown of deeply lobed vibrant green leaves without chlorosis.",
            "Smooth unblemished dark green developing fruits clustered firmly around trunk.",
            "Erect sturdy pseudostem with clean petioles."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Papaya Canopy (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply 20kg well-rotted FYM and 250g neem cake per tree every 6 months."],
            "organicHi": ["प्रति पौधा 20 किलो गोबर की सड़ी खाद और 250 ग्राम नीम की खली दें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Maintain ring weeding and avoid water stagnation at tree collar."],
            "preventionHi": ["तने के पास पानी न रुकने दें और थाला साफ रखें।"],
            "irrigation": ["Regular drip irrigation avoiding root-collar flooding."],
            "irrigationHi": ["नियमित ड्रिप सिंचाई दें ताकि जड़ सड़न न हो।"]
        },
        "keywords": ["papaya", "papita", "healthy", "fruit", "clean"]
    },

    # ==========================================
    # FRUITS: GUAVA (Psidium guajava)
    # ==========================================
    {
        "id": "guava_wilt",
        "crop": "Guava",
        "cropHi": "अमरूद",
        "category": "fruits",
        "scientificName": "Psidium guajava",
        "diseaseName": "Guava - Wilt Disease (Root & Vascular Wilt)",
        "diseaseNameHi": "अमरूद - उकठा रोग (Guava Wilt)",
        "pathogen": "Fusarium oxysporum f. sp. psidii / F. solani",
        "pathogenType": "Fungal Pathogen (Nectriaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 95.8,
        "severity": "severe",
        "spreadRisk": "Critical soil-borne pathogen, causes total tree collapse within 15-30 days",
        "spreadRiskHi": "अत्यधिक गंभीर (मिट्टी जनित रोग, 15-30 दिन में पूरा पेड़ सूख जाता है)",
        "optimalConditions": "23°C - 32°C with high soil pH >7.5, water stagnation, and root nematodes",
        "optimalConditionsHi": "23°C - 32°C तापमान, क्षारीय मिट्टी और जलभराव",
        "imageUrl": "https://images.unsplash.com/photo-1536511132770-e5058c7e8c46?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Yellowing and light curl of leaves on single twigs or one side of the tree canopy.",
            "Foliage withers, turns brown, and clings dried to dead branches.",
            "Dark brown vascular discoloration inside root xylem and bark splitting near collar."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 50.0, "h": 50.0, "label": "Vascular Wilt Discoloration (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Soil drench with Trichoderma harzianum @ 25g/tree mixed in 5kg neem cake.",
                "Apply Aspergillus niger strain AN-27 bio-inoculant around root zone."
            ],
            "organicHi": [
                "ट्राइकोडर्मा (25 ग्राम/पेड़) को 5 किलो नीम खली में मिलाकर जड़ों में डालें।",
                "जड़ों के आसपास एस्परजिलस नाइजर जैव-टीके का प्रयोग करें।"
            ],
            "chemical": [
                "Root Zone Drench: Carbendazim 50% WP @ 2.0g/L (5-10 liters per tree) twice a year.",
                "Propiconazole 25% EC @ 1.5ml/L trunk injection or basin drenching."
            ],
            "chemicalHi": [
                "कार्बेंडाजिम 50% WP (2 ग्राम/लीटर) के घोल से थाले को अच्छी तरह तर करें।",
                "प्रोपिकोनाज़ोल (1.5 मिली/लीटर) का थाले में ड्रेन्चिंग करें।"
            ],
            "prevention": [
                "Plant wilt-resistant rootstocks like Psidium cattleianum (Strawberry guava).",
                "Avoid deep inter-cultivation that damages root system and admits fungus."
            ],
            "preventionHi": [
                "उकठा प्रतिरोधी रूटस्टॉक पर ग्राफ्टेड पौधे ही लगाएं।",
                "गहरी जुताई से बचें ताकि अमरूद की जड़ें न कटें।"
            ],
            "irrigation": [
                "Strictly avoid waterlogging; create drainage trenches around orchard perimeter."
            ],
            "irrigationHi": [
                "बगीचे में पानी बिल्कुल न ठहरने दें, जल निकासी नाली बनाएं।"
            ]
        },
        "keywords": ["guava", "amrood", "wilt", "fusarium", "uktha", "drying", "root rot"]
    },
    {
        "id": "guava_anthracnose",
        "crop": "Guava",
        "cropHi": "अमरूद",
        "category": "fruits",
        "scientificName": "Psidium guajava",
        "diseaseName": "Guava - Anthracnose & Dieback",
        "diseaseNameHi": "अमरूद - एन्थ्रेक्नोज व डाइबैक रोग",
        "pathogen": "Colletotrichum gloeosporioides (Penz.)",
        "pathogenType": "Fungal Pathogen (Glomerellaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 94.5,
        "severity": "moderate",
        "spreadRisk": "Moderate to high during rainy monsoon season and high relative humidity",
        "spreadRiskHi": "बरसात के मौसम में तेज फैलाव",
        "optimalConditions": "25°C - 30°C with continuous damp weather and rain splash",
        "optimalConditionsHi": "25°C - 30°C तापमान और लगातार बारिश",
        "imageUrl": "https://images.unsplash.com/photo-1536511132770-e5058c7e8c46?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Dieback of tender branches from top downward with dry withered twigs.",
            "Dark pin-head necrotic spots on leaves and young green fruits.",
            "Corky, raised brown cankers on mature fruit skin with sunken center."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 40.0, "h": 35.0, "label": "Fruit Canker Lesion (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Spray 1% Bordeaux mixture before monsoon and after harvest pruning.",
                "Pseudomonas fluorescens (5g/L) foliar spray on fruit clusters."
            ],
            "organicHi": [
                "बरसात से पहले और कटाई के बाद 1% बोर्डो मिश्रण का छिड़काव करें।",
                "स्यूडोमोनास फ्लोरेसेन्स (5 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "chemical": [
                "Copper Oxychloride 50% WP @ 2.5g/L or Mancozeb 75% WP @ 2.0g/L.",
                "Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L."
            ],
            "chemicalHi": [
                "कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) अथवा मैंकोजेब का छिड़काव करें।",
                "एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर) का स्प्रे करें।"
            ],
            "prevention": [
                "Prune dead twigs 5 cm below infected point and paste cut surfaces with Bordeaux paste.",
                "Collect and burn mummified fruits and dried branches."
            ],
            "preventionHi": [
                "सूखी टहनियों को काटकर उन पर बोर्डो पेस्ट लगाएं।",
                "खेत से सड़े-सूखे फलों को हटाकर नष्ट करें।"
            ],
            "irrigation": [
                "Regulate irrigation; avoid micro-sprinklers inside tree foliage."
            ],
            "irrigationHi": [
                "पेड़ की पत्तियों पर पानी छिड़कने वाले फव्वारों से बचें।"
            ]
        },
        "keywords": ["guava", "amrood", "anthracnose", "dieback", "canker", "cork"]
    },
    {
        "id": "guava_healthy",
        "crop": "Guava",
        "cropHi": "अमरूद",
        "category": "fruits",
        "scientificName": "Psidium guajava",
        "diseaseName": "Guava - Healthy Tree & Fruit",
        "diseaseNameHi": "अमरूद - रोगमुक्त स्वस्थ वृक्ष व फल",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Sunny sub-tropical conditions with well-aerated loam",
        "optimalConditionsHi": "धूपदार उपोष्णकटिबंधीय मौसम व दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1536511132770-e5058c7e8c46?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Glossy dark green oblong opposite leaves with prominent lateral veins.",
            "Smooth light green to yellow unblemished developing fruits.",
            "Clean mottled copper-brown peeling bark."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Guava Canopy (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply 25kg FYM and 200g vermicompost per mature tree."],
            "organicHi": ["प्रति वयस्क पेड़ 25 किलो गोबर खाद और केंचुआ खाद दें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Annual regulatory pruning after rainy season harvest."],
            "preventionHi": ["बरसात के बाद हल्की छंटाई करें ताकि नई शाखाएं निकलें।"],
            "irrigation": ["Basin irrigation at 10-15 day intervals in winter and 7-8 days in summer."],
            "irrigationHi": ["सर्दियों में 10-15 दिन और गर्मियों में 7-8 दिन पर पानी दें।"]
        },
        "keywords": ["guava", "amrood", "healthy", "fruit", "clean"]
    },

    # ==========================================
    # FRUITS: POMEGRANATE (Punica granatum)
    # ==========================================
    {
        "id": "pomegranate_bacterial_blight",
        "crop": "Pomegranate",
        "cropHi": "अनार",
        "category": "fruits",
        "scientificName": "Punica granatum",
        "diseaseName": "Pomegranate - Bacterial Blight (Telya Disease)",
        "diseaseNameHi": "अनार - जीवाणु झुलसा / तेल्या रोग (Telya Disease)",
        "pathogen": "Xanthomonas axonopodis pv. punicae",
        "pathogenType": "Bacterial Pathogen (Xanthomonadaceae)",
        "pathogenTypeHi": "जीवाणु रोगकारक (जैंथोमोनास)",
        "confidence": 96.8,
        "severity": "severe",
        "spreadRisk": "Devastating - Causing up to 90% economic crop loss in Western/Central India",
        "spreadRiskHi": "अत्यधिक विनाशकारी (महाराष्ट्र व राजस्थान में 90% तक फसल नुकसान)",
        "optimalConditions": "25°C - 35°C with intermittent rain showers, high humidity >80%, and wind splash",
        "optimalConditionsHi": "25°C - 35°C तापमान, रुक-रुक कर बारिश और 80% से अधिक आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Water-soaked dark lesions on leaf blades surrounded by chlorotic yellow halos.",
            "Dark oily brown to black raised circular cankers on fruit rind cracking in 'L' or 'Y' patterns (Telya symptom).",
            "Cankers on branches leading to girdling, dieback, and branch splitting."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 40.0, "h": 40.0, "label": "Telya Oily Spot Canker (97% Conf)", "confidence": 97.0}
        ],
        "remedies": {
            "organic": [
                "Bacteriophage or Bacillus subtilis bio-agent foliar wash (5ml/L) before monsoon.",
                "Apply 1% Bordeaux mixture strictly immediately after pruning."
            ],
            "organicHi": [
                "बैसिलस सबटिलिस (5 मिली/लीटर) का बारिश से पहले छिड़काव करें।",
                "छंटाई के तुरंत बाद 1% बोर्डो मिश्रण का स्प्रे करें।"
            ],
            "chemical": [
                "Streptocycline 90:10 @ 0.5g/L + Copper Oxychloride 50% WP @ 2.5g/L spray.",
                "2-Bromo-2-nitropropane-1,3-diol (Bronopol) @ 0.5g/L + Copper Hydroxide @ 2.0g/L."
            ],
            "chemicalHi": [
                "स्ट्रेप्टोसाइक्लिन (0.5 ग्राम/लीटर) + कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) का छिड़काव करें।",
                "ब्रोनोपोल (0.5 ग्राम/लीटर) और कॉपर हाइड्रॉक्साइड का स्प्रे करें।"
            ],
            "prevention": [
                "Follow strict 'Harda' orchard sanitation: paste all pruning cuts with Copper paste.",
                "Defoliate infected orchard using Ethrel before resting period to break bacterial cycle."
            ],
            "preventionHi": [
                "छंटाई के सभी कटे हिस्सों पर कॉपर पेस्ट लगाएं।",
                "इथ्रेल से पत्तियां गिराकर जीवाणु चक्र को तोड़ें।"
            ],
            "irrigation": [
                "Adopt sub-surface drip irrigation; strictly prohibit flood or sprinkler irrigation."
            ],
            "irrigationHi": [
                "केवल ड्रिप सिंचाई अपनाएं; फव्वारा सिंचाई बिल्कुल न करें।"
            ]
        },
        "keywords": ["pomegranate", "anar", "telya", "bacterial blight", "xanthomonas", "oily spot", "cracking"]
    },
    {
        "id": "pomegranate_anthracnose",
        "crop": "Pomegranate",
        "cropHi": "अनार",
        "category": "fruits",
        "scientificName": "Punica granatum",
        "diseaseName": "Pomegranate - Anthracnose Fruit Spot",
        "diseaseNameHi": "अनार - एन्थ्रेक्नोज / फल धब्बा रोग",
        "pathogen": "Colletotrichum gloeosporioides",
        "pathogenType": "Fungal Pathogen (Glomerellaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 95.0,
        "severity": "moderate",
        "spreadRisk": "High foliar and fruit damage in warm humid rainy periods",
        "spreadRiskHi": "बरसात और नमी में तेज फैलाव",
        "optimalConditions": "24°C - 30°C with high relative humidity (>85%)",
        "optimalConditionsHi": "24°C - 30°C तापमान और 85% से अधिक आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Small circular dark reddish-brown to black spots on fruit rind and leaf margins.",
            "Spots coalesce into irregular necrotic patches causing fruit rind cracking and seed rotting.",
            "Yellowing and premature defoliation of infected leaves."
        ],
        "boundingBoxes": [
            {"x": 30.0, "y": 25.0, "w": 35.0, "h": 35.0, "label": "Anthracnose Fruit Spot (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Spray 1% Bordeaux mixture at 15-day intervals during monsoon flush.",
                "Apply Trichoderma viride (10g/L) bio-agent."
            ],
            "organicHi": [
                "बरसात के समय 1% बोर्डो मिश्रण का 15 दिन के अंतराल पर छिड़काव करें।",
                "ट्राइकोडर्मा विरिडी (10 ग्राम/लीटर) का स्प्रे करें।"
            ],
            "chemical": [
                "Difenoconazole 25% EC @ 1.0ml/L or Propiconazole @ 1.0ml/L.",
                "Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L."
            ],
            "chemicalHi": [
                "डिफेनोकोनाज़ोल (1 मिली/लीटर) अथवा प्रोपिकोनाज़ोल का छिड़काव करें।",
                "एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर) का स्प्रे करें।"
            ],
            "prevention": [
                "Bagging: Cover developing pomegranate fruits with butter paper bags to block fungal spores.",
                "Remove and burn mummified fruits and pruned infected twigs."
            ],
            "preventionHi": [
                "फलों पर बटर पेपर बैग लगाएं ताकि फफूंद के बीजाणु न पहुंचें।",
                "पेड़ पर लटके सूखे सड़े फलों को हटाकर नष्ट करें।"
            ],
            "irrigation": [
                "Maintain uniform moisture; avoid sudden flood watering that cracks fruit."
            ],
            "irrigationHi": [
                "समान नमी रखें ताकि फल न चटकें।"
            ]
        },
        "keywords": ["pomegranate", "anar", "anthracnose", "fruit spot", "colletotrichum"]
    },
    {
        "id": "pomegranate_healthy",
        "crop": "Pomegranate",
        "cropHi": "अनार",
        "category": "fruits",
        "scientificName": "Punica granatum",
        "diseaseName": "Pomegranate - Healthy Tree & Ruby Fruits",
        "diseaseNameHi": "अनार - रोगमुक्त स्वस्थ वृक्ष व चमकदार फल",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Semi-arid climate with warm dry summers and cool winters",
        "optimalConditionsHi": "शुष्क गर्म गर्मी और हल्की सर्दी",
        "imageUrl": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Glossy small narrow lanceolate vibrant green leaves with reddish young twigs.",
            "Flawless glossy ruby-red to pink unblemished developing fruits.",
            "Robust calyx and intact rind without cracking or spots."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Pomegranate Canopy (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply 20kg FYM + 2kg vermicompost + 50g VAM mycorrhiza per plant."],
            "organicHi": ["प्रति पौधा 20 किलो सड़ी गोबर खाद और माइकोराइज़ा दें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Prune water sprouts and thin fruit clusters to 1 fruit per node."],
            "preventionHi": ["अनावश्यक टहनियां हटाएं और प्रति गांठ 1 ही फल रखें।"],
            "irrigation": ["Regulated drip irrigation scheduled during fruit swelling stage."],
            "irrigationHi": ["फल बढ़ते समय नियमित टपक सिंचाई दें।"]
        },
        "keywords": ["pomegranate", "anar", "healthy", "fruit", "clean"]
    },

    # ==========================================
    # VEGETABLES: BHINDI / OKRA (Abelmoschus esculentus)
    # ==========================================
    {
        "id": "okra_yellow_vein_mosaic",
        "crop": "Bhindi (Okra)",
        "cropHi": "भिंडी",
        "category": "vegetables",
        "scientificName": "Abelmoschus esculentus",
        "diseaseName": "Bhindi (Okra) - Yellow Vein Mosaic Virus (YVMV)",
        "diseaseNameHi": "भिंडी - पीला शिरा मोज़ेक रोग (YVMV)",
        "pathogen": "Bhendi Yellow Vein Mosaic Begomovirus (BYVMV)",
        "pathogenType": "Viral Pathogen (Geminiviridae)",
        "pathogenTypeHi": "विषाणु रोगकारक (जेमिनिविरीडी)",
        "confidence": 97.2,
        "severity": "severe",
        "spreadRisk": "Critical - Transmitted by Whitefly (Bemisia tabaci); causes up to 90% yield loss",
        "spreadRiskHi": "अत्यधिक गंभीर (सफेद मक्खी द्वारा फैलाव, 90% तक फसल बर्बाद)",
        "optimalConditions": "28°C - 36°C with dry warm weather and heavy whitefly vector infestation",
        "optimalConditionsHi": "28°C - 36°C तापमान और सफेद मक्खी का भारी प्रकोप",
        "imageUrl": "https://images.unsplash.com/photo-1597362925123-77861d3fbac7?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Clear network of bright yellow veins contrasting sharply with green leaf tissue.",
            "Leaves turn completely chlorotic yellow, become thick, brittle and reduced in size.",
            "Pods become small, yellow-white, fibrous, malformed, and unmarketable."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 45.0, "label": "Yellow Vein Network (97% Conf)", "confidence": 97.0}
        ],
        "remedies": {
            "organic": [
                "Install 20-25 Yellow Sticky Traps per hectare to capture whitefly vectors.",
                "Spray Neem Seed Kernel Extract (NSKE 5%) or Neem Oil (1500ppm) @ 3-5ml/L at 7-day intervals."
            ],
            "organicHi": [
                "सफेद मक्खी पकड़ने के लिए खेत में 20-25 पीले चिपचिपे ट्रैप प्रति हेक्टेयर लगाएं।",
                "नीम का काढ़ा (NSKE 5%) अथवा नीम तेल (3-5 मिली/लीटर) का नियमित छिड़काव करें।"
            ],
            "chemical": [
                "Whitefly Control: Thiamethoxam 25% WG @ 0.3g/L or Acetamiprid 20% SP @ 0.3g/L.",
                "Pyriproxyfen 10% EC @ 2.0ml/L or Diafenthiuron 50% WP @ 1.2g/L."
            ],
            "chemicalHi": [
                "सफेद मक्खी रोकथाम: थायमेथॉक्सम 25% WG (0.3 ग्राम/लीटर) अथवा एसिटामिप्रिड का छिड़काव करें।",
                "पाइरीप्रॉक्सीफेन (2 मिली/लीटर) अथवा डायफेनथियुरॉन (1.2 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Sow certified YVMV-tolerant hybrids like Parbhani Kranti, Arka Anamika, or Kashi Kranti.",
                "Rogue out and destroy infected plants at early stage before vector spreads."
            ],
            "preventionHi": [
                "पीला मोज़ेक प्रतिरोधी किस्में (अर्का अनामिका, परभणी क्रांति, काशी क्रांति) ही लगाएं।",
                "संक्रमित पौधों को प्रारंभिक अवस्था में ही उखाड़कर नष्ट करें।"
            ],
            "irrigation": [
                "Drip fertigation to maintain balanced vegetative growth without over-succulence."
            ],
            "irrigationHi": [
                "ड्रिप सिंचाई अपनाएं ताकि पौधा अधिक रसीला न बने।"
            ]
        },
        "keywords": ["okra", "bhindi", "yellow vein", "yvmv", "whitefly", "mosaic", "chlorosis"]
    },
    {
        "id": "okra_powdery_mildew",
        "crop": "Bhindi (Okra)",
        "cropHi": "भिंडी",
        "category": "vegetables",
        "scientificName": "Abelmoschus esculentus",
        "diseaseName": "Bhindi (Okra) - Powdery Mildew",
        "diseaseNameHi": "भिंडी - चूर्णी फफूंद रोग (Powdery Mildew)",
        "pathogen": "Erysiphe cichoracearum DC.",
        "pathogenType": "Fungal Pathogen (Erysiphaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 95.0,
        "severity": "moderate",
        "spreadRisk": "High in cool dry season with low humidity",
        "spreadRiskHi": "सूखे और हल्के ठंडे मौसम में तेज फैलाव",
        "optimalConditions": "20°C - 28°C with dry foliage and moderate shade",
        "optimalConditionsHi": "20°C - 28°C तापमान और सूखी पत्तियां",
        "imageUrl": "https://images.unsplash.com/photo-1597362925123-77861d3fbac7?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "White talcum-powder-like patches on both upper and lower leaf surfaces.",
            "Patches coalesce into full white coating, causing leaves to turn brown, dry and shed.",
            "Premature defoliation leads to sun-scalding of developing okra pods."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 40.0, "h": 35.0, "label": "Powdery White Patch (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Foliar spray with Wettable Sulfur 80% WP @ 2.5-3.0g/L.",
                "Milk solution spray (1:9 dilution with water) on sunny mornings."
            ],
            "organicHi": [
                "घुलनशील गंधक (2.5-3 ग्राम/लीटर) का पत्तियों पर छिड़काव करें।",
                "कच्चे दूध का पानी में घोल (1:9) सुबह के समय छिड़कें।"
            ],
            "chemical": [
                "Hexaconazole 5% EC @ 1.0ml/L or Myclobutanil 10% WP @ 1.0g/L.",
                "Azoxystrobin 23% SC @ 1.0ml/L for rapid eradicant control."
            ],
            "chemicalHi": [
                "हेक्साकोनाज़ोल 5% EC (1 मिली/लीटर) अथवा माइक्लोबुटानिल का छिड़काव करें।",
                "एज़ोक्सीस्ट्रोबिन (1 मिली/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Maintain plant-to-plant spacing (45 x 30 cm) for canopy aeration.",
                "Destroy infected crop debris after harvest."
            ],
            "preventionHi": [
                "उचित दूरी (45 x 30 सेमी) पर पौधे लगाएं ताकि हवा व धूप मिले।",
                "फसल अवशेषों को खेत से बाहर जलाएं।"
            ],
            "irrigation": [
                "Avoid late afternoon sprinkler irrigation that promotes evening humidity."
            ],
            "irrigationHi": [
                "दोपहर बाद सिंचाई से बचें ताकि शाम को पत्तियां गीली न रहें।"
            ]
        },
        "keywords": ["okra", "bhindi", "powdery mildew", "churna", "white patch"]
    },
    {
        "id": "okra_healthy",
        "crop": "Bhindi (Okra)",
        "cropHi": "भिंडी",
        "category": "vegetables",
        "scientificName": "Abelmoschus esculentus",
        "diseaseName": "Bhindi (Okra) - Healthy Crop & Tender Pods",
        "diseaseNameHi": "भिंडी - रोगमुक्त स्वस्थ फसल व कोमल फलियां",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Warm summer and rainy season with fertile sandy loam",
        "optimalConditionsHi": "गर्म धूपदार मौसम और उपजाऊ बलुई दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1597362925123-77861d3fbac7?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Broad palmate lobed vibrant dark green leaves free of chlorosis.",
            "Crisp, tender, ribbed bright green unblemished pods at each node.",
            "Erect vigorous stem with healthy yellow flowers and purple center."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Okra Canopy (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply vermicompost @ 2 tonnes/ha and foliar spray Panchagavya 3%."],
            "organicHi": ["केंचुआ खाद डालें और पंचगव्य 3% का नियमित छिड़काव करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Regular harvesting of tender pods every 2-3 days to stimulate fruiting."],
            "preventionHi": ["हर 2-3 दिन में कोमल भिंडी की तुड़ाई करते रहें।"],
            "irrigation": ["Furrow or drip irrigation at 4-5 day intervals in summer."],
            "irrigationHi": ["गर्मियों में 4-5 दिन के अंतराल पर सिंचाई करें।"]
        },
        "keywords": ["okra", "bhindi", "healthy", "pod", "clean"]
    },

    # ==========================================
    # VEGETABLES: CHILLI / CAPSICUM (Capsicum annuum)
    # ==========================================
    {
        "id": "chilli_leaf_curl",
        "crop": "Chilli",
        "cropHi": "मिर्च",
        "category": "vegetables",
        "scientificName": "Capsicum annuum",
        "diseaseName": "Chilli - Leaf Curl & Murda Complex",
        "diseaseNameHi": "मिर्च - मरोड़िया रोग / पर्ण कुंचन (Leaf Curl)",
        "pathogen": "Chilli Leaf Curl Begomovirus (ChiLCV)",
        "pathogenType": "Viral Pathogen (Geminiviridae)",
        "pathogenTypeHi": "विषाणु रोगकारक (जेमिनिविरीडी)",
        "confidence": 96.5,
        "severity": "severe",
        "spreadRisk": "Critical - Transmitted by Whitefly and Thrips/Mites (Murda disease complex)",
        "spreadRiskHi": "अत्यधिक गंभीर (सफेद मक्खी व थ्रिप्स द्वारा फैलाव, पत्तियां मुड़ना)",
        "optimalConditions": "26°C - 34°C with dry warm spells and heavy sucking insect pressure",
        "optimalConditionsHi": "26°C - 34°C तापमान और रसचूसक कीटों का प्रकोप",
        "imageUrl": "https://images.unsplash.com/photo-1588252303782-cb80119abd6d?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Upward curling and boat-shaped rolling of leaves (Thrips injury) or downward curling with puckering (Mite injury).",
            "Severe leaf crowding, shortening of petioles, and stunted bushy bunchy top appearance.",
            "Drastic reduction in flowering, fruit set failure, and distorted small chillies."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 40.0, "label": "Leaf Curl & Puckering (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Install Blue Sticky Traps (for Thrips) and Yellow Sticky Traps (for Whiteflies) @ 25/ha.",
                "Spray Cold-Pressed Neem Oil (1500ppm) @ 4ml/L + Pongamia (Karanj) oil @ 2ml/L."
            ],
            "organicHi": [
                "थ्रिप्स हेतु नीले ट्रैप और सफेद मक्खी हेतु पीले ट्रैप (25 प्रति हेक्टेयर) लगाएं।",
                "नीम तेल (4 मिली/लीटर) और करंज तेल (2 मिली/लीटर) का छिड़काव करें।"]
            ,
            "chemical": [
                "Thrips & Whitefly: Spinetoram 11.7% SC @ 1.0ml/L or Fipronil 5% SC @ 2.0ml/L.",
                "Diafenthiuron 50% WP @ 1.2g/L or Spiromesifen 22.9% SC @ 1.0ml/L (for mites)."
            ],
            "chemicalHi": [
                "थ्रिप्स व सफेद मक्खी: स्पिनेटोरम (1 मिली/लीटर) अथवा फिप्रोनिल (2 मिली/लीटर) का छिड़काव करें।",
                "माइट्स नियंत्रण: डायफेनथियुरॉन (1.2 ग्राम/लीटर) अथवा स्पाइरोमेसिफेन का छिड़काव करें।"
            ],
            "prevention": [
                "Grow 2-3 border rows of Maize or Bajra around chilli nursery and main field.",
                "Seedling root dip in Imidacloprid (0.5ml/L) for 15 minutes before transplanting."
            ],
            "preventionHi": [
                "खेत के चारों ओर मक्का या बाजरा की बाड़ लगाएं ताकि कीट न आएं।",
                "रोपाई से पहले पौध की जड़ों को इमिडाक्लोप्रिड घोल में 15 मिनट डुबोएं।"
            ],
            "irrigation": [
                "Drip irrigation to avoid drought stress that exacerbates sucking pest attacks."
            ],
            "irrigationHi": [
                "ड्रिप सिंचाई अपनाएं ताकि पौधों में पानी का तनाव न हो।"
            ]
        },
        "keywords": ["chilli", "mirch", "leaf curl", "murda", "thrips", "mite", "whitefly", "puckering"]
    },
    {
        "id": "chilli_anthracnose",
        "crop": "Chilli",
        "cropHi": "मिर्च",
        "category": "vegetables",
        "scientificName": "Capsicum annuum",
        "diseaseName": "Chilli - Anthracnose & Dieback (Fruit Rot)",
        "diseaseNameHi": "मिर्च - एन्थ्रेक्नोज / फल सड़न व डाइबैक",
        "pathogen": "Colletotrichum capsici (Syd.) E.J. Butler & Bisby",
        "pathogenType": "Fungal Pathogen (Glomerellaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 96.0,
        "severity": "severe",
        "spreadRisk": "High in rainy warm season and causes heavy post-harvest rotting of red chillies",
        "spreadRiskHi": "बरसात के मौसम में 50% तक फल सड़न और लाल मिर्च खराब होना",
        "optimalConditions": "26°C - 30°C with high relative humidity (>85%) and rain splash",
        "optimalConditionsHi": "26°C - 30°C तापमान और 85% से अधिक आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1588252303782-cb80119abd6d?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Dieback of twigs starting from the tender tip downward with dried pale white branches.",
            "Sunken, circular to elliptical dark necrotic spots on ripening red and green pods.",
            "Concentric rings of minute black dot-like acervuli visible inside fruit lesions."
        ],
        "boundingBoxes": [
            {"x": 28.0, "y": 25.0, "w": 38.0, "h": 35.0, "label": "Fruit Rot Acervuli (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Seed treatment with Trichoderma viride @ 10g/kg of seed.",
                "Foliar wash with Pseudomonas fluorescens (10g/L) during flowering."
            ],
            "organicHi": [
                "बुवाई से पहले बीज को ट्राइकोडर्मा (10 ग्राम/किग्रा) से उपचारित करें।",
                "फूल आने पर स्यूडोमोनास फ्लोरेसेन्स (10 ग्राम/लीटर) का स्प्रे करें।"
            ],
            "chemical": [
                "Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L at fruit set.",
                "Tebuconazole 50% + Trifloxystrobin 25% WG (Nativo) @ 0.7g/L or Mancozeb @ 2.5g/L."
            ],
            "chemicalHi": [
                "एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर) का फल बनते समय छिड़काव करें।",
                "टेबुकोनाज़ोल + ट्राइफ्लोक्सीस्ट्रोबिन (नेटिवो 0.7 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Collect and burn all dried twigs and diseased fallen chilli pods.",
                "Dry harvested ripe chillies on clean polythene sheets, not on bare damp soil."
            ],
            "preventionHi": [
                "सूखी टहनियों और सड़ी मिर्चियों को इकट्ठा करके जलाएं।",
                "तुड़ाई के बाद लाल मिर्च को साफ तिरपाल पर सुखाएं, गीली मिट्टी पर नहीं।"
            ],
            "irrigation": [
                "Strictly avoid overhead sprinkler irrigation that splashes fungal spores."
            ],
            "irrigationHi": [
                "फव्वारा सिंचाई से बचें ताकि बीजाणु न छिटकें।"
            ]
        },
        "keywords": ["chilli", "mirch", "anthracnose", "dieback", "fruit rot", "colletotrichum"]
    },
    {
        "id": "chilli_healthy",
        "crop": "Chilli",
        "cropHi": "मिर्च",
        "category": "vegetables",
        "scientificName": "Capsicum annuum",
        "diseaseName": "Chilli - Healthy Crop & Glossy Peppers",
        "diseaseNameHi": "मिर्च - रोगमुक्त स्वस्थ पौधा व चमकदार मिर्च",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Warm sunny days with fertile well-drained loamy soil",
        "optimalConditionsHi": "धूपदार गर्म मौसम और अच्छी जल निकासी वाली दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1588252303782-cb80119abd6d?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Flat uncurled vibrant dark green leaves with smooth intact margins.",
            "Heavy bearing of crisp, glossy, unblemished green or red chillies.",
            "Vigorous branching with abundant star-shaped white flowers."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Chilli Foliage (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply vermicompost @ 3 tonnes/ha and spray fermented butter milk 5%."],
            "organicHi": ["केंचुआ खाद डालें और खट्टी छाछ (5%) का छिड़काव करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Mulching with silver-black plastic mulch to conserve moisture and deter thrips."],
            "preventionHi": ["सिल्वर-ब्लैक प्लास्टिक मल्चिंग बिछाएं ताकि कीट दूर रहें।"],
            "irrigation": ["Scheduled drip fertigation with 19:19:19 water-soluble fertilizers."],
            "irrigationHi": ["ड्रिप द्वारा संतुलित जल-घुलनशील खाद (19:19:19) दें।"]
        },
        "keywords": ["chilli", "mirch", "healthy", "pepper", "clean"]
    },

    # ==========================================
    # VEGETABLES: CABBAGE & CAULIFLOWER (Brassica oleracea)
    # ==========================================
    {
        "id": "cabbage_black_rot",
        "crop": "Cabbage",
        "cropHi": "पत्तागोभी",
        "category": "vegetables",
        "scientificName": "Brassica oleracea var. capitata",
        "diseaseName": "Cabbage - Black Rot (V-Shaped Marginal Chlorosis)",
        "diseaseNameHi": "पत्तागोभी - काला सड़न रोग (Black Rot)",
        "pathogen": "Xanthomonas campestris pv. campestris",
        "pathogenType": "Bacterial Pathogen (Xanthomonadaceae)",
        "pathogenTypeHi": "जीवाणु रोगकारक (जैंथोमोनास)",
        "confidence": 96.2,
        "severity": "severe",
        "spreadRisk": "Critical - Seed-borne and water-splash dispersed; devastates cole crops",
        "spreadRiskHi": "अत्यधिक गंभीर (बीज जनित जीवाणु, पत्तागोभी व फूलगोभी में तेज फैलाव)",
        "optimalConditions": "25°C - 32°C with high relative humidity, rain splash, and warm dew",
        "optimalConditionsHi": "25°C - 32°C तापमान, बारिश के छींटे और रात की ओस",
        "imageUrl": "https://images.unsplash.com/photo-1550989460-0adf9ea622e2?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Characteristic V-shaped yellow chlorotic lesions starting at leaf margins with point toward the midrib.",
            "Leaf veins within yellow lesion turn distinct black or dark brown.",
            "Cross-section of stem shows a distinct ring of black vascular bundles and foul odor."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 40.0, "label": "V-Shaped Black Rot Lesion (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Hot Water Seed Treatment: Soak seeds in hot water at 50°C for 25-30 minutes before sowing.",
                "Foliar spray with Bacillus subtilis bio-fungicide (5ml/L)."
            ],
            "organicHi": [
                "बुवाई से पहले बीजों को 50°C गर्म पानी में 25-30 मिनट तक उपचारित करें।",
                "बैसिलस सबटिलिस जैविक कवकनाशी (5 मिली/लीटर) का छिड़काव करें।"
            ],
            "chemical": [
                "Streptocycline @ 0.5g/L + Copper Oxychloride 50% WP @ 2.5g/L foliar spray.",
                "Kasugamycin 3% SL @ 2.0ml/L for systemic bactericidal lesion arrest."
            ],
            "chemicalHi": [
                "स्ट्रेप्टोसाइक्लिन (0.5 ग्राम/लीटर) + कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) का छिड़काव करें।",
                "कासुगामाइसिन 3% SL (2 मिली/लीटर) का जीवाणुनाशक स्प्रे करें।"
            ],
            "prevention": [
                "Practice a strict 3-year crop rotation avoiding cruciferous/cole crops.",
                "Purchase only certified disease-free hot-water treated seeds."
            ],
            "preventionHi": [
                "सरसों व गोभी वर्गीय फसलों के साथ 3 साल का फसल चक्र अपनाएं।",
                "प्रमाणित रोगमुक्त उपचारित बीजों की ही बुवाई करें।"
            ],
            "irrigation": [
                "Avoid overhead sprinkler irrigation; water only in morning hours."
            ],
            "irrigationHi": [
                "फव्वारा सिंचाई से बचें; केवल सुबह के समय क्यारियों में पानी दें।"
            ]
        },
        "keywords": ["cabbage", "patta gobhi", "black rot", "xanthomonas", "v-shaped", "vein blackening"]
    },
    {
        "id": "cabbage_downy_mildew",
        "crop": "Cabbage",
        "cropHi": "पत्तागोभी",
        "category": "vegetables",
        "scientificName": "Brassica oleracea var. capitata",
        "diseaseName": "Cabbage - Downy Mildew",
        "diseaseNameHi": "पत्तागोभी - मृदुरोमिल फफूंद (Downy Mildew)",
        "pathogen": "Hyaloperonospora parasitica (Pers.) Constant.",
        "pathogenType": "Oomycete Pathogen (Peronosporaceae)",
        "pathogenTypeHi": "ऊमाईसिट फफूंद",
        "confidence": 95.0,
        "severity": "moderate",
        "spreadRisk": "High in cool humid winter mornings and crowded seedbeds",
        "spreadRiskHi": "सर्दियों में घने पौधों और कोहरे में तेज फैलाव",
        "optimalConditions": "10°C - 16°C with prolonged morning leaf wetness and foggy nights",
        "optimalConditionsHi": "10°C - 16°C तापमान, कोहरा और पत्ती पर लगातार नमी",
        "imageUrl": "https://images.unsplash.com/photo-1550989460-0adf9ea622e2?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Small angular pale green to yellow spots on upper leaf surfaces bounded by veins.",
            "White fluffy to purplish downy fungal mycelium on the underside of yellow leaf patches.",
            "Severely infected lower leaves turn yellow, dry out, and drop prematurely."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 40.0, "h": 35.0, "label": "Downy Mildew Fluff (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Foliar wash with Copper Hydroxide @ 2.0g/L or Bordeaux mixture 0.8%.",
                "Trichoderma harzianum bio-agent (10g/L) spray on lower leaves."
            ],
            "organicHi": [
                "कॉपर हाइड्रॉक्साइड (2 ग्राम/लीटर) अथवा 0.8% बोर्डो मिश्रण का छिड़काव करें।",
                "ट्राइकोडर्मा (10 ग्राम/लीटर) का निचली पत्तियों पर स्प्रे करें।"
            ],
            "chemical": [
                "Metalaxyl 8% + Mancozeb 64% WP (Ridomil MZ) @ 2.5g/L.",
                "Cymoxanil 8% + Mancozeb 64% WP @ 2.0g/L or Dimethomorph 50% WP @ 1.0g/L."
            ],
            "chemicalHi": [
                "मेटालेक्सिल + मैंकोजेब (रिडोमिल 2.5 ग्राम/लीटर) का छिड़काव करें।",
                "डाइमेथोमॉर्फ 50% WP (1 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Thin out nursery beds to prevent overcrowded damp microclimate.",
                "Remove and bury infected lower leaves before head formation."
            ],
            "preventionHi": [
                "पौधशाला में पौधे बहुत घने न रखें ताकि हवा का संचार बना रहे।",
                "संक्रमित निचली पत्तियों को तोड़कर नष्ट करें।"
            ],
            "irrigation": [
                "Irrigate strictly in morning so sun dries foliar canopy before dusk."
            ],
            "irrigationHi": [
                "सुबह के समय ही सिंचाई करें ताकि शाम से पहले पत्तियां सूख जाएं।"
            ]
        },
        "keywords": ["cabbage", "patta gobhi", "downy mildew", "fungus", "white fluff"]
    },
    {
        "id": "cabbage_healthy",
        "crop": "Cabbage",
        "cropHi": "पत्तागोभी",
        "category": "vegetables",
        "scientificName": "Brassica oleracea var. capitata",
        "diseaseName": "Cabbage - Healthy Specimen & Firm Head",
        "diseaseNameHi": "पत्तागोभी - रोगमुक्त स्वस्थ गड्डा व पत्तियां",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Cool sunny winter weather with moisture-retentive fertile loam",
        "optimalConditionsHi": "ठंडा धूपदार शीतकालीन मौसम और उपजाऊ दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1550989460-0adf9ea622e2?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Dense, tight, heavy firm green to blue-green unblemished cabbage head.",
            "Waxy glaucous outer wrapper leaves free of marginal blackening or spots.",
            "Vigorous root system with white clean taproot."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Cabbage Head (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply 25 tonnes FYM per hectare and top-dress with neem cake 250kg/ha."],
            "organicHi": ["गोबर की सड़ी खाद और नीम की खली का खेत में प्रयोग करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Maintain weed-free beds and monitor for diamondback moth larvae."],
            "preventionHi": ["खरपतवार न पनपने दें और कीटों की निगरानी रखें।"],
            "irrigation": ["Uniform soil moisture; avoid dry spells followed by sudden heavy watering that cracks heads."],
            "irrigationHi": ["समान रूप से सिंचाई करें ताकि पत्तागोभी का गड्डा फटे नहीं।"]
        },
        "keywords": ["cabbage", "patta gobhi", "healthy", "head", "clean"]
    },

    # ==========================================
    # FRUITS: WATERMELON & MELON (Citrullus lanatus)
    # ==========================================
    {
        "id": "watermelon_fusarium_wilt",
        "crop": "Watermelon",
        "cropHi": "तरबूज",
        "category": "fruits",
        "scientificName": "Citrullus lanatus",
        "diseaseName": "Watermelon - Fusarium Wilt (Midday Collapse)",
        "diseaseNameHi": "तरबूज - फ्यूजेरियम उकठा रोग (Fusarium Wilt)",
        "pathogen": "Fusarium oxysporum f. sp. niveum",
        "pathogenType": "Fungal Pathogen (Nectriaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 96.5,
        "severity": "severe",
        "spreadRisk": "Critical soil-borne pathogen causing sudden irreversible midday vine wilt and death",
        "spreadRiskHi": "अत्यधिक गंभीर (दोपहर में पूरी बेल अचानक सूखकर गिर जाती है)",
        "optimalConditions": "25°C - 30°C in sandy loam soils with root-knot nematode injury",
        "optimalConditionsHi": "25°C - 30°C तापमान, बलुई मिट्टी और जड़ों में घाव",
        "imageUrl": "https://images.unsplash.com/photo-1587049352846-4a222e784d38?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Individual runner vines exhibit dull gray-green wilting during hot sunny afternoons, recovering at night.",
            "Permanent complete collapse of entire vine within 3-5 days with dark brown vascular root discoloration.",
            "White to pale pinkish fungal mycelial fluff near soil crown during humid damp mornings."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 40.0, "label": "Fusarium Vascular Wilt (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Apply Trichoderma viride @ 5kg/ha enriched in 500kg FYM during field preparation.",
                "Seed treatment with Trichoderma harzianum @ 10g/kg of watermelon seed."
            ],
            "organicHi": [
                "ट्राइकोडर्मा विरिडी (5 किग्रा/हेक्टेयर) को सड़ी गोबर खाद में मिलाकर खेत में डालें।",
                "बुवाई पूर्व बीज को ट्राइकोडर्मा (10 ग्राम/किग्रा) से उपचारित करें।"
            ],
            "chemical": [
                "Root Drenching: Carbendazim 50% WP @ 2.0g/L or Thiophanate Methyl 70% WP @ 1.5g/L around collar.",
                "Fosetyl-Al 80% WP @ 2.0g/L soil basin drench for systemic vascular protection."
            ],
            "chemicalHi": [
                "कार्बेंडाजिम 50% WP (2 ग्राम/लीटर) अथवा थायोफैनेट मिथाइल से तने के पास ड्रेन्चिंग करें।",
                "फॉसेटाइल-अल (2 ग्राम/लीटर) का जड़ों में छिड़काव करें।"
            ],
            "prevention": [
                "Strict 4-year crop rotation avoiding cucurbits (melons, cucumbers, gourds).",
                "Graft onto wilt-resistant bottle gourd or wild watermelon rootstocks."
            ],
            "preventionHi": [
                "कद्दू वर्गीय फसलों के साथ 4 साल का फसल चक्र अपनाएं।",
                "उकठा प्रतिरोधी लौकी के मूलवृंत पर ग्राफ्टिंग करें।"
            ],
            "irrigation": [
                "Sub-surface drip irrigation; avoid flooding the main vine crown collar."
            ],
            "irrigationHi": [
                "ड्रिप सिंचाई अपनाएं; बेल के मुख्य तने पर पानी न ठहरने दें।"
            ]
        },
        "keywords": ["watermelon", "tarbooj", "fusarium wilt", "uktha", "collapse", "vine wilt"]
    },
    {
        "id": "watermelon_anthracnose",
        "crop": "Watermelon",
        "cropHi": "तरबूज",
        "category": "fruits",
        "scientificName": "Citrullus lanatus",
        "diseaseName": "Watermelon - Anthracnose & Fruit Rot",
        "diseaseNameHi": "तरबूज - एन्थ्रेक्नोज / फल व पत्ता धब्बा रोग",
        "pathogen": "Colletotrichum orbiculare (Berk. & Mont.) Arx",
        "pathogenType": "Fungal Pathogen (Glomerellaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 95.2,
        "severity": "moderate",
        "spreadRisk": "High foliar and fruit damage in warm humid rainy periods",
        "spreadRiskHi": "बरसात और उच्च आर्द्रता में पत्तों और फलों पर तेज फैलाव",
        "optimalConditions": "24°C - 30°C with frequent rains and relative humidity >85%",
        "optimalConditionsHi": "24°C - 30°C तापमान और लगातार बारिश",
        "imageUrl": "https://images.unsplash.com/photo-1587049352846-4a222e784d38?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Circular to irregular dark brown to black necrotic spots on leaves with yellow halos.",
            "Elongated water-soaked sunken cankers on vine stems causing girdling.",
            "Circular, sunken, water-soaked lesions on fruit rind with pink gelatinous spore masses under humid conditions."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 40.0, "h": 35.0, "label": "Anthracnose Fruit Spot (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Foliar spray with Pseudomonas fluorescens @ 10g/L at vine runner stage.",
                "Apply 1% Bordeaux mixture on leaves prior to monsoon onset."
            ],
            "organicHi": [
                "स्यूडोमोनास फ्लोरेसेन्स (10 ग्राम/लीटर) का बेल फैलने पर छिड़काव करें।",
                "बारिश से पहले 1% बोर्डो मिश्रण का पत्तियों पर स्प्रे करें।"
            ],
            "chemical": [
                "Mancozeb 75% WP @ 2.5g/L or Chlorothalonil 75% WP @ 2.0g/L.",
                "Azoxystrobin 23% SC @ 1.0ml/L or Difenoconazole 25% EC @ 1.0ml/L."
            ],
            "chemicalHi": [
                "मैंकोजेब 75% WP (2.5 ग्राम/लीटर) अथवा क्लोरोथैलोनिल का छिड़काव करें।",
                "एज़ोक्सीस्ट्रोबिन 23% SC (1 मिली/लीटर) का स्प्रे करें।"
            ],
            "prevention": [
                "Destroy infected vine residues immediately after fruit harvest.",
                "Use certified disease-free treated seed."
            ],
            "preventionHi": [
                "तुड़ाई के बाद संक्रमित बेलों को खेत से हटाकर जलाएं।",
                "प्रमाणित उपचारित बीजों की ही बुवाई करें।"
            ],
            "irrigation": [
                "Avoid overhead sprinkler irrigation; keep foliage dry."
            ],
            "irrigationHi": [
                "फव्वारा सिंचाई से बचें ताकि पत्तियां गीली न रहें।"
            ]
        },
        "keywords": ["watermelon", "tarbooj", "anthracnose", "fruit rot", "colletotrichum"]
    },
    {
        "id": "watermelon_healthy",
        "crop": "Watermelon",
        "cropHi": "तरबूज",
        "category": "fruits",
        "scientificName": "Citrullus lanatus",
        "diseaseName": "Watermelon - Healthy Crop & Juicy Melons",
        "diseaseNameHi": "तरबूज - रोगमुक्त स्वस्थ बेल व रसीले फल",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Warm sunny days with fertile well-drained sandy loam",
        "optimalConditionsHi": "धूपदार गर्म मौसम और बलुई दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1587049352846-4a222e784d38?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Vigorous sprawling runners with deeply lobed vibrant green leaves.",
            "Heavy, unblemished, glossy green rind with distinct dark striping.",
            "Yellow ground spot and dried tendril indicating peak natural maturity."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Watermelon (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply vermicompost @ 3 tonnes/ha and spray fermented buttermilk 5%."],
            "organicHi": ["केंचुआ खाद डालें और खट्टी छाछ का छिड़काव करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Mulch melon beds with straw or silver plastic to prevent ground rind rot."],
            "preventionHi": ["फलों के नीचे पुआल या प्लास्टिक मल्चिंग बिछाएं ताकि फल मिट्टी से न सड़ें।"],
            "irrigation": ["Controlled drip irrigation; taper watering 10 days before harvest to build high brix sugar."],
            "irrigationHi": ["तुड़ाई से 10 दिन पहले पानी कम करें ताकि फल में मिठास बढ़े।"]
        },
        "keywords": ["watermelon", "tarbooj", "healthy", "melon", "clean"]
    },

    # ==========================================
    # VEGETABLES: CAULIFLOWER (Brassica oleracea var. botrytis)
    # ==========================================
    {
        "id": "cauliflower_black_rot",
        "crop": "Cauliflower",
        "cropHi": "फूलगोभी",
        "category": "vegetables",
        "scientificName": "Brassica oleracea var. botrytis",
        "diseaseName": "Cauliflower - Black Rot (Vein Blackening & Curd Rot)",
        "diseaseNameHi": "फूलगोभी - काला सड़न रोग (Black Rot)",
        "pathogen": "Xanthomonas campestris pv. campestris",
        "pathogenType": "Bacterial Pathogen (Xanthomonadaceae)",
        "pathogenTypeHi": "जीवाणु रोगकारक",
        "confidence": 96.5,
        "severity": "severe",
        "spreadRisk": "Critical - Seed and rain-splash dispersed; causes total curd rotting and blackening",
        "spreadRiskHi": "अत्यधिक गंभीर (बीज जनित जीवाणु, पूरे फूलगोभी को सड़ा देता है)",
        "optimalConditions": "24°C - 30°C with high relative humidity and warm morning dews",
        "optimalConditionsHi": "24°C - 30°C तापमान और सुबह की ओस",
        "imageUrl": "https://images.unsplash.com/photo-1568584711075-3d021a7c3ca3?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Distinct V-shaped chlorotic yellow lesions at leaf margins pointing towards the midrib.",
            "Veins within yellow lesion turn distinct black, and vascular bundles in stem turn black.",
            "Curds develop brown to black surface discoloration and soft foul-smelling rot."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 40.0, "label": "V-Shaped Black Rot (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Hot water seed treatment at 50°C for 30 minutes before sowing.",
                "Foliar wash with Bacillus subtilis bio-agent (5ml/L)."
            ],
            "organicHi": [
                "बीज को 50°C गर्म पानी में 30 मिनट तक उपचारित करें।",
                "बैसिलस सबटिलिस जैव घोल (5 मिली/लीटर) का स्प्रे करें।"
            ],
            "chemical": [
                "Streptocycline @ 0.5g/L + Copper Oxychloride 50% WP @ 2.5g/L foliar spray.",
                "Kasugamycin 3% SL @ 2.0ml/L at early onset."
            ],
            "chemicalHi": [
                "स्ट्रेप्टोसाइक्लिन (0.5 ग्राम/लीटर) + कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) का छिड़काव करें।",
                "कासुगामाइसिन (2 मिली/लीटर) का स्प्रे करें।"
            ],
            "prevention": [
                "Maintain 3-year crop rotation avoiding cabbage, mustard, and radish.",
                "Disinfect nursery potting soil with solarization."
            ],
            "preventionHi": [
                "गोभी और सरसों वर्गीय फसलों के साथ 3 साल का फसल चक्र अपनाएं।",
                "नर्सरी की मिट्टी का सौरीकरण करें।"
            ],
            "irrigation": [
                "Furrow irrigation only; avoid overhead water droplets falling on developing curds."
            ],
            "irrigationHi": [
                "नालीदार सिंचाई करें; फूल पर पानी की बूंदें न गिरने दें।"
            ]
        },
        "keywords": ["cauliflower", "phool gobhi", "black rot", "xanthomonas", "v-shaped", "curd rot"]
    },
    {
        "id": "cauliflower_downy_mildew",
        "crop": "Cauliflower",
        "cropHi": "फूलगोभी",
        "category": "vegetables",
        "scientificName": "Brassica oleracea var. botrytis",
        "diseaseName": "Cauliflower - Downy Mildew",
        "diseaseNameHi": "फूलगोभी - मृदुरोमिल फफूंद (Downy Mildew)",
        "pathogen": "Hyaloperonospora brassicae (Gäum.) Göker",
        "pathogenType": "Oomycete Pathogen (Peronosporaceae)",
        "pathogenTypeHi": "ऊमाईसिट फफूंद",
        "confidence": 95.0,
        "severity": "moderate",
        "spreadRisk": "High in cool, humid winter mornings and crowded seedbeds",
        "spreadRiskHi": "सर्दियों की सुबह और घनी पौधशाला में तेज फैलाव",
        "optimalConditions": "10°C - 16°C with prolonged morning leaf wetness and foggy weather",
        "optimalConditionsHi": "10°C - 16°C तापमान, कोहरा और पत्ती पर नमी",
        "imageUrl": "https://images.unsplash.com/photo-1568584711075-3d021a7c3ca3?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Pale green to angular yellow spots on upper leaf surfaces bounded by veins.",
            "White to greyish downy fungal mycelium on the underside of yellow leaf patches.",
            "Developing curds show internal grayish-brown streaks and brown surface patches."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 25.0, "w": 40.0, "h": 35.0, "label": "Downy Mildew Lesion (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Copper Hydroxide @ 2.0g/L foliar spray.",
                "Trichoderma harzianum bio-agent (10g/L) spray on lower leaves."
            ],
            "organicHi": [
                "कॉपर हाइड्रॉक्साइड (2 ग्राम/लीटर) का छिड़काव करें।",
                "ट्राइकोडर्मा (10 ग्राम/लीटर) का निचली पत्तियों पर स्प्रे करें।"
            ],
            "chemical": [
                "Metalaxyl 8% + Mancozeb 64% WP (Ridomil MZ) @ 2.5g/L.",
                "Cymoxanil 8% + Mancozeb 64% WP @ 2.0g/L or Dimethomorph 50% WP @ 1.0g/L."
            ],
            "chemicalHi": [
                "मेटालेक्सिल + मैंकोजेब (रिडोमिल 2.5 ग्राम/लीटर) का छिड़काव करें।",
                "डाइमेथोमॉर्फ (1 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Thin out nursery beds to prevent overcrowded damp microclimate.",
                "Destroy infected crop debris after harvest."
            ],
            "preventionHi": [
                "पौधशाला में पौधे बहुत घने न रखें।",
                "फसल अवशेषों को खेत से बाहर जलाएं।"
            ],
            "irrigation": [
                "Morning irrigation only so foliage dries before dusk."
            ],
            "irrigationHi": [
                "सुबह के समय ही सिंचाई करें ताकि शाम तक पत्तियां सूख जाएं।"
            ]
        },
        "keywords": ["cauliflower", "phool gobhi", "downy mildew", "fungus", "white fluff"]
    },
    {
        "id": "cauliflower_healthy",
        "crop": "Cauliflower",
        "cropHi": "फूलगोभी",
        "category": "vegetables",
        "scientificName": "Brassica oleracea var. botrytis",
        "diseaseName": "Cauliflower - Healthy Snow-White Curd",
        "diseaseNameHi": "फूलगोभी - रोगमुक्त स्वस्थ व चमकदार सफेद फूल",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Cool sunny winter weather with moisture-retentive fertile loam",
        "optimalConditionsHi": "ठंडा धूपदार शीतकालीन मौसम और उपजाऊ दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1568584711075-3d021a7c3ca3?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Dense, compact, heavy snow-white curd free of riciness or yellowing.",
            "Upright waxy wrapper leaves protecting the curd from direct sun scorch.",
            "Vigorous clean stalk and root system."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Cauliflower Curd (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply 25 tonnes FYM per hectare and top-dress with neem cake 250kg/ha."],
            "organicHi": ["गोबर की सड़ी खाद और नीम की खली का खेत में प्रयोग करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Blanching: Tie wrapper leaves over developing curd to keep it pure snow-white."],
            "preventionHi": ["फूल को सफेद रखने हेतु बाहरी पत्तियों से ढकें (ब्लैंचिंग)।"],
            "irrigation": ["Uniform soil moisture; avoid dry spells followed by sudden heavy watering."],
            "irrigationHi": ["समान रूप से सिंचाई करें ताकि फूल बिखरे नहीं।"]
        },
        "keywords": ["cauliflower", "phool gobhi", "healthy", "curd", "clean"]
    },

    # ==========================================
    # VEGETABLES: BITTER GOURD & BOTTLE GOURD (Momordica charantia)
    # ==========================================
    {
        "id": "bitter_gourd_downy_mildew",
        "crop": "Bitter Gourd",
        "cropHi": "करेला",
        "category": "vegetables",
        "scientificName": "Momordica charantia",
        "diseaseName": "Bitter Gourd - Downy Mildew (Angular Leaf Spot)",
        "diseaseNameHi": "करेला - मृदुरोमिल फफूंद (कोणीय पत्ती धब्बा)",
        "pathogen": "Pseudoperonospora cubensis (Berk. & M.A. Curtis) Rostovzev",
        "pathogenType": "Oomycete Pathogen (Peronosporaceae)",
        "pathogenTypeHi": "ऊमाईसिट फफूंद",
        "confidence": 95.8,
        "severity": "severe",
        "spreadRisk": "High in rainy warm season and causes heavy foliar scorching and defoliation",
        "spreadRiskHi": "बरसात के मौसम में तेज फैलाव, पत्तियां झुलसकर सूख जाती हैं",
        "optimalConditions": "20°C - 27°C with high relative humidity (>85%) and rain splash",
        "optimalConditionsHi": "20°C - 27°C तापमान और 85% से अधिक आर्द्रता",
        "imageUrl": "https://images.unsplash.com/photo-1597362925123-77861d3fbac7?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Angular yellow chlorotic lesions sharply bounded by leaf veins on upper surfaces.",
            "Purplish-brown downy fungal growth on underside of lesions during humid mornings.",
            "Lesions turn brown, necrotic and dry, giving trellis canopy a scorched appearance."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 40.0, "label": "Angular Downy Mildew (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Foliar spray with Copper Hydroxide @ 2.0g/L or 0.8% Bordeaux mixture.",
                "Apply Trichoderma viride (10g/L) bio-agent."
            ],
            "organicHi": [
                "कॉपर हाइड्रॉक्साइड (2 ग्राम/लीटर) अथवा 0.8% बोर्डो मिश्रण का छिड़काव करें।",
                "ट्राइकोडर्मा विरिडी (10 ग्राम/लीटर) का स्प्रे करें।"
            ],
            "chemical": [
                "Cymoxanil 8% + Mancozeb 64% WP @ 2.0g/L or Metalaxyl 8% + Mancozeb 64% WP @ 2.5g/L.",
                "Dimethomorph 50% WP @ 1.0g/L or Famoxadone + Cymoxanil @ 1.0g/L."
            ],
            "chemicalHi": [
                "साइमोक्सानिल + मैंकोजेब (2 ग्राम/लीटर) अथवा रिडोमिल (2.5 ग्राम/लीटर) का छिड़काव करें।",
                "डाइमेथोमॉर्फ (1 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Erect sturdy trellising to lift vine canopy off wet damp soil.",
                "Prune lower infected leaves up to 45 cm from ground level."
            ],
            "preventionHi": [
                "मचान विधि से बेल को ऊपर चढ़ाएं ताकि जमीन से संपर्क न हो।",
                "जमीन से 45 सेमी तक की निचली पत्तियां हटा दें।"
            ],
            "irrigation": [
                "Drip irrigation along trellis line; never spray water on trellis canopy."
            ],
            "irrigationHi": [
                "मचान पर ड्रिप सिंचाई अपनाएं; पत्तियों पर पानी न डालें।"
            ]
        },
        "keywords": ["bitter gourd", "karela", "downy mildew", "angular spot", "foliage scorch"]
    },
    {
        "id": "bitter_gourd_mosaic",
        "crop": "Bitter Gourd",
        "cropHi": "करेला",
        "category": "vegetables",
        "scientificName": "Momordica charantia",
        "diseaseName": "Bitter Gourd - Yellow Mosaic Virus",
        "diseaseNameHi": "करेला - पीला मोज़ेक विषाणु रोग",
        "pathogen": "Bitter Gourd Yellow Mosaic Begomovirus",
        "pathogenType": "Viral Pathogen (Geminiviridae)",
        "pathogenTypeHi": "विषाणु रोगकारक (जेमिनिविरीडी)",
        "confidence": 96.5,
        "severity": "severe",
        "spreadRisk": "Critical - Transmitted by Whiteflies (Bemisia tabaci); causes severe stunting and deformed fruits",
        "spreadRiskHi": "अत्यधिक गंभीर (सफेद मक्खी द्वारा फैलाव, फल छोटे व विकृत हो जाते हैं)",
        "optimalConditions": "28°C - 35°C with dry warm spells and heavy whitefly vector infestation",
        "optimalConditionsHi": "28°C - 35°C तापमान और सफेद मक्खी का प्रकोप",
        "imageUrl": "https://images.unsplash.com/photo-1597362925123-77861d3fbac7?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Bright yellow mosaic mottling and blistering on young leaves.",
            "Leaf downward cupping, vein clearing, and shortened internodes.",
            "Fruits remain small, severely deformed, pale yellow, and unmarketable."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 40.0, "label": "Yellow Mosaic Mottling (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Install 25 Yellow Sticky Traps per hectare to capture whitefly vectors.",
                "Spray Cold-Pressed Neem Oil (1500ppm) @ 5ml/L at 7-day intervals."
            ],
            "organicHi": [
                "सफेद मक्खी पकड़ने हेतु 25 पीले चिपचिपे ट्रैप प्रति हेक्टेयर लगाएं।",
                "नीम तेल (5 मिली/लीटर) का साप्ताहिक छिड़काव करें।"
            ],
            "chemical": [
                "Thiamethoxam 25% WG @ 0.3g/L or Acetamiprid 20% SP @ 0.3g/L.",
                "Diafenthiuron 50% WP @ 1.2g/L or Pyriproxyfen 10% EC @ 2.0ml/L."
            ],
            "chemicalHi": [
                "थायमेथॉक्सम 25% WG (0.3 ग्राम/लीटर) अथवा एसिटामिप्रिड का छिड़काव करें।",
                "डायफेनथियुरॉन (1.2 ग्राम/लीटर) का स्प्रे करें।"
            ],
            "prevention": [
                "Rogue out and destroy infected vines as soon as mosaic symptoms appear.",
                "Grow barrier crops like Maize or Sorghum around the field perimeter."
            ],
            "preventionHi": [
                "संक्रमित बेलों को देखते ही उखाड़कर नष्ट करें।",
                "खेत के चारों ओर मक्का या ज्वार की बाड़ लगाएं।"
            ],
            "irrigation": [
                "Drip fertigation to maintain balanced growth without water stress."
            ],
            "irrigationHi": [
                "ड्रिप सिंचाई द्वारा संतुलित खाद दें।"
            ]
        },
        "keywords": ["bitter gourd", "karela", "mosaic", "yellowing", "whitefly", "virus"]
    },
    {
        "id": "bitter_gourd_healthy",
        "crop": "Bitter Gourd",
        "cropHi": "करेला",
        "category": "vegetables",
        "scientificName": "Momordica charantia",
        "diseaseName": "Bitter Gourd - Healthy Trellis & Crisp Pods",
        "diseaseNameHi": "करेला - रोगमुक्त स्वस्थ बेल व कोमल करेले",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Warm tropical climate with fertile well-drained loamy soil",
        "optimalConditionsHi": "उष्णकटिबंधीय गर्म मौसम और उपजाऊ दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1597362925123-77861d3fbac7?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Dense lush green palmate leaves climbing vigorously on trellis netting.",
            "Crisp, deeply ribbed, unblemished dark green developing bitter gourds.",
            "Abundant bright yellow male and female flowers with robust fruit set."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Bitter Gourd (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply 20 tonnes FYM/ha and foliar spray Panchagavya 3%."],
            "organicHi": ["गोबर की सड़ी खाद डालें और पंचगव्य 3% का छिड़काव करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Regular harvesting of tender pods every 2-3 days to encourage continuous flushes."],
            "preventionHi": ["हर 2-3 दिन में कोमल फलों की तुड़ाई करते रहें।"],
            "irrigation": ["Regular drip watering at 3-4 day intervals during summer."],
            "irrigationHi": ["गर्मियों में 3-4 दिन के अंतराल पर सिंचाई करें।"]
        },
        "keywords": ["bitter gourd", "karela", "healthy", "pod", "clean"]
    },

    # ==========================================
    # VEGETABLES: GREEN PEA (Pisum sativum)
    # ==========================================
    {
        "id": "pea_powdery_mildew",
        "crop": "Green Pea",
        "cropHi": "मटर",
        "category": "vegetables",
        "scientificName": "Pisum sativum",
        "diseaseName": "Green Pea - Powdery Mildew",
        "diseaseNameHi": "मटर - चूर्णी फफूंद रोग (Powdery Mildew)",
        "pathogen": "Erysiphe pisi DC.",
        "pathogenType": "Fungal Pathogen (Erysiphaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 96.0,
        "severity": "severe",
        "spreadRisk": "Critical in late winter dry season; can destroy up to 80% pod yield",
        "spreadRiskHi": "सर्दियों के अंत में भारी नुकसान (80% तक फली नष्ट)",
        "optimalConditions": "20°C - 26°C with dry sunny days following humid mornings",
        "optimalConditionsHi": "20°C - 26°C तापमान, सुबह ओस और दिन में खिली धूप",
        "imageUrl": "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "White talcum-powder-like superficial patches on upper surface of leaves and stipules.",
            "Fungal coating rapidly covers stems, tendrils, and developing pea pods.",
            "Infected pods become small, yellow-brown, shriveled with unpalatable bitter seeds."
        ],
        "boundingBoxes": [
            {"x": 25.0, "y": 20.0, "w": 40.0, "h": 35.0, "label": "Powdery Mildew Coating (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Spray Wettable Sulfur 80% WP @ 3.0g/L at first appearance of white spots.",
                "Milk solution foliar wash (1:9 dilution with water) on sunny mornings."
            ],
            "organicHi": [
                "सुलफेक्स / घुलनशील गंधक (3 ग्राम/लीटर) का छिड़काव करें।",
                "कच्चे दूध का पानी में घोल (1:9) धूप वाले दिन छिड़कें।"
            ],
            "chemical": [
                "Hexaconazole 5% EC @ 1.0ml/L or Dinocap 48% EC @ 1.0ml/L.",
                "Azoxystrobin 23% SC @ 1.0ml/L or Myclobutanil 10% WP @ 1.0g/L."
            ],
            "chemicalHi": [
                "हेक्साकोनाज़ोल 5% EC (1 मिली/लीटर) अथवा डाइनोकैप का छिड़काव करें।",
                "एज़ोक्सीस्ट्रोबिन 23% SC (1 मिली/लीटर) का स्प्रे करें।"
            ],
            "prevention": [
                "Sow powdery mildew-resistant cultivars like Arka Ajit, Rachna, or Pant Uphar.",
                "Early sowing in mid-October to escape late-season epidemic."
            ],
            "preventionHi": [
                "चूर्णी फफूंद प्रतिरोधी किस्में (अर्का अजीत, रचना, पंत उपहार) ही बोएं।",
                "अक्टूबर के मध्य में अगेती बुवाई करें।"
            ],
            "irrigation": [
                "Avoid late evening sprinkler irrigation."
            ],
            "irrigationHi": [
                "देर शाम फव्वारा सिंचाई से बचें।"
            ]
        },
        "keywords": ["green pea", "matar", "pea", "powdery mildew", "churna", "white spots"]
    },
    {
        "id": "pea_healthy",
        "crop": "Green Pea",
        "cropHi": "मटर",
        "category": "vegetables",
        "scientificName": "Pisum sativum",
        "diseaseName": "Green Pea - Healthy Vines & Plump Pods",
        "diseaseNameHi": "मटर - रोगमुक्त स्वस्थ पौधा व भरे हुए दाने",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Cool sunny winter weather with well-drained fertile loam",
        "optimalConditionsHi": "ठंडा धूपदार शीतकालीन मौसम और उपजाऊ दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Crisp bluish-green compound leaves with curling climbing tendrils.",
            "Long, straight, plump, vibrant green pods packed with sweet tender peas.",
            "Abundant clean white pea blossoms with sturdy node attachments."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Green Pea Pods (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Inoculate seeds with Rhizobium leguminosarum bio-fertilizer before sowing."],
            "organicHi": ["बुवाई से पहले बीज को राइजोबियम कल्चर से उपचारित करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Provide bamboo staking or wire netting to support tall vine varieties."],
            "preventionHi": ["लंबे पौधों को बांस या जाली का सहारा दें।"],
            "irrigation": ["Critical irrigation at flowering and pod filling stages."],
            "irrigationHi": ["फूल खिलते और फलियों में दाना भरते समय सिंचाई अवश्य करें।"]
        },
        "keywords": ["green pea", "matar", "pea", "healthy", "pod", "clean"]
    },

    # ==========================================
    # VEGETABLES: GINGER & TURMERIC (Zingiber officinale)
    # ==========================================
    {
        "id": "ginger_rhizome_rot",
        "crop": "Ginger",
        "cropHi": "अदरक",
        "category": "vegetables",
        "scientificName": "Zingiber officinale",
        "diseaseName": "Ginger - Rhizome Rot / Soft Rot (Ghaat Rog)",
        "diseaseNameHi": "अदरक - कंद सड़न / गांठ रोग (Rhizome Soft Rot)",
        "pathogen": "Pythium aphanidermatum / P. myriotylum",
        "pathogenType": "Oomycete Pathogen (Pythiaceae)",
        "pathogenTypeHi": "ऊमाईसिट फफूंद (कंद सड़न)",
        "confidence": 96.8,
        "severity": "severe",
        "spreadRisk": "Devastating - Causes 50-80% crop destruction in poorly drained soils",
        "spreadRiskHi": "अत्यधिक विनाशकारी (जलभराव वाली मिट्टी में 50-80% कंद सड़ जाते हैं)",
        "optimalConditions": "26°C - 32°C with water stagnation, continuous monsoon rains, and heavy clay soil",
        "optimalConditionsHi": "26°C - 32°C तापमान, खेत में पानी का भराव और भारी बारिश",
        "imageUrl": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Yellowing of lower leaves progressing upward along the margins and midrib.",
            "Collar region of the pseudostem becomes water-soaked, soft, discolored, and easily pulls out from root.",
            "Underground rhizomes rot into a soft watery foul-smelling pulp leaving only fibrous strands."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 45.0, "label": "Soft Rot Rhizome Pulp (97% Conf)", "confidence": 97.0}
        ],
        "remedies": {
            "organic": [
                "Seed Rhizome Treatment: Dip seed rhizomes in Trichoderma harzianum (10g/L) for 30 minutes before planting.",
                "Soil incorporation of Neem cake @ 2 tonnes/ha mixed with Trichoderma."
            ],
            "organicHi": [
                "बुवाई पूर्व बीज कंद को ट्राइकोडर्मा (10 ग्राम/लीटर) के घोल में 30 मिनट डुबोएं।",
                "नीम की खली (2 टन/हेक्टेयर) को ट्राइकोडर्मा मिलाकर खेत में डालें।"
            ],
            "chemical": [
                "Rhizome Seed Dip: Metalaxyl-M 31.8% ES @ 1.5ml/L or Mancozeb 75% WP @ 3.0g/L for 30 minutes.",
                "Soil Drenching: Copper Oxychloride 50% WP @ 3.0g/L or Metalaxyl-Mancozeb @ 2.5g/L around collar."
            ],
            "chemicalHi": [
                "कंद शोधन: बीज को मेटालेक्सिल (1.5 मिली/लीटर) अथवा मैंकोजेब (3 ग्राम/लीटर) में 30 मिनट डुबोएं।",
                "जड़ों में कॉपर ऑक्सीक्लोराइड (3 ग्राम/लीटर) अथवा रिडोमिल की ड्रेन्चिंग करें।"
            ],
            "prevention": [
                "Plant strictly on raised beds (15-20 cm high) with deep drainage channels.",
                "Select disease-free healthy seed rhizomes from certified nurseries."
            ],
            "preventionHi": [
                "15-20 सेमी ऊंची क्यारियों (Raised beds) पर ही बुवाई करें ताकि पानी न ठहरे।",
                "प्रमाणित स्वस्थ बीज कंदों का ही चयन करें।"
            ],
            "irrigation": [
                "Ensure zero waterlogging; provide drainage trenches across sloping terrain."
            ],
            "irrigationHi": [
                "खेत में पानी का निकास उत्तम रखें, जलभराव न होने दें।"
            ]
        },
        "keywords": ["ginger", "adrak", "turmeric", "haldi", "rhizome rot", "soft rot", "pythium", "ghaat rog"]
    },
    {
        "id": "ginger_healthy",
        "crop": "Ginger",
        "cropHi": "अदरक",
        "category": "vegetables",
        "scientificName": "Zingiber officinale",
        "diseaseName": "Ginger - Healthy Rhizome & Robust Shoots",
        "diseaseNameHi": "अदरक - रोगमुक्त स्वस्थ कंद व हरी पत्तियां",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Warm humid sub-tropical climate with rich loamy soil rich in organic matter",
        "optimalConditionsHi": "गर्म आर्द्र मौसम और जीवांश युक्त भुरभुरी दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Erect vigorous reed-like leafy pseudostems with vibrant dark green lanceolate leaves.",
            "Firm, plump, aromatic, golden-buff subterranean rhizomes with prominent pink buds.",
            "Sturdy white adventitious fibrous roots free of necrosis or discoloration."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Ginger Rhizome (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply green leaf mulch (30 tonnes/ha) at planting and repeated after 45 and 90 days."],
            "organicHi": ["बुवाई के समय और 45-90 दिन बाद हरी पत्तियों की मल्चिंग (पलवार) करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Earthing up soil around growing rhizomes to prevent greening and exposed rot."],
            "preventionHi": ["कंदों पर समय-समय पर मिट्टी चढ़ाते रहें ताकि कंद ढके रहें।"],
            "irrigation": ["Scheduled sprinkler or drip irrigation keeping soil moist but never soaked."],
            "irrigationHi": ["मिट्टी में केवल नमी रखें, कीचड़ न बनने दें।"]
        },
        "keywords": ["ginger", "adrak", "healthy", "rhizome", "clean"]
    },

    # ==========================================
    # VEGETABLES: CARROT (Daucus carota)
    # ==========================================
    {
        "id": "carrot_alternaria_blight",
        "crop": "Carrot",
        "cropHi": "गाजर",
        "category": "vegetables",
        "scientificName": "Daucus carota subsp. sativus",
        "diseaseName": "Carrot - Alternaria Leaf Blight",
        "diseaseNameHi": "गाजर - अल्टरनेरिया पत्ती झुलसा रोग",
        "pathogen": "Alternaria dauci (Kühn) Groves & Skolko",
        "pathogenType": "Fungal Pathogen (Pleosporaceae)",
        "pathogenTypeHi": "फफूंद रोगकारक",
        "confidence": 95.5,
        "severity": "severe",
        "spreadRisk": "High in warm humid weather; destroys carrot foliage making mechanical harvest impossible",
        "spreadRiskHi": "गर्म आर्द्र मौसम में पत्तियां सूख जाती हैं और गाजर की पैदावार घटती है",
        "optimalConditions": "20°C - 28°C with frequent rain or dew and prolonged foliar wetness >8 hours",
        "optimalConditionsHi": "20°C - 28°C तापमान और 8 घंटे से अधिक पत्तियों पर नमी",
        "imageUrl": "https://images.unsplash.com/photo-1598170845058-32b9d6a5da37?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Dark brown to black necrotic spots with chlorotic yellow halos on carrot leaflets.",
            "Older outer leaves infected first, curling, withering, and dying giving top a burned look.",
            "Petiole lesions cause leaves to break off when pulling roots during harvest."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 40.0, "label": "Alternaria Foliar Blight (95% Conf)", "confidence": 95.0}
        ],
        "remedies": {
            "organic": [
                "Hot water seed treatment at 50°C for 20 minutes before sowing.",
                "Foliar wash with Bacillus subtilis (5ml/L) or Trichoderma viride (10g/L)."
            ],
            "organicHi": [
                "बीज को 50°C गर्म पानी में 20 मिनट उपचारित करें।",
                "बैसिलस सबटिलिस (5 मिली/लीटर) अथवा ट्राइकोडर्मा का स्प्रे करें।"
            ],
            "chemical": [
                "Iprodione 50% WP @ 2.0g/L or Mancozeb 75% WP @ 2.5g/L.",
                "Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L."
            ],
            "chemicalHi": [
                "इप्रोडियोन 50% WP (2 ग्राम/लीटर) अथवा मैंकोजेब (2.5 ग्राम/लीटर) का छिड़काव करें।",
                "एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर) का स्प्रे करें।"
            ],
            "prevention": [
                "Rotate with non-umbelliferous crops (avoid celery, parsley, parsnip) for 2 years.",
                "Use certified disease-free treated seed."
            ],
            "preventionHi": [
                "धनिया और गाजर वर्गीय फसलों के साथ 2 साल का फसल चक्र अपनाएं।",
                "उपचारित प्रमाणित बीजों का ही उपयोग करें।"
            ],
            "irrigation": [
                "Avoid overhead irrigation in late afternoon."
            ],
            "irrigationHi": [
                "शाम के समय फव्वारा सिंचाई से बचें।"
            ]
        },
        "keywords": ["carrot", "gajar", "alternaria", "leaf blight", "foliar burn"]
    },
    {
        "id": "carrot_healthy",
        "crop": "Carrot",
        "cropHi": "गाजर",
        "category": "vegetables",
        "scientificName": "Daucus carota subsp. sativus",
        "diseaseName": "Carrot - Healthy Crisp Taproot & Feathery Tops",
        "diseaseNameHi": "गाजर - रोगमुक्त स्वस्थ लाल/नारंगी कंद व पत्तियां",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Cool sunny autumn and winter season with deep stone-free sandy loam",
        "optimalConditionsHi": "ठंडा मौसम और पत्थर-मुक्त गहरी भुरभुरी बलुई दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1598170845058-32b9d6a5da37?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Lush feathery upright dark green compound foliage free of spots.",
            "Long, straight, tapering, smooth, unblemished orange or red taproots without forking.",
            "Intact sweet crisp core without cracking or nematode galling."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Crisp Carrot (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply well-decomposed FYM @ 20 tonnes/ha during deep summer plowing."],
            "organicHi": ["गर्मियों की गहरी जुताई के समय 20 टन सड़ी गोबर खाद डालें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Thorough deep soil tilth to 30 cm depth to prevent crooked, forked roots."],
            "preventionHi": ["30 सेमी तक गहरी जुताई करें ताकि गाजर दोमुंही या टेढ़ी न हो।"],
            "irrigation": ["Uniform light furrow or drip irrigation to prevent root splitting and cracking."],
            "irrigationHi": ["समान रूप से हल्की सिंचाई करें ताकि गाजर फटे नहीं।"]
        },
        "keywords": ["carrot", "gajar", "healthy", "root", "clean"]
    },

    # ==========================================
    # VEGETABLES: SPINACH (Spinacia oleracea)
    # ==========================================
    {
        "id": "spinach_downy_mildew",
        "crop": "Spinach",
        "cropHi": "पालक",
        "category": "vegetables",
        "scientificName": "Spinacia oleracea",
        "diseaseName": "Spinach - Downy Mildew (Blue Mold)",
        "diseaseNameHi": "पालक - मृदुरोमिल फफूंद (ब्लू मोल्ड)",
        "pathogen": "Peronospora effusa (Kunze) Rabenh.",
        "pathogenType": "Oomycete Pathogen (Peronosporaceae)",
        "pathogenTypeHi": "ऊमाईसिट फफूंद",
        "confidence": 96.2,
        "severity": "severe",
        "spreadRisk": "Critical in cool damp weather; can devastate entire commercial green harvests overnight",
        "spreadRiskHi": "ठंडे आर्द्र मौसम में अत्यधिक विनाशकारी (रातों-रात पूरा खेत खराब)",
        "optimalConditions": "10°C - 18°C with relative humidity >90% and morning leaf wetness",
        "optimalConditionsHi": "10°C - 18°C तापमान, 90% से अधिक आर्द्रता और कोहरा",
        "imageUrl": "https://images.unsplash.com/photo-1576045057995-568f588f82fb?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Pale yellow to chlorotic irregular spots on upper leaf surfaces.",
            "Dense dull purplish-gray to violet downy fungal sporulation on lower leaf surface.",
            "Infected leaves turn yellow, blister, curl, turn brown, and rot rapidly."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 40.0, "label": "Downy Mildew Blue Mold (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Copper Hydroxide @ 2.0g/L or Bacillus subtilis (5ml/L) protective foliar wash.",
                "Avoid leaf wetness; practice wide plant spacing."
            ],
            "organicHi": [
                "कॉपर हाइड्रॉक्साइड (2 ग्राम/लीटर) अथवा बैसिलस सबटिलिस का छिड़काव करें।",
                "पौधों के बीच उचित दूरी रखें।"
            ],
            "chemical": [
                "Metalaxyl-M (Mefenoxam) @ 1.5ml/L or Fosetyl-Al @ 2.0g/L.",
                "Mandipropamid 23.4% SC @ 0.8ml/L or Dimethomorph 50% WP @ 1.0g/L."
            ],
            "chemicalHi": [
                "मेटालेक्सिल-एम (1.5 मिली/लीटर) अथवा फॉसेटाइल-अल का छिड़काव करें।",
                "डाइमेथोमॉर्फ (1 ग्राम/लीटर) का छिड़काव करें।"
            ],
            "prevention": [
                "Plant downy mildew race-resistant spinach varieties.",
                "Do not harvest wet leaves; dry greens immediately after harvest."
            ],
            "preventionHi": [
                "मृदुरोमिल प्रतिरोधी किस्मों की ही बुवाई करें।",
                "गीली पत्तियों की तुड़ाई न करें।"
            ],
            "irrigation": [
                "Drip irrigation or early morning furrow watering so leaves dry fast in sunlight."
            ],
            "irrigationHi": [
                "सुबह के समय ही पानी दें ताकि धूप निकलते ही पत्तियां सूख जाएं।"
            ]
        },
        "keywords": ["spinach", "palak", "downy mildew", "blue mold", "peronospora", "yellow patches"]
    },
    {
        "id": "spinach_healthy",
        "crop": "Spinach",
        "cropHi": "पालक",
        "category": "vegetables",
        "scientificName": "Spinacia oleracea",
        "diseaseName": "Spinach - Healthy Vibrant Green Foliage",
        "diseaseNameHi": "पालक - रोगमुक्त स्वस्थ व कोमल हरी पत्तियां",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Cool sunny winter weather with moisture-retentive fertile loam",
        "optimalConditionsHi": "ठंडा धूपदार मौसम और उपजाऊ दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1576045057995-568f588f82fb?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Crisp, succulent, deep vibrant green leaves with smooth or savoyed unblemished blades.",
            "Sturdy tender green petioles without spots or basal rotting.",
            "Vigorous clean taproot with white feeder root hairs."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Spinach Greens (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply vermicompost @ 2 tonnes/ha and spray vermiwash 5%."],
            "organicHi": ["केंचुआ खाद डालें और वर्मीवॉश (5%) का छिड़काव करें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Multi-cut harvesting: Cut outer leaves leaving crown intact for regrowth."],
            "preventionHi": ["निचली पत्तियों की कटाई करें ताकि नए पत्ते फिर से फूटें।"],
            "irrigation": ["Frequent light furrow watering keeping soil uniformly moist."],
            "irrigationHi": ["हल्की और नियमित सिंचाई करें ताकि पत्तियां कोमल रहें।"]
        },
        "keywords": ["spinach", "palak", "healthy", "greens", "clean"]
    },

    # ==========================================
    # FRUITS: PINEAPPLE (Ananas comosus)
    # ==========================================
    {
        "id": "pineapple_heart_rot",
        "crop": "Pineapple",
        "cropHi": "अनानास",
        "category": "fruits",
        "scientificName": "Ananas comosus",
        "diseaseName": "Pineapple - Heart Rot & Fruit Collapse",
        "diseaseNameHi": "अनानास - हार्ट रॉट व तना सड़न रोग",
        "pathogen": "Phytophthora nicotianae var. parasitica / P. cinnamomi",
        "pathogenType": "Oomycete Pathogen (Peronosporaceae)",
        "pathogenTypeHi": "ऊमाईसिट फफूंद (हार्ट रॉट)",
        "confidence": 96.0,
        "severity": "severe",
        "spreadRisk": "High in waterlogged acidic tropical soils and heavy monsoon deluges",
        "spreadRiskHi": "भारी मानसूनी बारिश और जलभराव वाले बगीचों में तेज फैलाव",
        "optimalConditions": "24°C - 30°C with saturated soil, poor drainage, and heavy tropical rain",
        "optimalConditionsHi": "24°C - 30°C तापमान और मिट्टी में पानी का ठहराव",
        "imageUrl": "https://images.unsplash.com/photo-1550258987-190a2d41a8ba?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Central heart leaves turn yellowish-red, lose turgor, and pull out effortlessly from plant center.",
            "Base of pulled heart leaves shows a water-soaked, soft, brownish-white rotting with distinct foul odor.",
            "Developing fruit collapses into a watery fermented rotting mass."
        ],
        "boundingBoxes": [
            {"x": 20.0, "y": 20.0, "w": 45.0, "h": 45.0, "label": "Pineapple Heart Rot (96% Conf)", "confidence": 96.0}
        ],
        "remedies": {
            "organic": [
                "Dip planting suckers/slips in Trichoderma harzianum (10g/L) for 20 minutes before planting.",
                "Apply 1% Bordeaux mixture to plant heart before rainy season."
            ],
            "organicHi": [
                "रोपाई से पहले अनानास के सकर्स को ट्राइकोडर्मा घोल में 20 मिनट डुबोएं।",
                "बारिश शुरू होने से पहले पौधे के मध्य भाग पर 1% बोर्डो मिश्रण डालें।"
            ],
            "chemical": [
                "Sucker Dip: Fosetyl-Al 80% WP (Aliette) @ 2.0g/L or Metalaxyl-Mancozeb @ 2.5g/L for 15 minutes.",
                "Foliar spray with Copper Oxychloride 50% WP @ 2.5g/L into the plant whorl."
            ],
            "chemicalHi": [
                "रोपाई पूर्व सकर्स को फॉसेटाइल-अल (2 ग्राम/लीटर) के घोल में डुबोएं।",
                "पौधे के बीच में कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) का स्प्रे करें।"
            ],
            "prevention": [
                "Plant on raised ridges or contour mounds with good natural drainage.",
                "Cure planting slips in full sun for 2 weeks before planting to heal cut wounds."
            ],
            "preventionHi": [
                "उठी हुई मेड़ों (Ridges) पर ही रोपाई करें ताकि जल निकासी बनी रहे।",
                "रोपने से पहले सकर्स को 2 हफ्ते धूप में सुखाएं ताकि घाव भर जाएं।"
            ],
            "irrigation": [
                "Avoid water stagnation around plant base at all times."
            ],
            "irrigationHi": [
                "पौधे की जड़ों के पास पानी बिल्कुल न रुकने दें।"
            ]
        },
        "keywords": ["pineapple", "ananas", "heart rot", "fruit rot", "phytophthora"]
    },
    {
        "id": "pineapple_healthy",
        "crop": "Pineapple",
        "cropHi": "अनानास",
        "category": "fruits",
        "scientificName": "Ananas comosus",
        "diseaseName": "Pineapple - Healthy Spiky Crown & Golden Fruit",
        "diseaseNameHi": "अनानास - रोगमुक्त स्वस्थ वृक्ष व सुनहरा फल",
        "pathogen": "None",
        "pathogenType": "Healthy",
        "pathogenTypeHi": "स्वस्थ",
        "confidence": 98.6,
        "severity": "mild",
        "spreadRisk": "Zero",
        "spreadRiskHi": "शून्य",
        "optimalConditions": "Warm tropical climate with sandy loam soil and moderate humidity",
        "optimalConditionsHi": "उष्णकटिबंधीय धूप और हल्की अम्लीय बलुई दोमट मिट्टी",
        "imageUrl": "https://images.unsplash.com/photo-1550258987-190a2d41a8ba?auto=format&fit=crop&w=800&q=80",
        "symptoms": [
            "Tough, waxy, trough-shaped dark green leaves arranged in a dense symmetrical rosette.",
            "Heavy, golden-yellow, cylindrical syncarp fruit with prominent fragrant eyes.",
            "Stiff, erect, healthy green apical crown without yellowing or tip necrosis."
        ],
        "boundingBoxes": [
            {"x": 15.0, "y": 15.0, "w": 70.0, "h": 70.0, "label": "Healthy Pineapple (99% Conf)", "confidence": 99.0}
        ],
        "remedies": {
            "organic": ["Apply 25 tonnes FYM per hectare and top-dress with wood ash (potassium source)."],
            "organicHi": ["गोबर की सड़ी खाद और लकड़ी की राख (पोटैशियम स्रोत) डालें।"],
            "chemical": ["No chemical treatment required."],
            "chemicalHi": ["किसी दवा की आवश्यकता नहीं है।"],
            "prevention": ["Mulching with black polythene to prevent weed growth and conserve moisture."],
            "preventionHi": ["काली प्लास्टिक मल्चिंग का उपयोग करें ताकि खरपतवार न पनपें।"],
            "irrigation": ["Light drip irrigation scheduled during fruit development."],
            "irrigationHi": ["फल बढ़ते समय हल्की ड्रिप सिंचाई दें।"]
        },
        "keywords": ["pineapple", "ananas", "healthy", "fruit", "crown", "clean"]
    }

]
