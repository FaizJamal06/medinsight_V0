from fastapi import APIRouter, Depends, HTTPException, status, Response
from fastapi.security import HTTPBearer
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models import User
from app.core.security import (
    verify_password,
    get_password_hash,
    create_access_token,
    create_refresh_token,
    decode_token
)
from app.schemas.auth_schemas import UserLogin, UserRegister, Token, RefreshTokenRequest
from app.core.config import settings
import pyotp
import qrcode
import io
import base64

router = APIRouter()
security = HTTPBearer()


@router.post("/register", response_model=dict)
async def register(user_data: UserRegister, db: Session = Depends(get_db)):
    """Register a new user."""
    # Check if user exists
    existing = db.query(User).filter(User.email == user_data.email).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )
    
    # Create MFA secret
    mfa_secret = pyotp.random_base32()
    
    # Create user
    db_user = User(
        email=user_data.email,
        hashed_password=get_password_hash(user_data.password),
        full_name=user_data.full_name,
        role=user_data.role,
        mfa_enabled=True,
        mfa_secret=mfa_secret
    )
    
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    
    # Generate QR code for MFA
    totp_uri = pyotp.totp.TOTP(mfa_secret).provisioning_uri(
        name=user_data.email,
        issuer_name=settings.MFA_ISSUER
    )
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(totp_uri)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    qr_code_base64 = base64.b64encode(buffer.getvalue()).decode()
    
    return {
        "message": "User registered successfully",
        "user_id": db_user.id,
        "mfa_qr_code": f"data:image/png;base64,{qr_code_base64}",
        "mfa_secret": mfa_secret  # Only for initial setup
    }


@router.post("/login", response_model=Token)
async def login(
    user_data: UserLogin,
    response: Response,
    db: Session = Depends(get_db)
):
    """PROTOTYPE MODE: Login accepts any email/password combination."""
    # Check if user exists, if not create one automatically
    user = db.query(User).filter(User.email == user_data.email).first()
    
    if not user:
        # Auto-create user for prototype (skip password hashing to avoid bcrypt issues)
        mfa_secret = pyotp.random_base32()
        user = User(
            email=user_data.email,
            hashed_password="prototype_dummy_hash",  # Dummy password hash (not used in prototype)
            full_name=user_data.email.split("@")[0],  # Use email prefix as name
            role="doctor",
            mfa_enabled=False,  # Disable MFA for prototype
            mfa_secret=mfa_secret,
            is_active=True
        )
        db.add(user)
        db.commit()
        db.refresh(user)
    else:
        # Ensure user is active (activate if needed)
        if not user.is_active:
            user.is_active = True
            db.commit()
    
    # PROTOTYPE: Skip password and MFA verification
    # Just create tokens for any email/password combination
    
    # Create tokens
    access_token = create_access_token(data={"sub": user.id, "role": user.role})
    refresh_token = create_refresh_token(data={"sub": user.id})
    
    # Set refresh token in HttpOnly cookie
    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=False,  # Allow HTTP for local development
        samesite="lax",
        max_age=settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60
    )
    
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post("/refresh", response_model=Token)
async def refresh_token(
    request: RefreshTokenRequest,
    response: Response,
    db: Session = Depends(get_db)
):
    """Refresh access token using refresh token."""
    payload = decode_token(request.refresh_token)
    
    if not payload or payload.get("type") != "refresh":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid refresh token"
        )
    
    user_id = payload.get("sub")
    user = db.query(User).filter(User.id == user_id).first()
    
    if not user or not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found or inactive"
        )
    
    # Create new tokens
    access_token = create_access_token(data={"sub": user.id, "role": user.role})
    refresh_token = create_refresh_token(data={"sub": user.id})
    
    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=True,
        samesite="lax",
        max_age=settings.REFRESH_TOKEN_EXPIRE_DAYS * 24 * 60 * 60
    )
    
    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer"
    }


@router.post("/logout")
async def logout(response: Response):
    """Logout user by clearing refresh token cookie."""
    response.delete_cookie(key="refresh_token")
    return {"message": "Logged out successfully"}

