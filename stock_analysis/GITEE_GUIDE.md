# 🚀 使用 Gitee（码云）快速部署

## 为什么用 Gitee？

✅ 国内访问速度快
✅ 完全免费
✅ 界面类似 GitHub
✅ 部署时可以用 GitHub（最后一步导过去）

---

## 第1步：注册 Gitee

1. 访问 https://gitee.com
2. 点击右上角 "注册"
3. 填写信息，完成注册
4. 完成实名认证（免费，5分钟）

---

## 第2步：创建仓库

1. 登录 Gitee
2. 点击右上角 `+` → `新建仓库`
3. 填写：
   - **仓库名称**: `stock-dashboard`
   - **是否公开**: 选择"公开"或"私有"都可以
   - **初始化仓库**: 全部不选（我们有代码了）
4. 点击 `创建`

---

## 第3步：推送代码到 Gitee

**方法A：用命令行（推荐）**

```bash
# 进入你的项目目录
cd /Users/liangenguang/myenv

# 初始化 Git（如果还没有）
git init

# 添加所有需要的文件
git add maotai_dashboard.py requirements.txt .streamlit/

# 提交
git commit -m "初始提交：股票监控面板"

# 添加远程仓库（替换成你的 Gitee 地址）
git remote add origin https://gitee.com/你的用户名/stock-dashboard.git

# 推送
git branch -M main
git push -u origin main
```

**方法B：在 Gitee 网页上传**

1. 在你的仓库页面，点击 "克隆/下载"
2. 选择 "从本地上传"
3. 把这些文件拖进去：
   - `maotai_dashboard.py`
   - `requirements.txt`
   - `.streamlit/config.toml`
4. 点击 "提交"

---

## 第4步：部署到 Streamlit Cloud

**重要：Streamlit Cloud 只支持 GitHub！**

### 方法A：从 Gitee 导到 GitHub（推荐）

1. 在 Gitee 仓库页面，找到右上角 "从 GitHub 导入"
2. 或者直接在 GitHub 创建新仓库，克隆 Gitee 的内容

**方法B：直接用 GitHub（解决慢的问题）**

如果 GitHub 慢，可以：
- 用加速代理：https://ghproxy.com
- 或者用命令（后面教）

---

## 加速 GitHub 访问

### 方法1：使用代理加速

```bash
# 设置 Git 代理（如果你有代理）
git config --global http.proxy http://127.0.0.1:7890
git config --global https.proxy http://127.0.0.1:7890

# 推送完成后取消代理
git config --global --unset http.proxy
git config --global --unset https.proxy
```

### 方法2：修改 Hosts（需要管理员权限）

在 `/etc/hosts` 添加：
```
140.82.112.4 github.com
140.82.114.9 github.com
151.101.1.6 github.com
151.101.1.194 github.com
```

### 方法3：使用 ghproxy

```bash
# 使用加速地址克隆
git clone https://ghproxy.com/https://github.com/用户名/仓库.git
```

---

## 最简单方案（推荐）⭐⭐⭐⭐⭐

### 先用 Gitee 保存代码，最后一步再导到 GitHub

1. **用 Gitee**（速度快）
   - 注册 Gitee
   - 创建仓库
   - 推送代码

2. **在 Gitee 仓库**，点击右上角 "导出到 GitHub"
   - 一键导出
   - 会自动创建 GitHub 仓库

3. **在 GitHub 仓库**，部署到 Streamlit Cloud
   - 访问 https://share.streamlit.io
   - 选择从 GitHub 导入

---

## 快速开始命令

### 如果你选择 Gitee：

```bash
cd /Users/liangenguang/myenv
git init
git add maotai_dashboard.py requirements.txt .streamlit/
git commit -m "初始提交"
git remote add origin https://gitee.com/你的用户名/stock-dashboard.git
git branch -M main
git push -u origin main
```

### 如果你选择 GitHub（不加速）：

```bash
cd /Users/liangenguang/myenv
git init
git add maotai_dashboard.py requirements.txt .streamlit/
git commit -m "初始提交"
git remote add origin https://github.com/egliang/stock-dashboard.git
git branch -M main
git push -u origin main
```

（把 `egliang` 换成你的 GitHub 用户名）

---

## 💡 总结

| 方案 | 速度 | 推荐度 |
|------|------|--------|
| **Gitee（国内）** | ⚡⚡⚡⚡⚡ | ⭐⭐⭐⭐⭐ |
| **GitHub（不加速）** | ⚡⚡ | ⭐⭐⭐ |
| **GitHub（代理）** | ⚡⚡⚡⚡⚡ | ⭐⭐⭐⭐ |
| **Gitee + GitHub** | ⚡⚡⚡⚡⚡ | ⭐⭐⭐⭐⭐ |

**推荐：先 Gitee 保存代码，再导到 GitHub 部署！**

---

**有问题随时问我！** 🚀
