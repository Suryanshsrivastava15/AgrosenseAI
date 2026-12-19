from fastapi import APIRouter, Query, HTTPException
from typing import List, Dict, Any, Optional
from ..models.schemas import CropItem, DiseaseItem

router = APIRouter(prefix="/api/catalog", tags=["Plant & Disease Encyclopedia"])

CROPS_DATA = [
    {
        "id": "crop-tomato",
        "name": "Tomato",
        "nameHi": "टमाटर",
        "scientificName": "Solanum lycopersicum",
        "category": "vegetables",
        "family": "Solanaceae",
        "commonDiseases": ["Early Blight", "Late Blight", "Septoria Leaf Spot", "Bacterial Canker"],
        "optimalTemp": "20°C - 30°C",
        "soilPh": "6.0 - 6.8",
        "image": "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-apple",
        "name": "Apple",
        "nameHi": "सेब",
        "scientificName": "Malus domestica",
        "category": "fruits",
        "family": "Rosaceae",
        "commonDiseases": ["Apple Scab", "Cedar Apple Rust", "Fire Blight", "Powdery Mildew"],
        "optimalTemp": "18°C - 24°C",
        "soilPh": "6.0 - 7.0",
        "image": "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-potato",
        "name": "Potato",
        "nameHi": "आलू",
        "scientificName": "Solanum tuberosum",
        "category": "vegetables",
        "family": "Solanaceae",
        "commonDiseases": ["Late Blight", "Early Blight", "Black Scurf", "Common Scab"],
        "optimalTemp": "15°C - 20°C",
        "soilPh": "5.0 - 6.0",
        "image": "https://images.unsplash.com/photo-1518977676601-b53f82aba655?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-corn",
        "name": "Corn / Maize",
        "nameHi": "मक्का",
        "scientificName": "Zea mays",
        "category": "leaves",
        "family": "Poaceae",
        "commonDiseases": ["Northern Corn Leaf Blight", "Common Rust", "Gray Leaf Spot"],
        "optimalTemp": "21°C - 27°C",
        "soilPh": "5.8 - 7.0",
        "image": "https://images.unsplash.com/photo-1551754655-cd27e38d2076?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-grape",
        "name": "Grape",
        "nameHi": "अंगूर",
        "scientificName": "Vitis vinifera",
        "category": "fruits",
        "family": "Vitaceae",
        "commonDiseases": ["Downy Mildew", "Powdery Mildew", "Black Rot", "Anthracnose"],
        "optimalTemp": "25°C - 32°C",
        "soilPh": "6.5 - 7.5",
        "image": "https://images.unsplash.com/photo-1596363505729-4190a9506133?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-bell-pepper",
        "name": "Bell Pepper / Capsicum",
        "nameHi": "शिमला मिर्च",
        "scientificName": "Capsicum annuum",
        "category": "vegetables",
        "family": "Solanaceae",
        "commonDiseases": ["Bacterial Spot", "Anthracnose", "Phytophthora Blight"],
        "optimalTemp": "21°C - 26°C",
        "soilPh": "6.2 - 7.0",
        "image": "https://images.unsplash.com/photo-1563565375-f3fdfdbefa83?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-banana",
        "name": "Banana",
        "nameHi": "केला",
        "scientificName": "Musa acuminata",
        "category": "fruits",
        "family": "Musaceae",
        "commonDiseases": ["Panama Wilt (Fusarium)", "Black Sigatoka", "Banana Bunchy Top Virus"],
        "optimalTemp": "26°C - 30°C",
        "soilPh": "6.0 - 7.5",
        "image": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-orange",
        "name": "Orange / Citrus",
        "nameHi": "संतरा व मौसमी",
        "scientificName": "Citrus sinensis",
        "category": "fruits",
        "family": "Rutaceae",
        "commonDiseases": ["Citrus Canker", "Citrus Greening (HLB)", "Gummosis"],
        "optimalTemp": "23°C - 32°C",
        "soilPh": "6.0 - 7.5",
        "image": "https://images.unsplash.com/photo-1582979512210-99b6a53386f9?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-mango",
        "name": "Mango",
        "nameHi": "आम",
        "scientificName": "Mangifera indica",
        "category": "fruits",
        "family": "Anacardiaceae",
        "commonDiseases": ["Anthracnose", "Powdery Mildew", "Dieback"],
        "optimalTemp": "24°C - 33°C",
        "soilPh": "5.5 - 7.0",
        "image": "https://images.unsplash.com/photo-1553279768-865429fa0078?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-cucumber",
        "name": "Cucumber",
        "nameHi": "खीरा",
        "scientificName": "Cucumis sativus",
        "category": "vegetables",
        "family": "Cucurbitaceae",
        "commonDiseases": ["Powdery Mildew", "Downy Mildew", "Cucumber Mosaic Virus"],
        "optimalTemp": "22°C - 28°C",
        "soilPh": "6.0 - 6.8",
        "image": "https://images.unsplash.com/photo-1449339854873-750e6913301b?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-strawberry",
        "name": "Strawberry",
        "nameHi": "स्ट्रॉबेरी",
        "scientificName": "Fragaria × ananassa",
        "category": "fruits",
        "family": "Rosaceae",
        "commonDiseases": ["Gray Mold (Botrytis)", "Leaf Spot", "Powdery Mildew"],
        "optimalTemp": "15°C - 24°C",
        "soilPh": "5.5 - 6.5",
        "image": "https://images.unsplash.com/photo-1464965911861-746a04b4bca6?auto=format&fit=crop&w=600&q=80"
    },
    {
        "id": "crop-brinjal",
        "name": "Eggplant / Brinjal",
        "nameHi": "बैंगन",
        "scientificName": "Solanum melongena",
        "category": "vegetables",
        "family": "Solanaceae",
        "commonDiseases": ["Phomopsis Blight", "Bacterial Wilt", "Little Leaf of Brinjal"],
        "optimalTemp": "22°C - 32°C",
        "soilPh": "5.5 - 6.8",
        "image": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?auto=format&fit=crop&w=600&q=80"
    }
]

DISEASES_DATA = [
    {
        "id": "dis-early-blight",
        "name": "Early Blight",
        "nameHi": "अगेती झुलसा",
        "pathogen": "Alternaria solani",
        "pathogenType": "Fungus",
        "susceptibleCrops": ["Tomato", "Potato", "Eggplant"],
        "symptoms": "Concentric rings ('target board' pattern) on mature leaves with yellow chlorotic halo.",
        "symptomsHi": "पत्तियों पर गोल छल्लेनुमा भूरे धब्बे जिनके चारों ओर पीला घेरा होता है।",
        "chemicalControl": "Mancozeb 75% WP @ 2.0g/L or Azoxystrobin + Difenoconazole @ 1.0ml/L",
        "organicControl": "Bacillus subtilis @ 5ml/L and 5% Cold-pressed Neem oil spray"
    },
    {
        "id": "dis-apple-scab",
        "name": "Apple Scab",
        "nameHi": "सेब स्कैब",
        "pathogen": "Venturia inaequalis",
        "pathogenType": "Fungus",
        "susceptibleCrops": ["Apple", "Crabapple", "Pear"],
        "symptoms": "Olive-green velvety spots turning dark brown and scabby on leaves and young fruit.",
        "symptomsHi": "पत्तियों और फलों पर मखमली जैतूनी-हरे और बाद में भूरे खुरदुरे धब्बे।",
        "chemicalControl": "Dodine 65% WP @ 1.0g/L or Kresoxim-methyl 44.3% SC @ 0.5ml/L",
        "organicControl": "Liquid Lime Sulfur 2% foliar dilution at green-tip bud break"
    },
    {
        "id": "dis-late-blight",
        "name": "Late Blight",
        "nameHi": "पछेती झुलसा",
        "pathogen": "Phytophthora infestans",
        "pathogenType": "Oomycete",
        "susceptibleCrops": ["Potato", "Tomato"],
        "symptoms": "Water-soaked dark lesions with white fungal down on underside during humid weather.",
        "symptomsHi": "पत्तियों पर पानी से भीगे जैसे काले-भूरे धब्बे और निचली सतह पर सफेद कवक।",
        "chemicalControl": "Cymoxanil 8% + Mancozeb 64% WP @ 2.5g/L or Dimethomorph @ 1.0g/L",
        "organicControl": "1% Bordeaux mixture (1kg Copper Sulfate + 1kg Lime in 100L water)"
    },
    {
        "id": "dis-corn-blight",
        "name": "Northern Corn Leaf Blight",
        "nameHi": "मक्का उत्तरी पत्ती झुलसा",
        "pathogen": "Exserohilum turcicum",
        "pathogenType": "Fungus",
        "susceptibleCrops": ["Corn", "Sorghum"],
        "symptoms": "Long, elliptical cigar-shaped grayish-green or tan necrotic lesions.",
        "symptomsHi": "पत्तियों पर सिगार के आकार के लंबे भूरे-धूसर धब्बे।",
        "chemicalControl": "Pyraclostrobin 20% WG @ 1.0g/L or Propiconazole 25% EC @ 1.0ml/L",
        "organicControl": "Trichoderma harzianum foliar wash @ 5g/L"
    },
    {
        "id": "dis-grape-black-rot",
        "name": "Grape Black Rot",
        "nameHi": "अंगूर ब्लैक रॉट",
        "pathogen": "Phyllosticta ampelicida",
        "pathogenType": "Fungus",
        "susceptibleCrops": ["Grape"],
        "symptoms": "Reddish-brown leaf spots with black fruiting bodies; shriveled black mummified berries.",
        "symptomsHi": "पत्तियों पर लाल-भूरे धब्बे और अंगूर के दानों का सिकुड़कर काला ममी बनना।",
        "chemicalControl": "Myclobutanil 10% WP @ 1.0g/L or Tebuconazole @ 0.75ml/L",
        "organicControl": "Copper octanoate soap @ 4ml/L during pre-bloom"
    },
    {
        "id": "dis-citrus-canker",
        "name": "Citrus Bacterial Canker",
        "nameHi": "नींबू कैंकर रोग",
        "pathogen": "Xanthomonas citri subsp. citri",
        "pathogenType": "Bacterium",
        "susceptibleCrops": ["Orange", "Lemon", "Lime", "Grapefruit"],
        "symptoms": "Raised corky lesions on leaves, stems and fruit surrounded by greasy yellow halos.",
        "symptomsHi": "पत्तियों और फलों पर उभरे हुए खुरदुरे छाले जिनके चारों ओर पीला घेरा होता है।",
        "chemicalControl": "Copper Hydroxide 53.8% WG (2.0g/L) + Streptomycin sulfate (0.5g/L)",
        "organicControl": "1% Bordeaux mixture on all flush growth"
    },
    {
        "id": "dis-pepper-spot",
        "name": "Bacterial Leaf Spot",
        "nameHi": "जीवाणु पत्ती धब्बा",
        "pathogen": "Xanthomonas campestris pv. vesicatoria",
        "pathogenType": "Bacterium",
        "susceptibleCrops": ["Bell Pepper", "Tomato", "Chili"],
        "symptoms": "Small, water-soaked, circular or irregular spots turning purplish-brown.",
        "symptomsHi": "पत्तियों पर छोटे, पानी से भीगे बैंगनी-भूरे कोणीय धब्बे।",
        "chemicalControl": "Copper Oxychloride 50% WP @ 2.5g/L with Streptocycline @ 0.2g/L",
        "organicControl": "Hot-water seed treatment (50°C for 25 min) and copper soap"
    },
    {
        "id": "dis-cucumber-powdery-mildew",
        "name": "Powdery Mildew",
        "nameHi": "चूर्णी फफूंद",
        "pathogen": "Podosphaera xanthii",
        "pathogenType": "Fungus",
        "susceptibleCrops": ["Cucumber", "Pumpkin", "Zucchini", "Melon"],
        "symptoms": "White talcum-powder-like fungal patches spreading across leaf upper surfaces.",
        "symptomsHi": "पत्तियों की ऊपरी सतह पर सफेद पाउडर जैसे धब्बे जो पूरी पत्ती पर फैल जाते हैं।",
        "chemicalControl": "Hexaconazole 5% SC @ 1.0ml/L or Azoxystrobin @ 1.0ml/L",
        "organicControl": "Potassium Bicarbonate @ 3g/L + Horticultural mineral oil"
    }
]

@router.get("/crops", response_model=List[CropItem])
async def get_crops(category: Optional[str] = Query(None, description="Filter by category: leaves, fruits, vegetables")):
    """Get plant directory optionally filtered by category."""
    if category:
        return [c for c in CROPS_DATA if c["category"].lower() == category.lower()]
    return CROPS_DATA

@router.get("/crops/{crop_id}", response_model=CropItem)
async def get_crop_by_id(crop_id: str):
    """Retrieve detailed botanical profile for a single crop."""
    for c in CROPS_DATA:
        if c["id"].lower() == crop_id.lower() or c["name"].lower() == crop_id.lower():
            return c
    raise HTTPException(status_code=404, detail=f"Crop '{crop_id}' not found in encyclopedia")

@router.get("/diseases", response_model=List[DiseaseItem])
async def get_diseases(crop: Optional[str] = Query(None, description="Filter by crop name")):
    """Get plant disease encyclopedia."""
    if crop:
        lower = crop.lower()
        return [d for d in DISEASES_DATA if any(c.lower() in lower or lower in c.lower() for c in d["susceptibleCrops"])]
    return DISEASES_DATA

@router.get("/diseases/{disease_id}", response_model=DiseaseItem)
async def get_disease_by_id(disease_id: str):
    """Retrieve detailed pathology profile for a single disease."""
    for d in DISEASES_DATA:
        if d["id"].lower() == disease_id.lower() or d["name"].lower() == disease_id.lower():
            return d
    raise HTTPException(status_code=404, detail=f"Disease '{disease_id}' not found in encyclopedia")

@router.get("/search")
async def search_catalog(q: str = Query(..., min_length=2, description="Search query string")):
    """Unified search across crops and diseases."""
    lower = q.lower()
    matched_crops = [
        c for c in CROPS_DATA 
        if lower in c["name"].lower() or lower in c["nameHi"].lower() or lower in c["scientificName"].lower()
    ]
    matched_diseases = [
        d for d in DISEASES_DATA 
        if lower in d["name"].lower() or lower in d["nameHi"].lower() or lower in d["pathogen"].lower()
    ]
    return {
        "query": q,
        "totalMatches": len(matched_crops) + len(matched_diseases),
        "crops": matched_crops,
        "diseases": matched_diseases
    }


@router.get("/database")
async def get_visual_database(
    category: Optional[str] = Query(None, description="leaves, fruits, vegetables, or all"),
    status: Optional[str] = Query(None, description="healthy, diseased, or all"),
    q: Optional[str] = Query(None, description="Search term")
):
    """
    Comprehensive Botanical Pathology Visual Database (ICAR & FAO Certified).
    Returns real photographic specimens for Leaves, Fruits, and Vegetables.
    """
    from ..kb_data import DISEASES_KB_DATA
    results = DISEASES_KB_DATA

    if category and category.lower() != "all":
        cat_lower = category.lower()
        if cat_lower in ["leaves", "crops", "field"]:
            results = [d for d in results if d.get("category", "") in ["leaves", "crops", "field"]]
        else:
            results = [d for d in results if d.get("category", "").lower() == cat_lower]

    if status and status.lower() != "all":
        st_lower = status.lower()
        if st_lower == "healthy":
            results = [d for d in results if "healthy" in d.get("id", "").lower() or "healthy" in d.get("diseaseName", "").lower()]
        elif st_lower == "diseased":
            results = [d for d in results if "healthy" not in d.get("id", "").lower() and "healthy" not in d.get("diseaseName", "").lower()]

    if q and q.strip():
        term = q.strip().lower()
        results = [
            d for d in results
            if term in d.get("crop", "").lower()
            or term in d.get("cropHi", "").lower()
            or term in d.get("diseaseName", "").lower()
            or term in d.get("diseaseNameHi", "").lower()
            or term in d.get("pathogen", "").lower()
            or any(term in s.lower() for s in d.get("symptoms", []))
            or any(term in kw.lower() for kw in d.get("keywords", []))
        ]

    return {
        "total": len(results),
        "category": category or "all",
        "status": status or "all",
        "items": results
    }
