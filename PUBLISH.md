# GitHub 发布指南

本文档说明如何将点云转换工具发布到 GitHub。

## 准备工作

已完成的文件:
- ✅ `pointcloud_converter_gui.py` - 主程序 (已修改为使用配置文件)
- ✅ `config.yaml.example` - 配置文件示例
- ✅ `requirements.txt` - Python 依赖
- ✅ `.gitignore` - Git 忽略文件
- ✅ `setup.sh` - 一键安装脚本
- ✅ `run.sh` - 启动脚本
- ✅ `README.md` - 项目说明
- ✅ `INSTALL.md` - 详细安装指南

## 发布步骤

### 1. 初始化 Git 仓库 (如果还没有)

```bash
cd /home/luo/map_ws
git init
```

### 2. 添加文件到 Git

```bash
# 添加主要文件
git add pointcloud_converter_gui.py
git add config.yaml.example
git add requirements.txt
git add setup.sh
git add run.sh
git add .gitignore
git add README.md
git add INSTALL.md

# 添加源码目录 (确保包含 CMakeLists.txt 等源文件)
git add las2pcd/
git add pointcloud_divider-master/

# 添加其他文档 (如果有)
git add QUICKSTART.md
git add UPDATE.md
```

### 3. 创建第一次提交

```bash
git commit -m "Initial commit: Point Cloud Converter GUI

功能特性:
- LAS → PCD 转换 (RGB 和强度模式)
- 点云分割
- PCD 增强
- 批量处理
- 一键流程

技术亮点:
- 使用配置文件而非硬编码路径
- 跨平台友好
- 完整的安装脚本
- 详细的文档"
```

### 4. 在 GitHub 上创建仓库

1. 登录 GitHub
2. 点击右上角 "+" → "New repository"
3. 填写信息:
   - **Repository name**: `pointcloud-converter-gui`
   - **Description**: "点云地图转换工具 - 支持 LAS→PCD 转换、点云分割、批量处理的图形界面工具"
   - **Public** 或 **Private** (根据需要选择)
   - 不要勾选 "Initialize this repository with a README" (我们已经有了)

### 5. 关联远程仓库并推送

```bash
# 关联远程仓库 (替换为你的 GitHub 用户名)
git remote add origin https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git

# 推送到 GitHub
git branch -M main
git push -u origin main
```

### 6. 创建 Release (可选但推荐)

1. 在 GitHub 仓库页面,点击 "Releases"
2. 点击 "Create a new release"
3. 填写信息:
   - **Tag version**: `v1.0.0`
   - **Release title**: "v1.0.0 - 首次发布"
   - **Description**:
     ```
     ## 🎉 首次发布

     点云地图转换工具正式发布!

     ### ✨ 主要功能
     - LAS → PCD 转换 (支持 RGB 和强度模式)
     - 点云分割 (按网格分割大型点云)
     - PCD 增强 (Gamma 校正)
     - 批量处理
     - 一键流程 (LAS → PCD → 分割 → 增强)

     ### 📦 安装方法
     ```bash
     git clone https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git
     cd pointcloud-converter-gui
     ./setup.sh
     ./run.sh
     ```

     ### 📖 文档
     - [安装指南](INSTALL.md)
     - [项目说明](README.md)

     ### 💡 技术特性
     - 基于 PyQt5 的图形界面
     - 使用配置文件管理路径
     - 自动检测 LAS 文件元数据
     - 多线程处理,实时进度显示

     ### 🙏 致谢
     感谢以下开源项目:
     - PDAL - Point Data Abstraction Library
     - PCL - Point Cloud Library
     - libLAS - LAS file library
     ```

4. 点击 "Publish release"

## 别人如何使用

用户只需要三步:

```bash
# 1. 克隆仓库
git clone https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git
cd pointcloud-converter-gui

# 2. 运行安装
./setup.sh

# 3. 启动程序
./run.sh
```

## 更新说明

当你更新代码后:

```bash
# 1. 添加修改的文件
git add .

# 2. 提交更改
git commit -m "描述你的更改"

# 3. 推送到 GitHub
git push
```

## 重要提示

### ⚠️ 不要提交这些文件
`.gitignore` 已经配置好,以下文件/目录不会被提交:
- `build/` - 编译输出
- `*.pcd`, `*.las` - 点云数据文件
- `config.yaml` - 用户配置 (只提交 config.yaml.example)
- `__pycache__/` - Python 缓存
- 测试数据目录 (`las/`, `pcd/`, `fp/`, `yi/`)

### ✅ 必须提交的源码
确保以下源码被提交:
- `las2pcd/*.cpp` - C++ 源文件
- `las2pcd/CMakeLists.txt` - 编译配置
- `pointcloud_divider-master/src/` - 分割工具源码
- `pointcloud_divider-master/CMakeLists.txt`

### 📝 检查清单

发布前检查:
- [ ] 所有硬编码路径已移除
- [ ] `config.yaml.example` 配置正确
- [ ] `requirements.txt` 包含所有 Python 依赖
- [ ] `setup.sh` 可以成功运行
- [ ] `.gitignore` 配置正确
- [ ] README.md 说明清晰
- [ ] INSTALL.md 步骤完整

## 示例 README 徽章

可以在 README.md 开头添加:

```markdown
![Version](https://img.shields.io/badge/version-1.0.0-blue)
![Python](https://img.shields.io/badge/python-3.6+-green)
![License](https://img.shields.io/badge/license-MIT-orange)
![Platform](https://img.shields.io/badge/platform-Linux-lightgrey)
```

## 许可证

建议添加 MIT License:

创建 `LICENSE` 文件:
```bash
cat > LICENSE << 'EOF'
MIT License

Copyright (c) 2025 Your Name

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
EOF
```

## 持续维护

建议在 GitHub 上:
1. 启用 Issues - 让用户报告问题
2. 创建 Pull Request 模板
3. 添加 CONTRIBUTING.md 指导贡献者
4. 使用 GitHub Actions 进行 CI/CD (可选)

## 获取帮助

如果在发布过程中遇到问题:
- GitHub 文档: https://docs.github.com/
- Git 教程: https://git-scm.com/book/zh/v2

祝发布顺利! 🎉
