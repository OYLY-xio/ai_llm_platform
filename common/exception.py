from fastapi import Request
from fastapi.responses import JSONResponse
from common.response import fail
from common.logger import logger

# 全局异常捕获函数，所有接口报错统一进入这里
async def global_exception_handler(request: Request, exc: Exception):
    # 错误信息落地日志，记录报错接口地址+异常详情
    logger.error(f"路径:{request.url.path},异常:{str(exc)}")
    # 统一返回固定json格式
    return JSONResponse(content=fail(msg=str(exc)).model_dump())