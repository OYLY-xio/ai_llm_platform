from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from database import get_db
from models.user import User
from passlib.hash import bcrypt #密码加密校验
from jose import jwt #jwt签发
from config import JWT_SECRET,JWT_ALGORITHM
from common.response import success,fail

router=APIRouter(prefix="/api/auth")

# 登录接口
@router.post("/login")
def login(username:str,pwd:str,db:Session=Depends(get_db)):
    # 根据用户名查用户
    user=db.query(User).filter(User.username==username).first()
    # 用户不存在 / 密码校验失败
    if not user or not bcrypt.verify(pwd,user.password):
        return fail(msg="账号密码错误")
    # 签发token，payload存放用户id
    token=jwt.encode({"uid":user.id},JWT_SECRET,algorithm=JWT_ALGORITHM)
    # 返回token和角色
    return success(data={"token":token,"role":user.role})