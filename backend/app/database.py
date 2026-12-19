import sqlite3
import json
import os
from typing import List, Dict, Any, Optional
from datetime import datetime
from .kb_data import DISEASES_KB_DATA

DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "agrosense.db")

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Table: Plant Pathology Knowledge Base
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS plant_diseases_kb (
        id TEXT PRIMARY KEY,
        crop TEXT,
        crop_hi TEXT,
        category TEXT,
        scientific_name TEXT,
        disease_name TEXT,
        disease_name_hi TEXT,
        pathogen TEXT,
        pathogen_type TEXT,
        pathogen_type_hi TEXT,
        confidence REAL,
        severity TEXT,
        spread_risk TEXT,
        spread_risk_hi TEXT,
        optimal_conditions TEXT,
        optimal_conditions_hi TEXT,
        image_url TEXT,
        symptoms TEXT,
        bounding_boxes TEXT,
        remedies TEXT,
        keywords TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Populate / Update plant_diseases_kb with authoritative records
    for item in DISEASES_KB_DATA:
        cursor.execute("""
        INSERT OR REPLACE INTO plant_diseases_kb (
            id, crop, crop_hi, category, scientific_name, disease_name, disease_name_hi,
            pathogen, pathogen_type, pathogen_type_hi, confidence, severity,
            spread_risk, spread_risk_hi, optimal_conditions, optimal_conditions_hi,
            image_url, symptoms, bounding_boxes, remedies, keywords
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            item["id"],
            item["crop"],
            item.get("cropHi", item["crop"]),
            item.get("category", "vegetables"),
            item.get("scientificName", ""),
            item["diseaseName"],
            item.get("diseaseNameHi", item["diseaseName"]),
            item.get("pathogen", ""),
            item.get("pathogenType", ""),
            item.get("pathogenTypeHi", ""),
            float(item.get("confidence", 92.0)),
            item.get("severity", "moderate"),
            item.get("spreadRisk", ""),
            item.get("spreadRiskHi", ""),
            item.get("optimalConditions", ""),
            item.get("optimalConditionsHi", ""),
            item.get("imageUrl", ""),
            json.dumps(item.get("symptoms", [])),
            json.dumps(item.get("boundingBoxes", [])),
            json.dumps(item.get("remedies", {})),
            json.dumps(item.get("keywords", []))
        ))

    # Table: Scans / Uploads History
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS uploads (
        id TEXT PRIMARY KEY,
        name TEXT,
        crop TEXT,
        date TEXT,
        status TEXT,
        severity TEXT,
        confidence TEXT,
        image TEXT,
        raw_data TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Table: Feedback Logs (with verified flag and corrected diagnosis)
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS feedback (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        scan_id TEXT,
        feedback TEXT,
        corrected_crop TEXT,
        corrected_disease TEXT,
        verified INTEGER DEFAULT 0,
        model_version TEXT DEFAULT 'leaf-mobilenet-v1',
        notes TEXT,
        submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Schema migration for existing databases
    for col_def in [
        ("corrected_crop", "TEXT"),
        ("corrected_disease", "TEXT"),
        ("verified", "INTEGER DEFAULT 0"),
        ("model_version", "TEXT DEFAULT 'leaf-mobilenet-v1'")
    ]:
        try:
            cursor.execute(f"ALTER TABLE feedback ADD COLUMN {col_def[0]} {col_def[1]}")
        except Exception:
            pass

    # Table: Models Registry
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS models (
        version TEXT PRIMARY KEY,
        name TEXT,
        architecture TEXT,
        input_size TEXT,
        num_classes INTEGER,
        test_accuracy REAL,
        status TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

    # Seed baseline and active models in registry
    models_seed = [
        ("leaf-b7-v1", "PlantVillage EfficientNet-B7 Frozen Baseline", "EfficientNet-B7", "600x600", 38, 94.18, "FROZEN_BASELINE"),
        ("leaf-b7-v2", "Fine-Tuned Agricultural Pathology Model", "MobileNetV2 / EfficientNet", "224x224", 38, 91.67, "TRAINED"),
        ("leaf-mobilenet-v1", "Production Edge ONNX Classifier", "MobileNetV2-ONNX", "224x224", 38, 94.18, "ACTIVE_DEPLOYED")
    ]
    cursor.executemany("""
    INSERT OR REPLACE INTO models (version, name, architecture, input_size, num_classes, test_accuracy, status)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, models_seed)

    # Table: User Profiles
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        email TEXT PRIMARY KEY,
        name TEXT,
        role TEXT,
        institution TEXT,
        avatar TEXT,
        password TEXT
    )
    """)

    # Populate default seed user if empty
    cursor.execute("SELECT COUNT(*) FROM users")
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
        INSERT INTO users (email, name, role, institution, avatar, password)
        VALUES (?, ?, ?, ?, ?, ?)
        """, (
            "elena.vance@agrosense.ai",
            "Dr. Elena Vance",
            "Senior Agricultural Pathologist",
            "Global Agro-Bioscience Institute",
            "https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=200&q=80",
            "demo123"
        ))

    # Populate seed uploads if empty
    cursor.execute("SELECT COUNT(*) FROM uploads")
    if cursor.fetchone()[0] == 0:
        seed_uploads = [
            (
                "up-1",
                "tomato_diseased.jpg",
                "Tomato",
                "Today, 10:24 AM",
                "Early Blight Detected",
                "Moderate",
                "92%",
                "https://images.unsplash.com/photo-1592924357228-91a4daadcfea?auto=format&fit=crop&w=600&q=80",
                "{}"
            ),
            (
                "up-2",
                "apple_orchard_leaf.jpg",
                "Apple",
                "Yesterday, 4:15 PM",
                "Apple Scab",
                "Moderate",
                "94%",
                "https://images.unsplash.com/photo-1560806887-1e4cd0b6cbd6?auto=format&fit=crop&w=600&q=80",
                "{}"
            ),
            (
                "up-3",
                "potato_crop_field.jpg",
                "Potato",
                "Sep 06, 2026",
                "Late Blight",
                "High",
                "96%",
                "https://images.unsplash.com/photo-1518977676601-b53f82aba655?auto=format&fit=crop&w=600&q=80",
                "{}"
            )
        ]
        cursor.executemany("""
        INSERT INTO uploads (id, name, crop, date, status, severity, confidence, image, raw_data)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, seed_uploads)

    conn.commit()
    conn.close()

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# Uploads CRUD
def get_all_uploads() -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, crop, date, status, severity, confidence, image FROM uploads ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def insert_upload(record: Dict[str, Any]):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT OR REPLACE INTO uploads (id, name, crop, date, status, severity, confidence, image, raw_data)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        record.get("id"),
        record.get("name"),
        record.get("crop"),
        record.get("date", datetime.now().strftime("%b %d, %Y")),
        record.get("status"),
        record.get("severity"),
        record.get("confidence"),
        record.get("image"),
        json.dumps(record.get("raw_data", {}))
    ))
    conn.commit()
    conn.close()

def get_upload_by_id(upload_id: str) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, crop, date, status, severity, confidence, image, raw_data, created_at FROM uploads WHERE id = ?", (upload_id,))
    row = cursor.fetchone()
    conn.close()
    if not row:
        return None
    d = dict(row)
    if d.get("raw_data"):
        try:
            d["raw_data"] = json.loads(d["raw_data"])
        except Exception:
            d["raw_data"] = {}
    return d

def get_database_stats() -> Dict[str, Any]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM uploads")
    total_scans = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM uploads WHERE status LIKE '%Healthy%'")
    healthy_count = cursor.fetchone()[0]
    disease_count = total_scans - healthy_count

    cursor.execute("SELECT crop, COUNT(*) as count FROM uploads GROUP BY crop ORDER BY count DESC LIMIT 5")
    top_crops = [{"crop": row[0], "count": row[1]} for row in cursor.fetchall()]

    cursor.execute("SELECT COUNT(*) FROM feedback")
    feedback_count = cursor.fetchone()[0]

    conn.close()
    return {
        "totalScans": total_scans,
        "diseaseDetections": disease_count,
        "healthyDetections": healthy_count,
        "topCrops": top_crops,
        "recentActivityCount": total_scans,
        "feedbackLogged": feedback_count
    }

def delete_upload_by_id(upload_id: str) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT image FROM uploads WHERE id = ?", (upload_id,))
    row = cursor.fetchone()
    if row and row[0]:
        img_val = row[0]
        # If stored locally under /uploads/
        if "/uploads/" in img_val:
            fname = img_val.split("/uploads/")[-1]
            local_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "uploads", fname)
            if os.path.exists(local_path):
                try:
                    os.remove(local_path)
                except Exception:
                    pass

    cursor.execute("DELETE FROM uploads WHERE id = ?", (upload_id,))
    rows_affected = cursor.rowcount
    conn.commit()
    conn.close()
    return rows_affected > 0

# Feedback logging
def save_feedback(
    scan_id: str,
    feedback: str,
    corrected_crop: Optional[str] = None,
    corrected_disease: Optional[str] = None,
    verified: bool = False,
    model_version: str = "leaf-mobilenet-v1",
    notes: str = ""
):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO feedback (scan_id, feedback, corrected_crop, corrected_disease, verified, model_version, notes)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (scan_id, feedback, corrected_crop, corrected_disease, 1 if verified else 0, model_version, notes))
    conn.commit()
    conn.close()

def get_all_feedback() -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, scan_id, feedback, corrected_crop, corrected_disease, verified, model_version, notes, submitted_at FROM feedback ORDER BY submitted_at DESC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_model_registry() -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT version, name, architecture, input_size, num_classes, test_accuracy, status, created_at FROM models ORDER BY created_at ASC")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

# User Auth helpers
def get_user_by_email(email: str) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT email, name, role, institution, avatar FROM users WHERE email = ?", (email,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def create_user(email: str, name: str, role: str, institution: str, avatar: str, password: str = ""):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
    INSERT OR REPLACE INTO users (email, name, role, institution, avatar, password)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (email, name, role, institution, avatar, password))
    conn.commit()
    conn.close()

# ==========================================
# Plant Pathology Knowledge Base Helpers
# ==========================================

def _parse_kb_row(row: sqlite3.Row) -> Dict[str, Any]:
    d = dict(row)
    for field in ["symptoms", "bounding_boxes", "remedies", "keywords"]:
        val = d.get(field)
        if isinstance(val, str):
            try:
                d[field] = json.loads(val)
            except Exception:
                d[field] = [] if field != "remedies" else {}
    return d

def get_all_kb_diseases(category: Optional[str] = None, crop: Optional[str] = None) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM plant_diseases_kb WHERE 1=1"
    params = []
    if category:
        query += " AND category = ?"
        params.append(category.lower())
    if crop:
        query += " AND LOWER(crop) = ?"
        params.append(crop.lower())
    query += " ORDER BY crop ASC, disease_name ASC"
    cursor.execute(query, params)
    rows = cursor.fetchall()
    conn.close()
    return [_parse_kb_row(r) for r in rows]

def get_kb_disease_by_id(disease_id: str) -> Optional[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM plant_diseases_kb WHERE id = ?", (disease_id,))
    row = cursor.fetchone()
    conn.close()
    return _parse_kb_row(row) if row else None

def search_kb_diseases(query_text: str, category: Optional[str] = None, crop: Optional[str] = None) -> List[Dict[str, Any]]:
    conn = get_db_connection()
    cursor = conn.cursor()
    terms = [t.strip().lower() for t in query_text.split() if len(t.strip()) > 1]
    
    base_query = "SELECT * FROM plant_diseases_kb WHERE 1=1"
    params = []
    if category:
        base_query += " AND category = ?"
        params.append(category.lower())
    if crop:
        base_query += " AND LOWER(crop) = ?"
        params.append(crop.lower())
        
    cursor.execute(base_query, params)
    rows = cursor.fetchall()
    conn.close()
    
    parsed = [_parse_kb_row(r) for r in rows]
    if not terms:
        return parsed
        
    scored = []
    for item in parsed:
        searchable_corpus = (
            f"{item.get('crop', '')} {item.get('crop_hi', '')} {item.get('disease_name', '')} "
            f"{item.get('disease_name_hi', '')} {item.get('pathogen', '')} {item.get('pathogen_type', '')} "
            f"{' '.join(item.get('keywords', []))} {' '.join(item.get('symptoms', []))}"
        ).lower()
        score = sum(1 for term in terms if term in searchable_corpus)
        if score > 0:
            scored.append((score, item))
            
    scored.sort(key=lambda x: x[0], reverse=True)
    return [item for _, item in scored]

# Initialize on module load
init_db()

