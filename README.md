# 股票均价成本分析系统

基于真实K线数据的股票均价成本分析工具，准确计算累计持仓成本线。

## 🌐 快速开始

### 🚀 方式一：在线使用（推荐）

**访问：https://YOUR-APP.vercel.app** （部署后更新此链接）

无需安装，打开浏览器即可使用！

### 💻 方式二：本地运行

```bash
# 1. 克隆项目
git clone https://github.com/panchenwei/stock.git
cd stock

# 2. 安装依赖
pip install -r requirements.txt

# 3. 运行应用
python app.py

# 4. 访问 http://localhost:5000
```

---

## 💡 为什么GitHub仓库只显示README？

**GitHub是代码托管平台，不是Web服务器。**

- ✅ **GitHub** = 存储代码的地方（像图纸）
- ✅ **部署后的网站** = 实际运行的应用（像真实的房子）

要查看实际运行的Web应用，需要部署到服务器。

---

## 🎯 核心特性

- **精确计算**：基于真实成交量和成交额计算均价（均价 = 成交额 / 成交量 / 100）
- **累计成本线**：动态展示持仓成本演变过程
- **可视化图表**：K线图 + 均价线的完整展示
- **数据详实**：包含每日K线数据和均价明细
- **免费部署**：支持Vercel Serverless部署，完全免费

---

## 🚀 3分钟部署到Vercel

### 第1步：推送代码到GitHub（如果还没有）

```bash
git add .
git commit -m "Ready for deployment"
git push
```

### 第2步：部署到Vercel

1. 访问 **https://vercel.com**
2. 用GitHub账号登录
3. 点击 **"New Project"**
4. 选择此仓库：`panchenwei/stock`
5. 点击 **"Deploy"**
6. 等待1-2分钟

### 第3步：完成！

- 获得您的网址：`https://your-app.vercel.app`
- 任何人都可以访问
- 推送代码自动更新

**详细指南** → [Vercel部署指南.md](Vercel部署指南.md)

---

## 📊 功能说明

### 均价计算方法

- **每日均价** = 当日成交额 / 当日成交量 / 100（元/股）
- **累计均价** = 累计成交额 / 累计成交量 / 100（元/股）

### 统计指标

- 交易日数
- 最新累计均价
- 期间全部均价
- 最高/最低均价
- 总成交量
- 总成交额

### 使用示例

1. 输入股票代码（例如：600519 贵州茅台，000988 华工科技）
2. 选择开始日期和结束日期
3. 点击"开始分析"按钮
4. 查看K线图、统计数据和详细数据表格

---

## 🛠️ 技术栈

### 后端（Serverless函数）
- Python 3.9+
- Pandas - 数据处理
- Matplotlib + mplfinance - 图表绘制
- Requests - API调用

### 前端
- HTML5 + CSS3
- JavaScript (Vanilla)
- 响应式设计

### 部署
- Vercel Serverless Functions
- 自动CI/CD

---

## 📁 项目结构

```
stock/
├── api/
│   └── analyze.py          # Serverless后端函数
├── index.html              # 前端页面
├── app.py                  # 本地开发服务器（Flask）
├── templates/
│   └── index.html          # Flask模板（本地用）
├── requirements.txt        # Python依赖
├── vercel.json             # Vercel配置
├── README.md               # 项目说明
└── Vercel部署指南.md       # 详细部署教程
```

---

## 🌟 部署选项对比

| 平台 | 难度 | 费用 | 部署时间 | 推荐度 |
|------|------|------|----------|--------|
| **Vercel** | ⭐ 超简单 | 免费 | 3分钟 | ⭐⭐⭐⭐⭐ |
| Render | ⭐⭐ 简单 | 免费 | 5分钟 | ⭐⭐⭐⭐ |
| PythonAnywhere | ⭐⭐⭐ 中等 | 免费 | 10分钟 | ⭐⭐⭐ |

**推荐使用Vercel**：
- ✅ 最简单 - 3步完成
- ✅ 最快速 - 全球CDN
- ✅ 自动部署 - 推送代码自动更新
- ✅ 免费HTTPS - 自动SSL证书

其他部署选项请查看 → [DEPLOYMENT.md](DEPLOYMENT.md)

---

## 🔄 开发工作流

### 本地开发

```bash
# 激活虚拟环境
.\env\Scripts\Activate.ps1  # Windows
source env/bin/activate      # macOS/Linux

# 运行开发服务器
python app.py

# 访问 http://localhost:5000
```

### 部署更新

```bash
# 修改代码后
git add .
git commit -m "Update feature"
git push

# Vercel自动重新部署！
```

---

## 📝 注意事项

1. **数据来源**：使用东方财富公开API，仅供学习研究
2. **数据准确性**：计算结果仅供参考，请以官方数据为准
3. **网络要求**：需要互联网连接获取实时数据
4. **免费额度**：Vercel免费版完全够用个人项目

---

## 🐛 问题排查

### 部署失败？

1. 检查 `requirements.txt` 是否正确
2. 查看Vercel部署日志找具体错误
3. 参考 [Vercel部署指南.md](Vercel部署指南.md)

### 本地运行失败？

1. 确保Python版本 >= 3.9
2. 激活虚拟环境
3. 重新安装依赖：`pip install -r requirements.txt`

### 数据获取失败？

1. 检查网络连接
2. 确认股票代码正确
3. 日期范围内有交易数据

---

## 📚 相关文档

- [Vercel部署指南.md](Vercel部署指南.md) - Vercel部署详细教程
- [DEPLOYMENT.md](DEPLOYMENT.md) - 多平台部署选项
- [本地运行指南.md](本地运行指南.md) - 本地开发说明

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

### 开发计划

- [ ] 添加更多技术指标
- [ ] 支持多股票对比分析
- [ ] 导出分析报告（PDF/Excel）
- [ ] 用户收藏功能
- [ ] 实时行情推送

---

## 📄 许可证

MIT License

---

## ⚠️ 免责声明

本系统仅供学习交流使用，不构成任何投资建议。股市有风险，投资需谨慎。

---

## 👨‍💻 作者

开发于 2025年

---

## 🎉 立即开始

1. **Fork此仓库**
2. **部署到Vercel** - https://vercel.com
3. **3分钟后获得您的在线应用**
4. **分享给朋友使用**

**Happy Coding! 🚀**
