from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from database import get_db          # 获取数据库会话依赖
from common.auth import get_current_user # jwt鉴权依赖
from common.response import success   # 统一成功返回格式
from models.model_config import ModelConfig # 模型表ORM实体

# 创建路由对象，统一接口前缀
router = APIRouter(prefix="/api/model")

# 查询全部模型列表接口
@router.get("/list")
def list_model(db: Session = Depends(get_db), uid=Depends(get_current_user)):
    # 查询model_config全表数据
    res = db.query(ModelConfig).all()
    # 包装统一返回体
    return success(data=res)

# 新增大模型配置接口
@router.post("/add")
def add_model(name: str, ak: str, base_url: str, temp: float,
              db: Session = Depends(get_db), uid=Depends(get_current_user)):
    # 组装ORM对象
    new_model = ModelConfig(model_name=name, api_key=ak, base_url=base_url, temperature=temp)
    db.add(new_model)     # 添加到会话
    db.commit()           # 提交入库
    return success(msg="添加成功")

# 启用/禁用模型
@router.put("/switch")
def switch_model(mid: int, enable: int = Query(ge=0, le=1),
                 db: Session = Depends(get_db), uid=Depends(get_current_user)):
    # 根据主键查数据
    item = db.query(ModelConfig).get(mid)
    # 修改启用状态 0禁用 1启用
    item.is_enable = enable
    db.commit()
    return success(msg="修改成功")