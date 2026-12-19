export const sampleScans = [
  {
    "id": "sample-tomato-early-blight",
    "name": "Tomato Foliage Specimen (Solanum lycopersicum)",
    "nameHi": "टमाटर की पत्ती (सोलनम लाइकोपर्सिकम)",
    "crop": "Tomato",
    "cropHi": "टमाटर",
    "category": "vegetables",
    "diseaseName": "Tomato - Early Blight",
    "diseaseNameHi": "टमाटर - अगेती झुलसा (Early Blight)",
    "pathogen": "Alternaria solani (Sorauer)",
    "pathogenType": "Fungal Pathogen (Pleosporaceae)",
    "pathogenTypeHi": "फफूंद रोगकारक (प्लिओस्पोरेसी)",
    "confidence": 94,
    "severity": "severe",
    "spreadRisk": "High (Conidial wind and rain-splash dispersal)",
    "spreadRiskHi": "उच्च (हवा और बारिश की बूंदों से तीव्र फैलाव)",
    "optimalConditions": "24°C - 29°C with prolonged foliar moisture (>85% RH)",
    "optimalConditionsHi": "24°C - 29°C तापमान और 85% से अधिक आर्द्रता",
    "imageUrl": "/samples/5_Tomato_Early_Blight.jpg",
    "boundingBoxes": [
      {
        "x": 28,
        "y": 24,
        "w": 32,
        "h": 30,
        "label": "Concentric Target Spot (94% Conf)"
      },
      {
        "x": 62,
        "y": 48,
        "w": 24,
        "h": 26,
        "label": "Marginal Chlorosis (89% Conf)"
      }
    ],
    "remedies": {
      "organic": [
        "Apply Bio-Fungicide: Spray Bacillus subtilis (Serenade ASO) at 5ml/L every 7 days.",
        "Neem Seed Kernel Extract (NSKE 5%): Apply cold-pressed neem oil (3ml/L) with mild surfactant at dusk.",
        "Trichoderma viride foliar wash: 10g/L bio-inoculant to suppress foliar fungal growth."
      ],
      "organicHi": [
        "जैव कवकनाशी का प्रयोग: बैसिलस सबटिलिस (5 मिली/लीटर) का प्रत्येक 7 दिन पर छिड़काव करें।",
        "नीम तेल घोल: शुद्ध नीम तेल (3 मिली/लीटर) शाम के समय पत्तियों पर छिड़कें।",
        "ट्राइकोडर्मा विरिडी जैव-घोल (10 ग्राम/लीटर) से पत्तियों को धोएं।"
      ],
      "chemical": [
        "Curative Spray: Mancozeb 75% WP @ 2.0g/L or Chlorothalonil 75% WP @ 2.5g/L.",
        "Systemic Rotation: Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L.",
        "Copper Protectant: Copper Oxychloride 50% WP @ 2.5g/L on lower stems."
      ],
      "chemicalHi": [
        "सटीक कवकनाशी: मैंकोजेब 75% WP (2 ग्राम/लीटर) अथवा क्लोरोथैलोनिल 75% WP का छिड़काव करें।",
        "प्रणालीगत कवकनाशी: एज़ोक्सीस्ट्रोबिन 18.2% + डिफेनोकोनाज़ोल 11.4% SC (1 मिली/लीटर)।",
        "कॉपर ऑक्सीक्लोराइड 50% WP (2.5 ग्राम/लीटर) का निचले तनों पर छिड़काव करें।"
      ],
      "prevention": [
        "Prune lower foliage: Remove any leaves within 15 cm of soil surface.",
        "Apply organic straw mulch around root zones.",
        "Implement minimum 3-year crop rotation excluding Solanaceous plants."
      ],
      "preventionHi": [
        "निचली पत्तियों की छंटाई: जमीन से 15 सेमी ऊंचाई तक की सभी पत्तियां हटा दें।",
        "जड़ों के आसपास पुआल की मल्चिंग बिछाएं।",
        "कम से कम 3 साल तक सोलेनेसी कुल (आलू, बैंगन, मिर्च) की फसलें न लगाएं।"
      ],
      "irrigation": [
        "Switch strictly to micro-drip fertigation. Never apply overhead sprinkler irrigation.",
        "Irrigate solely in early morning hours to allow rapid canopy drying."
      ],
      "irrigationHi": [
        "केवल ड्रिप सिंचाई अपनाएं, फव्वारा सिंचाई से पत्तियों को भीगने न दें।",
        "हमेशा सुबह के समय सिंचाई करें ताकि पत्तियां जल्दी सूख जाएं।"
      ]
    }
  },
  {
    "id": "sample-apple-scab",
    "name": "Apple Foliar Specimen (Malus domestica)",
    "nameHi": "सेब की पत्ती (मेलस डोमेस्टिका)",
    "crop": "Apple",
    "cropHi": "सेब",
    "category": "fruits",
    "diseaseName": "Apple - Apple Scab",
    "diseaseNameHi": "सेब - स्कैब रोग (Apple Scab)",
    "pathogen": "Venturia inaequalis (Cooke) G. Winter",
    "pathogenType": "Fungal Pathogen (Venturiaceae)",
    "pathogenTypeHi": "फफूंद रोगकारक (वेंचुरियासी)",
    "confidence": 95,
    "severity": "moderate",
    "spreadRisk": "Moderate to High via wind-borne ascospores in wet spring",
    "spreadRiskHi": "मध्यम से उच्च (वसंत ऋतु में हवा और नमी से फैलाव)",
    "optimalConditions": "16°C - 24°C with continuous foliar wetness >9 hours",
    "optimalConditionsHi": "16°C - 24°C तापमान और 9 घंटे से अधिक पत्ती गीलापन",
    "imageUrl": "/samples/1_Apple_Scab.jpg",
    "boundingBoxes": [
      {
        "x": 30,
        "y": 30,
        "w": 40,
        "h": 35,
        "label": "Olive-Green Velvety Scab Lesion (95%)"
      }
    ],
    "remedies": {
      "organic": [
        "Spray Lime Sulfur solution or wettable sulfur (3g/L) before pink bud stage.",
        "Apply Potassium bicarbonate (5g/L) upon initial lesion detection."
      ],
      "organicHi": [
        "पिंक बड अवस्था से पहले चूना-गंधक घोल या घुलनशील गंधक (3 ग्राम/लीटर) का छिड़काव करें।",
        "आरंभिक लक्षण दिखते ही पोटैशियम बाइकार्बोनेट (5 ग्राम/लीटर) का स्प्रे करें।"
      ],
      "chemical": [
        "Difenoconazole 25% EC @ 0.5ml/L or Myclobutanil 10% WP @ 1.0g/L.",
        "Captan 50% WP @ 2.5g/L or Dodine 65% WP @ 1.0g/L during early petal fall."
      ],
      "chemicalHi": [
        "डिफेनोकोनाज़ोल 25% EC (0.5 मिली/लीटर) अथवा माइक्लोबुटानिल 10% WP का छिड़काव करें।",
        "पंखुड़ी झड़ने के समय कैप्टन 50% WP (2.5 ग्राम/लीटर) का स्प्रे करें।"
      ],
      "prevention": [
        "Shred and rake fallen orchard leaves in autumn to prevent overwintering pseudothecia.",
        "Prune tree canopy annually for optimal sunlight penetration and rapid leaf drying."
      ],
      "preventionHi": [
        "पतझड़ में गिरी हुई पत्तियों को इकट्ठा कर नष्ट करें।",
        "बगीचे में छंटाई करें ताकि धूप और हवा का आवागमन सुचारू रहे।"
      ],
      "irrigation": [
        "Avoid overhead irrigation; maintain basin or drip irrigation."
      ],
      "irrigationHi": [
        "फव्वारा सिंचाई से बचें; थाला या ड्रिप सिंचाई अपनाएं।"
      ]
    }
  },
  {
    "id": "sample-corn-common-rust",
    "name": "Corn Foliage Specimen (Zea mays)",
    "nameHi": "मक्का की पत्ती (ज़िया मेज़)",
    "crop": "Corn (Maize)",
    "cropHi": "मक्का",
    "category": "leaves",
    "diseaseName": "Corn - Common Rust",
    "diseaseNameHi": "मक्का - रतुआ / रस्ट रोग (Common Rust)",
    "pathogen": "Puccinia sorghi Schwein.",
    "pathogenType": "Fungal Pathogen (Pucciniaceae)",
    "pathogenTypeHi": "फफूंद रोगकारक",
    "confidence": 92,
    "severity": "moderate",
    "spreadRisk": "High in cool, moist weather via windblown urediniospores",
    "spreadRiskHi": "ठंडे और नम मौसम में हवा द्वारा तेजी से प्रसार",
    "optimalConditions": "16°C - 23°C with high relative humidity (>95%)",
    "optimalConditionsHi": "16°C - 23°C तापमान और 95% से अधिक आर्द्रता",
    "imageUrl": "/samples/3_Corn_Common_Rust.jpg",
    "boundingBoxes": [
      {
        "x": 25,
        "y": 20,
        "w": 45,
        "h": 50,
        "label": "Golden-Brown Rust Pustule (92%)"
      }
    ],
    "remedies": {
      "organic": [
        "Foliar sulfur dust or wettable sulfur (3g/L) at early vegetative stages.",
        "Neem extract (5ml/L) spray to inhibit urediniospore germination."
      ],
      "organicHi": [
        "वानस्पतिक अवस्था में घुलनशील गंधक (3 ग्राम/लीटर) का छिड़काव करें।",
        "नीम का अर्क (5 मिली/लीटर) स्प्रे करें ताकि रतुआ के बीजाणु न पनपें।"
      ],
      "chemical": [
        "Azoxystrobin 18.2% + Difenoconazole 11.4% SC @ 1.0ml/L.",
        "Propiconazole 25% EC @ 1.0ml/L or Mancozeb 75% WP @ 2.5g/L."
      ],
      "chemicalHi": [
        "एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल (1 मिली/लीटर) का छिड़काव करें।",
        "प्रोपिकोनाज़ोल 25% EC (1 मिली/लीटर) अथवा मैंकोजेब (2.5 ग्राम/लीटर) स्प्रे करें।"
      ],
      "prevention": [
        "Plant rust-resistant hybrid cultivars.",
        "Ensure balanced nitrogen fertilization; excess nitrogen elevates vulnerability."
      ],
      "preventionHi": [
        "रतुआ प्रतिरोधी संकर किस्में ही लगाएं।",
        "संतुलित नाइट्रोजन दें; अत्यधिक यूरिया से रोग बढ़ता है।"
      ],
      "irrigation": [
        "Morning furrow irrigation; avoid splashing foliage late in the evening."
      ],
      "irrigationHi": [
        "सुबह के समय सिंचाई करें; शाम को पत्तियों पर पानी न पड़ने दें।"
      ]
    }
  },
  {
    "id": "sample-corn-northern-leaf-blight",
    "name": "Corn Specimen (Northern Leaf Blight)",
    "nameHi": "मक्का की पत्ती (उत्तरी झुलसा)",
    "crop": "Corn (Maize)",
    "cropHi": "मक्का",
    "category": "leaves",
    "diseaseName": "Corn - Northern Leaf Blight",
    "diseaseNameHi": "मक्का - उत्तरी पर्ण झुलसा (Northern Leaf Blight)",
    "pathogen": "Exserohilum turcicum (Pass.) K.J. Leonard & Suggs",
    "pathogenType": "Fungal Pathogen (Pleosporaceae)",
    "pathogenTypeHi": "फफूंद रोगकारक",
    "confidence": 90,
    "severity": "severe",
    "spreadRisk": "High in warm humid conditions causing cigar-shaped necrotic lesions",
    "spreadRiskHi": "गर्म व नम मौसम में सिगार के आकार के बड़े धब्बों का फैलाव",
    "optimalConditions": "18°C - 27°C with extended dew periods (6-18 hours)",
    "optimalConditionsHi": "18°C - 27°C तापमान और पत्तियों पर ओस का लंबा ठहराव",
    "imageUrl": "/samples/4_Corn_Northern_Leaf_Blight.jpg",
    "boundingBoxes": [
      {
        "x": 20,
        "y": 30,
        "w": 60,
        "h": 25,
        "label": "Cigar-Shaped Necrotic Lesion (90%)"
      }
    ],
    "remedies": {
      "organic": [
        "Trichoderma harzianum foliar application (10g/L).",
        "Copper hydroxide (2g/L) protective barrier."
      ],
      "organicHi": [
        "ट्राइकोडर्मा हरजियानम (10 ग्राम/लीटर) का छिड़काव करें।",
        "कॉपर हाइड्रॉक्साइड (2 ग्राम/लीटर) का सुरक्षात्मक स्प्रे करें।"
      ],
      "chemical": [
        "Pyraclostrobin 20% WG @ 1.0g/L or Azoxystrobin 23% SC @ 1.0ml/L.",
        "Mancozeb 75% WP @ 2.5g/L on lower foliage at first symptom appearance."
      ],
      "chemicalHi": [
        "पायराक्लोस्ट्रोबिन 20% WG (1 ग्राम/लीटर) अथवा एज़ोक्सीस्ट्रोबिन (1 मिली/लीटर)।",
        "लक्षण दिखते ही मैंकोजेब (2.5 ग्राम/लीटर) का निचली पत्तियों पर स्प्रे करें।"
      ],
      "prevention": [
        "Deep plowing of crop residues post-harvest to bury fungal conidia.",
        "Practice 2-year crop rotation with non-host legumes or oilseeds."
      ],
      "preventionHi": [
        "कटाई के बाद अवशेषों को गहरी जुताई से मिट्टी में दबा दें।",
        "दलहन या तिलहन के साथ 2 वर्षीय फसल चक्र अपनाएं।"
      ],
      "irrigation": [
        "Maintain uniform soil moisture; avoid ponding."
      ],
      "irrigationHi": [
        "खेत में पानी भरने न दें; उचित जल निकास रखें।"
      ]
    }
  },
  {
    "id": "sample-bell-pepper-bacterial-spot",
    "name": "Bell Pepper Foliar Specimen",
    "nameHi": "शिमला मिर्च की पत्ती",
    "crop": "Bell Pepper",
    "cropHi": "शिमला मिर्च",
    "category": "vegetables",
    "diseaseName": "Bell Pepper - Bacterial Leaf Spot",
    "diseaseNameHi": "शिमला मिर्च - जीवाणु धब्बा रोग (Bacterial Spot)",
    "pathogen": "Xanthomonas euvesicatoria / campestris",
    "pathogenType": "Bacterial Pathogen (Xanthomonadaceae)",
    "pathogenTypeHi": "जीवाणु रोगकारक",
    "confidence": 93,
    "severity": "moderate",
    "spreadRisk": "High in warm rainy periods through wind-driven water droplets",
    "spreadRiskHi": "गर्म बारिश के मौसम में पानी के छींटों से तेज प्रसार",
    "optimalConditions": "24°C - 30°C with high relative humidity (>80%)",
    "optimalConditionsHi": "24°C - 30°C तापमान और 80% से अधिक नमी",
    "imageUrl": "/samples/Bell_Pepper_Bacterial_Spot.jpg",
    "boundingBoxes": [
      {
        "x": 30,
        "y": 30,
        "w": 35,
        "h": 35,
        "label": "Angular Water-Soaked Bacterial Spot (93%)"
      }
    ],
    "remedies": {
      "organic": [
        "Spray Bacillus subtilis bio-agent (5ml/L) every 7 days.",
        "Copper Octanoate (soap) organic foliar bactericide."
      ],
      "organicHi": [
        "बैसिलस सबटिलिस जैव-कीटनाशक (5 मिली/लीटर) का हर 7 दिन पर छिड़काव करें।",
        "कॉपर सॉप आधारित जैविक जीवाणुनाशक का उपयोग करें।"
      ],
      "chemical": [
        "Copper Hydroxide 53.8% DF @ 2.0g/L + Streptocycline @ 0.1g/L.",
        "Copper Oxychloride 50% WP @ 2.5g/L."
      ],
      "chemicalHi": [
        "कॉपर हाइड्रॉक्साइड (2 ग्राम/लीटर) + स्ट्रेप्टोसाइक्लिन (1 ग्राम प्रति 10 लीटर पानी)।",
        "कॉपर ऑक्सीक्लोराइड 50% WP (2.5 ग्राम/लीटर) का छिड़काव करें।"
      ],
      "prevention": [
        "Use certified disease-free treated hybrid seed.",
        "Avoid working in field when foliage is wet to stop bacterial transfer."
      ],
      "preventionHi": [
        "प्रमाणित उपचारित बीज ही बोएं।",
        "पत्तियां गीली होने पर खेत में काम न करें ताकि जीवाणु न फैले।"
      ],
      "irrigation": [
        "Drip irrigation strictly. Avoid overhead sprinklers."
      ],
      "irrigationHi": [
        "केवल ड्रिप सिंचाई करें। फव्वारा सिंचाई न करें।"
      ]
    }
  },
  {
    "id": "sample-bhindi-yvmv",
    "name": "Okra Specimen (Abelmoschus esculentus)",
    "nameHi": "भिंडी की पत्ती (एबेलमोस्कस एस्कुलेंटस)",
    "crop": "Bhindi (Okra)",
    "cropHi": "भिंडी",
    "category": "vegetables",
    "diseaseName": "Bhindi - Yellow Vein Mosaic Virus (YVMV)",
    "diseaseNameHi": "भिंडी - पीला शिरा मोज़ेक रोग (YVMV)",
    "pathogen": "Bhendi Yellow Vein Mosaic Begomovirus (BYVMV)",
    "pathogenType": "Viral Pathogen (Geminiviridae)",
    "pathogenTypeHi": "विषाणु रोगकारक (सफेद मक्खी द्वारा प्रसारित)",
    "confidence": 97,
    "severity": "critical",
    "spreadRisk": "Critical - Transmitted rapidly by Whitefly (Bemisia tabaci)",
    "spreadRiskHi": "अत्यधिक गंभीर (सफेद मक्खी द्वारा तेजी से फैलता है)",
    "optimalConditions": "28°C - 38°C dry warm climate favorable for whitefly proliferation",
    "optimalConditionsHi": "28°C - 38°C गर्म मौसम में सफेद मक्खी का प्रकोप",
    "imageUrl": "/samples/Bhindi_Yellow_Vein_Mosaic_Real.jpg",
    "boundingBoxes": [
      {
        "x": 20,
        "y": 20,
        "w": 60,
        "h": 60,
        "label": "Yellow Vein Chlorosis (97%)"
      }
    ],
    "remedies": {
      "organic": [
        "Install Yellow Sticky Traps @ 15-20 traps per acre to trap vector whiteflies.",
        "Spray 5% Neem Seed Kernel Extract (NSKE) or Neem Oil (5ml/L) with soap.",
        "Immediately rouge out and burn infected plants showing early yellowing."
      ],
      "organicHi": [
        "सफेद मक्खी को फंसाने के लिए 15-20 पीले चिपचिपे कार्ड (Yellow Sticky Traps) लगाएं।",
        "नीम का तेल (5 मिली/लीटर) का नियमित छिड़काव करें।",
        "शुरुआती पीली पड़ी पत्तियों वाले पौधों को तुरंत उखाड़कर नष्ट करें।"
      ],
      "chemical": [
        "Imidacloprid 17.8% SL @ 0.5ml/L or Acetamiprid 20% SP @ 0.2g/L.",
        "Thiamethoxam 25% WG @ 0.3g/L or Diafenthiuron 50% WP @ 1.0g/L."
      ],
      "chemicalHi": [
        "इमिडाक्लोप्रिड 17.8% SL (0.5 मिली/लीटर) अथवा एसिटामिप्रिड (0.2 ग्राम/लीटर)।",
        "थियामेथोक्सम 25% WG (0.3 ग्राम/लीटर) का सफेद मक्खी नियंत्रण हेतु छिड़काव करें।"
      ],
      "prevention": [
        "Sow YVMV-resistant cultivars like Parbhani Kranti, Arka Anamika, or Kashi Kranti.",
        "Synchronize planting and maintain field sanitation."
      ],
      "preventionHi": [
        "रोग प्रतिरोधी किस्में (परभणी क्रांति, अर्का अनामिका, काशी क्रांति) ही बोएं।",
        "मेड़ों को खरपतवार मुक्त रखें।"
      ],
      "irrigation": [
        "Maintain uniform irrigation to minimize crop stress."
      ],
      "irrigationHi": [
        "पौधों को तनाव से बचाने के लिए समय पर सिंचाई करें।"
      ]
    }
  },
  {
    "id": "sample-mango-anthracnose",
    "name": "Mango Foliage Specimen (Mangifera indica)",
    "nameHi": "आम की पत्ती (मेंगिफेरा इंडिका)",
    "crop": "Mango",
    "cropHi": "आम",
    "category": "fruits",
    "diseaseName": "Mango - Anthracnose (Blossom Blight & Fruit Tear-Staining)",
    "diseaseNameHi": "आम - एन्थ्रेक्नोज / फल व बौर झुलसा",
    "pathogen": "Colletotrichum gloeosporioides (Penz.) Penz. & Sacc.",
    "pathogenType": "Fungal Pathogen (Glomerellaceae)",
    "pathogenTypeHi": "फफूंद रोगकारक",
    "confidence": 95,
    "severity": "severe",
    "spreadRisk": "High in monsoon rain causing shot-hole leaf drops and fruit rotting",
    "spreadRiskHi": "बरसात में पत्तियों में छेद और फल सड़न का भारी नुकसान",
    "optimalConditions": "24°C - 30°C with persistent rain and relative humidity >90%",
    "optimalConditionsHi": "24°C - 30°C तापमान और 90% से अधिक आर्द्रता",
    "imageUrl": "/samples/Mango_Anthracnose_Scientific.jpg",
    "boundingBoxes": [
      {
        "x": 25,
        "y": 25,
        "w": 40,
        "h": 40,
        "label": "Anthracnose Tear-Stain Lesion (95%)"
      }
    ],
    "remedies": {
      "organic": [
        "Bordeaux Mixture (1%) spray prior to flowering and after fruit set.",
        "Trichoderma viride bio-agent wash (10g/L) during monsoon."
      ],
      "organicHi": [
        "फूल आने से पहले और फल बनने के बाद 1% बोर्डो मिश्रण का छिड़काव करें।",
        "बरसात के समय ट्राइकोडर्मा विरिडी (10 ग्राम/लीटर) का स्प्रे करें।"
      ],
      "chemical": [
        "Azoxystrobin 23% SC @ 1.0ml/L or Difenoconazole 25% EC @ 0.5ml/L.",
        "Carbendazim 50% WP @ 1.0g/L or Mancozeb 75% WP @ 2.5g/L."
      ],
      "chemicalHi": [
        "एज़ोक्सीस्ट्रोबिन (1 मिली/लीटर) अथवा डिफेनोकोनाज़ोल (0.5 मिली/लीटर)।",
        "कार्बेंडाजिम 50% WP (1 ग्राम/लीटर) अथवा मैंकोजेब (2.5 ग्राम/लीटर) का छिड़काव करें।"
      ],
      "prevention": [
        "Prune dead twigs, mummified inflorescences and burn them.",
        "Hot water treatment of harvested fruits at 52°C for 5 minutes."
      ],
      "preventionHi": [
        "सूखी टहनियों और सड़े बौर को काटकर जला दें।",
        "फलों को तुड़ाई के बाद 52°C गर्म पानी में 5 मिनट उपचारित करें।"
      ],
      "irrigation": [
        "Stop irrigation 30 days before flowering to encourage uniform bloom."
      ],
      "irrigationHi": [
        "फूल आने से 1 महीना पहले सिंचाई रोक दें।"
      ]
    }
  },
  {
    "id": "sample-pomegranate-telya",
    "name": "Pomegranate Specimen (Punica granatum)",
    "nameHi": "अनार का फल (प्यूनिका ग्रेनेटम)",
    "crop": "Pomegranate",
    "cropHi": "अनार",
    "category": "fruits",
    "diseaseName": "Pomegranate - Bacterial Blight (Telya Disease)",
    "diseaseNameHi": "अनार - जीवाणु झुलसा / तेल्या रोग (Telya Disease)",
    "pathogen": "Xanthomonas axonopodis pv. punicae",
    "pathogenType": "Bacterial Pathogen (Xanthomonadaceae)",
    "pathogenTypeHi": "जीवाणु रोगकारक (जैंथोमोनास)",
    "confidence": 97,
    "severity": "critical",
    "spreadRisk": "Devastating - Causing up to 90% economic crop loss in Western India",
    "spreadRiskHi": "अत्यधिक विनाशकारी (महाराष्ट्र व राजस्थान में 90% तक फसल नुकसान)",
    "optimalConditions": "25°C - 35°C with intermittent rain showers and high humidity",
    "optimalConditionsHi": "25°C - 35°C तापमान, रुक-रुक कर बारिश और अधिक उमस",
    "imageUrl": "/samples/Pomegranate_Fruit_Real.jpg",
    "boundingBoxes": [
      {
        "x": 25,
        "y": 25,
        "w": 40,
        "h": 40,
        "label": "Telya Oily Spot Canker (97%)"
      }
    ],
    "remedies": {
      "organic": [
        "Bacteriophage or Bacillus subtilis bio-agent foliar wash (5ml/L).",
        "Bagging developing fruits with butter paper bags to prevent infection."
      ],
      "organicHi": [
        "बैसिलस सबटिलिस जैव-कीटनाशक (5 मिली/लीटर) का स्प्रे करें।",
        "फलों को बटर पेपर की थैलियों से ढकें ताकि बारिश का पानी न लगे।"
      ],
      "chemical": [
        "Streptocycline @ 0.5g/L + Copper Oxychloride 50% WP @ 2.5g/L.",
        "Bordeaux Mixture (1%) after defoliation and pre-monsoon flush."
      ],
      "chemicalHi": [
        "स्ट्रेप्टोसाइक्लिन (0.5 ग्राम/लीटर) + कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर)।",
        "मानसून से पहले 1% बोर्डो मिश्रण का सघन छिड़काव करें।"
      ],
      "prevention": [
        "Prune cankered branches 2 inches below infection and paste with 10% Bordeaux paste.",
        "Plant certified tissue-culture disease-free saplings."
      ],
      "preventionHi": [
        "प्रभावित टहनियों को काटकर बोर्डो पेस्ट (10%) का लेप लगाएं।",
        "प्रमाणित रोगमुक्त पौधे ही लगाएं।"
      ],
      "irrigation": [
        "Drip irrigation solely; avoid waterlogging in root zone."
      ],
      "irrigationHi": [
        "केवल ड्रिप सिंचाई करें; जड़ों में पानी न ठहरने दें।"
      ]
    }
  },
  {
    "id": "sample-papaya-ringspot",
    "name": "Papaya Specimen (Carica papaya)",
    "nameHi": "पपीते का फल व पत्ती (कैरिका पपाया)",
    "crop": "Papaya",
    "cropHi": "पपीता",
    "category": "fruits",
    "diseaseName": "Papaya - Ringspot Virus (PRSV)",
    "diseaseNameHi": "पपीता - रिंगस्पॉट विषाणु रोग (PRSV)",
    "pathogen": "Papaya Ringspot Potyvirus (PRSV)",
    "pathogenType": "Viral Pathogen (Potyviridae)",
    "pathogenTypeHi": "विषाणु रोगकारक (एफिड कीटों द्वारा प्रसारित)",
    "confidence": 96,
    "severity": "severe",
    "spreadRisk": "Critical - Transmitted non-persistently by aphids (Aphis gossypii)",
    "spreadRiskHi": "अत्यधिक गंभीर (माहू / एफिड कीटों द्वारा तेजी से फैलता है)",
    "optimalConditions": "22°C - 32°C warm weather favoring aphid migration",
    "optimalConditionsHi": "22°C - 32°C गर्म मौसम में एफिड कीटों की सक्रियता",
    "imageUrl": "/samples/Papaya_Ringspot_Virus_Real.jpg",
    "boundingBoxes": [
      {
        "x": 20,
        "y": 20,
        "w": 50,
        "h": 50,
        "label": "Concentric Ringspot Lesion (96%)"
      }
    ],
    "remedies": {
      "organic": [
        "Silver reflective plastic mulch to deter aphid vector landings.",
        "Foliar spray with 2% neem oil emulsion at 10-day intervals.",
        "Eradicate and burn infected plants immediately."
      ],
      "organicHi": [
        "एफिड कीटों को भगाने के लिए चांदी जैसी चमकदार प्लास्टिक मल्च बिछाएं।",
        "नीम तेल (2%) का 10 दिन के अंतराल पर छिड़काव करें।",
        "रोगग्रस्त पौधों को तुरंत काटकर जला दें।"
      ],
      "chemical": [
        "Imidacloprid 17.8% SL @ 0.5ml/L or Acetamiprid 20% SP @ 0.3g/L for vector control.",
        "Thiamethoxam 25% WG @ 0.3g/L."
      ],
      "chemicalHi": [
        "एफिड नियंत्रण के लिए इमिडाक्लोप्रिड (0.5 मिली/लीटर) का छिड़काव करें।",
        "थियामेथोक्सम 25% WG (0.3 ग्राम/लीटर) का स्प्रे करें।"
      ],
      "prevention": [
        "Grow barrier crops like border rows of corn, sorghum, or pigeon pea.",
        "Plant PRSV-tolerant varieties like Red Lady 786 in protected nets."
      ],
      "preventionHi": [
        "खेत की सीमा पर मक्का या ज्वार की 3-4 कतारें (बैरियर क्रॉप) लगाएं।",
        "नेट हाउस में रेड लेडी 786 जैसी सहनशील किस्में लगाएं।"
      ],
      "irrigation": [
        "Avoid flood irrigation; keep soil moist but well-drained."
      ],
      "irrigationHi": [
        "खेत में पानी जमा न होने दें; हल्की सिंचाई करें।"
      ]
    }
  },
  {
    "id": "sample-chilli-pepper-disease",
    "name": "Chilli Pepper Foliar Specimen",
    "nameHi": "मिर्च की पत्ती (कैप्सिकम एनम)",
    "crop": "Chilli",
    "cropHi": "मिर्च",
    "category": "vegetables",
    "diseaseName": "Chilli - Bacterial Leaf Spot & Blight",
    "diseaseNameHi": "मिर्च - जीवाणु पर्ण धब्बा व झुलसा",
    "pathogen": "Xanthomonas campestris pv. vesicatoria",
    "pathogenType": "Bacterial Pathogen",
    "pathogenTypeHi": "जीवाणु रोगकारक",
    "confidence": 94,
    "severity": "moderate",
    "spreadRisk": "High foliar damage during warm rainy weather",
    "spreadRiskHi": "बारिश में पत्तियों पर काले धब्बों का फैलाव",
    "optimalConditions": "25°C - 30°C with high relative humidity (>85%)",
    "optimalConditionsHi": "25°C - 30°C तापमान और 85% से अधिक आर्द्रता",
    "imageUrl": "/samples/Chilli_Pepper_Disease_Real.jpg",
    "boundingBoxes": [
      {
        "x": 25,
        "y": 25,
        "w": 40,
        "h": 40,
        "label": "Bacterial Spot Lesion (94%)"
      }
    ],
    "remedies": {
      "organic": [
        "Neem Seed Kernel Extract 5% spray every 10 days.",
        "Trichoderma viride root drenching and foliar spray (10g/L)."
      ],
      "organicHi": [
        "नीम के बीज का अर्क (5%) हर 10 दिन पर छिड़कें।",
        "ट्राइकोडर्मा विरिडी (10 ग्राम/लीटर) से जड़ों को तर करें।"
      ],
      "chemical": [
        "Copper Oxychloride 50% WP @ 2.5g/L + Streptocycline @ 0.1g/L.",
        "Kasugamycin 3% SL @ 2.0ml/L."
      ],
      "chemicalHi": [
        "कॉपर ऑक्सीक्लोराइड (2.5 ग्राम/लीटर) + स्ट्रेप्टोसाइक्लिन (1 ग्राम प्रति 10 लीटर पानी)।",
        "कासुगामाइसिन 3% SL (2 मिली/लीटर) का छिड़काव करें।"
      ],
      "prevention": [
        "Seed treatment with hot water (50°C for 25 min) or Thiram @ 3g/kg.",
        "Crop rotation away from Solanaceae crops for 2 years."
      ],
      "preventionHi": [
        "बीज को बोने से पहले थीरम (3 ग्राम/किलो) से उपचारित करें।",
        "2 साल तक मिर्च के खेत में आलू या टमाटर न लगाएं।"
      ],
      "irrigation": [
        "Drip irrigation to avoid wetting foliage."
      ],
      "irrigationHi": [
        "ड्रिप सिंचाई करें ताकि पत्तियां गीली न रहें।"
      ]
    }
  },
  {
    "id": "sample-potato-leaf",
    "name": "Potato Specimen (Solanum tuberosum)",
    "nameHi": "आलू की पत्ती (सोलनम ट्यूबरोसम)",
    "crop": "Potato",
    "cropHi": "आलू",
    "category": "vegetables",
    "diseaseName": "Potato - Late Blight (Foliar)",
    "diseaseNameHi": "आलू - पछेती झुलसा (Late Blight)",
    "pathogen": "Phytophthora infestans (Mont.) de Bary",
    "pathogenType": "Oomycete Water Mold",
    "pathogenTypeHi": "ओओमाइसेट जल कवक",
    "confidence": 96,
    "severity": "critical",
    "spreadRisk": "Critical - Devastates entire field in cool overcast weather within 72 hours",
    "spreadRiskHi": "अति-गंभीर (3 दिनों के भीतर पूरा खेत नष्ट हो सकता है)",
    "optimalConditions": "12°C - 20°C with relative humidity >90% and morning fog",
    "optimalConditionsHi": "12°C - 20°C तापमान, घना कोहरा और 90% से अधिक नमी",
    "imageUrl": "/samples/Potato_Leaf.jpg",
    "boundingBoxes": [
      {
        "x": 25,
        "y": 20,
        "w": 45,
        "h": 40,
        "label": "Water-Soaked Necrotic Lesion (96%)"
      }
    ],
    "remedies": {
      "organic": [
        "Spray 1% Bordeaux mixture before onset of overcast cloudy weather.",
        "Apply potassium phosphite booster (3ml/L) to enhance systemic resistance."
      ],
      "organicHi": [
        "बादल छाने की सूचना मिलते ही 1% बोर्डो मिश्रण का छिड़काव करें।",
        "पोटैशियम फास्फाइट (3 मिली/लीटर) से पौधे की रोग प्रतिरोधक क्षमता बढ़ाएं।"
      ],
      "chemical": [
        "Cymoxanil 8% + Mancozeb 64% WP @ 2.5g/L or Dimethomorph 50% WP @ 1.0g/L.",
        "Metalaxyl 8% + Mancozeb 64% WP @ 2.5g/L as preventative."
      ],
      "chemicalHi": [
        "साइमोक्सानिल + मैंकोजेब (2.5 ग्राम/लीटर) अथवा डाइमेथोमॉर्फ का छिड़काव करें।",
        "मेटालेक्सिल + मैंकोजेब (2.5 ग्राम/लीटर) का सुरक्षात्मक स्प्रे करें।"
      ],
      "prevention": [
        "Plant certified disease-free seed tubers.",
        "Destroy and bury infected potato foliage before tuber lifting."
      ],
      "preventionHi": [
        "प्रमाणित रोगमुक्त आलू बीज ही बोएं।",
        "आलू खुदाई से पहले संक्रमित बेलों को काटकर नष्ट करें।"
      ],
      "irrigation": [
        "Irrigate strictly in morning hours; avoid water stagnation in furrows."
      ],
      "irrigationHi": [
        "हमेशा सुबह सिंचाई करें; नालियों में पानी जमा न रहने दें।"
      ]
    }
  },
  {
    "id": "sample-watermelon-healthy",
    "name": "Watermelon Canopy Specimen",
    "nameHi": "तरबूज की बेल व पत्ती",
    "crop": "Watermelon",
    "cropHi": "तरबूज",
    "category": "fruits",
    "diseaseName": "Watermelon - Healthy Crop & Robust Foliage",
    "diseaseNameHi": "तरबूज - रोगमुक्त स्वस्थ बेल व रसीले फल",
    "pathogen": "None",
    "pathogenType": "Healthy",
    "pathogenTypeHi": "स्वस्थ",
    "confidence": 98,
    "severity": "mild",
    "spreadRisk": "Zero (Certified Healthy Field Specimen)",
    "spreadRiskHi": "शून्य (पूर्णतः स्वस्थ पौधा)",
    "optimalConditions": "24°C - 32°C warm sunny climate with balanced fertigation",
    "optimalConditionsHi": "24°C - 32°C भरपूर धूप व संतुलित पोषण",
    "imageUrl": "/samples/Watermelon_Crop_Real.jpg",
    "boundingBoxes": [
      {
        "x": 15,
        "y": 15,
        "w": 70,
        "h": 70,
        "label": "Healthy Foliar Canopy (99%)"
      }
    ],
    "remedies": {
      "organic": [
        "Maintain seaweed extract foliar nutrition (2ml/L) every 15 days.",
        "Apply vermicompost and Trichoderma viride around vine roots."
      ],
      "organicHi": [
        "हर 15 दिन पर सीवीड अर्क (2 मिली/लीटर) का पोषण स्प्रे करें।",
        "जड़ों के पास वर्मीकम्पोस्ट और ट्राइकोडर्मा डालें।"
      ],
      "chemical": [
        "No fungicides needed for healthy crop.",
        "Maintain balanced water-soluble 19:19:19 NPK fertigation."
      ],
      "chemicalHi": [
        "स्वस्थ फसल में किसी कवकनाशी की आवश्यकता नहीं है।",
        "संतुलित 19:19:19 घुलनशील खाद ड्रिप से दें।"
      ],
      "prevention": [
        "Continue straw mulching to keep developing melons off moist soil.",
        "Monitor for fruit flies and aphids using pheromone traps."
      ],
      "preventionHi": [
        "फलों को मिट्टी के संपर्क से बचाने हेतु पुआल की मल्चिंग जारी रखें।",
        "फल मक्खी हेतु फेरोमोन ट्रैप लगाएं।"
      ],
      "irrigation": [
        "Regular drip irrigation, reducing water 10 days before harvest for higher sweetness."
      ],
      "irrigationHi": [
        "तुड़ाई से 10 दिन पहले पानी कम करें ताकि मिठास बढ़ सके।"
      ]
    }
  }
];
