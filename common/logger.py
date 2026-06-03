# 导入日志内置模块
import logging

# 配置全局日志格式、级别
logging.basicConfig(
    level=logging.INFO,  # 只打印INFO及以上级别日志：INFO/WARN/ERROR
    format="%(asctime)s | %(levelname)s | %(message)s", # 日志输出格式：时间|级别|内容
    datefmt="%Y-%m-%d %H:%M:%S" # 时间格式化样式
)
# 创建本项目日志实例，统一全项目使用
logger = logging.getLogger("ai_platform")