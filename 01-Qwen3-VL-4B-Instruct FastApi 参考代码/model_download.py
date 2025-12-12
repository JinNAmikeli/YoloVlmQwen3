# model_download.py 完整修正代码
from modelscope.hub.snapshot_download import snapshot_download
import os

# 1. 定义ubuntu用户有权限的缓存目录
cache_dir = '/home/ubuntu/autodl-fs'
os.makedirs(cache_dir, exist_ok=True)  # 确保目录存在

# 2. 下载模型到该目录
model_dir = snapshot_download(
    'Qwen/Qwen3-VL-4B-Instruct',
    cache_dir=cache_dir,
    revision='master'
)
print(f'模型下载完成，路径：{model_dir}')  # 打印实际下载路径，供后续加载使用
