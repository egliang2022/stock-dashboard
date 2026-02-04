"""
贵州茅台股价数据获取与分析
使用 AKShare 获取近一年股价数据
"""

import akshare as ak
import pandas as pd
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei', 'Heiti TC']
plt.rcParams['axes.unicode_minus'] = False

# 设置股票代码（茅台股票代码：600519）
stock_code = 'sh600519'
stock_name = '贵州茅台'

print(f"{'=' * 60}")
print(f"开始获取 {stock_name} ({stock_code}) 的股价数据")
print(f"{'=' * 60}")

# 获取过去一年的数据
end_date = datetime.now().strftime('%Y%m%d')
start_date = (datetime.now() - timedelta(days=365)).strftime('%Y%m%d')

print(f"数据时间范围: {start_date} 至 {end_date}")
print(f"\n正在从 AKShare 下载数据...\n")

# 获取股票数据
try:
    # 方法1: 获取历史行情数据
    stock_df = ak.stock_zh_a_hist(symbol="600519", period="daily", start_date=start_date, end_date=end_date, adjust="")
    
    # 方法2: 如果上面失败，尝试另一个接口
    if stock_df.empty:
        print("方法1失败，尝试方法2...")
        stock_df = ak.stock_zh_a_daily(symbol=f"sh600519", start_date=start_date, end_date=end_date, adjust="")
    
    # 重命名列
    column_mapping = {
        '日期': 'date',
        '开盘': 'open',
        '收盘': 'close',
        '最高': 'high',
        '最低': 'low',
        '成交量': 'volume',
        '成交额': 'amount',
        '振幅': 'amplitude',
        '涨跌幅': 'change_pct',
        '涨跌额': 'change_amount',
        '换手率': 'turnover'
    }
    
    stock_df.rename(columns=column_mapping, inplace=True)
    
    # 确保有必要的列
    required_columns = ['date', 'open', 'close', 'high', 'low', 'volume']
    if all(col in stock_df.columns for col in required_columns):
        print(f"✓ 成功获取 {len(stock_df)} 条数据")
        print(f"\n数据列: {', '.join(stock_df.columns.tolist())}")
        
        # 显示前5条数据
        print(f"\n{'=' * 60}")
        print(f"数据预览（前5条）:")
        print(f"{'=' * 60}")
        print(stock_df.head().to_string())
        
        # 保存为CSV文件
        csv_file = '/Users/liangenguang/myenv/maotai_stock_data.csv'
        stock_df.to_csv(csv_file, index=False, encoding='utf-8-sig')
        print(f"\n{'=' * 60}")
        print(f"✓ 数据已保存到: {csv_file}")
        print(f"{'=' * 60}")
        
        # 数据分析
        print(f"\n{'=' * 60}")
        print(f"数据分析报告")
        print(f"{'=' * 60}")
        
        latest_price = stock_df['close'].iloc[-1]
        earliest_price = stock_df['close'].iloc[0]
        price_change = latest_price - earliest_price
        price_change_pct = (price_change / earliest_price) * 100
        
        highest_price = stock_df['high'].max()
        lowest_price = stock_df['low'].min()
        avg_price = stock_df['close'].mean()
        avg_volume = stock_df['volume'].mean()
        
        print(f"\n📊 基本信息:")
        print(f"   最新收盘价: ¥{latest_price:.2f}")
        print(f"   一年前收盘价: ¥{earliest_price:.2f}")
        print(f"   价格变动: ¥{price_change:+.2f} ({price_change_pct:+.2f}%)")
        print(f"\n📈 价格区间:")
        print(f"   最高价: ¥{highest_price:.2f}")
        print(f"   最低价: ¥{lowest_price:.2f}")
        print(f"   平均价: ¥{avg_price:.2f}")
        print(f"\n📊 交易数据:")
        print(f"   平均日成交量: {avg_volume:,.0f} 股")
        print(f"   数据总天数: {len(stock_df)} 天")
        
        # 绘制股价走势图
        print(f"\n{'=' * 60}")
        print(f"正在生成股价走势图...")
        print(f"{'=' * 60}")
        
        fig, axes = plt.subplots(2, 1, figsize=(14, 10))
        
        # 子图1: 股价走势
        ax1 = axes[0]
        ax1.plot(stock_df['date'], stock_df['close'], linewidth=1.5, color='#2E86AB', label='收盘价')
        ax1.fill_between(stock_df['date'], stock_df['low'], stock_df['high'], 
                        alpha=0.2, color='#A23B72', label='价格区间')
        ax1.set_title(f'{stock_name} 股价走势图 ({start_date} - {end_date})', fontsize=16, fontweight='bold')
        ax1.set_xlabel('日期', fontsize=12)
        ax1.set_ylabel('价格 (元)', fontsize=12)
        ax1.legend(loc='best')
        ax1.grid(True, alpha=0.3)
        ax1.tick_params(axis='x', rotation=45)
        
        # 子图2: 成交量
        ax2 = axes[1]
        colors = ['red' if stock_df['close'].iloc[i] >= stock_df['open'].iloc[i] else 'green' 
                 for i in range(len(stock_df))]
        ax2.bar(stock_df['date'], stock_df['volume'], color=colors, alpha=0.6, width=1)
        ax2.set_title('成交量', fontsize=14, fontweight='bold')
        ax2.set_xlabel('日期', fontsize=12)
        ax2.set_ylabel('成交量 (股)', fontsize=12)
        ax2.grid(True, alpha=0.3)
        ax2.tick_params(axis='x', rotation=45)
        
        plt.tight_layout()
        
        # 保存图表
        chart_file = '/Users/liangenguang/myenv/maotai_stock_chart.png'
        plt.savefig(chart_file, dpi=150, bbox_inches='tight')
        print(f"✓ 图表已保存到: {chart_file}")
        print(f"{'=' * 60}")
        
        plt.show()
        
    else:
        print(f"错误: 数据缺少必要的列")
        print(f"当前列: {stock_df.columns.tolist()}")
        
except Exception as e:
    print(f"错误: 获取数据失败")
    print(f"错误信息: {e}")
    import traceback
    traceback.print_exc()

print(f"\n{'=' * 60}")
print(f"程序执行完成")
print(f"{'=' * 60}")
