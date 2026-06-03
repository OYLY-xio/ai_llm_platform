from sqlalchemy import Column, Integer, Text, DateTime
from database import Base
from datetime import datetime

class ChatRecord(Base):
    __tablename__ = "chat_record"
    id = Column(Integer, primary_key=True, autoincrement=True) #主键
    user_id = Column(Integer) #提问用户ID
    model_id = Column(Integer) #使用哪个模型
    question = Column(Text) #用户问题
    answer = Column(Text) #AI回答内容
    cost_ms = Column(Integer) #接口耗时(毫秒)
    create_time = Column(DateTime, default=datetime.now) #创建时间默认当前