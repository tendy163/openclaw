from datetime import datetime, timedelta
from typing import Optional

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel

from app.core.config import settings

router = APIRouter()

# 密码加密上下文
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/token")


class Token(BaseModel):
    """令牌响应模型"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class User(BaseModel):
    """用户模型"""
    username: str
    email: Optional[str] = None
    permission_level: int = 1  # 默认公开权限
    disabled: bool = False


class UserInDB(User):
    """数据库用户模型"""
    hashed_password: str


# 模拟用户数据库（实际项目中使用真实数据库）
fake_users_db = {
    "vip_user": {
        "username": "vip_user",
        "hashed_password": pwd_context.hash("vip123"),
        "permission_level": 4,
        "disabled": False,
    },
    "standard_user": {
        "username": "standard_user",
        "hashed_password": pwd_context.hash("standard123"),
        "permission_level": 3,
        "disabled": False,
    },
    "trial_user": {
        "username": "trial_user",
        "hashed_password": pwd_context.hash("trial123"),
        "permission_level": 2,
        "disabled": False,
    },
    "public_user": {
        "username": "public_user",
        "hashed_password": pwd_context.hash("public123"),
        "permission_level": 1,
        "disabled": False,
    },
}


def verify_password(plain_password, hashed_password):
    """验证密码"""
    return pwd_context.verify(plain_password, hashed_password)


def get_user(db, username: str):
    """获取用户"""
    if username in db:
        user_dict = db[username]
        return UserInDB(**user_dict)


def authenticate_user(fake_db, username: str, password: str):
    """用户认证"""
    user = get_user(fake_db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    """创建访问令牌"""
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt


@router.post("/token", response_model=Token)
async def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends()):
    """获取访问令牌"""
    user = authenticate_user(fake_users_db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="用户名或密码错误",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username, "permission_level": user.permission_level},
        expires_delta=access_token_expires
    )
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    }


@router.get("/me")
async def read_users_me(token: str = Depends(oauth2_scheme)):
    """获取当前用户信息"""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub")
        permission_level: int = payload.get("permission_level")
        if username is None:
            raise HTTPException(status_code=400, detail="无效令牌")
    except JWTError:
        raise HTTPException(status_code=400, detail="无效令牌")
    
    user = get_user(fake_users_db, username)
    if user is None:
        raise HTTPException(status_code=400, detail="用户不存在")
    
    return {"username": user.username, "permission_level": user.permission_level}