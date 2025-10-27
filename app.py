from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import pandas as pd
from datetime import datetime
import requests
import os
import base64
from io import BytesIO
import matplotlib
matplotlib.use('Agg')  # 使用非GUI后端
import matplotlib.pyplot as plt
import mplfinance as mpf

app = Flask(__name__)
CORS(app)

class StockAnalyzer:
    """股票均价分析器 - 基于日K线数据"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def get_stock_prefix(self, stock_code):
        """获取股票代码前缀"""
        if stock_code.startswith('6'):
            return f'1.{stock_code}'  # 上海
        else:
            return f'0.{stock_code}'  # 深圳
    
    def get_daily_kline(self, stock_code, start_date, end_date):
        """
        获取日K线数据并计算每日均价
        均价 = 成交额 / 成交量
        """
        url = "http://push2his.eastmoney.com/api/qt/stock/kline/get"
        
        params = {
            'secid': self.get_stock_prefix(stock_code),
            'fields1': 'f1,f2,f3,f4,f5,f6',
            'fields2': 'f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61',
            'klt': '101',  # 日K线
            'fqt': '1',  # 前复权
            'beg': start_date,
            'end': end_date
        }
        
        try:
            response = requests.get(url, params=params, headers=self.headers, timeout=10)
            data = response.json()
            
            if data['data'] is None or 'klines' not in data['data']:
                return None
            
            klines = data['data']['klines']
            
            if len(klines) == 0:
                return None
            
            results = []
            
            for kline in klines:
                parts = kline.split(',')
                
                date = parts[0]
                open_price = float(parts[1])
                close_price = float(parts[2])
                high_price = float(parts[3])
                low_price = float(parts[4])
                volume = float(parts[5])  # 成交量（手）
                amount = float(parts[6])  # 成交额（元）
                
                # 计算均价（每股）
                if volume > 0:
                    avg_price_per_lot = amount / volume  # 元/手
                    avg_price = avg_price_per_lot / 100  # 元/股（1手=100股）
                else:
                    avg_price = 0
                
                results.append({
                    'date': date,
                    'open': open_price,
                    'close': close_price,
                    'high': high_price,
                    'low': low_price,
                    'volume': volume,
                    'amount': amount,
                    'daily_avg_price': avg_price  # 当日独立均价
                })
            
            # 转换为DataFrame
            df = pd.DataFrame(results)
            
            # 计算累计持仓成本线
            df['cumulative_volume'] = df['volume'].cumsum()
            df['cumulative_amount'] = df['amount'].cumsum()
            df['avg_price'] = (df['cumulative_amount'] / df['cumulative_volume']) / 100  # 累计均价（元/股）
            
            return df
            
        except Exception as e:
            print(f"获取数据出错: {e}")
            return None
    
    def generate_chart(self, df, stock_code):
        """生成K线图表，返回base64编码的图片"""
        if df is None or len(df) == 0:
            return None
        
        try:
            # 设置中文字体
            plt.rcParams['font.sans-serif'] = ['Microsoft YaHei', 'SimHei', 'Arial Unicode MS']
            plt.rcParams['axes.unicode_minus'] = False
            
            # 准备mplfinance所需的数据格式
            plot_df = df.copy()
            plot_df['date'] = pd.to_datetime(plot_df['date'])
            plot_df.set_index('date', inplace=True)
            
            # 重命名列以匹配mplfinance要求
            plot_df.rename(columns={
                'open': 'Open',
                'high': 'High',
                'low': 'Low',
                'close': 'Close',
                'volume': 'Volume'
            }, inplace=True)
            
            # 创建均价线数据
            avg_price_line = mpf.make_addplot(plot_df['avg_price'], panel=0, 
                                              color='orange', width=2, 
                                              label='累计均价')
            
            # 自定义颜色
            mc = mpf.make_marketcolors(up='red', down='green',
                                       edge='inherit',
                                       wick='inherit',
                                       volume='in')
            
            # 自定义样式
            s = mpf.make_mpf_style(marketcolors=mc,
                                   gridstyle='-',
                                   y_on_right=False)
            
            # 绘图
            fig, axes = mpf.plot(plot_df,
                                type='candle',
                                style=s,
                                addplot=avg_price_line,
                                volume=True,
                                title=f'{stock_code} 股票分析图',
                                ylabel='价格 (元/股)',
                                ylabel_lower='成交量 (手)',
                                figsize=(14, 8),
                                returnfig=True)
            
            # 添加图例
            axes[0].legend(['累计均价'], loc='upper left')
            
            # 将图表转换为base64字符串
            buffer = BytesIO()
            plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
            buffer.seek(0)
            image_base64 = base64.b64encode(buffer.read()).decode('utf-8')
            plt.close(fig)
            
            return image_base64
            
        except Exception as e:
            print(f"绘图时出错: {str(e)}")
            return None

# 创建分析器实例
analyzer = StockAnalyzer()

@app.route('/')
def index():
    """主页"""
    return render_template('index.html')

@app.route('/analyze', methods=['POST'])
def analyze():
    """分析股票数据"""
    try:
        data = request.json
        stock_code = data.get('stock_code', '').strip()
        start_date = data.get('start_date', '').replace('-', '')
        end_date = data.get('end_date', '').replace('-', '')
        
        if not stock_code or not start_date or not end_date:
            return jsonify({'error': '请提供完整的参数'}), 400
        
        # 获取数据
        df = analyzer.get_daily_kline(stock_code, start_date, end_date)
        
        if df is None or len(df) == 0:
            return jsonify({'error': '未获取到数据，请检查股票代码和日期范围'}), 404
        
        # 生成图表
        chart_base64 = analyzer.generate_chart(df, stock_code)
        
        # 准备返回的数据
        result = {
            'stock_code': stock_code,
            'start_date': start_date,
            'end_date': end_date,
            'chart': chart_base64,
            'statistics': {
                'trading_days': len(df),
                'avg_price': round(df['avg_price'].mean(), 2),
                'max_avg_price': round(df['avg_price'].max(), 2),
                'min_avg_price': round(df['avg_price'].min(), 2),
                'total_volume': int(df['volume'].sum()),
                'total_amount': round(df['amount'].sum(), 2),
                'period_avg_price': round(df['amount'].sum() / df['volume'].sum() / 100, 2),
                'latest_avg_price': round(df['avg_price'].iloc[-1], 2)
            },
            'data': df[['date', 'open', 'close', 'high', 'low', 'volume', 'amount', 'daily_avg_price', 'avg_price']].to_dict(orient='records')
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': f'分析出错: {str(e)}'}), 500

if __name__ == '__main__':
    # 确保templates目录存在
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    print("=" * 60)
    print("股票均价成本分析系统")
    print("=" * 60)
    print("服务器启动中...")
    print("访问地址: http://localhost:5000")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)

