from sqlalchemy.orm import Session #数据库会话
from models.model_config import ModelConfig #模型表实体
from langchain_openai import ChatOpenAI #langchain封装大模型调用

# 根据模型ID查询配置，返回可用LLM对象
def get_model_by_id(db: Session, mid: int):
    # 查询：ID匹配+启用状态=1
    cfg = db.query(ModelConfig).filter(ModelConfig.id == mid, ModelConfig.is_enable == 1).first()
    # 无配置抛异常
    if not cfg:
        raise Exception("模型不存在或未启用")
    # 实例化大模型对象
    llm = ChatOpenAI(
        openai_api_key=cfg.api_key, #密钥从数据库取
        openai_api_base=cfg.base_url, #接口地址
        temperature=cfg.temperature, #随机系数
        max_tokens=cfg.max_tokens, #最大长度
        streaming=True #开启流式输出，用于SSE
    )
    return llm