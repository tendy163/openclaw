from fastapi import APIRouter, Depends, HTTPException
from jose import JWTError, jwt

from app.core.config import settings

router = APIRouter()


def get_current_user_permission(token: str) -> int:
    """从令牌获取用户权限级别"""
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
        username: str = payload.get("sub")
        permission_level: int = payload.get("permission_level", 1)
        if username is None:
            return 1  # 默认公开权限
        return permission_level
    except JWTError:
        return 1  # 默认公开权限


@router.get("/check/{required_level}")
async def check_permission(required_level: int, token: str):
    """
    检查用户是否具备所需权限级别
    
    Args:
        required_level: 所需权限级别 (1-4)
        token: JWT令牌
    
    Returns:
        权限检查结果
    """
    user_permission = get_current_user_permission(token)
    
    if user_permission >= required_level:
        return {
            "allowed": True,
            "user_permission": user_permission,
            "required_permission": required_level,
            "message": "权限验证通过"
        }
    else:
        raise HTTPException(
            status_code=403,
            detail={
                "allowed": False,
                "user_permission": user_permission,
                "required_permission": required_level,
                "message": "权限不足"
            }
        )


@router.get("/levels")
async def get_permission_levels():
    """获取权限级别定义"""
    return {
        "permission_levels": settings.PERMISSION_LEVELS,
        "description": {
            "4": "VIP用户 - 最高权限，访问所有功能和数据",
            "3": "标准用户 - 访问大部分功能和标准数据",
            "2": "试用用户 - 访问基本功能和限时数据",
            "1": "公开用户 - 仅访问公开数据"
        }
    }