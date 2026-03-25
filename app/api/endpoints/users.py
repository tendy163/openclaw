from fastapi import APIRouter

router = APIRouter()


@router.get("/")
async def list_users():
    """获取用户列表（模拟数据）"""
    return [
        {"id": 1, "username": "vip_user", "permission_level": 4, "role": "VIP用户"},
        {"id": 2, "username": "standard_user", "permission_level": 3, "role": "标准用户"},
        {"id": 3, "username": "trial_user", "permission_level": 2, "role": "试用用户"},
        {"id": 4, "username": "public_user", "permission_level": 1, "role": "公开用户"},
    ]