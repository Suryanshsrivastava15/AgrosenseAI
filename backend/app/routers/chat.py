from fastapi import APIRouter
from typing import List, Dict
from ..models.schemas import RagChatRequest, RagChatResponse
from ..services.rag_service import rag_service

router = APIRouter(prefix="/api/chat", tags=["Agricultural RAG Chatbot"])

@router.post("/rag", response_model=RagChatResponse)
async def query_agronomic_rag(body: RagChatRequest):
    """
    Query the Agricultural RAG Advisor grounded in ICAR/FAO agronomic literature.
    Supports queries in both English and Hindi.
    """
    return rag_service.query(
        text=body.query,
        language=body.language or "en",
        context_scan=body.scan_context
    )

@router.get("/suggestions")
async def get_suggested_queries(lang: str = "en") -> List[str]:
    """Get common diagnostic agronomic questions."""
    if lang.lower() == "hi":
        return [
            "टमाटर के अगेती झुलसा का जैविक नियंत्रण कैसे करें?",
            "कॉपर ऑक्सीक्लोराइड कवकनाशी की सही मात्रा क्या है?",
            "सेब के स्कैब रोग से पत्तियों का बचाव कैसे करें?",
            "फूल आते समय कौन सी खाद या स्प्रे करना चाहिए?",
            "आलू के पछेती झुलसा (Late Blight) के लक्षण और दवा बताएं।"
        ]
    return [
        "How to effectively treat Early Blight on Tomatoes using organic methods?",
        "What is the recommended dosage for Copper Oxychloride fungicide?",
        "How to manage Apple Scab during wet monsoon seasons?",
        "Best foliar nutrient spray during fruit flowering phase?",
        "Emergency curative treatment protocol for Potato Late Blight."
    ]
