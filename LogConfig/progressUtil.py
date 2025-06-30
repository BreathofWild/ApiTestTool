import threading
from tqdm import tqdm
import time

# 全局变量，用于存储当前进度
progress_counter = 0
# 全局变量，用于控制进度条线程的运行状态
is_running = True

# 全局变量，用于存储当前进度
progress_counter = 0
# 全局变量，用于控制进度条线程的运行状态
is_running = True

def progress_bar_thread(total):
    """
    该函数作为一个线程运行，用于显示进度条
    """
    global progress_counter, is_running
    # 创建一个 tqdm 进度条对象，设置总进度为 100
    with tqdm(total=total, desc="Processing", unit="it") as pbar:
        while is_running:
            # 获取当前的进度计数器
            current_progress = progress_counter
            # 更新进度条到当前进度
            pbar.n = current_progress
            # 更新进度条的显示
            pbar.refresh()
            # 短暂休眠，避免过于频繁地更新进度条
            time.sleep(0.1)