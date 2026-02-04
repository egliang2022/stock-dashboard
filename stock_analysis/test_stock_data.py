"""
测试不同股票的数据获取
"""

import akshare as ak
from datetime import datetime, timedelta

stocks = {
    "贵州茅台": "600519",
    "五粮液": "000858",
    "泸州老窖": "000568",
}

end_date = datetime.now().strftime('%Y%m%d')
start_date = (datetime.now() - timedelta(days=30)).strftime('%Y%m%d')

print("=" * 60)
print("测试不同股票数据获取")
print("=" * 60)
print(f"时间范围: {start_date} 至 {end_date}\n")

for name, code in stocks.items():
    print(f"\n{'=' * 60}")
    print(f"测试: {name} ({code})")
    print(f"{'=' * 60}")
    
    try:
        df = ak.stock_zh_a_hist(
            symbol=code, 
            period="daily", 
            start_date=start_date, 
            end_date=end_date, 
            adjust=""
        )
        
        print(f"✓ 成功获取 {len(df)} 条数据")
        print(f"列名: {list(df.columns)}")
        print(f"\n前3行数据:")
        print(df.head(3).to_string())
        
    except Exception as e:
        print(f"✗ 失败: {e}")
        import traceback
        traceback.print_exc()

print("\n" + "=" * 60)
print("测试完成")
print("=" * 60)
