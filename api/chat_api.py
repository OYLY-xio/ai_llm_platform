from fastapi import APIRouter, Depends, Query
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from database import get_db #依赖获取数据库会话
from common.auth import get_current_user #JWT鉴权依赖
from common.response import success
from service.chat_service import chat_normal, chat_stream

router = APIRouter(prefix="/api/chat") #路由统一前缀

# 普通问答接口
@router.post("/normal")
def normal_chat(
    question: str = Query(...), #从url传参问题
    model_id: int = Query(...), #选用模型ID
    db: Session = Depends(get_db), #自动注入数据库连接
    uid = Depends(get_current_user) #鉴权，必须登录
):
    res = chat_normal(db, uid, model_id, question)
    return success(data=res) #统一格式返回

# 流式问答接口
@router.post("/stream")
def stream_chat(
    question: str = Query(...),
    model_id: int = Query(...),
    db: Session = Depends(get_db),
    uid = Depends(get_current_user)
):
    gen = chat_stream(db, uid, model_id, question) #获取生成器
    # StreamingResponse：返回流式SSE响应
    return StreamingResponse(gen, media_type="text/event-stream")