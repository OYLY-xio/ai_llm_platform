from sqlalchemy.orm import Session
from models.chat_record import ChatRecord
from redis_client import rd, CHAT_MEM_EXPIRE
from service.model_service import get_model_by_id
import time
from common.logger import logger       # 导入日志工具
from datetime import datetime          # 获取当前日期

# 生成每日统计redis的key：api:count:20250603
def get_day_key():
    day = datetime.now().strftime("%Y%m%d")
    return f"api:count:{day}"

# 读取用户历史对话
def get_history(uid):
    key = f"chat:mem:{uid}"
    data = rd.lrange(key, 0, -1)
    his = []
    for idx in range(0, len(data), 2):
        q = data[idx]
        if idx+1 < len(data):
            a = data[idx+1]
            his.append(("human", q))
            his.append(("ai", a))
    return his

# 保存本轮问答到redis上下文
def save_chat_mem(uid, question, ans):
    key = f"chat:mem:{uid}"
    rd.rpush(key, question, ans)
    rd.expire(key, CHAT_MEM_EXPIRE)

# 普通非流式对话
def chat_normal(db: Session, uid: int, mid: int, q: str):
    # 记录用户对话行为日志
    logger.info(f"【普通对话】用户{uid},模型{mid},问题:{q}")
    rd.incr(get_day_key()) # redis计数器+1，统计当日总调用量
    start = int(time.time()*1000)
    llm = get_model_by_id(db, mid)
    history = get_history(uid)
    msg = history + [("human", q)]
    resp = llm.invoke(msg)
    ans = resp.content
    cost = int(time.time()*1000) - start
    # 对话记录入库
    rec = ChatRecord(user_id=uid, model_id=mid, question=q, answer=ans, cost_ms=cost)
    db.add(rec)
    db.commit()
    save_chat_mem(uid, q, ans)
    return {"answer": ans, "cost_ms": cost}

# SSE流式对话生成器
def chat_stream(db: Session, uid: int, mid: int, q: str):
    logger.info(f"【流式对话】用户{uid},模型{mid},问题:{q}")
    rd.incr(get_day_key()) # 调用统计+1
    start = int(time.time()*1000)
    llm = get_model_by_id(db, mid)
    history = get_history(uid)
    msg = history + [("human", q)]
    full_ans = ""
    # 循环分片输出
    for chunk in llm.stream(msg):
        full_ans += chunk.content
        yield f"data:{chunk.content}\n\n"
    # 输出结束落库
    cost = int(time.time()*1000) - start
    rec = ChatRecord(user_id=uid, model_id=mid, question=q, answer=full_ans, cost_ms=cost)
    db.add(rec)
    db.commit()
    save_chat_mem(uid, q, full_ans)