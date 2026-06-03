#数据库配置
DB_URL = "mysql+pymysql://root:123456@localhost:3306/ai_platform"
#redis配置
REDIS_HOST = "127.0.0.1"
REDIS_PORT = 6379
#jwt密钥
JWT_SECRET = "ai_platform_secret_2026"
JWT_ALGORITHM = "HS256"
#每日默认调用次数
DEFAULT_DAILY = 20