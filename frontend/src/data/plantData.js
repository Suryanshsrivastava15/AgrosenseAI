export const plantCatalog = [
  // FRUITS
  {
    id: 'fruit-apple-scab',
    name: 'Apple (Malus domestica)',
    hindiName: 'सेब (मेलस डोमेस्टिका)',
    category: 'fruits',
    status: 'diseased',
    diseaseName: 'Apple Scab',
    diseaseNameHi: 'सेब का स्कैब रोग',
    pathogen: 'Venturia inaequalis',
    pathogenType: 'Ascomycete Fungus',
    severity: 'moderate',
    riskLevel: 'Caution',
    imageUrl: 'https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Olive-green to velvety dark brown lesions on leaves and young fruit.',
      'Distortion, puckering, and early drop of infected foliage.',
      'Corky, cracked scab patches on mature fruit surface reducing market value.'
    ],
    symptomsHi: [
      'पत्तियों और छोटे फलों पर जैतून-हरे से मखमली भूरे रंग के धब्बे।',
      'पत्तियों का मुड़ना और असमय झड़ जाना।',
      'फलों पर खुरदरे, फटे हुए काले धब्बे जिससे फल की गुणवत्ता घट जाती है।'
    ],
    biologicalCycle: 'Overwinters as pseudothecia in dead leaves on the orchard floor; ascospores eject during wet spring thaws.',
    biologicalCycleHi: 'सर्दियों में गिरी हुई सूखी पत्तियों में जीवित रहता है; वसंत ऋतु में बारिश के दौरान बीजाणु फैलते हैं।',
    recommendedSpray: 'Dodine 65% WP or Kresoxim-methyl 44.3% SC applied during petal-fall and pink-bud stages.',
    recommendedSprayHi: 'डोडिन 65% WP अथवा क्रेक्सोक्सिम-मिथाइल 44.3% SC का कलियां खिलने के समय छिड़काव।',
    optimalTemp: '17°C - 24°C',
    humidityTrigger: '>85% continuous for 9 hours'
  },
  {
    id: 'fruit-grape-black-rot',
    name: 'Grape (Vitis vinifera)',
    hindiName: 'अंगूर (वाइटिस विनिफेरा)',
    category: 'fruits',
    status: 'diseased',
    diseaseName: 'Grape Black Rot',
    diseaseNameHi: 'अंगूर का ब्लैक रॉट रोग',
    pathogen: 'Phyllosticta ampelicida',
    pathogenType: 'Fungal Pathogen',
    severity: 'severe',
    riskLevel: 'High Risk',
    imageUrl: 'https://images.unsplash.com/photo-1596363505729-4190a9506133?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Small reddish-brown circular spots with dark borders on leaves.',
      'Small black pycnidia pimples forming concentric rings inside spots.',
      'Berries turn light brown, soften, then shrivel into hard, black mummies.'
    ],
    symptomsHi: [
      'पत्तियों पर लाल-भूरे गोल धब्बे जिनके किनारे गहरे रंग के होते हैं।',
      'धब्बों के अंदर छोटे काले दानों के छल्ले बन जाते हैं।',
      'अंगूर के दाने भूरे होकर सिकुड़ जाते हैं और काले ममीकृत हो जाते हैं।'
    ],
    biologicalCycle: 'Overwinters in berry mummies hanging on vines or fallen ground trash; spores spread by spring rain splash.',
    biologicalCycleHi: 'बेल पर लटके सूखे काले अंगूरों में रहता है; वसंत की बारिश की छींटों से फैलता है।',
    recommendedSpray: 'Myclobutanil 10% WP or Tebuconazole 25.9% EC every 10 to 14 days from pre-bloom.',
    recommendedSprayHi: 'माइक्लोबुटानिल 10% WP या टेबुकोनाज़ोल 25.9% EC का फूल आने से पहले हर 10-14 दिन में छिड़काव।',
    optimalTemp: '21°C - 27°C',
    humidityTrigger: '>80% RH'
  },
  {
    id: 'fruit-citrus-canker',
    name: 'Citrus / Orange (Citrus sinensis)',
    hindiName: 'नींबू व संतरा (सिट्रस साइनेंसिस)',
    category: 'fruits',
    status: 'diseased',
    diseaseName: 'Citrus Bacterial Canker',
    diseaseNameHi: 'नींबू का कैंकर रोग (जीवाणु जनित)',
    pathogen: 'Xanthomonas citri subsp. citri',
    pathogenType: 'Bacterium',
    severity: 'critical',
    riskLevel: 'Critical Outbreak',
    imageUrl: 'https://images.unsplash.com/photo-1582979512210-99b6a53386f9?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Raised corky lesions on both leaf surfaces surrounded by prominent yellow haloes.',
      'Crater-like rough pustules on fruit rinds and green twigs.',
      'Premature fruit drop and severe twig dieback.'
    ],
    symptomsHi: [
      'पत्तियों की दोनों सतहों पर उभरे हुए खुरदरे धब्बे जिनके चारों ओर पीला छल्ला होता है।',
      'फलों के छिलके और हरी टहनियों पर गड्ढेदार फफोले।',
      'समय से पहले फलों का गिरना और टहनियों का सूखना।'
    ],
    biologicalCycle: 'Bacteria enter through stomata and leafminer wounds; dispersed by wind-driven driving rain.',
    biologicalCycleHi: 'जीवाणु पत्तियों के रंध्रों और कीटों के घावों से प्रवेश करते हैं; तेज आंधी-बारिश से फैलते हैं।',
    recommendedSpray: 'Copper Hydroxide 53.8% WG combined with Kasugamycin 3% SL.',
    recommendedSprayHi: 'कॉपर हाइड्रोक्साइड 53.8% WG के साथ कासुगामाइसिन 3% SL का छिड़काव।',
    optimalTemp: '26°C - 35°C',
    humidityTrigger: 'Rainstorms + High RH'
  },
  {
    id: 'fruit-strawberry-healthy',
    name: 'Strawberry (Fragaria × ananassa)',
    hindiName: 'स्ट्रॉबेरी (स्वस्थ पौधा)',
    category: 'fruits',
    status: 'healthy',
    diseaseName: 'Healthy Specimen',
    diseaseNameHi: 'रोगमुक्त स्वस्थ पौधा',
    pathogen: 'None',
    pathogenType: 'Vigorous Chlorophyll Matrix',
    severity: 'healthy',
    riskLevel: 'Safe',
    imageUrl: 'https://images.unsplash.com/photo-1464965911861-746a04b4bca6?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Lush emerald green trifoliate leaves with crisp serrated margins.',
      'Stout central crown with vigorous white capillary root network.',
      'Unblemished floral petals and symmetrical conical fruit development.'
    ],
    symptomsHi: [
      'चमकीली हरी तीन पत्तियां जिनके किनारे साफ और स्वस्थ हैं।',
      'मजबूत तना (क्राउन) और स्वस्थ सफेद जड़ों का जाल।',
      'दागरहित फूल और संतुलित खूबसूरत फल विकास।'
    ],
    biologicalCycle: 'Active vegetative stolon reproduction and blooming phase under optimal photoperiod.',
    biologicalCycleHi: 'उचित धूप व तापमान में तेजी से बढ़ने और फूलने की अवस्था।',
    recommendedSpray: 'Maintenance bi-weekly application of cold-pressed seaweed kelp extract (2ml/L).',
    recommendedSprayHi: 'हर 14 दिन पर समुद्री शैवाल अर्क (2 मिली/लीटर) का सुरक्षात्मक छिड़काव।',
    optimalTemp: '18°C - 24°C',
    humidityTrigger: 'Moderate (55-70%)'
  },

  // VEGETABLES
  {
    id: 'veg-tomato-early-blight',
    name: 'Tomato (Solanum lycopersicum)',
    hindiName: 'टमाटर (सोलनम लाइकोपर्सिकम)',
    category: 'vegetables',
    status: 'diseased',
    diseaseName: 'Early Blight',
    diseaseNameHi: 'टमाटर का अगेती झुलसा',
    pathogen: 'Alternaria solani',
    pathogenType: 'Fungus',
    severity: 'severe',
    riskLevel: 'High Risk',
    imageUrl: 'https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Concentric target-board rings on older lower leaves surrounded by yellow chlorosis.',
      'Collar rot lesions girdling lower stems of transplants.',
      'Sunken dark leathery lesions at stem-end of ripening tomatoes.'
    ],
    symptomsHi: [
      'निचली पुरानी पत्तियों पर निशाने बोर्ड जैसे छल्लेदार गहरे धब्बे।',
      'पौधे के तने के निचले हिस्से पर काला घेरा पड़ना।',
      'टमाटर के डंठल के पास काले, धंसे हुए चमड़े जैसे धब्बे।'
    ],
    biologicalCycle: 'Survives in Solanaceous crop debris in topsoil; spores splash onto lower foliage in wet weather.',
    biologicalCycleHi: 'खेत की मिट्टी में पुरानी सड़ी पत्तियों में रहता है; बारिश की छींटों से निचली पत्तियों पर पहुंचता है।',
    recommendedSpray: 'Mancozeb 75% WP @ 2.5g/L or Azoxystrobin + Difenoconazole @ 1ml/L.',
    recommendedSprayHi: 'मैंकोजेब 75% WP (2.5 ग्राम/लीटर) या एज़ोक्सीस्ट्रोबिन + डिफेनोकोनाज़ोल का छिड़काव।',
    optimalTemp: '24°C - 29°C',
    humidityTrigger: '>85% RH with dew'
  },
  {
    id: 'veg-potato-late-blight',
    name: 'Potato (Solanum tuberosum)',
    hindiName: 'आलू (सोलनम ट्यूबरोसम)',
    category: 'vegetables',
    status: 'diseased',
    diseaseName: 'Late Blight (Famine Pathogen)',
    diseaseNameHi: 'आलू का पछेती झुलसा (अति-गंभीर)',
    pathogen: 'Phytophthora infestans',
    pathogenType: 'Oomycete',
    severity: 'critical',
    riskLevel: 'Critical Outbreak',
    imageUrl: 'https://images.unsplash.com/photo-1518977676601-b53f82aba655?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Irregular water-soaked greasy patches rapidly expanding into dark necrotic lesions.',
      'Delicate white fungal downy sporulation on lower leaf surface under humid conditions.',
      'Brown granular rot extending deep into potato flesh underneath the skin.'
    ],
    symptomsHi: [
      'पत्तियों पर पानी से भीगे जैसे धब्बे जो तेजी से काले होकर पूरी पत्ती को सुखा देते हैं।',
      'नमी वाले मौसम में पत्ती की निचली सतह पर सफेद फफूंद की परत।',
      'आलू के कंद के अंदर भूरे रंग की दानेदार सड़न।'
    ],
    biologicalCycle: 'Rapid 3-5 day asexual cycle producing millions of sporangia carried on damp winds for miles.',
    biologicalCycleHi: 'मात्र 3-5 दिनों में लाखों नए बीजाणु बनाकर हवा के साथ मीलों दूर फैल जाता है।',
    recommendedSpray: 'Cymoxanil 8% + Mancozeb 64% WP @ 2.5g/L or Dimethomorph 50% WP @ 1.5g/L.',
    recommendedSprayHi: 'साइमोक्सानिल + मैंकोजेब (2.5 ग्राम/लीटर) या डाइमथोमॉर्फ का तुरंत छिड़काव।',
    optimalTemp: '12°C - 22°C',
    humidityTrigger: '>90% RH with cool fog'
  },
  {
    id: 'veg-pepper-bacterial-spot',
    name: 'Bell Pepper (Capsicum annuum)',
    hindiName: 'शिमला मिर्च (कैप्सिकम एनम)',
    category: 'vegetables',
    status: 'diseased',
    diseaseName: 'Bacterial Leaf Spot',
    diseaseNameHi: 'शिमला मिर्च का जीवाणु धब्बा रोग',
    pathogen: 'Xanthomonas vesicatoria',
    pathogenType: 'Bacterium',
    severity: 'moderate',
    riskLevel: 'Caution',
    imageUrl: 'https://images.unsplash.com/photo-1596040033229-a9821ebd058d?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Small circular to angular water-soaked leaf spots turning necrotic dark brown.',
      'Pitted scab-like blister spots on green bell pepper pods.',
      'Defoliation of upper canopy leaving peppers exposed to sunscald.'
    ],
    symptomsHi: [
      'पत्तियों पर छोटे कोणीय पानी जैसे धब्बे जो बाद में गहरे भूरे हो जाते हैं।',
      'मिर्च के फलों पर खुरदरे फफोले जैसे धब्बे।',
      'ऊपरी पत्तियों का गिरना जिससे फल धूप में जलने लगते हैं।'
    ],
    biologicalCycle: 'Seed-borne and debris-surviving bacterium transmitted via farm implements and driving rain.',
    biologicalCycleHi: 'बीज व पुराने अवशेषों में जीवित रहता है; कृषि औजारों व बारिश से फैलता है।',
    recommendedSpray: 'Copper Oxychloride 50% WP + Streptomycin Sulphate 90:10 @ 0.5g/L.',
    recommendedSprayHi: 'कॉपर ऑक्सीक्लोराइड 50% WP + स्ट्रेप्टोमाइसिन सल्फेट (0.5 ग्राम/लीटर)।',
    optimalTemp: '24°C - 32°C',
    humidityTrigger: 'Rainstorms with warm winds'
  },
  {
    id: 'veg-cucumber-powdery-mildew',
    name: 'Cucumber (Cucumis sativus)',
    hindiName: 'खीरा (कुकुमिस सैटाइवस)',
    category: 'vegetables',
    status: 'diseased',
    diseaseName: 'Powdery Mildew',
    diseaseNameHi: 'खीरे का चूर्णिल आसिता (सफेद चूर्णी रोग)',
    pathogen: 'Podosphaera xanthii',
    pathogenType: 'Fungus',
    severity: 'moderate',
    riskLevel: 'Caution',
    imageUrl: 'https://images.unsplash.com/photo-1449339854873-750e6913301b?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'White talcum powder-like fungal patches on upper leaf surfaces and petioles.',
      'Leaves become chlorotic, turn crisp brown and brittle.',
      'Severely reduced fruit yield and premature vine senescence.'
    ],
    symptomsHi: [
      'पत्तियों की ऊपरी सतह और डंठल पर सफेद पाउडर जैसा चूर्ण दिखाई देना।',
      'पत्तियां पीली पड़कर सूखी और कुरकुरी हो जाती हैं।',
      'फलों का उत्पादन कम होना और बेल का जल्दी सूख जाना।'
    ],
    biologicalCycle: 'Wind-transported airborne conidia; unlike most fungi, thrives in high humidity without requiring free water on leaves.',
    biologicalCycleHi: 'हवा से फैलने वाला रोग; बिना पानी के केवल उच्च नमी में भी तेजी से फैलता है।',
    recommendedSpray: 'Potassium Bicarbonate organic wash (4g/L) or Penconazole 10% EC @ 0.5ml/L.',
    recommendedSprayHi: 'पोटैशियम बाइकार्बोनेट (4 ग्राम/लीटर) अथवा पेनकोनाज़ोल 10% EC का छिड़काव।',
    optimalTemp: '20°C - 28°C',
    humidityTrigger: 'Dry foliage + High atmospheric RH'
  },

  // CROPS
  {
    id: 'crop-corn-leaf-blight',
    name: 'Corn / Maize (Zea mays)',
    hindiName: 'मक्का (ज़िया मेज़)',
    category: 'crops',
    status: 'diseased',
    diseaseName: 'Northern Corn Leaf Blight (NCLB)',
    diseaseNameHi: 'मक्का का उत्तरी पत्ता झुलसा रोग',
    pathogen: 'Exserohilum turcicum',
    pathogenType: 'Fungus',
    severity: 'severe',
    riskLevel: 'High Risk',
    imageUrl: 'https://images.unsplash.com/photo-1551754655-cd27e38d2076?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Long, elliptical cigar-shaped grayish-green to tan lesions (2.5 to 15 cm long).',
      'Dark fungal sporulation inside lesions under damp weather conditions.',
      'Extensive loss of photosynthetic leaf area causing ear shrinkage.'
    ],
    symptomsHi: [
      'पत्तियों पर सिगार के आकार के लंबे (2.5 से 15 सेमी) भूरे-हरे धब्बे।',
      'नम मौसम में धब्बों के अंदर गहरे रंग के बीजाणु दिखाई देना।',
      'पत्तियों के सूखने से भुट्टे छोटे और कमजोर रह जाना।'
    ],
    biologicalCycle: 'Overwinters in corn residue; rain splash and wind currents lift conidia onto young canopy leaves.',
    biologicalCycleHi: 'खेत में बचे मक्के के डंठलों में रहता है; बारिश की छींटों से नई पत्तियों पर पहुंचता है।',
    recommendedSpray: 'Pyraclostrobin + Fluxapyroxad @ 1.5ml/L or Propiconazole 25% EC @ 1ml/L.',
    recommendedSprayHi: 'पायराक्लोस्ट्रोबिन + फ्लक्सापायरोक्साड या प्रोपिकोनाज़ोल 25% EC का छिड़काव।',
    optimalTemp: '18°C - 27°C',
    humidityTrigger: '>6 hours leaf wetness'
  },
  {
    id: 'crop-wheat-stripe-rust',
    name: 'Wheat (Triticum aestivum)',
    hindiName: 'गेहूं (ट्रिटिकम एस्टिवम)',
    category: 'crops',
    status: 'diseased',
    diseaseName: 'Stripe Rust / Yellow Rust',
    diseaseNameHi: 'गेहूं का पीला रतुआ (येलो रस्ट)',
    pathogen: 'Puccinia striiformis f. sp. tritici',
    pathogenType: 'Basidiomycete Fungus',
    severity: 'critical',
    riskLevel: 'Critical Outbreak',
    imageUrl: 'https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Parallel linear stripes of bright yellow-orange uredinial pustules along leaf veins.',
      'Chlorotic stripes across flag leaves leading to grain shriveling.',
      'Entire field can display yellow scorched appearance within 10 days.'
    ],
    symptomsHi: [
      'पत्ती की नसों के साथ-साथ चमकीले पीले-नारंगी पाउडर की समानांतर धारियां।',
      'झंडा पत्ती (Flag leaf) के सूखने से दानों का सिकुड़ जाना।',
      'पूरा खेत 10 दिनों में पीला झुलसा हुआ दिखने लगता है।'
    ],
    biologicalCycle: 'Urediniospores can travel hundreds of kilometers on high altitude jet streams; rapid polycyclic infection.',
    biologicalCycleHi: 'इसके बीजाणु तेज हवाओं के साथ सैकड़ों किलोमीटर दूर तक उड़कर फैल सकते हैं।',
    recommendedSpray: 'Tebuconazole 25.9% EC @ 1.0ml/L or Azoxystrobin 18.2% + Cyproconazole 7.3% SC.',
    recommendedSprayHi: 'टेबुकोनाज़ोल 25.9% EC (1 मिली/लीटर) या प्रोपिकोनाज़ोल का तुरंत छिड़काव।',
    optimalTemp: '10°C - 16°C',
    humidityTrigger: 'Cool damp nights with dew'
  },
  {
    id: 'crop-rice-blast',
    name: 'Rice / Paddy (Oryza sativa)',
    hindiName: 'धान / चावल (ओराइज़ा सैटाइवा)',
    category: 'crops',
    status: 'diseased',
    diseaseName: 'Rice Blast (Magnaporthe)',
    diseaseNameHi: 'धान का ब्लास्ट / झोंका रोग',
    pathogen: 'Magnaporthe oryzae',
    pathogenType: 'Ascomycete Fungus',
    severity: 'critical',
    riskLevel: 'Critical Outbreak',
    imageUrl: 'https://images.unsplash.com/photo-1536304929831-ee1ca9d44906?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Diamond or spindle-shaped lesions with grayish centers and brown reddish borders.',
      'Neck blast: Inflorescence stem turns black, breaking off and causing empty chaffy panicles.',
      'Node blast causing stem lodging before grain maturity.'
    ],
    symptomsHi: [
      'पत्तियों पर नाव या धुरी के आकार के धब्बे जिनका केंद्र राख जैसे रंग का होता है।',
      'गर्दन तोड़ (नेक ब्लास्ट): बाली की गर्दन काली पड़कर टूट जाती है और दाने नहीं बनते।',
      'गांठों पर संक्रमण जिससे धान का पौधा गिर जाता है।'
    ],
    biologicalCycle: 'Appressorium creates extreme mechanical pressure (up to 8 MPa) to puncture rice cuticle.',
    biologicalCycleHi: 'कवक की विशेष संरचना पत्ती की बाहरी त्वचा को भेदकर अंदर प्रवेश करती है।',
    recommendedSpray: 'Tricyclazole 75% WP @ 0.6g/L or Isoprothiolane 40% EC @ 1.5ml/L.',
    recommendedSprayHi: 'ट्राइसाइक्लाज़ोल 75% WP (0.6 ग्राम/लीटर) अथवा आइसोप्रोथियोलेन 40% EC का छिड़काव।',
    optimalTemp: '24°C - 28°C',
    humidityTrigger: '>90% RH with prolonged dew'
  },
  {
    id: 'crop-soybean-healthy',
    name: 'Soybean (Glycine max)',
    hindiName: 'सोयाबीन (ग्लाइसिन मैक्स)',
    category: 'crops',
    status: 'healthy',
    diseaseName: 'Healthy Canopy Reference',
    diseaseNameHi: 'स्वस्थ फसल संदर्भ',
    pathogen: 'None',
    pathogenType: 'Vigorous Nodulating Legume',
    severity: 'healthy',
    riskLevel: 'Safe',
    imageUrl: 'https://images.unsplash.com/photo-1595974482597-4b8da8879bc5?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Broad trifoliate leaflets with robust pubescence and vibrant deep green pigment.',
      'Active pink/red leghaemoglobin in root Bradyrhizobium nodules.',
      'High pod-load set with uniform seed filling.'
    ],
    symptomsHi: [
      'गहरी हरी तीन पत्तियां जिन पर बारीक रोएं और भरपूर क्लोरोफिल होता है।',
      'जड़ों में नाइट्रोजन स्थिरीकरण करने वाली स्वस्थ गुलाबी ग्रंथियां (नोड्यूल्स)।',
      'फलियों का भरपूर और एकसमान विकास।'
    ],
    biologicalCycle: 'Active pod-fill stage with optimized biological nitrogen fixation.',
    biologicalCycleHi: 'उचित जैविक नाइट्रोजन स्थिरीकरण के साथ फलियों के भरने की अवस्था।',
    recommendedSpray: 'Foliar micronutrient complex (Zinc + Boron + Molybdenum) at flowering onset.',
    recommendedSprayHi: 'फूल आने के समय सूक्ष्म पोषक तत्व (जिंक + बोरॉन) का छिड़काव।',
    optimalTemp: '22°C - 30°C',
    humidityTrigger: 'Balanced (60-75%)'
  },

  // LEAVES REFERENCE
  {
    id: 'leaf-soybean-rust',
    name: 'Soybean Foliar Rust (Phakopsora)',
    hindiName: 'सोयाबीन पत्ती रतुआ (फकोस्पोरा)',
    category: 'leaves',
    status: 'diseased',
    diseaseName: 'Asian Soybean Rust (ASR)',
    diseaseNameHi: 'एशियाई सोयाबीन रतुआ रोग',
    pathogen: 'Phakopsora pachyrhizi',
    pathogenType: 'Basidiomycete Fungus',
    severity: 'severe',
    riskLevel: 'High Risk',
    imageUrl: 'https://images.unsplash.com/photo-1530595467537-0b5996c41f2d?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Minute tan to dark brown polygonal lesions primarily on underside of lower leaves.',
      'Volcano-shaped raised uredinia pustules releasing clouds of tan spores.',
      'Premature defoliation resulting in catastrophic yield drops up to 80%.'
    ],
    symptomsHi: [
      'निचली पत्तियों की निचली सतह पर छोटे बहुकोणीय भूरे धब्बे।',
      'ज्वालामुखी जैसे उभरे हुए फफोले जिनसे पाउडर जैसे बीजाणु निकलते हैं।',
      'पत्तियों का तेजी से झड़ना जिससे 80% तक फसल नुकसान हो सकता है।'
    ],
    biologicalCycle: 'Wind-dispersed urediniospores with rapid 9-day cycle under canopy humidity.',
    biologicalCycleHi: 'हवा से उड़ने वाले बीजाणु जो अनुकूल नमी में 9 दिनों में पूरी फसल को घेर लेते हैं।',
    recommendedSpray: 'Tebuconazole 25.9% EC + Azoxystrobin 11% SC @ 1.25ml/L.',
    recommendedSprayHi: 'टेबुकोनाज़ोल + एज़ोक्सीस्ट्रोबिन का संयुक्त सुरक्षात्मक छिड़काव।',
    optimalTemp: '18°C - 26°C',
    humidityTrigger: '>6 hours leaf dew'
  },
  {
    id: 'leaf-olive-peacock-spot',
    name: 'Olive Tree Leaf (Olea europaea)',
    hindiName: 'जैतून की पत्ती (ओलिया यूरोपिया)',
    category: 'leaves',
    status: 'diseased',
    diseaseName: 'Olive Peacock Spot (Spilocaea)',
    diseaseNameHi: 'जैतून का मोर-पंख धब्बा रोग',
    pathogen: 'Spilocaea oleaginea',
    pathogenType: 'Fungus',
    severity: 'moderate',
    riskLevel: 'Caution',
    imageUrl: 'https://images.unsplash.com/photo-1508746829417-e6f548d8d6ed?auto=format&fit=crop&w=800&q=80',
    symptoms: [
      'Circular concentric dark green to black eye spots resembling peacock feathers.',
      'Yellow chlorotic halos surrounding lesions on the upper leaf blade.',
      'Massive premature leaf shedding leading to biennial bearing failure.'
    ],
    symptomsHi: [
      'पत्ती पर मोर के पंख की आंख जैसे गोल गहरे हरे-काले छल्लेदार धब्बे।',
      'धब्बों के चारों तरफ चमकीला पीला घेरा।',
      'पत्तियों का भारी संख्या में गिरना जिससे फल उत्पादन प्रभावित होता है।'
    ],
    biologicalCycle: 'Conidia spread through water splash during damp Mediterranean autumns and winters.',
    biologicalCycleHi: 'बारिश और ओस के पानी से पतझड़ और सर्दियों में फैलता है।',
    recommendedSpray: 'Bordeaux mixture 1% or Copper Hydroxide 50% WP in autumn and early spring.',
    recommendedSprayHi: 'बोर्डो मिश्रण 1% अथवा कॉपर हाइड्रोक्साइड 50% WP का शरद ऋतु में छिड़काव।',
    optimalTemp: '15°C - 20°C',
    humidityTrigger: '>14 hours free moisture'
  }
];
