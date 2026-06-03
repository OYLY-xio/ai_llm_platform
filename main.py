from fastapi import FastAPI
from common.exception import global_exception_handler
from database import Base,engine
#导入路由后续补充
app = FastAPI(title="AI统一服务平台")
from api.auth_api import router as auth_router
from api.chat_api import router as chat_router
# 导入模型路由并注册
from api.model_api import router as model_router
app.include_router(model_router)
app.include_router(auth_router)
app.include_router(chat_router)
#注册全局异常
app.add_exception_handler(Exception,global_exception_handler)

#创建所有数据表(首次运行开启)
#Base.metadata.create_all(bind=engine)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app",host="0.0.0.0",port=8001,reload=True)