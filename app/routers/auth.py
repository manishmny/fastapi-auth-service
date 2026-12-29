from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm

from app.core.redis import blacklist_token, is_token_blacklisted
from app.models.user import User
from app.schemas.auth import (
    MessageResponse,
    RegisterRequest,
    TokenResponse,
    UserResponse,
)
from app.services.auth_service import (
    create_access_token,
    decode_token,
    get_token_ttl_seconds,
    hash_password,
    verify_password,
)

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


# ── Register ──────────────────────────────
@router.post("/register", response_model=MessageResponse, status_code=201)
async def register(body: RegisterRequest):
    existing = await User.find_one(User.email == body.email)
    if existing:
        raise HTTPException(400, "Email already registered")
    existing_username = await User.find_one(User.username == body.username)
    if existing_username:
        raise HTTPException(400, "Username already registered")
    user = User(username=body.username, email=body.email,
                hashed_password=hash_password(body.password))
    await user.insert()
    return {"message": "User created"}

# ── Login ─────────────────────────────────
@router.post("/login", response_model=TokenResponse)
async def login(form: OAuth2PasswordRequestForm = Depends()):
    user = await User.find_one(User.username == form.username)
    if not user or not verify_password(form.password, user.hashed_password):
        raise HTTPException(401, "Invalid credentials")
    token = create_access_token({"sub": str(user.id)})
    return {"access_token": token, "token_type": "bearer"}

# ── Dependency: get current user ──────────
async def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = decode_token(token)
    if not payload:
        raise HTTPException(401, "Invalid or expired token")
    if await is_token_blacklisted(token):
        raise HTTPException(401, "Token has been revoked")
    user = await User.get(payload["sub"])
    if not user:
        raise HTTPException(404, "User not found")
    return user

# ── Protected route example ───────────────
@router.get("/me", response_model=UserResponse)
async def me(user: User = Depends(get_current_user)):
    return UserResponse(
        id=str(user.id),
        username=user.username,
        email=user.email,
        is_active=user.is_active,
        created_at=user.created_at,
    )


@router.post("/logout", response_model=MessageResponse)
async def logout(token: str = Depends(oauth2_scheme)):
    payload = decode_token(token)
    if not payload:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
                            detail="Invalid or expired token")
    await blacklist_token(token, get_token_ttl_seconds(payload))
    return {"message": "Logged out successfully"}
