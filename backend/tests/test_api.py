import io
import os
import sys
import unittest
from PIL import Image

# Ensure backend folder is in Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from app.main import app

class AgroSenseBackendTestSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.client = TestClient(app)

    def test_01_root_and_health(self):
        """Verify root and health check endpoints"""
        resp = self.client.get("/")
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()["status"], "online")

        resp = self.client.get("/api/health")
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertEqual(data["status"], "healthy")
        self.assertIn("detection", data["endpoints"])
        self.assertIn("sprayAdvisory", data["endpoints"])

    def test_02_sample_scans(self):
        """Verify benchmark sample scans endpoint"""
        resp = self.client.get("/api/detection/sample-scans")
        self.assertEqual(resp.status_code, 200)
        scans = resp.json()
        self.assertGreaterEqual(len(scans), 4)
        self.assertTrue(any(s["crop"] == "Tomato" for s in scans))
        self.assertTrue(any(s["crop"] == "Apple" for s in scans))

    def test_03_scan_with_file_upload(self):
        """Verify file upload, image processing, storage in /uploads/, and database recording"""
        sample_path = os.path.join(os.path.dirname(__file__), "..", "..", "sample_test_images", "1_Apple_Scab.jpg")
        if os.path.exists(sample_path):
            with open(sample_path, "rb") as f:
                image_bytes = f.read()
        else:
            img = Image.new("RGB", (200, 200), color=(34, 139, 34))
            buf = io.BytesIO()
            img.save(buf, format="JPEG")
            image_bytes = buf.getvalue()

        resp = self.client.post(
            "/api/detection/scan",
            files={"file": ("test_foliage.jpg", image_bytes, "image/jpeg")},
            data={"crop_hint": "Apple", "category": "fruits"}
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertTrue(data["id"].startswith("scan-"))
        self.assertTrue(len(data["crop"]) > 0)
        self.assertIn("/uploads/", data["imageUrl"])
        self.assertIsInstance(data["boundingBoxes"], list)
        self.assertEqual(len(data["boundingBoxes"]), 0)
        self.assertIn("organic", data["remedies"])

        scan_id = data["id"]

        # Verify static file serving for the uploaded image
        img_url = data["imageUrl"]
        img_resp = self.client.get(img_url)
        self.assertEqual(img_resp.status_code, 200)
        self.assertIn("image", img_resp.headers.get("content-type", ""))

        # Verify that scan was saved in uploads list
        uploads_resp = self.client.get("/api/uploads")
        self.assertEqual(uploads_resp.status_code, 200)
        uploads_list = uploads_resp.json()
        self.assertTrue(any(u["id"] == scan_id for u in uploads_list))

        # Verify getting single scan detail with raw_data
        detail_resp = self.client.get(f"/api/uploads/{scan_id}")
        self.assertEqual(detail_resp.status_code, 200)
        detail_data = detail_resp.json()
        self.assertEqual(detail_data["id"], scan_id)
        self.assertIsNotNone(detail_data.get("raw_data"))

        # Verify clinical report generation from this real scan
        report_resp = self.client.get(f"/api/report/scan/{scan_id}")
        self.assertEqual(report_resp.status_code, 200)
        report_data = report_resp.json()
        self.assertIn("REP-AGRI-", report_data["reportId"])
        self.assertEqual(report_data["specimen"]["crop"], data["crop"])

        # Cleanup: delete the test upload and check disk removal
        del_resp = self.client.delete(f"/api/uploads/{scan_id}")
        self.assertEqual(del_resp.status_code, 200)

        # Verify deleted
        get_deleted = self.client.get(f"/api/uploads/{scan_id}")
        self.assertEqual(get_deleted.status_code, 404)

    def test_04_scan_validation_and_healthy_specimen(self):
        """Verify strict file validation (400 if missing) and neural image scan inference"""
        # 1. Missing file must raise 400 Bad Request
        resp_missing = self.client.post("/api/detection/scan", data={"crop_hint": "Tomato"})
        self.assertEqual(resp_missing.status_code, 400)
        self.assertEqual(resp_missing.json()["detail"], "No image file provided for scanning.")

        # 2. Valid image scan
        img = Image.new("RGB", (224, 224), color=(34, 139, 34))
        buf = io.BytesIO()
        img.save(buf, format="JPEG")
        image_bytes = buf.getvalue()

        resp = self.client.post(
            "/api/detection/scan",
            files={"file": ("specimen_leaf.jpg", image_bytes, "image/jpeg")},
            data={"crop_hint": "Tomato"}
        )
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertTrue(data["id"].startswith("scan-"))
        self.assertIsInstance(data["topPredictions"], list)
        self.assertIsInstance(data["boundingBoxes"], list)
        self.assertEqual(len(data["boundingBoxes"]), 0)

    def test_05_feedback(self):
        """Verify diagnostic accuracy feedback logging"""
        resp = self.client.post(
            "/api/detection/feedback",
            json={"scan_id": "up-1", "feedback": "correct", "notes": "Target concentric rings clearly visible"}
        )
        self.assertEqual(resp.status_code, 200)
        self.assertEqual(resp.json()["status"], "success")

    def test_06_rag_chat(self):
        """Verify agronomic RAG expert queries in English and Hindi"""
        # English query
        resp_en = self.client.post(
            "/api/chat/rag",
            json={"query": "How to treat Early Blight on Tomatoes?", "language": "en"}
        )
        self.assertEqual(resp_en.status_code, 200)
        data_en = resp_en.json()
        self.assertIn("bot", data_en["sender"])
        self.assertGreater(len(data_en["text"]), 20)
        self.assertGreater(len(data_en["citations"]), 0)
        self.assertGreater(len(data_en["suggested_actions"]), 0)

        # Hindi query
        resp_hi = self.client.post(
            "/api/chat/rag",
            json={"query": "टमाटर के अगेती झुलसा का उपचार बताएं", "language": "hi"}
        )
        self.assertEqual(resp_hi.status_code, 200)
        data_hi = resp_hi.json()
        self.assertIn("कॉपर", data_hi["text"])

        # Suggestions
        sug_resp = self.client.get("/api/chat/suggestions?lang=hi")
        self.assertEqual(sug_resp.status_code, 200)
        self.assertGreater(len(sug_resp.json()), 0)

    def test_07_analytics_and_spray_advisory(self):
        """Verify dashboard metrics, sensor telemetry, and precision spray window"""
        # Dashboard
        dash_resp = self.client.get("/api/analytics/dashboard")
        self.assertEqual(dash_resp.status_code, 200)
        dash = dash_resp.json()
        self.assertIn("totalScans", dash)
        self.assertIn("weeklyData", dash)
        self.assertEqual(len(dash["weeklyData"]), 7)

        # Sensors
        sens_resp = self.client.get("/api/analytics/sensors")
        self.assertEqual(sens_resp.status_code, 200)
        sens = sens_resp.json()
        self.assertIsInstance(sens["ambientTempC"], (int, float))
        self.assertIn("pathogenSporeRisk", sens)

        # Spray Advisory
        spray_resp = self.client.get("/api/analytics/spray-advisory")
        self.assertEqual(spray_resp.status_code, 200)
        spray = spray_resp.json()
        self.assertIn(spray["windowStatus"], ["Optimal", "Marginal", "Unsafe"])
        self.assertIn("windSpeedKph", spray)
        self.assertIn("recommendedAdjuvant", spray)
        self.assertGreater(len(spray["restrictedChemicals"]), 0)

    def test_08_catalog_encyclopedia(self):
        """Verify crops and diseases catalog, search, and detail endpoints"""
        # All crops
        crops_resp = self.client.get("/api/catalog/crops")
        self.assertEqual(crops_resp.status_code, 200)
        crops = crops_resp.json()
        self.assertGreaterEqual(len(crops), 10)

        # Filter crops by category
        fruits_resp = self.client.get("/api/catalog/crops?category=fruits")
        self.assertEqual(fruits_resp.status_code, 200)
        fruits = fruits_resp.json()
        self.assertTrue(all(c["category"] == "fruits" for c in fruits))

        # Single crop detail
        crop_detail = self.client.get("/api/catalog/crops/crop-tomato")
        self.assertEqual(crop_detail.status_code, 200)
        self.assertEqual(crop_detail.json()["name"], "Tomato")

        # Diseases catalog
        dis_resp = self.client.get("/api/catalog/diseases")
        self.assertEqual(dis_resp.status_code, 200)
        self.assertGreaterEqual(len(dis_resp.json()), 8)

        # Single disease detail
        dis_detail = self.client.get("/api/catalog/diseases/dis-early-blight")
        self.assertEqual(dis_detail.status_code, 200)
        self.assertEqual(dis_detail.json()["name"], "Early Blight")

        # Search catalog
        search_resp = self.client.get("/api/catalog/search?q=scab")
        self.assertEqual(search_resp.status_code, 200)
        search_data = search_resp.json()
        self.assertGreater(search_data["totalMatches"], 0)

    def test_09_auth_endpoints(self):
        """Verify user authentication endpoints"""
        resp_me = self.client.get("/api/auth/me")
        self.assertEqual(resp_me.status_code, 200)
        user = resp_me.json()
        self.assertEqual(user["email"], "elena.vance@agrosense.ai")
        self.assertTrue(user["isLoggedIn"])

        # Login endpoint
        resp_login = self.client.post(
            "/api/auth/login",
            json={"email": "manoj.kumar@agrosense.ai", "password": "password123"}
        )
        self.assertEqual(resp_login.status_code, 200)
        self.assertEqual(resp_login.json()["email"], "manoj.kumar@agrosense.ai")

if __name__ == "__main__":
    unittest.main()
