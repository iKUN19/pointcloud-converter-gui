#!/bin/bash
# 点云转换工具一键安装脚本
# 适用于 Ubuntu/Debian 系统

set -e  # 遇到错误立即退出

echo "========================================="
echo "  点云转换工具 - 一键安装脚本"
echo "========================================="
echo ""

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

echo -e "${YELLOW}[步骤 1/6]${NC} 检查系统..."
if [ ! -f /etc/os-release ]; then
    echo -e "${RED}错误: 无法检测操作系统${NC}"
    exit 1
fi

. /etc/os-release
echo "检测到系统: $NAME $VERSION"
echo ""

echo -e "${YELLOW}[步骤 2/6]${NC} 安装系统依赖..."
echo "需要 sudo 权限来安装系统软件包"

# 更新软件包列表
sudo apt-get update

# 安装必需的系统依赖
sudo apt-get install -y \
    python3 \
    python3-pip \
    cmake \
    build-essential \
    git

# 安装点云处理工具
echo "安装点云处理工具..."
sudo apt-get install -y \
    pdal \
    libpdal-dev \
    liblas-bin \
    liblas-dev \
    liblaszip-dev

# 安装 PCL 和 yaml-cpp
echo "安装 PCL 和 yaml-cpp..."
sudo apt-get install -y \
    libpcl-dev \
    libyaml-cpp-dev

echo -e "${GREEN}✓ 系统依赖安装完成${NC}"
echo ""

echo -e "${YELLOW}[步骤 3/6]${NC} 安装 Python 依赖..."
if [ -f requirements.txt ]; then
    pip3 install --user -r requirements.txt
    echo -e "${GREEN}✓ Python 依赖安装完成${NC}"
else
    echo -e "${YELLOW}警告: requirements.txt 未找到,手动安装依赖${NC}"
    pip3 install --user PyQt5 PyYAML
fi
echo ""

echo -e "${YELLOW}[步骤 4/6]${NC} 编译 las2pcd 工具..."
if [ -d "las2pcd" ]; then
    cd las2pcd
    mkdir -p build
    cd build

    echo "运行 CMake..."
    cmake ..

    echo "编译中..."
    make -j$(nproc)

    cd "$SCRIPT_DIR"

    # 检查编译结果
    if [ -f "las2pcd/build/las2pcd" ] && [ -f "las2pcd/build/las2pcd_intensity" ]; then
        echo -e "${GREEN}✓ las2pcd 编译成功${NC}"
    else
        echo -e "${RED}✗ las2pcd 编译失败${NC}"
        echo "请检查编译日志"
    fi
else
    echo -e "${YELLOW}警告: las2pcd 目录不存在,跳过编译${NC}"
fi
echo ""

echo -e "${YELLOW}[步骤 5/6]${NC} 编译 pointcloud_divider 工具..."
if [ -d "pointcloud_divider-master" ]; then
    cd pointcloud_divider-master
    mkdir -p build
    cd build

    echo "运行 CMake..."
    cmake ..

    echo "编译中..."
    make -j$(nproc)

    cd "$SCRIPT_DIR"

    # 检查编译结果
    if [ -f "pointcloud_divider-master/build/pointcloud_divider" ]; then
        echo -e "${GREEN}✓ pointcloud_divider 编译成功${NC}"
    else
        echo -e "${RED}✗ pointcloud_divider 编译失败${NC}"
        echo "请检查编译日志"
    fi
else
    echo -e "${YELLOW}警告: pointcloud_divider-master 目录不存在,跳过编译${NC}"
fi
echo ""

echo -e "${YELLOW}[步骤 6/6]${NC} 生成配置文件..."
if [ ! -f "config.yaml" ]; then
    if [ -f "config.yaml.example" ]; then
        cp config.yaml.example config.yaml
        echo -e "${GREEN}✓ 已从 config.yaml.example 生成 config.yaml${NC}"
    else
        # 手动创建配置文件
        cat > config.yaml << 'EOF'
# 点云转换工具配置文件
executables:
  las2pcd: "las2pcd/build/las2pcd"
  las2pcd_intensity: "las2pcd/build/las2pcd_intensity"
  pcd_enhancer: "las2pcd/build/pcd_enhancer"
  pointcloud_divider: "pointcloud_divider-master/build/pointcloud_divider"

defaults:
  divider:
    grid_size_x: 20
    grid_size_y: 20
    leaf_size: 0.2
    merge_pcds: false
  output_prefix: "pointcloud_map"
EOF
        echo -e "${GREEN}✓ 已创建默认 config.yaml${NC}"
    fi
else
    echo -e "${YELLOW}config.yaml 已存在,跳过生成${NC}"
fi
echo ""

echo "========================================="
echo -e "${GREEN}安装完成!${NC}"
echo "========================================="
echo ""
echo "验证安装:"
echo "  1. 检查可执行文件:"
echo "     ls -l las2pcd/build/las2pcd"
echo "     ls -l las2pcd/build/las2pcd_intensity"
echo "     ls -l las2pcd/build/pcd_enhancer"
echo "     ls -l pointcloud_divider-master/build/pointcloud_divider"
echo ""
echo "  2. 测试工具:"
echo "     pdal --version"
echo "     lasinfo --version"
echo ""
echo "启动程序:"
echo "     python3 pointcloud_converter_gui.py"
echo ""
echo "  或使用启动脚本:"
echo "     ./run.sh"
echo ""
echo "遇到问题?"
echo "  - 查看 README.md 获取更多信息"
echo "  - 检查编译日志中的错误信息"
echo "  - 确保所有依赖都已正确安装"
echo ""
