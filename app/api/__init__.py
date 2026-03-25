from fastapi import APIRouter
from app.api.endpoints import auth, users, permission, tushare

api_router = APIRouter()

# 注册各个API模块
api_router.include_router(auth.router, prefix="/auth", tags=["认证"])
api_router.include_router(users.router, prefix="/users", tags=["用户管理"])
api_router.include_router(permission.router, prefix="/permission", tags=["权限控制"])
api_router.include_router(tushare.router, prefix="/tushare", tags=["Tushare数据"])