from jose import jwt,JWTError
from fastapi import Depends,HTTPException
from fastapi.security import OAuth2PasswordBearer
from config import JWT_SECRET,JWT_ALGORITHM

# 指定登录接口地址，自动从header取token
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/auth/login")

# 依赖函数：解析token，返回当前登录用户ID
def get_current_user(token:str=Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token,JWT_SECRET,algorithms=[JWT_ALGORITHM])
        uid:int = payload.get("uid")
        if not uid:
            raise HTTPException(status_code=401,detail="token失效")
        return uid
    except JWTError: #token篡改/过期捕获
        raise HTTPException(status_code=401,detail="token错误")