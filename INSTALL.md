# 安装指南

本文档提供详细的安装和部署步骤,帮助你快速设置点云转换工具。

## 目录

- [快速开始](#快速开始)
- [系统要求](#系统要求)
- [详细安装步骤](#详细安装步骤)
- [验证安装](#验证安装)
- [常见问题](#常见问题)

## 快速开始

如果你使用 Ubuntu/Debian 系统,可以使用一键安装脚本:

```bash
# 1. 克隆仓库
git clone https://github.com/your-username/pointcloud-converter-gui.git
cd pointcloud-converter-gui

# 2. 运行安装脚本
chmod +x setup.sh
./setup.sh

# 3. 启动程序
./run.sh
```

## 系统要求

### 操作系统
- Ubuntu 18.04+ / Debian 10+ (推荐)
- 其他 Linux 发行版 (需要手动调整依赖安装命令)

### 硬件要求
- CPU: 多核处理器 (推荐 4 核以上)
- 内存: 最低 4GB (推荐 8GB+)
- 磁盘: 根据点云文件大小,建议至少 10GB 可用空间

### 软件依赖

#### 系统级依赖
- Python 3.6+
- CMake 3.10+
- GCC/G++ (支持 C++11)
- Git

#### 点云处理库
- PDAL (Point Data Abstraction Library)
- PCL (Point Cloud Library)
- LASzip (LAS 文件压缩支持)
- yaml-cpp

#### Python 库
- PyQt5 >= 5.10
- PyYAML >= 5.1

## 详细安装步骤

### 方法 1: 使用自动安装脚本 (推荐)

```bash
./setup.sh
```

安装脚本会自动完成:
1. 检测系统环境
2. 安装系统依赖
3. 安装 Python 依赖
4. 编译 C++ 工具
5. 生成配置文件

### 方法 2: 手动安装

#### 步骤 1: 安装系统依赖

Ubuntu/Debian:
```bash
sudo apt-get update
sudo apt-get install -y \
    python3 \
    python3-pip \
    cmake \
    build-essential \
    git \
    pdal \
    libpdal-dev \
    liblas-bin \
    liblas-dev \
    liblaszip-dev \
    libpcl-dev \
    libyaml-cpp-dev
```

#### 步骤 2: 安装 Python 依赖

```bash
pip3 install -r requirements.txt
```

或手动安装:
```bash
pip3 install PyQt5 PyYAML
```

#### 步骤 3: 编译 las2pcd 工具

```bash
cd las2pcd
mkdir -p build && cd build
cmake ..
make -j$(nproc)
cd ../..
```

检查编译结果:
```bash
ls -l las2pcd/build/las2pcd
ls -l las2pcd/build/las2pcd_intensity
ls -l las2pcd/build/pcd_enhancer
```

#### 步骤 4: 编译 pointcloud_divider 工具

```bash
cd pointcloud_divider-master
mkdir -p build && cd build
cmake ..
make -j$(nproc)
cd ../..
```

检查编译结果:
```bash
ls -l pointcloud_divider-master/build/pointcloud_divider
```

#### 步骤 5: 生成配置文件

```bash
cp config.yaml.example config.yaml
```

如果需要自定义路径,编辑 `config.yaml`:
```bash
nano config.yaml
```

## 验证安装

### 1. 检查系统工具

```bash
# 检查 PDAL
pdal --version

# 检查 lasinfo
lasinfo --version

# 检查 Python
python3 --version
```

### 2. 检查编译的可执行文件

```bash
# 检查文件是否存在
ls -l las2pcd/build/las2pcd
ls -l las2pcd/build/las2pcd_intensity
ls -l las2pcd/build/pcd_enhancer
ls -l pointcloud_divider-master/build/pointcloud_divider

# 测试可执行性
las2pcd/build/las2pcd --help
```

### 3. 检查 Python 依赖

```bash
python3 -c "import PyQt5; print('PyQt5 版本:', PyQt5.Qt.PYQT_VERSION_STR)"
python3 -c "import yaml; print('PyYAML 已安装')"
```

### 4. 测试启动程序

```bash
./run.sh
```

如果程序正常启动并显示图形界面,说明安装成功!

## 配置文件说明

配置文件 `config.yaml` 的结构:

```yaml
# 可执行程序路径
executables:
  las2pcd: "las2pcd/build/las2pcd"
  las2pcd_intensity: "las2pcd/build/las2pcd_intensity"
  pcd_enhancer: "las2pcd/build/pcd_enhancer"
  pointcloud_divider: "pointcloud_divider-master/build/pointcloud_divider"

# 默认参数
defaults:
  divider:
    grid_size_x: 20      # 网格大小 X (米)
    grid_size_y: 20      # 网格大小 Y (米)
    leaf_size: 0.2       # 降采样叶子大小 (米)
    merge_pcds: false    # 是否合并为单文件
  output_prefix: "pointcloud_map"  # 输出文件前缀
```

路径说明:
- 可以使用相对路径 (相对于配置文件位置)
- 也可以使用绝对路径
- 程序会自动处理路径转换

## 常见问题

### 1. CMake 版本太低

错误信息:
```
CMake 3.10 or higher is required.  You are running version 3.5
```

解决方法:
```bash
# Ubuntu 18.04+
sudo apt-get install cmake

# 或从源码安装最新版
wget https://github.com/Kitware/CMake/releases/download/v3.25.0/cmake-3.25.0.tar.gz
tar -xzf cmake-3.25.0.tar.gz
cd cmake-3.25.0
./bootstrap && make -j$(nproc) && sudo make install
```

### 2. 找不到 PCL 库

错误信息:
```
Could not find a package configuration file provided by "PCL"
```

解决方法:
```bash
sudo apt-get install libpcl-dev
```

### 3. 编译失败: yaml-cpp 相关错误

解决方法:
```bash
sudo apt-get install libyaml-cpp-dev
```

### 4. Python 导入错误

错误信息:
```
ModuleNotFoundError: No module named 'PyQt5'
```

解决方法:
```bash
pip3 install --user PyQt5
# 或使用系统包管理器
sudo apt-get install python3-pyqt5
```

### 5. PDAL 命令找不到

错误信息:
```
pdal: command not found
```

解决方法:
```bash
sudo apt-get install pdal libpdal-dev
```

### 6. 权限错误

错误信息:
```
Permission denied
```

解决方法:
```bash
# 给脚本添加执行权限
chmod +x setup.sh
chmod +x run.sh

# 或使用 bash 运行
bash setup.sh
```

### 7. 配置文件路径错误

症状: 程序启动但无法找到可执行文件

解决方法:
1. 检查 `config.yaml` 是否存在
2. 确认路径是否正确
```bash
cat config.yaml
ls -l las2pcd/build/las2pcd
```

### 8. 在虚拟环境中安装

如果你使用 Python 虚拟环境:

```bash
# 创建虚拟环境
python3 -m venv venv

# 激活虚拟环境
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 运行程序
python3 pointcloud_converter_gui.py
```

## 卸载

如果需要卸载程序:

```bash
# 1. 删除编译文件
rm -rf las2pcd/build
rm -rf pointcloud_divider-master/build

# 2. 删除配置文件
rm config.yaml

# 3. 卸载 Python 依赖 (可选)
pip3 uninstall PyQt5 PyYAML

# 4. 删除整个目录
cd ..
rm -rf pointcloud-converter-gui
```

## 开发者选项

### 修改源码后重新编译

```bash
# 重新编译 las2pcd
cd las2pcd/build
make clean
cmake ..
make -j$(nproc)
cd ../..

# 重新编译 pointcloud_divider
cd pointcloud_divider-master/build
make clean
cmake ..
make -j$(nproc)
cd ../..
```

### 调试模式

启用 CMake 调试模式:
```bash
cmake -DCMAKE_BUILD_TYPE=Debug ..
make -j$(nproc)
```

### 查看详细日志

运行程序时查看详细输出:
```bash
python3 pointcloud_converter_gui.py 2>&1 | tee debug.log
```

## 更多帮助

如果遇到未列出的问题:

1. 查看 [README.md](README.md) 了解功能说明
2. 检查 GitHub Issues: https://github.com/your-username/pointcloud-converter-gui/issues
3. 提交新的 Issue 描述你的问题

## 更新日志

参见 [CHANGELOG.md](CHANGELOG.md) 了解版本更新历史。
