# config.example.py
"""
配置文件示例
请复制此文件为 config.py 并填写你的Tushare Token
"""

# Tushare Pro Token (从 https://tushare.pro/ 获取)
TUSHARE_TOKEN = "YOUR_TUSHARE_TOKEN_HERE"

# 分析参数
TRADE_DATE = "2025-01-10"           # 分析日期，默认最新交易日
TEMPERATURE_THRESHOLD = 5.0         # 温度阈值
HISTORICAL_YEARS = 10               # 历史分析年数

# 输出配置
OUTPUT_DIR = "./output"             # 输出目录
ENABLE_EXCEL_EXPORT = True          # 是否导出Excel
ENABLE_DATABASE = True              # 是否保存到数据库