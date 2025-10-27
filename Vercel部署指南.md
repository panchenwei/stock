# Vercel 部署指南

## 🎯 为什么选择 Vercel？

- ✅ **完全免费** - 个人项目永久免费
- ✅ **无需服务器** - Serverless架构，自动扩展
- ✅ **超简单** - 3步完成部署
- ✅ **自动部署** - 推送到GitHub自动更新
- ✅ **全球CDN** - 访问速度快
- ✅ **支持Python** - 完美支持您的Flask应用
- ✅ **HTTPS自动配置** - 免费SSL证书

---

## 📋 部署步骤（3分钟）

### 第1步：准备GitHub仓库

**如果您还没有推送代码到GitHub：**

```bash
# 初始化Git（如果还没有）
git init
git add .
git commit -m "Initial commit"

# 推送到GitHub
git branch -M main
git remote add origin https://github.com/panchenwei/stock.git
git push -u origin main
```

### 第2步：注册Vercel并连接GitHub

1. **访问 Vercel**
   - 打开 https://vercel.com
   - 点击右上角 "Sign Up"

2. **用GitHub账号登录**
   - 选择 "Continue with GitHub"
   - 授权Vercel访问您的GitHub仓库

3. **完成注册**
   - 填写基本信息
   - 进入控制面板

### 第3步：部署项目

1. **创建新项目**
   - 点击 "New Project" 或 "Add New..."
   - 选择 "Project"

2. **导入仓库**
   - 在列表中找到 `panchenwei/stock`
   - 点击 "Import"

3. **配置项目（自动检测）**
   Vercel会自动检测到`vercel.json`配置文件，您只需确认：
   
   ```
   Framework Preset: Other
   Root Directory: ./
   Build Command: (留空)
   Output Directory: (留空)
   Install Command: pip install -r requirements.txt
   ```

4. **点击 Deploy**
   - 等待1-2分钟
   - 部署完成！🎉

### 第4步：获取您的网址

部署成功后，您会看到：

```
🎉 Your project has been deployed!

https://stock-xxxxx.vercel.app
```

**这就是您的在线网址！** 任何人都可以访问。

---

## 🔄 代码更新后自动部署

每次您推送代码到GitHub，Vercel会自动重新部署：

```bash
# 修改代码后
git add .
git commit -m "更新功能"
git push

# Vercel会自动检测并重新部署！
```

在Vercel控制面板可以看到部署进度和日志。

---

## 🌐 自定义域名（可选）

### 使用Vercel免费域名

默认域名格式：`https://your-project.vercel.app`

### 绑定自己的域名

1. 在Vercel项目设置中点击 "Domains"
2. 输入您的域名（需要先购买域名）
3. 按照提示配置DNS记录
4. 等待验证完成

---

## 📊 查看部署状态和日志

### 控制面板

访问 https://vercel.com/dashboard

- **Deployments** - 查看所有部署历史
- **Logs** - 查看运行日志
- **Analytics** - 访问统计（需升级）
- **Settings** - 项目设置

### 实时日志

点击任一部署 → "Functions" → 选择函数 → 查看实时日志

---

## ⚙️ 环境变量配置（如果需要）

如果您的应用需要API密钥等敏感信息：

1. 进入项目设置
2. 点击 "Environment Variables"
3. 添加变量：
   ```
   Key: API_KEY
   Value: your-secret-key
   ```
4. 点击 "Save"
5. 重新部署生效

---

## 🐛 常见问题

### Q1: 部署失败，显示"Build Error"

**A:** 检查以下项：
1. `requirements.txt` 文件是否正确
2. Python依赖是否都能安装
3. 查看部署日志找到具体错误

### Q2: 部署成功但访问404

**A:** 检查：
1. `vercel.json` 配置是否正确
2. 路由配置是否匹配
3. 文件路径是否正确

### Q3: 访问速度慢

**A:** 
- Vercel有全球CDN，首次访问可能较慢
- 后续访问会很快
- 可以考虑使用自定义域名+CDN加速

### Q4: 函数超时

**A:** 
- Vercel免费版函数最长执行10秒
- 如果数据处理时间过长，考虑优化代码
- 或升级到Pro版（60秒超时）

### Q5: 部署后中文显示乱码

**A:** 
- 确保所有文件使用UTF-8编码
- 在Python代码中正确设置编码
- 已经在`api/analyze.py`中配置好了

---

## 📈 项目架构说明

```
项目根目录/
├── api/
│   └── analyze.py      # Serverless函数（Python后端）
├── index.html          # 前端页面（直接部署）
├── vercel.json         # Vercel配置文件
├── requirements.txt    # Python依赖
└── README.md
```

### 工作原理

1. **前端**：`index.html` 直接作为静态页面部署
2. **后端**：`api/analyze.py` 作为Serverless函数
3. **调用**：前端通过 `/api/analyze` 调用后端函数
4. **数据流**：
   ```
   用户浏览器 → index.html → /api/analyze → 
   Serverless函数 → 获取股票数据 → 返回结果 → 显示图表
   ```

---

## 🎉 部署成功后

### 1. 更新README

把您的Vercel网址更新到README.md：

```markdown
## 🌐 在线体验

https://stock-xxxxx.vercel.app
```

### 2. 分享您的项目

- 发给朋友
- 放在简历里
- 写在面试作品集
- 发到社交媒体

### 3. 监控使用情况

在Vercel控制面板查看：
- 访问次数
- 函数调用次数
- 带宽使用
- 错误日志

---

## 💡 高级技巧

### 1. 预览部署

每个Git分支都会自动部署预览版本：

```bash
git checkout -b feature-new
git push origin feature-new
# Vercel自动创建预览链接
```

### 2. 回滚部署

在Vercel控制面板可以一键回滚到之前的任何版本。

### 3. 性能优化

- 启用缓存
- 压缩图片
- 使用CDN

---

## 📞 获取帮助

- **Vercel文档**: https://vercel.com/docs
- **Python Runtime**: https://vercel.com/docs/functions/serverless-functions/runtimes/python
- **社区论坛**: https://github.com/vercel/vercel/discussions

---

## ✨ 总结

使用Vercel部署的优势：

| 特性 | 本地运行 | Vercel部署 |
|------|---------|------------|
| 需要服务器 | ✅ 需要 | ❌ 不需要 |
| 24小时运行 | ❌ 关机停止 | ✅ 永久运行 |
| 公开访问 | ❌ 仅本地 | ✅ 全球访问 |
| HTTPS | ❌ 手动配置 | ✅ 自动配置 |
| 自动部署 | ❌ 手动更新 | ✅ 推送自动部署 |
| 成本 | 免费 | 免费 |

**立即部署，让全世界都能访问您的股票分析工具！** 🚀

