# data_fetcher.py
import tushare as ts
import pandas as pd
import sqlite3
from datetime import datetime, timedelta
from config import TUSHARE_TOKEN, DB_CONFIG


class DataFetcher:
    def __init__(self):
        self.pro = ts.pro_api(TUSHARE_TOKEN)
        self.conn = sqlite3.connect(DB_CONFIG['db_path'])

    def get_stock_basic_info(self):
        """获取股票基础信息"""
        print("获取股票基础信息...")
        df = self.pro.stock_basic(
            exchange='',
            list_status='L',
            fields='ts_code,symbol,name,industry,area,market,list_date'
        )
        df.to_sql(DB_CONFIG['basic_table'], self.conn,
                  if_exists='replace', index=False)
        return df

    def get_daily_valuation(self, trade_date):
        """获取当日估值数据"""
        print(f"获取{trade_date}估值数据...")
        date_str = trade_date.replace('-', '')
        df = self.pro.bak_basic(
            trade_date=date_str,
            fields='ts_code,trade_date,pe,pb,ps,total_mv'
        )
        df.to_sql(DB_CONFIG['daily_table'], self.conn,
                  if_exists='append', index=False)
        return df

    def get_historical_data(self, ts_code, start_date, end_date):
        """获取单只股票历史估值数据"""
        try:
            df = self.pro.daily_basic(
                ts_code=ts_code,
                start_date=start_date,
                end_date=end_date,
                fields='trade_date,pe_ttm,pb'
            )
            return df
        except Exception as e:
            print(f"获取{ts_code}历史数据失败: {e}")
            return pd.DataFrame()

    def close(self):
        self.conn.close()