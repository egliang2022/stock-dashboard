"""
贵州茅台股价高级分析
包含技术指标、预测模型、对比分析等
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS', 'SimHei', 'Heiti TC']
plt.rcParams['axes.unicode_minus'] = False

# 读取数据
df = pd.read_csv('/Users/liangenguang/myenv/maotai_stock_analysis.csv')
df['date'] = pd.to_datetime(df['date'])

print("=" * 60)
print("贵州茅台股价高级分析")
print("=" * 60)

# ============================================
# 1. 技术指标分析
# ============================================
print("\n" + "=" * 60)
print("1. 技术指标计算")
print("=" * 60)

# 移动平均线
df['MA5'] = df['close'].rolling(window=5).mean()
df['MA10'] = df['close'].rolling(window=10).mean()
df['MA20'] = df['close'].rolling(window=20).mean()
df['MA60'] = df['close'].rolling(window=60).mean()
print("✓ 计算移动平均线: MA5, MA10, MA20, MA60")

# RSI 相对强弱指标
def calculate_rsi(prices, period=14):
    delta = prices.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

df['RSI'] = calculate_rsi(df['close'])
print("✓ 计算RSI相对强弱指标")

# MACD 指标
def calculate_macd(prices, fast=12, slow=26, signal=9):
    exp1 = prices.ewm(span=fast, adjust=False).mean()
    exp2 = prices.ewm(span=slow, adjust=False).mean()
    macd = exp1 - exp2
    signal_line = macd.ewm(span=signal, adjust=False).mean()
    histogram = macd - signal_line
    return macd, signal_line, histogram

df['MACD'], df['MACD_signal'], df['MACD_hist'] = calculate_macd(df['close'])
print("✓ 计算MACD指标")

# 布林带
df['BB_middle'] = df['close'].rolling(window=20).mean()
df['BB_std'] = df['close'].rolling(window=20).std()
df['BB_upper'] = df['BB_middle'] + 2 * df['BB_std']
df['BB_lower'] = df['BB_middle'] - 2 * df['BB_std']
print("✓ 计算布林带")

# ATR 平均真实波幅
high_low = df['high'] - df['low']
high_close = np.abs(df['high'] - df['close'].shift())
low_close = np.abs(df['low'] - df['close'].shift())
ranges = pd.concat([high_low, high_close, low_close], axis=1)
true_range = ranges.max(axis=1)
df['ATR'] = true_range.rolling(window=14).mean()
print("✓ 计算ATR平均真实波幅")

print(f"\n当前技术指标（{df['date'].iloc[-1].strftime('%Y-%m-%d')}）:")
print(f"  收盘价: ¥{df['close'].iloc[-1]:.2f}")
print(f"  MA5: ¥{df['MA5'].iloc[-1]:.2f}")
print(f"  MA20: ¥{df['MA20'].iloc[-1]:.2f}")
print(f"  MA60: ¥{df['MA60'].iloc[-1]:.2f}")
print(f"  RSI: {df['RSI'].iloc[-1]:.2f}")
print(f"  MACD: {df['MACD'].iloc[-1]:.2f}")
print(f"  ATR: {df['ATR'].iloc[-1]:.2f}")
print(f"  布林带上轨: ¥{df['BB_upper'].iloc[-1]:.2f}")
print(f"  布林带下轨: ¥{df['BB_lower'].iloc[-1]:.2f}")

# ============================================
# 2. 波动率分析
# ============================================
print("\n" + "=" * 60)
print("2. 波动率分析")
print("=" * 60)

# 计算日度波动率
df['volatility'] = df['daily_change_pct'].rolling(window=20).std()

# 年化波动率
annual_volatility = df['daily_change_pct'].std() * np.sqrt(252)
print(f"年化波动率: {annual_volatility:.2f}%")

# 波动率区间
low_vol = df['volatility'].quantile(0.25)
high_vol = df['volatility'].quantile(0.75)
print(f"低波动率 (25%分位): {low_vol:.2f}%")
print(f"高波动率 (75%分位): {high_vol:.2f}%")

# 统计高波动和低波动天数
high_vol_days = len(df[df['volatility'] > high_vol])
low_vol_days = len(df[df['volatility'] < low_vol])
print(f"高波动天数: {high_vol_days} 天")
print(f"低波动天数: {low_vol_days} 天")

# ============================================
# 3. 价格通道和支撑阻力位
# ============================================
print("\n" + "=" * 60)
print("3. 价格通道和支撑阻力位")
print("=" * 60)

# 关键价格位
highest_price = df['high'].max()
lowest_price = df['low'].min()
current_price = df['close'].iloc[-1]

# Fibonacci 回撤位
fib_levels = [0.236, 0.382, 0.5, 0.618, 0.786]
price_range = highest_price - lowest_price

print(f"价格区间: ¥{lowest_price:.2f} - ¥{highest_price:.2f}")
print(f"Fibonacci 回撤位:")
for level in fib_levels:
    fib_price = highest_price - price_range * level
    print(f"  {level*100:.1f}%: ¥{fib_price:.2f}")

# 支撑位和阻力位（基于高低点）
support_levels = df[df['low'] == df['low'].rolling(10, center=True).min()]['low'].unique()
resistance_levels = df[df['high'] == df['high'].rolling(10, center=True).max()]['high'].unique()

print(f"\n主要支撑位: {sorted(support_levels[-5:])}")
print(f"主要阻力位: {sorted(resistance_levels[-5:])}")

# ============================================
# 4. 成交量分析
# ============================================
print("\n" + "=" * 60)
print("4. 成交量分析")
print("=" * 60)

# 成交量移动平均
df['volume_MA5'] = df['volume'].rolling(window=5).mean()
df['volume_MA20'] = df['volume'].rolling(window=20).mean()

# 量价关系
price_up = df['daily_change_pct'] > 0
price_down = df['daily_change_pct'] < 0
vol_up = df.loc[price_up, 'volume'].mean()
vol_down = df.loc[price_down, 'volume'].mean()

print(f"上涨日平均成交量: {vol_up:,.0f} 股")
print(f"下跌日平均成交量: {vol_down:,.0f} 股")
print(f"涨跌成交量比: {vol_up/vol_down:.2f}")

# 量能指标
obv = (df['volume'] * np.sign(df['daily_change_pct'])).cumsum()
df['OBV'] = obv
print(f"最新OBV指标: {obv.iloc[-1]:,.0f}")

# ============================================
# 5. 风险指标计算
# ============================================
print("\n" + "=" * 60)
print("5. 风险指标")
print("=" * 60)

# VaR (Value at Risk) - 95%置信度
var_95 = np.percentile(df['daily_change_pct'], 5)
print(f"95% VaR (日度): {var_95:.2f}%")
print(f"含义: 95%的概率日跌幅不会超过 {abs(var_95):.2f}%")

# 最大回撤
cummax = df['close'].cummax()
drawdown = (df['close'] - cummax) / cummax * 100
max_drawdown_idx = drawdown.idxmin()
max_drawdown = drawdown.iloc[max_drawdown_idx]
max_drawdown_date = df.loc[max_drawdown_idx, 'date']
print(f"\n最大回撤: {max_drawdown:.2f}%")
print(f"发生日期: {max_drawdown_date.strftime('%Y-%m-%d')}")

# 夏普比率（简化版，假设无风险利率3%）
risk_free_rate = 0.03 / 252  # 日度无风险利率
excess_returns = df['daily_change_pct']/100 - risk_free_rate
sharpe_ratio = excess_returns.mean() / excess_returns.std() * np.sqrt(252)
print(f"夏普比率: {sharpe_ratio:.2f}")

# ============================================
# 6. 趋势分析
# ============================================
print("\n" + "=" * 60)
print("6. 趋势分析")
print("=" * 60)

# 趋势判断
ma_short = df['MA5'].iloc[-1]
ma_long = df['MA20'].iloc[-1]
current_price = df['close'].iloc[-1]

if current_price > ma_short > ma_long:
    trend = "强势上升趋势"
elif current_price < ma_short < ma_long:
    trend = "弱势下降趋势"
elif ma_short > ma_long:
    trend = "短期上升，长期待定"
else:
    trend = "短期下降，长期待定"

print(f"趋势判断: {trend}")
print(f"当前价格: ¥{current_price:.2f}")
print(f"MA5: ¥{ma_short:.2f}")
print(f"MA20: ¥{ma_long:.2f}")

# ============================================
# 7. 可视化
# ============================================
print("\n" + "=" * 60)
print("生成可视化图表")
print("=" * 60)

fig, axes = plt.subplots(4, 1, figsize=(15, 16))

# 子图1: 价格与移动平均线
ax1 = axes[0]
ax1.plot(df['date'], df['close'], label='收盘价', linewidth=1.5, alpha=0.8)
ax1.plot(df['date'], df['MA5'], label='MA5', linewidth=1)
ax1.plot(df['date'], df['MA20'], label='MA20', linewidth=1)
ax1.plot(df['date'], df['MA60'], label='MA60', linewidth=1)
ax1.fill_between(df['date'], df['BB_lower'], df['BB_upper'], alpha=0.2, label='布林带')
ax1.set_title('价格与移动平均线', fontsize=14, fontweight='bold')
ax1.set_ylabel('价格 (元)', fontsize=11)
ax1.legend(loc='best', fontsize=9)
ax1.grid(True, alpha=0.3)

# 子图2: RSI指标
ax2 = axes[1]
ax2.plot(df['date'], df['RSI'], linewidth=1.5, color='purple')
ax2.axhline(y=70, color='red', linestyle='--', alpha=0.7, label='超买线(70)')
ax2.axhline(y=30, color='green', linestyle='--', alpha=0.7, label='超卖线(30)')
ax2.fill_between(df['date'], 70, 100, alpha=0.1, color='red')
ax2.fill_between(df['date'], 0, 30, alpha=0.1, color='green')
ax2.set_title('RSI相对强弱指标', fontsize=14, fontweight='bold')
ax2.set_ylabel('RSI', fontsize=11)
ax2.set_ylim(0, 100)
ax2.legend(loc='best', fontsize=9)
ax2.grid(True, alpha=0.3)

# 子图3: MACD
ax3 = axes[2]
ax3.plot(df['date'], df['MACD'], label='MACD', linewidth=1.5)
ax3.plot(df['date'], df['MACD_signal'], label='信号线', linewidth=1.5)
ax3.bar(df['date'], df['MACD_hist'], alpha=0.6, label='柱状图')
ax3.axhline(y=0, color='black', linestyle='-', linewidth=0.8)
ax3.set_title('MACD指标', fontsize=14, fontweight='bold')
ax3.set_ylabel('MACD', fontsize=11)
ax3.legend(loc='best', fontsize=9)
ax3.grid(True, alpha=0.3)

# 子图4: 波动率
ax4 = axes[3]
ax4.plot(df['date'], df['volatility'], linewidth=1.5, color='orange')
ax4.fill_between(df['date'], 0, df['volatility'], alpha=0.3, color='orange')
ax4.axhline(y=high_vol, color='red', linestyle='--', alpha=0.7, label='高波动线')
ax4.axhline(y=low_vol, color='green', linestyle='--', alpha=0.7, label='低波动线')
ax4.set_title('20日滚动波动率', fontsize=14, fontweight='bold')
ax4.set_ylabel('波动率 (%)', fontsize=11)
ax4.set_xlabel('日期', fontsize=11)
ax4.legend(loc='best', fontsize=9)
ax4.grid(True, alpha=0.3)

plt.tight_layout()

# 保存图表
chart_file = '/Users/liangenguang/myenv/maotai_advanced_chart.png'
plt.savefig(chart_file, dpi=150, bbox_inches='tight')
print(f"✓ 高级分析图表已保存: {chart_file}")

plt.show()

# ============================================
# 8. 保存高级分析数据
# ============================================
print("\n" + "=" * 60)
print("保存分析结果")
print("=" * 60)

output_file = '/Users/liangenguang/myenv/maotai_advanced_data.csv'
df.to_csv(output_file, index=False, encoding='utf-8-sig')
print(f"✓ 高级分析数据已保存: {output_file}")

# 保存关键指标
import json
advanced_summary = {
    'analysis_type': '高级技术分析',
    'date': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
    'current_price': float(current_price),
    'trend': trend,
    'technical_indicators': {
        'MA5': float(ma_short),
        'MA20': float(ma_long),
        'RSI': float(df['RSI'].iloc[-1]),
        'MACD': float(df['MACD'].iloc[-1]),
        'ATR': float(df['ATR'].iloc[-1])
    },
    'risk_metrics': {
        'annual_volatility': float(annual_volatility),
        'var_95': float(var_95),
        'max_drawdown': float(max_drawdown),
        'sharpe_ratio': float(sharpe_ratio)
    },
    'fibonacci_levels': {
        '23.6%': float(highest_price - price_range * 0.236),
        '38.2%': float(highest_price - price_range * 0.382),
        '50%': float(highest_price - price_range * 0.5),
        '61.8%': float(highest_price - price_range * 0.618),
        '78.6%': float(highest_price - price_range * 0.786)
    }
}

summary_file = '/Users/liangenguang/myenv/maotai_advanced_summary.json'
with open(summary_file, 'w', encoding='utf-8') as f:
    json.dump(advanced_summary, f, ensure_ascii=False, indent=2)
print(f"✓ 高级分析摘要已保存: {summary_file}")

print("\n" + "=" * 60)
print("✓ 高级分析完成！")
print("=" * 60)
