import streamlit as st
import sys
import os

# 切换到 stock_analysis 目录
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'stock_analysis'))
os.chdir('stock_analysis')

# 导入主程序
exec(open('maotai_dashboard.py').read())
