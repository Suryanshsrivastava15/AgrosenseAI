# 📄 AgroSense AI — Dataset Cards & Pathology Manifests
**Standard:** AgroSense AI Agricultural Pathology & Computer Vision Specifications  
**Governing Principles:** ICAR & FAO Phytosanitary Standards, CC-BY 4.0 Compliance

---

## 1. Primary Benchmark Leaf Dataset: PlantVillage (Foliar Diseases)

### 1.1 Metadata
- **Dataset Name:** PlantVillage
- **Source:** Penn State University / EPFL (Hughes & Salathé, 2015)
- **License:** Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0)
- **Total Images:** 54,305
- **Number of Classes:** 38
- **Category:** Foliar Leaves (`leaf`)
- **Input Resolution:** Native variable, standardized to 224x224 (MobileNetV2 / Edge) and 600x600 (EfficientNet-B7)
- **Intended Model:** `leaf-b7-v1` / `leaf-mobilenet-v1`
- **Intended Use:** Foliar pathogen classification across 14 commercial agricultural crops.

### 1.2 Crops and Disease Taxonomy (38 Classes)
1. **Apple (`Malus domestica`):** Apple Scab (`Venturia inaequalis`), Black Rot (`Botryosphaeria obtusa`), Cedar Apple Rust (`Gymnosporangium juniperi-virginianae`), Healthy Foliage.
2. **Blueberry (`Vaccinium corymbosum`):** Healthy Foliage.
3. **Cherry (`Prunus avium`):** Powdery Mildew (`Podosphaera clandestina`), Healthy Foliage.
4. **Corn / Maize (`Zea mays`):** Cercospora Leaf Spot & Gray Leaf Spot (`Cercospora zeae-maydis`), Common Rust (`Puccinia sorghi`), Northern Leaf Blight (`Exserohilum turcicum`), Healthy Foliage.
5. **Grape (`Vitis vinifera`):** Black Rot (`Guignardia bidwellii`), Esca / Black Measles (`Phaeomoniella chlamydospora`), Isariopsis Leaf Spot (`Pseudocercospora cladosporioides`), Healthy Foliage.
6. **Orange / Citrus (`Citrus sinensis`):** Huanglongbing / Citrus Greening (`Candidatus Liberibacter`).
7. **Peach (`Prunus persica`):** Bacterial Spot (`Xanthomonas arboricola pv. pruni`), Healthy Foliage.
8. **Bell Pepper (`Capsicum annuum`):** Bacterial Spot (`Xanthomonas campestris pv. vesicatoria`), Healthy Foliage.
9. **Potato (`Solanum tuberosum`):** Early Blight (`Alternaria solani`), Late Blight (`Phytophthora infestans`), Healthy Foliage.
10. **Raspberry (`Rubus idaeus`):** Healthy Foliage.
11. **Soybean (`Glycine max`):** Healthy Foliage.
12. **Squash (`Cucurbita pepo`):** Powdery Mildew (`Erysiphe cichoracearum`).
13. **Strawberry (`Fragaria × ananassa`):** Leaf Scorch (`Diplocarpon earlianum`), Healthy Foliage.
14. **Tomato (`Solanum lycopersicum`):** Bacterial Spot, Early Blight, Late Blight, Leaf Mold (`Passalora fulva`), Septoria Leaf Spot, Two-spotted Spider Mite, Target Spot (`Corynespora cassiicola`), Tomato Yellow Leaf Curl Virus (TYLCV), Tomato Mosaic Virus (ToMV), Healthy Foliage.

### 1.3 Dataset Limitations & Honest Boundary
- **Controlled Lab Backgrounds:** PlantVillage specimens were photographed mostly on uniform grey or light blue sheets under controlled laboratory lighting.
- **Foliar Exclusivity:** The dataset contains **leaves only**. It does NOT include fruit rot or subterranean root rot specimens. Models trained strictly on PlantVillage must never be falsely advertised as whole-fruit or tuber disease classifiers.

---

## 2. Multi-Organ Diagnostic Registry: Fruits & Vegetables Real-World Benchmark

### 2.1 Metadata
- **Source:** Authenticated Extension Pathology Photographs (USDA-ARS, ICAR-IIHR, Wikimedia Commons Peer-Reviewed Specimens)
- **License:** Public Domain / CC-BY 3.0 / CC-BY-SA 4.0
- **Category:** Leaves (`leaf`), Whole Fruits (`fruit`), Field Crops (`field_crop`)
- **Intended Model:** Multi-Domain Classifier & Multimodal RAG Grounding Engine

### 2.2 Verified Specimens in AgroSense AI Registry
| Specimen Filename | Crop | Organ | Condition / Pathogen | Source Provenance |
|---|---|---|---|---|
| `Mango_Anthracnose_Scientific.jpg` | Mango | Leaf & Fruit | Anthracnose (*Colletotrichum gloeosporioides*) | ICAR-CISH / USDA Extension |
| `Healthy_Mango_Leaves.jpg` | Mango | Foliage | Clean, Healthy Flush Foliage | Verified Agricultural Field Specimen |
| `Papaya_Ringspot_Virus_Real.jpg` | Papaya | Foliage & Fruit | Papaya Ringspot Potyvirus (PRSV) | USDA Agricultural Research Service |
| `Bhindi_Yellow_Vein_Mosaic_Real.jpg` | Okra (Bhindi) | Foliage | Yellow Vein Mosaic Virus (YVMV) | ICAR-IIVR Field Pathology |
| `Tomato_Early_Blight_Real.jpg` | Tomato | Foliage | Concentric ring blight (*Alternaria solani*) | USDA Pathology Collection |
| `Apple_Scab_Real.jpg` | Apple | Foliage | Velvety olive lesions (*Venturia inaequalis*) | Cornell Fruit Pathology Archive |
| `Chilli_Pepper_Disease_Real.jpg` | Chilli | Foliage | Bacterial Leaf Spot (*Xanthomonas*) | Florida Agronomic Extension |
| `Pomegranate_Fruit_Real.jpg` | Pomegranate | Fruit | Bacterial Blight / Telya (*Xanthomonas axonopodis*) | ICAR-NRCP Solapur |
| `Watermelon_Crop_Real.jpg` | Watermelon | Foliage & Vine | Healthy Vine & Foliage | Field Extension Specimen |
| `Healthy_Potato_Tubers.jpg` | Potato | Tuber | Clean, Certified Disease-Free Seed Tubers | ICAR-CPRI Shimla |

---

## 3. Data Integrity & Leakage Prevention Rules
1. **Zero Test Contamination:** No test image from `manifests/test.csv` may ever be fed into training, validation, or hyperparameter search pipelines.
2. **Stratified Partitioning:** Splits maintain the exact proportional class representation across train (70%), validation (15%), and test (15%).
3. **No Synthetic Augmentation on Test:** Test metrics are measured strictly on unaltered, genuine photographic samples.
