"""
贵州茅台股价数据清洗与分析
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei', 'Heiti TC']
plt.rcParams['axes.unicode_minus'] = False

# 读取CSV文件
print("=" * 60)
print("贵州茅台股价数据分析")
print("=" * 60)

df = pd.read_csv('/Users/liangenguang/myenv/maotai_stock_data.csv')

# 将日期列转换为datetime格式
df['date'] = pd.to_datetime(df['date'])

# 按日期排序（确保数据按时间顺序）
df = df.sort_values('date').reset_index(drop=True)

print(f"\n✓ 成功读取 {len(df)} 条数据")
print(f"时间范围: {df['date'].min()} 至 {df['date'].max()}")
print(f"\n数据列: {', '.join(df.columns.tolist())}")

# ============================================
# 数据清洗
# ============================================
print("\n" + "=" * 60)
print("数据清洗")
print("=" * 60)

# 检查缺失值
missing_values = df.isnull().sum()
print(f"\n缺失值统计:")
for col, count in missing_values.items():
    if count > 0:
        print(f"  {col}: {count}")

# 填充或删除缺失值
df = df.dropna()  # 删除有缺失值的行
print(f"✓ 清洗后剩余 {len(df)} 条数据")

# ============================================
# 计算每日涨跌幅
# ============================================
print("\n" + "=" * 60)
print("计算每日涨跌幅")
print("=" * 60)

# 计算涨跌幅: (今日收盘价 - 昨日收盘价) / 昨日收盘价
df['daily_change_pct'] = df['close'].pct_change() * 100

# 第一天没有昨日数据，设为0
df['daily_change_pct'].fillna(0, inplace=True)

print(f"✓ 已计算每日涨跌幅")
print(f"\n涨跌幅统计:")
print(f"  平均涨跌幅: {df['daily_change_pct'].mean():+.2f}%")
print(f"  最大涨幅: {df['daily_change_pct'].max():+.2f}%")
print(f"  最大跌幅: {df['daily_change_pct'].min():+.2f}%")
print(f"  涨跌幅标准差: {df['daily_change_pct'].std():.2f}%")

# ============================================
# 计算过去一个月的平均成交量
# ============================================
print("\n" + "=" * 60)
print("计算过去一个月的平均成交量")
print("=" * 60)

# 获取最近的30个交易日数据
recent_30_days = df.tail(30)
avg_volume_recent = recent_30_days['volume'].mean()

print(f"✓ 过去30个交易日平均成交量: {avg_volume_recent:,.0f} 股")
print(f"\n过去30天成交量统计:")
print(f"  最高成交量: {recent_30_days['volume'].max():,.0f} 股")
print(f"  最低成交量: {recent_30_days['volume'].min():,.0f} 股")

# ============================================
# 找出涨幅最大和跌幅最大的一天
# ============================================
print("\n" + "=" * 60)
print("找出涨幅最大和跌幅最大的一天")
print("=" * 60)

# 涨幅最大的一天
max_gain_day = df.loc[df['daily_change_pct'].idxmax()]
print(f"\n📈 涨幅最大的一天:")
print(f"   日期: {max_gain_day['date'].strftime('%Y-%m-%d')}")
print(f"   收盘价: ¥{max_gain_day['close']:.2f}")
print(f"   涨跌幅: +{max_gain_day['daily_change_pct']:.2f}%")
print(f"   开盘价: ¥{max_gain_day['open']:.2f}")
print(f"   最高价: ¥{max_gain_day['high']:.2f}")
print(f"   最低价: ¥{max_gain_day['low']:.2f}")
print(f"   成交量: {max_gain_day['volume']:,.0f} 股")

# 跌幅最大的一天
max_loss_day = df.loc[df['daily_change_pct'].idxmin()]
print(f"\n📉 跌幅最大的一天:")
print(f"   日期: {max_loss_day['date'].strftime('%Y-%m-%d')}")
print(f"   收盘价: ¥{max_loss_day['close']:.2f}")
print(f"   涨跌幅: {max_loss_day['daily_change_pct']:.2f}%")
print(f"   开盘价: ¥{max_loss_day['open']:.2f}")
print(f"   最高价: ¥{max_loss_day['high']:.2f}")
print(f"   最低价: ¥{max_loss_day['low']:.2f}")
print(f"   成交量: {max_loss_day['volume']:,.0f} 股")

# ============================================
# 详细分析报告
# ============================================
print("\n" + "=" * 60)
print("详细分析报告")
print("=" * 60)

# 涨跌天数统计
up_days = len(df[df['daily_change_pct'] > 0])
down_days = len(df[df['daily_change_pct'] < 0])
flat_days = len(df[df['daily_change_pct'] == 0])

print(f"\n涨跌统计:")
print(f"  上涨天数: {up_days} 天 ({up_days/len(df)*100:.1f}%)")
print(f"  下跌天数: {down_days} 天 ({down_days/len(df)*100:.1f}%)")
print(f"  平盘天数: {flat_days} 天 ({flat_days/len(df)*100:.1f}%)")

# 价格统计
print(f"\n价格统计:")
print(f"  期初价格: ¥{df['close'].iloc[0]:.2f}")
print(f"  期末价格: ¥{df['close'].iloc[-1]:.2f}")
print(f"  价格变动: ¥{df['close'].iloc[-1] - df['close'].iloc[0]:+.2f}")
print(f"  总体涨幅: {(df['close'].iloc[-1] / df['close'].iloc[0] - 1) * 100:+.2f}%")
print(f"  年化收益率: {(df['close'].iloc[-1] / df['close'].iloc[0]) ** (365/len(df)) * 100 - 100:+.2f}%")

# 成交量统计
print(f"\n成交量统计:")
print(f"  平均日成交量: {df['volume'].mean():,.0f} 股")
print(f"  总成交量: {df['volume'].sum():,.0f} 股")
print(f"  成交额: ¥{df['amount'].sum()/1e9:.2f} 亿元")

# ============================================
# 可视化呈现
# ============================================
print("\n" + "=" * 60)
print("生成可视化图表")
print("=" * 60)

fig, axes = plt.subplots(3, 1, figsize=(15, 12))

# 子图1: 股价走势图
ax1 = axes[0]
ax1.plot(df['date'], df['close'], linewidth=1.5, color='#1f77b4', label='收盘价')
ax1.fill_between(df['date'], df['low'], df['high'], alpha=0.3, color='#1f77b4', label='价格区间')
ax1.set_title('贵州茅台股价走势图', fontsize=16, fontweight='bold', pad=20)
ax1.set_ylabel('价格 (元)', fontsize=12)
ax1.legend(loc='upper left', fontsize=10)
ax1.grid(True, alpha=0.3, linestyle='--')
ax1.tick_params(axis='x', rotation=45)

# 标记涨幅最大和跌幅最大的一天
ax1.scatter([max_gain_day['date']], [max_gain_day['close']], 
           color='red', s=200, marker='^', zorder=5, label='最大涨幅')
ax1.scatter([max_loss_day['date']], [max_loss_day['close']], 
           color='green', s=200, marker='v', zorder=5, label='最大跌幅')

# 添加标注
ax1.annotate(f"最大涨幅\n{max_gain_day['daily_change_pct']:.2f}%", 
             xy=(max_gain_day['date'], max_gain_day['close']),
             xytext=(10, 10), textcoords='offset points',
             fontsize=9, bbox=dict(boxstyle='round,pad=0.5', facecolor='yellow', alpha=0.7),
             arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'))

ax1.annotate(f"最大跌幅\n{max_loss_day['daily_change_pct']:.2f}%", 
             xy=(max_loss_day['date'], max_loss_day['close']),
             xytext=(10, -30), textcoords='offset points',
             fontsize=9, bbox=dict(boxstyle='round,pad=0.5', facecolor='lightgreen', alpha=0.7),
             arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0'))

# 子图2: 成交量柱状图
ax2 = axes[1]
colors = ['#ff6b6b' if df['close'].iloc[i] >= df['open'].iloc[i] else '#4ecdc4' 
         for i in range(len(df))]
bars = ax2.bar(df['date'], df['volume'], color=colors, alpha=0.7, width=1)

# 添加30日平均成交量线
ax2.axhline(y=avg_volume_recent, color='orange', linestyle='--', linewidth=2, 
           label=f'30日平均成交量: {avg_volume_recent:,.0f}')
ax2.set_title('每日成交量（柱状图）', fontsize=14, fontweight='bold', pad=15)
ax2.set_ylabel('成交量 (股)', fontsize=12)
ax2.legend(loc='upper left', fontsize=10)
ax2.grid(True, alpha=0.3, linestyle='--', axis='y')
ax2.tick_params(axis='x', rotation=45)

# 子图3: 每日涨跌幅
ax3 = axes[2]
colors_change = ['#ff6b6b' if x >= 0 else '#4ecdc4' for x in df['daily_change_pct']]
ax3.bar(df['date'], df['daily_change_pct'], color=colors_change, alpha=0.7, width=1)
ax3.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
ax3.axhline(y=df['daily_change_pct'].mean(), color='orange', linestyle='--', linewidth=2,
           label=f'平均涨跌幅: {df["daily_change_pct"].mean():+.2f}%')
ax3.set_title('每日涨跌幅', fontsize=14, fontweight='bold', pad=15)
ax3.set_ylabel('涨跌幅 (%)', fontsize=12)
ax3.set_xlabel('日期', fontsize=12)
ax3.legend(loc='upper left', fontsize=10)
ax3.grid(True, alpha=0.3, linestyle='--', axis='y')
ax3.tick_params(axis='x', rotation=45)

plt.tight_layout()

# 保存图表
chart_file = '/Users/liangenguang/myenv/maotai_analysis_chart.png'
plt.savefig(chart_file, dpi=150, bbox_inches='tight')
print(f"✓ 图表已保存到: {chart_file}")

plt.show()

# ============================================
# 保存分析结果
# ============================================
print("\n" + "=" * 60)
print("保存分析结果")
print("=" * 60)

# 保存完整的分析数据
output_file = '/Users/liangenguang/myenv/maotai_stock_analysis.csv'
df.to_csv(output_file, index=False, encoding='utf-8-sig')
print(f"✓ 分析数据已保存到: {output_file}")

# 保存关键指标为JSON
import json
summary = {
    'stock_name': '贵州茅台',
    'stock_code': '600519',
    'analysis_date': datetime.now().strftime('%Y-%m-%d'),
    'data_period': {
        'start': df['date'].min().strftime('%Y-%m-%d'),
        'end': df['date'].max().strftime('%Y-%m-%d'),
        'trading_days': len(df)
    },
    'price_analysis': {
        'start_price': float(df['close'].iloc[0]),
        'end_price': float(df['close'].iloc[-1]),
        'price_change': float(df['close'].iloc[-1] - df['close'].iloc[0]),
        'total_return': float((df['close'].iloc[-1] / df['close'].iloc[0] - 1) * 100),
        'highest_price': float(df['high'].max()),
        'lowest_price': float(df['low'].min()),
        'average_price': float(df['close'].mean())
    },
    'max_gain_day': {
        'date': max_gain_day['date'].strftime('%Y-%m-%d'),
        'close_price': float(max_gain_day['close']),
        'change_pct': float(max_gain_day['daily_change_pct']),
        'volume': int(max_gain_day['volume'])
    },
    'max_loss_day': {
        'date': max_loss_day['date'].strftime('%Y-%m-%d'),
        'close_price': float(max_loss_day['close']),
        'change_pct': float(max_loss_day['daily_change_pct']),
        'volume': int(max_loss_day['volume'])
    },
    'volume_analysis': {
        'avg_volume': float(df['volume'].mean()),
        'avg_volume_30days': float(avg_volume_recent),
        'total_volume': int(df['volume'].sum())
    },
    'trading_statistics': {
        'up_days': int(up_days),
        'down_days': int(down_days),
        'flat_days': int(flat_days)
    }
}

summary_file = '/Users/liangenguang/myenv/maotai_analysis_summary.json'
with open(summary_file, 'w', encoding='utf-8') as f:
    json.dump(summary, f, ensure_ascii=False, indent=2)
print(f"✓ 分析摘要已保存到: {summary_file}")

print("\n" + "=" * 60)
print("✓ 分析完成！")
print("=" * 60)
