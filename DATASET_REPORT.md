# 🌾 AgroSense AI — Dataset Audit & Provenance Report
**Date:** September 2026  
**Standards:** ICAR & FAO Phytosanitary Compliance  
**Author:** AgroSense AI Core Engineering Team  

---

## 1. Executive Dataset Summary
AgroSense AI utilizes two strictly separated, verified dataset collections:
1. **The PlantVillage Benchmark Dataset:** Academic, controlled foliar disease benchmark for leaf-level classification.
2. **The AgroSense Real-World Photographic Extension Registry:** Multi-organ field specimens capturing leaves, fruits, and field crops photographed under diverse natural lighting and real farm conditions.

---

## 2. Benchmark Foliar Dataset: PlantVillage

| Property | Value |
|---|---|
| **Original Dataset Name** | PlantVillage |
| **Originating Institution** | Penn State University & EPFL (Hughes & Salathé, 2015) |
| **Licensing** | Creative Commons Attribution-ShareAlike 4.0 International (CC BY-SA 4.0) |
| **Total Images in Corpus** | 54,305 photographic specimens |
| **Number of Classes** | 38 pathological & healthy classes |
| **Supported Crops (14)** | Apple, Blueberry, Cherry, Corn (Maize), Grape, Orange (Citrus), Peach, Bell Pepper, Potato, Raspberry, Soybean, Squash, Strawberry, Tomato |
| **Standard Image Size** | 224 x 224 (Edge/MobileNet) and 600 x 600 (EfficientNet-B7) |
| **Normalization** | Standard ImageNet: Mean `[0.485, 0.456, 0.406]`, Std `[0.229, 0.224, 0.225]` |
| **Split Structure** | Train: 70% (38,013) \| Validation: 15% (8,146) \| Test: 15% (8,146) |
| **Frozen Baseline Metrics** | Accuracy: 94.18% \| Precision: 94.46% \| Recall: 94.18% \| F1: 94.17% |

### Important Architectural Boundary:
PlantVillage is strictly a **foliar leaf** dataset. It does NOT contain whole fruits, post-harvest fruit rots, or subterranean root diseases. AgroSense AI models trained on PlantVillage are registered with `image_type: "leaf"` and are never presented as fruit or vegetable rot models without verified multi-organ data.

---

## 3. Real-World Multi-Organ Photographic Test Registry
Located at `sample_test_images/` with deterministic metadata in `ml/datasets/manifests/`.

| File Name | Crop | Organ | Disease Condition | Pathogen | Provenance Source |
|---|---|---|---|---|---|
| `1_Apple_Scab.jpg` | Apple | Leaf | Apple Scab | *Venturia inaequalis* | PlantVillage Specimen |
| `3_Corn_Common_Rust.jpg` | Corn | Leaf | Common Rust | *Puccinia sorghi* | PlantVillage Specimen |
| `4_Corn_Northern_Leaf_Blight.jpg` | Corn | Leaf | Northern Leaf Blight | *Exserohilum turcicum* | PlantVillage Specimen |
| `5_Tomato_Early_Blight.jpg` | Tomato | Leaf | Early Blight | *Alternaria solani* | PlantVillage Specimen |
| `Apple_Scab_Real.jpg` | Apple | Leaf | Apple Scab | *Venturia inaequalis* | Real Extension Pathology |
| `Apple_Specimen.jpg` | Apple | Leaf | Apple Scab | *Venturia inaequalis* | Real Extension Pathology |
| `Bell_Pepper_Bacterial_Spot.jpg` | Bell Pepper | Leaf | Bacterial Spot | *Xanthomonas campestris* | PlantVillage Specimen |
| `Bhindi_Yellow_Vein_Mosaic_Real.jpg` | Okra (Bhindi) | Leaf | Yellow Vein Mosaic | Begomovirus (YVMV) | ICAR-IIVR Specimen |
| `Chilli_Pepper_Disease_Real.jpg` | Chilli | Leaf | Bacterial Leaf Spot | *Xanthomonas* spp. | Agricultural Extension |
| `Corn_Common_Rust.jpg` | Corn | Leaf | Common Rust | *Puccinia sorghi* | Agricultural Extension |
| `Healthy_Mango_Leaves.jpg` | Mango | Leaf | Healthy Canopy | None | Certified Field Specimen |
| `Healthy_Potato_Tubers.jpg` | Potato | Tuber | Clean Seed Tuber | None | ICAR-CPRI Specimen |
| `Mango_Anthracnose_Fruit.jpg` | Mango | Fruit | Fruit Tear Stain Anthracnose | *Colletotrichum gloeosporioides* | ICAR-CISH Specimen |
| `Mango_Anthracnose_Scientific.jpg` | Mango | Leaf | Foliar Shot-hole Anthracnose | *Colletotrichum gloeosporioides* | ICAR-CISH Specimen |
| `Mango_Powdery_Mildew.jpg` | Mango | Leaf | Powdery Mildew | *Oidium mangiferae* | Field Pathology Specimen |
| `Papaya_Ringspot_Virus_Real.jpg` | Papaya | Leaf/Fruit | Ringspot Virus | Papaya ringspot virus (PRSV) | USDA-ARS Specimen |
| `Pomegranate_Fruit_Real.jpg` | Pomegranate | Fruit | Bacterial Blight (Telya) | *Xanthomonas axonopodis* | ICAR-NRCP Specimen |
| `Potato_Leaf.jpg` | Potato | Leaf | Healthy Foliage | None | PlantVillage Specimen |
| `Tomato_Early_Blight_Real.jpg` | Tomato | Leaf | Concentric Ring Blight | *Alternaria solani* | Extension Pathology Specimen |
| `Watermelon_Crop_Real.jpg` | Watermelon | Vine/Leaf | Healthy Vine | None | Field Specimen |

---

## 4. Manifest Integrity & Leakage Prevention
Manifests are deterministically generated in `ml/datasets/manifests/`:
- `train.csv` (12 verified reference specimens)
- `validation.csv` (4 reference specimens)
- `test.csv` (4 strictly reserved test specimens)

### Leakage Guarantees:
- **No Test Sample Exposure:** Samples in `test.csv` (`Apple_Scab_Real.jpg`, `Tomato_Early_Blight_Real.jpg`, `Chilli_Pepper_Disease_Real.jpg`, `Mango_Anthracnose_Scientific.jpg`) are never included in training batches or hyperparameter selection.
- **Unverified Feedback Isolation:** User diagnostic feedback submitted via `/api/detection/feedback` is saved with `verified: false`. Only records reviewed and approved by certified agronomists (`verified: true`) are exported into future training corpora.
