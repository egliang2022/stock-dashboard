"""
贵州茅台股价实时监控面板
使用 Streamlit 构建简单的Web Dashboard
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import akshare as ak

# 设置页面配置
st.set_page_config(
    page_title="股票股价监控",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 侧边栏
st.sidebar.header("⚙️ 控制面板")

# 选择股票
stocks = {
    "贵州茅台": "600519",
    "五粮液": "000858",
    "泸州老窖": "000568",
}
selected_stock = st.sidebar.selectbox("选择股票", list(stocks.keys()), index=0)
stock_code = stocks[selected_stock]

# 选择时间范围
time_range = st.sidebar.selectbox("数据时间范围", 
    ["近7天", "近30天", "近90天", "近一年", "全部"],
    index=3
)

time_map = {
    "近7天": 7,
    "近30天": 30,
    "近90天": 90,
    "近一年": 365,
    "全部": 0
}
days = time_map[time_range]

# 显示指标选择
show_ma = st.sidebar.checkbox("显示移动平均线", value=True)
show_volume = st.sidebar.checkbox("显示成交量", value=True)
show_rsi = st.sidebar.checkbox("显示RSI指标", value=False)

st.sidebar.markdown("---")

# 显示标题（在变量定义之后）
st.title(f"📊 {selected_stock} ({stock_code}) 股价实时监控面板")
st.markdown("---")
st.sidebar.subheader("📊 快速操作")
refresh_btn = st.sidebar.button("🔄 刷新数据")
download_btn = st.sidebar.button("💾 下载数据")

# 加载数据
def load_stock_data(stock_code, days=365):
    """加载股票数据"""
    try:
        end_date = datetime.now().strftime('%Y%m%d')
        if days > 0:
            from datetime import timedelta
            start_date = (datetime.now() - timedelta(days=days)).strftime('%Y%m%d')
        else:
            start_date = "20200101"
        
        df = ak.stock_zh_a_hist(symbol=stock_code, period="daily", 
                                start_date=start_date, end_date=end_date, adjust="")
        return df
    except Exception as e:
        st.error(f"数据加载失败: {e}")
        return pd.DataFrame()

# 加载数据
# 根据股票代码和时间范围生成缓存键
cache_key = f"{stock_code}_{days}"
if 'data_cache' not in st.session_state:
    st.session_state.data_cache = {}

if cache_key not in st.session_state.data_cache or refresh_btn:
    with st.spinner(f"正在加载{selected_stock}数据..."):
        df = load_stock_data(stock_code, days)
        st.session_state.data_cache[cache_key] = df

data = st.session_state.data_cache.get(cache_key, pd.DataFrame())

if data.empty:
    st.warning("⚠️ 暂无数据，请点击刷新按钮")
    st.stop()

# 重命名列（处理不同股票可能的不同列结构）
# 首先打印原始列名以便调试
original_columns = list(data.columns)
print(f"原始列名: {original_columns}")

# 标准化列名映射
column_mapping = {
    '日期': 'date',
    '股票代码': 'stock_code',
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

# 只重命名存在的列
for old_name, new_name in column_mapping.items():
    if old_name in data.columns:
        data = data.rename(columns={old_name: new_name})

# 确保关键列存在
required_columns = ['date', 'close', 'open', 'high', 'low', 'volume']
if not all(col in data.columns for col in required_columns):
    st.error(f"数据缺少必要的列。可用列: {list(data.columns)}")
    st.stop()

# 计算指标
if 'date' in data.columns:
    data['date'] = pd.to_datetime(data['date'])
data['MA5'] = data['close'].rolling(window=5).mean()
data['MA20'] = data['close'].rolling(window=20).mean()
data['MA60'] = data['close'].rolling(window=60).mean()

# 计算RSI
def calculate_rsi(prices, period=14):
    delta = prices.diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=period).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=period).mean()
    rs = gain / loss
    rsi = 100 - (100 / (1 + rs))
    return rsi

data['RSI'] = calculate_rsi(data['close'])

# ========== 顶部关键指标卡片 ==========
latest = data.iloc[-1]
prev = data.iloc[-2] if len(data) > 1 else data.iloc[-1]

col1, col2, col3, col4 = st.columns(4)

with col1:
    price_change = latest['close'] - prev['close']
    price_change_pct = (price_change / prev['close']) * 100
    color = "📈" if price_change >= 0 else "📉"
    st.metric(
        label="最新价格",
        value=f"¥{latest['close']:.2f}",
        delta=f"{color} {price_change:+.2f} ({price_change_pct:+.2f}%)"
    )

with col2:
    highest = data['high'].max()
    highest_pct = ((latest['close'] - highest) / highest) * 100
    st.metric(
        label="历史最高",
        value=f"¥{highest:.2f}",
        delta=f"{highest_pct:.2f}% 距最高"
    )

with col3:
    lowest = data['low'].min()
    lowest_pct = ((latest['close'] - lowest) / lowest) * 100
    st.metric(
        label="历史最低",
        value=f"¥{lowest:.2f}",
        delta=f"{lowest_pct:.2f}% 距最低"
    )

with col4:
    avg_volume = data['volume'].tail(30).mean()
    st.metric(
        label="30日平均成交量",
        value=f"{avg_volume:,.0f} 股"
    )

st.markdown("---")

# ========== 主要图表 ==========
col_chart1, col_chart2 = st.columns([2, 1])

with col_chart1:
    st.subheader("📈 股价走势")
    
    fig = go.Figure()
    
    # K线图（简化版）
    fig.add_trace(go.Scatter(
        x=data['date'], y=data['close'],
        mode='lines',
        name='收盘价',
        line=dict(color='#1f77b4', width=2)
    ))
    
    # 移动平均线
    if show_ma:
        fig.add_trace(go.Scatter(
            x=data['date'], y=data['MA5'],
            mode='lines', name='MA5', line=dict(color='orange', width=1)
        ))
        fig.add_trace(go.Scatter(
            x=data['date'], y=data['MA20'],
            mode='lines', name='MA20', line=dict(color='green', width=1)
        ))
        fig.add_trace(go.Scatter(
            x=data['date'], y=data['MA60'],
            mode='lines', name='MA60', line=dict(color='red', width=1)
        ))
    
    fig.update_layout(
        height=400,
        xaxis_title="日期",
        yaxis_title="价格 (元)",
        hovermode='x unified',
        showlegend=True
    )
    
    st.plotly_chart(fig, use_container_width=True)

with col_chart2:
    if show_volume:
        st.subheader("📊 成交量")
        
        colors = ['red' if data['close'].iloc[i] >= data['open'].iloc[i] else 'green' 
                 for i in range(len(data))]
        
        fig_vol = go.Figure()
        fig_vol.add_trace(go.Bar(
            x=data['date'], y=data['volume'],
            marker_color=colors,
            name='成交量'
        ))
        
        fig_vol.update_layout(
            height=400,
            xaxis_title="日期",
            yaxis_title="成交量 (股)",
            showlegend=False
        )
        
        st.plotly_chart(fig_vol, use_container_width=True)
    else:
        st.empty()

# ========== RSI 指标 ==========
if show_rsi:
    st.subheader("📉 RSI 相对强弱指标")
    
    fig_rsi = go.Figure()
    fig_rsi.add_trace(go.Scatter(
        x=data['date'], y=data['RSI'],
        mode='lines', name='RSI',
        line=dict(color='purple', width=2)
    ))
    fig_rsi.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="超买(70)")
    fig_rsi.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="超卖(30)")
    
    fig_rsi.update_layout(
        height=300,
        xaxis_title="日期",
        yaxis_title="RSI",
        yaxis_range=[0, 100],
        showlegend=False
    )
    
    st.plotly_chart(fig_rsi, use_container_width=True)

# ========== 数据表格 ==========
with st.expander("📋 查看详细数据"):
    st.dataframe(
        data[['date', 'open', 'close', 'high', 'low', 'volume', 'change_pct']]
        .tail(100)
        .sort_values('date', ascending=False),
        use_container_width=True,
        hide_index=True
    )

# ========== 下载数据 ==========
if download_btn:
    csv = data.to_csv(index=False).encode('utf-8-sig')
    st.download_button(
        label="📥 下载 CSV 数据",
        data=csv,
        file_name=f"{selected_stock}_stock_data.csv",
        mime="text/csv"
    )

# ========== 统计信息 ==========
st.markdown("---")
st.subheader("📊 统计分析")

col_stats1, col_stats2, col_stats3 = st.columns(3)

with col_stats1:
    st.info(f"""
    **价格统计**
    - 开盘价: ¥{latest['open']:.2f}
    - 收盘价: ¥{latest['close']:.2f}
    - 最高价: ¥{latest['high']:.2f}
    - 最低价: ¥{latest['low']:.2f}
    """)

with col_stats2:
    # 计算涨跌统计
    up_days = len(data[data['change_pct'] > 0])
    down_days = len(data[data['change_pct'] < 0])
    total_days = len(data)
    
    st.info(f"""
    **交易统计**
    - 上涨天数: {up_days} ({up_days/total_days*100:.1f}%)
    - 下跌天数: {down_days} ({down_days/total_days*100:.1f}%)
    - 交易天数: {total_days} 天
    """)

with col_stats3:
    # 计算收益率
    start_price = data['close'].iloc[0]
    total_return = ((latest['close'] - start_price) / start_price) * 100
    
    st.info(f"""
    **收益统计**
    - 期初价格: ¥{start_price:.2f}
    - 当前价格: ¥{latest['close']:.2f}
    - 总收益: {total_return:+.2f}%
    """)

# 页脚
st.markdown("---")
st.caption("💡 数据来源: AKShare | 更新时间: " + datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
