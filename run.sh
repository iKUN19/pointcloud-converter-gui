#!/bin/bash
# 点云转换工具启动脚本

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# 检查配置文件
if [ ! -f "config.yaml" ]; then
    echo "错误: 配置文件 config.yaml 不存在"
    echo "请先运行安装脚本: ./setup.sh"
    echo "或手动复制配置文件: cp config.yaml.example config.yaml"
    exit 1
fi

# 检查 Python 脚本
if [ ! -f "pointcloud_converter_gui.py" ]; then
    echo "错误: pointcloud_converter_gui.py 不存在"
    exit 1
fi

# 启动程序
echo "启动点云转换工具..."
python3 pointcloud_converter_gui.py
