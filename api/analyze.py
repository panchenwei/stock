from http.server import BaseHTTPRequestHandler
import json
import pandas as pd
from datetime import datetime
import requests
import base64
from io import BytesIO
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import mplfinance as mpf

class StockAnalyzer:
    """股票均价分析器 - 基于日K线数据"""
    
    def __init__(self):
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def get_stock_prefix(self, stock_code):
        """获取股票代码前缀"""
        if stock_code.startswith('6'):
            return f'1.{stock_code}'
        else:
            return f'0.{stock_code}'
    
    def get_daily_kline(self, stock_code, start_date, end_date):
        """获取日K线数据并计算每日均价"""
        url = "http://push2his.eastmoney.com/api/qt/stock/kline/get"
        
        params = {
            'secid': self.get_stock_prefix(stock_code),
            'fields1': 'f1,f2,f3,f4,f5,f6',
            'fields2': 'f51,f52,f53,f54,f55,f56,f57,f58,f59,f60,f61',
            'klt': '101',
            'fqt': '1',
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
                volume = float(parts[5])
                amount = float(parts[6])
                
                if volume > 0:
                    avg_price_per_lot = amount / volume
                    avg_price = avg_price_per_lot / 100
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
                    'daily_avg_price': avg_price
                })
            
            df = pd.DataFrame(results)
            df['cumulative_volume'] = df['volume'].cumsum()
            df['cumulative_amount'] = df['amount'].cumsum()
            df['avg_price'] = (df['cumulative_amount'] / df['cumulative_volume']) / 100
            
            return df
            
        except Exception as e:
            print(f"获取数据出错: {e}")
            return None
    
    def generate_chart(self, df, stock_code):
        """生成K线图表，返回base64编码的图片"""
        if df is None or len(df) == 0:
            return None
        
        try:
            plt.rcParams['font.sans-serif'] = ['DejaVu Sans']
            plt.rcParams['axes.unicode_minus'] = False
            
            plot_df = df.copy()
            plot_df['date'] = pd.to_datetime(plot_df['date'])
            plot_df.set_index('date', inplace=True)
            
            plot_df.rename(columns={
                'open': 'Open',
                'high': 'High',
                'low': 'Low',
                'close': 'Close',
                'volume': 'Volume'
            }, inplace=True)
            
            avg_price_line = mpf.make_addplot(plot_df['avg_price'], panel=0, 
                                              color='orange', width=2)
            
            mc = mpf.make_marketcolors(up='red', down='green',
                                       edge='inherit',
                                       wick='inherit',
                                       volume='in')
            
            s = mpf.make_mpf_style(marketcolors=mc,
                                   gridstyle='-',
                                   y_on_right=False)
            
            fig, axes = mpf.plot(plot_df,
                                type='candle',
                                style=s,
                                addplot=avg_price_line,
                                volume=True,
                                title=f'{stock_code} Stock Analysis',
                                ylabel='Price',
                                ylabel_lower='Volume',
                                figsize=(14, 8),
                                returnfig=True)
            
            buffer = BytesIO()
            plt.savefig(buffer, format='png', dpi=100, bbox_inches='tight')
            buffer.seek(0)
            image_base64 = base64.b64encode(buffer.read()).decode('utf-8')
            plt.close(fig)
            
            return image_base64
            
        except Exception as e:
            print(f"绘图时出错: {str(e)}")
            return None

class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        try:
            content_length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(content_length)
            data = json.loads(post_data.decode('utf-8'))
            
            stock_code = data.get('stock_code', '').strip()
            start_date = data.get('start_date', '').replace('-', '')
            end_date = data.get('end_date', '').replace('-', '')
            
            if not stock_code or not start_date or not end_date:
                self.send_response(400)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'error': '请提供完整的参数'}).encode())
                return
            
            analyzer = StockAnalyzer()
            df = analyzer.get_daily_kline(stock_code, start_date, end_date)
            
            if df is None or len(df) == 0:
                self.send_response(404)
                self.send_header('Content-type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'error': '未获取到数据'}).encode())
                return
            
            chart_base64 = analyzer.generate_chart(df, stock_code)
            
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
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps(result).encode())
            
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'error': str(e)}).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

