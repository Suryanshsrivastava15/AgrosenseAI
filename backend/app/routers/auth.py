from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from ..models.schemas import UserLoginRequest, UserRegisterRequest, UserProfile
from ..database import get_user_by_email, create_user

router = APIRouter(prefix="/api/auth", tags=["User Authentication"])

@router.post("/login", response_model=UserProfile)
async def login(body: UserLoginRequest):
    """Authenticate agronomist or researcher."""
    user = get_user_by_email(body.email)
    if not user:
        # Auto-create user for demo ease
        name = body.email.split("@")[0].replace(".", " ").title()
        avatar = "https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?auto=format&fit=crop&w=200&q=80"
        create_user(
            email=body.email,
            name=name,
            role="Registered Agronomist",
            institution="Agricultural Cooperative",
            avatar=avatar,
            password=body.password or ""
        )
        user = get_user_by_email(body.email)

    return UserProfile(
        name=user["name"],
        email=user["email"],
        role=user["role"],
        institution=user["institution"],
        avatar=user["avatar"],
        isLoggedIn=True
    )

@router.post("/register", response_model=UserProfile)
async def register(body: UserRegisterRequest):
    """Register a new field researcher or farmer."""
    avatar = "https://images.unsplash.com/photo-1570295999919-56ceb5ecca61?auto=format&fit=crop&w=200&q=80"
    create_user(
        email=body.email,
        name=body.name,
        role=body.role or "Agronomist",
        institution=body.institution or "Agricultural Cooperative",
        avatar=avatar,
        password=body.password or ""
    )
    return UserProfile(
        name=body.name,
        email=body.email,
        role=body.role or "Agronomist",
        institution=body.institution or "Agricultural Cooperative",
        avatar=avatar,
        isLoggedIn=True
    )

@router.get("/me", response_model=UserProfile)
async def get_current_user():
    """Get active session agronomist profile."""
    default_email = "elena.vance@agrosense.ai"
    user = get_user_by_email(default_email)
    if not user:
        return UserProfile(
            name="Dr. Elena Vance",
            email=default_email,
            role="Senior Agricultural Pathologist",
            institution="Global Agro-Bioscience Institute",
            avatar="https://images.unsplash.com/photo-1534528741775-53994a69daeb?auto=format&fit=crop&w=200&q=80",
            isLoggedIn=True
        )
    return UserProfile(
        name=user["name"],
        email=user["email"],
        role=user["role"],
        institution=user["institution"],
        avatar=user["avatar"],
        isLoggedIn=True
    )
