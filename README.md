# AI统一对话服务平台
## 项目简介
FastAPI+LangChain+MySQL+Redis实现AI中台，统一管理多个大模型，支持普通问答、SSE流式问答、JWT登录鉴权、多轮上下文记忆、日志记录、调用量统计。
## 技术栈
后端：FastAPI、SQLAlchemy
数据库：MySQL8.0、Redis
AI框架：LangChain、langchain-openai
权限：python-jwt、bcrypt密码加密
## 项目功能
1. 用户登录鉴权：JWT令牌校验，所有对话接口必须登录
2. 模型管理：新增/查看/启用禁用大模型配置（api_key、base_url）
3. 对话功能：一次性普通问答、SSE长链接流式打字效果输出
4. 上下文：Redis存储用户多轮聊天记录，24小时自动过期
5. 数据持久化：所有对话记录自动存入MySQL chat_record表
6. 系统日志：全链路异常/操作日志打印，方便排错
7. 调用统计：Redis自增统计每日接口调用总数
## 环境部署
### 1.安装依赖
pip install -r requirements.txt
### 2.前置环境
1. 本地开启MySQL，新建数据库ai_platform，修改config.py账号密码
2. 本地启动Redis服务，默认端口6379
### 3.项目启动
1. main.py打开 Base.metadata.create_all(bind=engine)，运行一次自动创建三张数据表，之后注释该行
2. 启动命令：python main.py
3. 接口文档地址：http://127.0.0.1:8000/docs
## 接口使用全流程
1. 调用/api/auth/login，传入账号密码获取token
2. docs页面右上角Authorize输入token完成全局登录鉴权
3. /api/model/add 添加大模型配置，保存得到model_id
4. 使用model_id调用/api/chat/normal（普通对话）、/api/chat/stream（流式对话）
## 目录结构
ai_platform/
├── main.py          #项目入口
├── config.py        #全局配置
├── database.py      #数据库连接
├── redis_client.py  #redis连接
├── common/          #工具类（异常、鉴权、日志、统一返回）
├── models/          #数据库ORM映射
├── api/             #所有接口路由
├── service/         #业务逻辑层