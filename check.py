import platform
import os

print(f"系统节点名: {platform.node()}")
print(f"系统架构: {platform.machine()}")
print(f"处理器信息: {platform.processor()}")
print(f"具体的系统版本: {platform.platform()}")
# 获取当前登录的用户名
print(f"当前用户: {os.getlogin() if hasattr(os, 'getlogin') else '未知'}")
