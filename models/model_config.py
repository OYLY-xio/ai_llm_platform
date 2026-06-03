# 导入字段类型
from sqlalchemy import Column, Integer, String, Float, SmallInteger
# 导入ORM基类
from database import Base

# 映射mysql model_config表
class ModelConfig(Base):
    # 绑定数据库真实表名
    __tablename__ = "model_config"
    id = Column(Integer, primary_key=True, autoincrement=True) #主键自增ID
    model_name = Column(String(50)) #模型名称：gpt-3.5/通义千问
    api_key = Column(String(255)) #大模型密钥
    base_url = Column(String(255)) #代理/厂商自定义接口地址
    temperature = Column(Float, default=0.3) #随机性 0精准~1发散
    max_tokens = Column(Integer, default=2048) #单次最大输出token
    is_enable = Column(SmallInteger, default=1) #1启用 0禁用