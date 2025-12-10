# GitHub 上传超详细教程

这是一个**零基础**也能看懂的 GitHub 上传教程,包含每一个命令的详细说明。

## 📋 目录
- [前期准备](#前期准备)
- [第一步: 本地 Git 初始化](#第一步-本地-git-初始化)
- [第二步: GitHub 创建仓库](#第二步-github-创建仓库)
- [第三步: 上传代码](#第三步-上传代码)
- [第四步: 验证成功](#第四步-验证成功)
- [常见错误解决](#常见错误解决)

---

## 前期准备

### 1. 检查 Git 是否安装

```bash
git --version
```

**如果显示版本号,说明已安装,跳到下一步**

**如果提示找不到命令,需要安装:**
```bash
sudo apt-get update
sudo apt-get install git
git --version  # 再次检查
```

### 2. 配置 Git 用户信息 (第一次使用必须做)

```bash
# 设置你的名字 (会显示在提交记录中)
git config --global user.name "你的名字"

# 设置你的邮箱 (最好用 GitHub 注册邮箱)
git config --global user.email "your-email@example.com"

# 检查配置是否成功
git config --global --list
```

**示例:**
```bash
git config --global user.name "Zhang San"
git config --global user.email "zhangsan@gmail.com"
```

### 3. 进入你的项目目录

```bash
cd /home/luo/map_ws
pwd  # 确认当前路径
ls   # 查看文件列表
```

---

## 第一步: 本地 Git 初始化

### 1.1 初始化 Git 仓库

```bash
cd /home/luo/map_ws
git init
```

**预期输出:**
```
Initialized empty Git repository in /home/luo/map_ws/.git/
```

**这一步做了什么:** 在当前目录创建了一个隐藏的 `.git` 文件夹,用来跟踪文件变化

### 1.2 查看当前状态

```bash
git status
```

**预期输出 (红色文字):**
```
On branch master

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        .gitignore
        INSTALL.md
        README.md
        config.yaml.example
        las2pcd/
        pointcloud_converter_gui.py
        ...

nothing added to commit but untracked files present (use "git add" to track)
```

**解读:** 红色文字表示这些文件还没有被 Git 跟踪

### 1.3 添加所有文件

```bash
git add .
```

**注意:** 这个点 `.` 表示添加当前目录所有文件

**这一步做了什么:** 告诉 Git 跟踪这些文件,.gitignore 中的文件会被自动排除

### 1.4 再次查看状态

```bash
git status
```

**预期输出 (绿色文字):**
```
On branch master

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   .gitignore
        new file:   INSTALL.md
        new file:   README.md
        ...
```

**解读:** 绿色文字表示这些文件已准备好提交

### 1.5 创建第一次提交

```bash
git commit -m "首次提交: 点云转换工具"
```

**预期输出:**
```
[master (root-commit) abc1234] 首次提交: 点云转换工具
 20 files changed, 3000 insertions(+)
 create mode 100644 .gitignore
 create mode 100644 INSTALL.md
 ...
```

**提交信息可以写得更详细:**
```bash
git commit -m "首次提交: 点云转换工具

功能:
- LAS → PCD 转换
- 点云分割
- 批量处理
- 一键安装脚本"
```

### 1.6 验证提交成功

```bash
git log --oneline
```

**预期输出:**
```
abc1234 (HEAD -> master) 首次提交: 点云转换工具
```

---

## 第二步: GitHub 创建仓库

### 2.1 注册/登录 GitHub

**如果没有账号:**
1. 访问: https://github.com/signup
2. 填写邮箱、密码、用户名
3. 验证邮箱

**如果已有账号:**
1. 访问: https://github.com
2. 点击右上角 "Sign in" 登录

### 2.2 创建新仓库

**方法一: 通过菜单**
1. 登录后,点击右上角 "+" 号
2. 选择 "New repository"

**方法二: 直接访问**
访问: https://github.com/new

### 2.3 填写仓库信息

**⚠️ 重要设置:**

**Repository name (仓库名):**
```
pointcloud-converter-gui
```
- 只能包含字母、数字、连字符、下划线
- 不能有空格

**Description (描述,可选):**
```
点云地图转换工具 - LAS转PCD、点云分割、批量处理
```

**Public or Private:**
- ✅ 选择 **Public** (公开,所有人可见)
- 或选择 **Private** (私有,只有你能看)

**⚠️ 下面三个选项都不要勾选:**
- ❌ **不要勾选** "Add a README file"
- ❌ **不要勾选** "Add .gitignore"
- ❌ **不要勾选** "Choose a license"

**为什么不勾选:** 因为我们本地已经有这些文件了

### 2.4 点击创建

点击绿色按钮: **"Create repository"**

### 2.5 记录仓库地址

创建成功后,你会看到一个页面,找到这两个地址:

**HTTPS 地址 (推荐):**
```
https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git
```

**SSH 地址:**
```
git@github.com:YOUR-USERNAME/pointcloud-converter-gui.git
```

**⚠️ 重要:**
- 把 `YOUR-USERNAME` 替换成你的 GitHub 用户名
- 例如你的用户名是 `zhangsan`,那地址就是:
  ```
  https://github.com/zhangsan/pointcloud-converter-gui.git
  ```

**复制这个地址!** 下一步会用到

---

## 第三步: 上传代码

### 3.1 连接本地和远程仓库

回到终端,在项目目录运行:

```bash
# 添加远程仓库 (把下面的地址替换成你的!)
git remote add origin https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git
```

**完整示例 (假设用户名是 zhangsan):**
```bash
git remote add origin https://github.com/zhangsan/pointcloud-converter-gui.git
```

**验证是否添加成功:**
```bash
git remote -v
```

**预期输出:**
```
origin  https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git (fetch)
origin  https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git (push)
```

### 3.2 重命名分支为 main

```bash
git branch -M main
```

**为什么要这样做:** GitHub 默认使用 `main` 作为主分支名,而老版本 Git 默认是 `master`

**验证分支名:**
```bash
git branch
```

**预期输出:**
```
* main
```

### 3.3 推送代码到 GitHub

```bash
git push -u origin main
```

**这一步做了什么:**
- `push`: 推送代码到远程
- `-u`: 设置上游分支,以后只需 `git push` 即可
- `origin`: 远程仓库的名字
- `main`: 分支名

### 3.4 输入 GitHub 凭证

**⚠️ 重要:** GitHub 不再支持密码登录,必须使用 **Personal Access Token (个人访问令牌)**

#### 创建 Personal Access Token

**步骤:**

1. 登录 GitHub
2. 点击右上角头像 → "Settings" (设置)
3. 左侧菜单拉到最下面,点击 "Developer settings"
4. 点击 "Personal access tokens" → "Tokens (classic)"
5. 点击 "Generate new token" → "Generate new token (classic)"
6. 填写信息:
   - **Note (备注):** `pointcloud-converter-gui`
   - **Expiration (过期时间):** 选择 `90 days` 或更长
   - **Select scopes (权限):** ✅ 勾选 `repo` (完整仓库权限)
7. 滚动到底部,点击绿色按钮 "Generate token"
8. **⚠️ 复制 Token!** (只显示一次,格式类似: `ghp_xxxxxxxxxxxxxxxxxxxx`)

**保存 Token 到安全的地方!** (记事本、密码管理器等)

#### 使用 Token 推送

```bash
git push -u origin main
```

**会提示输入用户名:**
```
Username for 'https://github.com':
```
输入你的 GitHub 用户名,按回车

**会提示输入密码:**
```
Password for 'https://YOUR-USERNAME@github.com':
```
**粘贴你刚才复制的 Token** (不是 GitHub 密码!),按回车

**注意:** 粘贴 Token 时不会显示任何字符,这是正常的,直接按回车即可

### 3.5 查看推送进度

**预期输出:**
```
Enumerating objects: 50, done.
Counting objects: 100% (50/50), done.
Delta compression using up to 8 threads
Compressing objects: 100% (40/40), done.
Writing objects: 100% (50/50), 25.00 KiB | 5.00 MiB/s, done.
Total 50 (delta 10), reused 0 (delta 0)
remote: Resolving deltas: 100% (10/10), done.
To https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git
 * [new branch]      main -> main
Branch 'main' set up to track remote branch 'main' from 'origin'.
```

**🎉 看到这个输出,说明上传成功!**

### 3.6 保存凭证 (可选,避免每次输入)

```bash
# 永久保存凭证
git config --global credential.helper store
```

下次推送就不用再输入 Token 了

---

## 第四步: 验证成功

### 4.1 在浏览器中查看

访问你的仓库:
```
https://github.com/YOUR-USERNAME/pointcloud-converter-gui
```

**替换 YOUR-USERNAME 为你的用户名!**

**你应该看到:**
- ✅ 所有文件都显示在页面上
- ✅ README.md 的内容在页面底部显示
- ✅ 文件数量正确

### 4.2 检查文件列表

在 GitHub 页面上,应该看到这些文件:

```
📄 .gitignore
📄 INSTALL.md
📄 PUBLISH.md
📄 README.md
📄 config.yaml.example
📁 las2pcd/
📁 pointcloud_divider-master/
📄 pointcloud_converter_gui.py
📄 requirements.txt
📄 run.sh
📄 setup.sh
```

### 4.3 测试克隆 (验证别人能否使用)

在另一个目录测试:

```bash
cd /tmp
git clone https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git
cd pointcloud-converter-gui
ls -la
```

**如果能看到所有文件,说明上传成功!** ✅

---

## 常见错误解决

### ❌ 错误 1: `git: command not found`

**原因:** 没有安装 Git

**解决:**
```bash
sudo apt-get update
sudo apt-get install git
```

### ❌ 错误 2: `fatal: remote origin already exists`

**原因:** 已经添加过远程仓库了

**解决:**
```bash
# 先删除旧的
git remote remove origin

# 再重新添加
git remote add origin https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git
```

### ❌ 错误 3: `remote: Permission denied`

**原因:** 用户名或 Token 错误

**解决:**
1. 确认用户名拼写正确
2. 重新生成 Personal Access Token
3. 确保 Token 勾选了 `repo` 权限
4. 清除保存的凭证:
   ```bash
   git config --global --unset credential.helper
   ```
5. 重新推送,输入新的 Token

### ❌ 错误 4: `error: failed to push some refs`

**完整错误信息:**
```
! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/...'
```

**原因:** 远程仓库有你本地没有的内容

**解决:**
```bash
# 拉取远程更改
git pull origin main --allow-unrelated-histories

# 如果有冲突,解决后再提交
git add .
git commit -m "合并远程更改"

# 再次推送
git push origin main
```

### ❌ 错误 5: `File xxx.pcd is 100.00 MB; exceeds GitHub's file size limit`

**原因:** 文件超过 100MB

**解决:**
```bash
# 1. 查看是哪个文件
git status

# 2. 从暂存区移除大文件
git rm --cached xxx.pcd

# 3. 添加到 .gitignore
echo "*.pcd" >> .gitignore
echo "*.las" >> .gitignore

# 4. 重新提交
git add .
git commit --amend -m "首次提交: 点云转换工具"

# 5. 强制推送 (小心使用!)
git push -u origin main --force
```

### ❌ 错误 6: 推送速度很慢

**原因:** 网络问题或文件太多

**解决:**
```bash
# 增加缓冲区大小
git config --global http.postBuffer 524288000

# 如果有代理,设置代理
git config --global http.proxy http://127.0.0.1:7890
```

### ❌ 错误 7: `Support for password authentication was removed`

**完整错误:**
```
remote: Support for password authentication was removed on August 13, 2021.
remote: Please use a personal access token instead.
```

**原因:** 使用了密码而不是 Token

**解决:**
- 不要输入 GitHub 密码
- 必须使用 Personal Access Token (见 3.4 节)

---

## 📝 后续更新代码流程

当你修改了代码,想更新到 GitHub:

```bash
# 1. 查看修改了哪些文件
git status

# 2. 添加修改的文件
git add .
# 或只添加特定文件
git add pointcloud_converter_gui.py

# 3. 提交更改
git commit -m "修复: 描述你修改了什么"

# 4. 推送到 GitHub
git push
```

**完整示例:**
```bash
# 修改了 pointcloud_converter_gui.py
git add pointcloud_converter_gui.py
git commit -m "修复: 修复 LAS 文件读取错误"
git push
```

---

## 🎯 快速参考命令

```bash
# === 第一次上传 ===
cd /home/luo/map_ws
git init
git add .
git commit -m "首次提交"
git remote add origin https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git
git branch -M main
git push -u origin main

# === 后续更新 ===
git add .
git commit -m "更新说明"
git push

# === 常用命令 ===
git status           # 查看状态
git log --oneline    # 查看提交历史
git remote -v        # 查看远程仓库
git branch           # 查看分支
```

---

## 🎉 完成!

**你的项目地址:**
```
https://github.com/YOUR-USERNAME/pointcloud-converter-gui
```

**别人可以这样使用:**
```bash
git clone https://github.com/YOUR-USERNAME/pointcloud-converter-gui.git
cd pointcloud-converter-gui
./setup.sh
./run.sh
```

**分享你的项目!** 🚀

---

## 📚 相关文档

- [INSTALL.md](INSTALL.md) - 详细安装指南
- [PUBLISH.md](PUBLISH.md) - 发布流程说明
- [README.md](README.md) - 项目说明

**需要更多帮助?**
- GitHub 官方文档: https://docs.github.com/cn
- Git 中文教程: https://git-scm.com/book/zh/v2
