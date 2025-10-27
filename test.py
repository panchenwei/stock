import requests
import pandas as pd
from datetime import datetime
import time
import matplotlib.pyplot as plt
import mplfinance as mpf
from matplotlib import font_manager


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
            response = requests.get(url, params=params, headers=self.headers)
            data = response.json()
            
            if data['data'] is None or 'klines' not in data['data']:
                print("未获取到K线数据")
                return None
            
            klines = data['data']['klines']
            
            if len(klines) == 0:
                print("K线数据为空")
                return None
            
            results = []
            
            print(f"\n共获取到 {len(klines)} 个交易日\n")
            
            for i, kline in enumerate(klines, 1):
                parts = kline.split(',')
                """
                K线数据格式:
                parts[0] = 日期
                parts[1] = 开盘价
                parts[2] = 收盘价
                parts[3] = 最高价
                parts[4] = 最低价
                parts[5] = 成交量(手)
                parts[6] = 成交额(元)
                parts[7] = 振幅
                parts[8] = 涨跌幅
                parts[9] = 涨跌额
                parts[10] = 换手率
                """
                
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
                
                print(f"[{i}/{len(klines)}] {date}: 成交量={volume:.0f}手, 成交额={amount:.2f}元, 当日均价={avg_price:.2f}元/股")
                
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
            
            # 计算累计持仓成本线（关键改进！）
            df['cumulative_volume'] = df['volume'].cumsum()
            df['cumulative_amount'] = df['amount'].cumsum()
            df['avg_price'] = (df['cumulative_amount'] / df['cumulative_volume']) / 100  # 累计均价（元/股）
            
            # 打印累计均价信息
            print("\n" + "=" * 60)
            print("累计持仓成本分析:")
            print("=" * 60)
            for idx, row in df.iterrows():
                print(f"{row['date']}: 累计均价={row['avg_price']:.2f}元/股 "
                      f"(当日均价={row['daily_avg_price']:.2f}元/股)")
            
            return df
            
        except Exception as e:
            print(f"获取数据出错: {e}")
            return None
    
    def analyze_stock(self, stock_code, start_date, end_date):
        """分析股票的每日均价"""
        print(f"=" * 60)
        print(f"开始分析股票: {stock_code}")
        print(f"时间范围: {start_date} 至 {end_date}")
        print(f"=" * 60)
        
        # 获取日K线数据并计算均价
        df = self.get_daily_kline(stock_code, start_date, end_date)
        
        if df is not None and len(df) > 0:
            # 保存结果
            output_file = f'{stock_code}_均价分析_{start_date}_{end_date}.csv'
            df.to_csv(output_file, index=False, encoding='utf-8-sig')
            
            print(f"\n" + "=" * 60)
            print(f"分析完成！结果已保存到: {output_file}")
            print(f"=" * 60)
            print(f"\n完整数据预览:\n")
            print(df.to_string(index=False))
            
            # 统计信息
            print(f"\n" + "=" * 60)
            print("统计信息:")
            print(f"=" * 60)
            print(f"交易日数量: {len(df)}")
            print(f"平均价格: {df['avg_price'].mean():.2f} 元/股")
            print(f"最高均价: {df['avg_price'].max():.2f} 元/股 ({df[df['avg_price'] == df['avg_price'].max()]['date'].values[0]})")
            print(f"最低均价: {df['avg_price'].min():.2f} 元/股 ({df[df['avg_price'] == df['avg_price'].min()]['date'].values[0]})")
            print(f"总成交量: {df['volume'].sum():.0f} 手")
            print(f"总成交额: {df['amount'].sum():.2f} 元")
            print(f"期间全部均价: {df['amount'].sum() / df['volume'].sum() / 100:.2f} 元/股")
            print(f"=" * 60)
            
            return df
        else:
            print("\n未获取到任何数据")
            return None
    
    def plot_analysis(self, df, stock_code):
        """
        绘制综合分析图表
        - 上图: K线蜡烛图 + 均价折线
        - 下图: 成交量柱形图
        """
        if df is None or len(df) == 0:
            print("没有数据可供绘图")
            return
        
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
                                              label='均价')
            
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
            axes[0].legend(['均价'], loc='upper left')
            
            # 保存图表
            chart_filename = f"{stock_code}_分析图_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
            plt.savefig(chart_filename, dpi=150, bbox_inches='tight')
            print(f"\n图表已保存到: {chart_filename}")
            
            # 显示图表
            plt.show()
            
        except Exception as e:
            print(f"\n绘图时出错: {str(e)}")
            import traceback
            traceback.print_exc()
    
    def analyze_and_plot(self, stock_code, start_date, end_date):
        """分析并绘制图表"""
        df = self.analyze_stock(stock_code, start_date, end_date)
        if df is not None:
            self.plot_analysis(df, stock_code)
        return df


if __name__ == "__main__":
    analyzer = StockAnalyzer()
    
    # 设置参数
    stock_code = "000988"  # 华工科技
    start_date = "20250923"
    end_date = "20251028"
    
    # 执行分析并绘图
    analyzer.analyze_and_plot(stock_code, start_date, end_date)
