# 导入redis第三方库
import redis
# 从配置文件读取redis连接参数
from config import REDIS_HOST, REDIS_PORT

# 创建redis连接实例，decode_responses=True：自动把bytes转字符串，不用手动decode
rd = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)
# 对话上下文有效期24小时，单位秒，超过自动删除历史对话
CHAT_MEM_EXPIRE = 86400