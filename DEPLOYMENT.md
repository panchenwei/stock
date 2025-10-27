# 部署指南

## 为什么GitHub只显示README？

GitHub仓库默认是**代码托管平台**，不会自动运行您的Flask应用。要让用户看到实际运行的Web页面，需要将应用部署到服务器。

## 部署方案选择

### ⭐ 方案1：Render（推荐 - 免费且简单）

**优点**：免费、自动部署、支持Python、无需信用卡

**步骤**：

1. 在项目根目录创建 `render.yaml`（已创建）

2. 访问 [Render.com](https://render.com)
   - 使用GitHub账号登录
   - 点击 "New +" → "Web Service"
   - 连接您的GitHub仓库：`panchenwei/stock`
   - Render会自动检测配置

3. 配置设置：
   - **Name**: stock-analyzer
   - **Environment**: Python 3
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
   - **Plan**: Free

4. 点击 "Create Web Service"，等待部署完成（约3-5分钟）

5. 获得部署地址，如：`https://stock-analyzer.onrender.com`

**注意**：免费版有限制
- 15分钟无访问会休眠
- 休眠后首次访问需要30秒唤醒

---

### 方案2：GitHub Pages + 静态版本（限制较多）

**说明**：GitHub Pages只能托管静态HTML，不支持Flask后端

**如何实现**：
1. 创建纯前端版本（JavaScript + HTML）
2. 使用公开的股票API直接在浏览器调用
3. 启用GitHub Pages

**限制**：
- 无法使用Python后端逻辑
- 无法使用matplotlib服务器端绘图
- 需要重写为纯JavaScript

---

### 方案3：PythonAnywhere（免费 + Python专用）

**优点**：专为Python设计、永久运行

**步骤**：
1. 注册 [PythonAnywhere.com](https://www.pythonanywhere.com)
2. 创建Web App → Flask
3. 上传代码或从GitHub拉取
4. 配置WSGI文件
5. 获得地址：`http://yourusername.pythonanywhere.com`

**限制**：
- 免费版每天访问量有限
- 只能使用白名单API

---

### 方案4：Vercel（现代化部署平台）

**优点**：快速、全球CDN、自动HTTPS

**步骤**：
1. 访问 [Vercel.com](https://vercel.com)
2. 使用GitHub登录
3. Import项目：`panchenwei/stock`
4. Vercel会自动部署

**注意**：需要添加 `vercel.json` 配置文件（已创建）

---

### 方案5：Railway（类似Heroku）

**优点**：简单易用、自动部署

**步骤**：
1. 访问 [Railway.app](https://railway.app)
2. 使用GitHub登录
3. "New Project" → "Deploy from GitHub repo"
4. 选择 `panchenwei/stock`
5. 自动部署并获得URL

**限制**：免费额度 $5/月，用完需付费

---

## 🚀 快速开始（推荐Render）

### 当前项目已包含的部署文件：

✅ `requirements.txt` - Python依赖
✅ `Procfile` - Render/Heroku部署配置
✅ `render.yaml` - Render自动部署配置
✅ `vercel.json` - Vercel部署配置

### 立即部署到Render：

1. 点击下面的按钮（需先提交部署文件到GitHub）：

   [![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/panchenwei/stock)

2. 或手动操作：
   - 访问 https://render.com
   - New Web Service
   - 连接 GitHub 仓库
   - 自动检测并部署

---

## 📝 更新README添加部署链接

部署成功后，在README.md中添加：

```markdown
## 在线演示

🌐 **在线访问**: https://your-app.onrender.com

（首次访问可能需要30秒启动）
```

---

## 🔧 本地开发

本地开发时仍然使用：

```bash
# 激活虚拟环境
.\env\Scripts\Activate.ps1  # Windows
source env/bin/activate      # Mac/Linux

# 运行应用
python app.py

# 访问
http://localhost:5000
```

---

## ❓ 常见问题

**Q: 为什么GitHub仓库不能直接运行应用？**
A: GitHub是代码托管平台，不是Web服务器。需要部署到支持Python运行的服务器。

**Q: 免费方案够用吗？**
A: 对于个人项目和演示，免费方案完全够用。

**Q: 部署后代码更新如何同步？**
A: 推送到GitHub后，Render/Vercel会自动重新部署。

**Q: 可以自定义域名吗？**
A: 可以，大部分平台的免费版都支持自定义域名。

---

## 💡 推荐方案总结

| 平台 | 难度 | 费用 | 推荐度 |
|------|------|------|--------|
| **Render** | ⭐ 简单 | 免费 | ⭐⭐⭐⭐⭐ |
| Vercel | ⭐⭐ 中等 | 免费 | ⭐⭐⭐⭐ |
| PythonAnywhere | ⭐⭐ 中等 | 免费 | ⭐⭐⭐⭐ |
| Railway | ⭐ 简单 | 有限免费 | ⭐⭐⭐ |
| GitHub Pages | ⭐⭐⭐ 需重写 | 免费 | ⭐⭐ |

**最佳选择**：Render - 最适合Flask应用，完全免费，5分钟部署完成！

