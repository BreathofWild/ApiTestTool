import logging
import colorlog

# 创建一个日志记录器
logger = colorlog.getLogger()
# 设置日志记录器的最低日志级别为 DEBUG
logger.setLevel(logging.DEBUG)

# 创建控制台处理器
handler = colorlog.StreamHandler()
handler.setFormatter(colorlog.ColoredFormatter(
    '%(log_color)s%(asctime)s - %(levelname)s - %(message)s',
    log_colors={
        'DEBUG': 'cyan',
        'INFO': 'green',
        'WARNING': 'yellow',
        'ERROR': 'red',
        'CRITICAL': 'red,bg_white',
    }
))
# 为控制台处理器设置日志级别为 INFO
handler.setLevel(logging.INFO)
# 将控制台处理器添加到日志记录器
logger.addHandler(handler)

# 创建文件处理器，用于保存所有级别的日志到 debug.log 文件，并指定编码为 utf-8
file_handler = logging.FileHandler('debug.log', encoding='utf-8')
# 设置文件处理器的日志级别为 DEBUG，确保它能处理所有级别的日志
file_handler.setLevel(logging.DEBUG)

# 为文件处理器设置格式化器
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
file_handler.setFormatter(formatter)
# 将文件处理器添加到日志记录器
logger.addHandler(file_handler)