import logging
import secrets
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.security import (
    clear_session_cookie,
    create_access_token,
    get_current_user,
    hash_password,
    set_session_cookie,
    verify_password,
)
from app.config import settings
from app.db.models import User
from app.db.session import get_db
from app.schemas.auth import (
    ForgotPasswordRequest,
    LoginRequest,
    ProfileUpdate,
    RegisterRequest,
    ResetPasswordRequest,
    TokenResponse,
    UserOut,
)
from app.security.rate_limit import limit_auth
from app.services.mail import send_password_reset

logger = logging.getLogger("northband.auth")
router = APIRouter(prefix="/auth", tags=["auth"])

_RESET_TTL = 30 * 60
_memory_resets: dict[str, str] = {}


def to_user_out(user: User) -> UserOut:
    return UserOut(
        id=str(user.id),
        email=user.email,
        display_name=user.display_name,
        target_band=user.target_band,
        preferred_module=user.preferred_module,
        exam_date=user.exam_date,
    )


def _issue_token(response: Response, user: User) -> TokenResponse:
    token = create_access_token(user.id)
    set_session_cookie(response, token)
    return TokenResponse(access_token=token, user=to_user_out(user))


async def _store_reset_token(user_id: UUID) -> str:
    token = secrets.token_urlsafe(32)
    key = f"northband:pwreset:{token}"
    try:
        from app.agents.events import get_redis

        redis = await get_redis()
        await redis.setex(key, _RESET_TTL, str(user_id))
    except Exception:
        _memory_resets[token] = str(user_id)
    return token


async def _consume_reset_token(token: str) -> str | None:
    key = f"northband:pwreset:{token}"
    try:
        from app.agents.events import get_redis

        redis = await get_redis()
        user_id = await redis.get(key)
        if user_id:
            await redis.delete(key)
            return str(user_id)
    except Exception:
        pass
    return _memory_resets.pop(token, None)


@router.post("/register", response_model=TokenResponse, dependencies=[Depends(limit_auth)])
async def register(
    body: RegisterRequest, response: Response, db: AsyncSession = Depends(get_db)
) -> TokenResponse:
    existing = await db.scalar(select(User).where(User.email == body.email.lower()))
    if existing:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already registered")
    user = User(
        email=body.email.lower(),
        password_hash=hash_password(body.password),
        display_name=body.display_name.strip(),
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return _issue_token(response, user)


@router.post("/login", response_model=TokenResponse, dependencies=[Depends(limit_auth)])
async def login(body: LoginRequest, response: Response, db: AsyncSession = Depends(get_db)) -> TokenResponse:
    user = await db.scalar(select(User).where(User.email == body.email.lower()))
    if user is None or not verify_password(body.password, user.password_hash):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    return _issue_token(response, user)


@router.post("/logout")
async def logout(response: Response) -> dict[str, bool]:
    clear_session_cookie(response)
    return {"ok": True}


@router.post("/forgot-password", dependencies=[Depends(limit_auth)])
async def forgot_password(
    body: ForgotPasswordRequest, db: AsyncSession = Depends(get_db)
) -> dict[str, str | bool | None]:
    user = await db.scalar(select(User).where(User.email == body.email.lower()))
    reset_token = None
    if user is not None:
        reset_token = await _store_reset_token(user.id)
        try:
            send_password_reset(user.email, reset_token)
        except Exception:
            logger.exception("Could not send password reset email")
        logger.info("Password reset issued for %s", user.email)
    payload: dict[str, str | bool | None] = {
        "ok": True,
        "message": "If that email is registered, you can reset the password with the token we issued.",
        "reset_token": None,
    }
    if reset_token and not settings.is_production:
        payload["reset_token"] = reset_token
    return payload


@router.post("/reset-password", response_model=TokenResponse, dependencies=[Depends(limit_auth)])
async def reset_password(
    body: ResetPasswordRequest, response: Response, db: AsyncSession = Depends(get_db)
) -> TokenResponse:
    user_id = await _consume_reset_token(body.token.strip())
    if not user_id:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Reset link is invalid or expired")
    user = await db.scalar(select(User).where(User.id == UUID(user_id)))
    if user is None:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Reset link is invalid or expired")
    user.password_hash = hash_password(body.new_password)
    await db.commit()
    await db.refresh(user)
    return _issue_token(response, user)


@router.get("/me", response_model=UserOut)
async def me(user: User = Depends(get_current_user)) -> UserOut:
    return to_user_out(user)


@router.patch("/me", response_model=UserOut)
async def update_me(
    body: ProfileUpdate,
    user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> UserOut:
    if body.display_name is not None:
        user.display_name = body.display_name.strip()
    if body.target_band is not None:
        user.target_band = body.target_band
    if body.preferred_module is not None:
        user.preferred_module = body.preferred_module
    if body.exam_date is not None:
        user.exam_date = body.exam_date.strip() or None
    if body.new_password:
        if not body.current_password or not verify_password(body.current_password, user.password_hash):
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Current password is wrong")
        user.password_hash = hash_password(body.new_password)
    await db.commit()
    await db.refresh(user)
    return to_user_out(user)
