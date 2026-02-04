# 🚀 部署到云端完整指南

## 方式1：Streamlit Cloud（最推荐）⭐⭐⭐⭐⭐

**完全免费，最简单！**

### 第1步：创建 GitHub 仓库

1. 登录 https://github.com
2. 点击右上角 `+` → `New repository`
3. 仓库名：`stock-dashboard`
4. 设为 Public（公开）或 Private（私有都可以）
5. 点击 `Create repository`

### 第2步：上传代码

**方式A：用 Git 命令（推荐）**

```bash
# 初始化 Git
cd /Users/liangenguang/myenv
git init

# 添加所有文件
git add maotai_dashboard.py requirements.txt .streamlit/

# 提交
git commit -m "初始提交：股票监控面板"

# 添加远程仓库（替换成你的仓库地址）
git remote add origin https://github.com/你的用户名/stock-dashboard.git

# 推送到 GitHub
git branch -M main
git push -u origin main
```

**方式B：在 GitHub 网页上传**

1. 在仓库页面点击 `uploading an existing file`
2. 把这些文件拖进去：
   - `maotai_dashboard.py`
   - `requirements.txt`
   - `.streamlit/config.toml`
3. 点击 `Commit changes`

### 第3步：部署到 Streamlit Cloud

1. 访问 https://share.streamlit.io
2. 点击 `Sign in with GitHub`（需要授权）
3. 点击 `New app`
4. 填写：
   - **Repository**: 选择你刚创建的仓库
   - **Branch**: `main`
   - **Main file path**: `maotai_dashboard.py`
5. 点击 `Deploy`

**等待 2-5 分钟，你的 Dashboard 就上线了！**

### 第4步：访问你的应用

部署成功后，你会得到一个类似这样的链接：
```
https://你的用户名-stock-dashboard.streamlit.app
```

**任何人都可以通过这个链接访问！**

---

## 方式2：HuggingFace Spaces（完全免费）⭐⭐⭐⭐⭐

**支持 Streamlit，也非常简单！**

### 第1步：创建 Space

1. 访问 https://huggingface.co/spaces
2. 登录或注册账号
3. 点击 `Create new Space`
4. 填写：
   - **Owner**: 你的用户名
   - **Space name**: `stock-dashboard`
   - **License**: MIT
   - **SDK**: 选择 `Streamlit`
5. 点击 `Create Space`

### 第2步：上传文件

有两种方式：

**方式A：网页上传**
1. 进入你的 Space 页面
2. 点击 `Files` → `Add files`
3. 上传：
   - `maotai_dashboard.py`
   - `requirements.txt`

**方式B：用 Git**
```bash
git clone https://huggingface.co/spaces/你的用户名/stock-dashboard
cd stock-dashboard
cp /Users/liangenguang/myenv/maotai_dashboard.py .
cp /Users/liangenguang/myenv/requirements.txt .
git add .
git commit -m "添加股票面板"
git push
```

### 第3步：自动部署

上传后，HuggingFace 会自动部署！
链接类似：`https://huggingface.co/spaces/你的用户名/stock-dashboard`

---

## 方式3：Render（免费套餐）⭐⭐⭐⭐

**功能更强大，支持后端数据库！**

### 第1步：注册 Render

1. 访问 https://render.com
2. 用 GitHub 账号登录
3. 点击 `New` → `Web Service`

### 第2步：配置

- **GitHub Repository**: 选择你的仓库
- **Name**: `stock-dashboard`
- **Build Command**: `pip install -r requirements.txt`
- **Start Command**: `streamlit run maotai_dashboard.py --server.port=$PORT --server.address=0.0.0.0`
- **Instance Type**: `Free`（免费版）

### 第3步：部署

点击 `Create Web Service`，等待几分钟即可。

---

## 💰 费用对比

| 平台 | 免费版限制 | 付费版价格 |
|------|-----------|-----------|
| **Streamlit Cloud** | 完全免费！ | 无需付费 |
| **HuggingFace** | 免费但有流量限制 | $9/月起 |
| **Render** | 免费版15分钟无访问休眠 | $7/月起 |
| **Railway** | $5 免费额度 | $5/月起 |
| **自己的服务器** | 无 | ¥20-100/月 |

---

## ⚠️ 注意事项

### 免费版限制

**Streamlit Cloud：**
- ✅ 完全免费，无时间限制
- ✅ 无流量限制
- ✅ 私有项目也可以
- ⚠️ CPU 资源有限（运行 Python 脚本够用）

**HuggingFace：**
- ✅ 完全免费
- ⚠️ 可能有并发限制
- ✅ 社区活跃

**Render：**
- ✅ 免费
- ⚠️ 15分钟没人用会休眠（再次访问需等30秒启动）

---

## 🎯 推荐选择

**新手、快速展示：Streamlit Cloud** ⭐⭐⭐⭐⭐
- 完全免费
- 最简单
- 官方支持

**需要社区展示：HuggingFace** ⭐⭐⭐⭐⭐
- 免费且强大
- 社区可见，容易获得关注

**需要数据库/后端：Render** ⭐⭐⭐⭐
- 功能最全
- 支持数据库

---

## 🛠️ 常见问题

### Q1: 部署失败怎么办？
**A:**
- 检查 `requirements.txt` 是否正确
- 查看日志，看具体错误
- 本地测试确保代码能运行

### Q2: 如何更新代码？
**A:**
- 本地修改代码
- `git push` 到 GitHub
- 自动重新部署！

### Q3: 数据怎么存储？
**A:**
- 免费版推荐：用数据库（如 SQLite、Supabase）
- 简单方案：每次从 API 获取新数据

### Q4: 能绑定自定义域名吗？
**A:**
- Streamlit Cloud：支持（付费）
- Render：支持
- 自己的服务器：完全支持

---

## 📋 快速开始清单

- [ ] 创建 GitHub 账号
- [ ] 创建 GitHub 仓库
- [ ] 上传代码到 GitHub
- [ ] 注册 Streamlit Cloud
- [ ] 部署应用
- [ ] 测试访问
- [ ] 分享链接给朋友！

---

## 🎉 恭喜！

部署完成后，你会得到：
- ✅ 一个永久可访问的网址
- ✅ 任何人都能访问你的 Dashboard
- ✅ 可以分享到简历、社交媒体
- ✅ 可以作为作品集展示

**开始部署吧！有问题随时问我！** 🚀
