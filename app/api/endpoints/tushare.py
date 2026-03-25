import json
from typing import Optional

import httpx
import pandas as pd
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

from app.core.config import settings

router = APIRouter()


class TushareRequest(BaseModel):
    """Tushare请求模型"""
    api_name: str
    params: dict
    fields: Optional[str] = None


# Tushare Pro API配置
TUSHARE_BASE_URL = "http://api.tushare.pro"


async def call_tushare_api(api_name: str, params: dict, fields: str = None):
    """调用Tushare Pro API"""
    if not settings.TUSHARE_TOKEN:
        # 模拟数据模式
        return {
            "code": 0,
            "msg": "success",
            "data": {
                "fields": ["ts_code", "trade_date", "open", "high", "low", "close", "vol"],
                "items": [
                    ["000001.SZ", "20240325", 10.5, 10.8, 10.3, 10.6, 1000000],
                    ["000002.SZ", "20240325", 20.5, 20.8, 20.3, 20.6, 2000000]
                ]
            }
        }
    
    request_data = {
        "api_name": api_name,
        "token": settings.TUSHARE_TOKEN,
        "params": params
    }
    
    if fields:
        request_data["fields"] = fields
    
    async with httpx.AsyncClient(timeout=settings.TUSHARE_TIMEOUT) as client:
        try:
            response = await client.post(TUSHARE_BASE_URL, json=request_data)
            response.raise_for_status()
            return response.json()
        except httpx.RequestError as e:
            raise HTTPException(status_code=500, detail=f"Tushare API请求失败: {str(e)}")


@router.post("/query")
async def query_tushare_data(request: TushareRequest):
    """
    查询Tushare数据
    
    Args:
        request: Tushare请求参数
    
    Returns:
        Tushare API响应数据
    """
    try:
        result = await call_tushare_api(request.api_name, request.params, request.fields)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"查询失败: {str(e)}")


@router.get("/stock_basic")
async def get_stock_basic(exchange: str = "", list_status: str = "L"):
    """获取股票基本信息"""
    params = {
        "exchange": exchange,
        "list_status": list_status
    }
    return await call_tushare_api("stock_basic", params)


@router.get("/daily")
async def get_daily_data(ts_code: str, trade_date: str = ""):
    """获取日线行情"""
    params = {
        "ts_code": ts_code,
        "trade_date": trade_date
    }
    return await call_tushare_api("daily", params)


@router.get("/health")
async def tushare_health_check():
    """Tushare服务健康检查"""
    try:
        # 尝试获取简单数据来验证连接
        result = await call_tushare_api("trade_cal", {"exchange": "SSE", "start_date": "20240101", "end_date": "20240105"})
        return {
            "status": "healthy",
            "tushare_available": True,
            "has_token": bool(settings.TUSHARE_TOKEN)
        }
    except Exception as e:
        return {
            "status": "unhealthy",
            "tushare_available": False,
            "error": str(e),
            "has_token": bool(settings.TUSHARE_TOKEN)
        }