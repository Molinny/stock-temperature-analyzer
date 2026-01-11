# data_processor.py
import pandas as pd
import numpy as np
from config import TEMPERATURE_THRESHOLD


class DataProcessor:
    @staticmethod
    def clean_valuation_data(df):
        """清洗估值数据"""
        if df.empty:
            return df, {}

        # 记录清洗过程
        original_count = len(df)
        quality_report = {
            'original_count': original_count,
            'missing_pe': df['pe'].isna().sum(),
            'missing_pb': df['pb'].isna().sum(),
            'invalid_pe': ((df['pe'] <= 0) | (df['pe'] > 1000)).sum(),
            'invalid_pb': ((df['pb'] <= 0) | (df['pb'] > 100)).sum()
        }

        # 创建清洗后的副本
        df_clean = df.copy()

        # 处理缺失值 - 标记但不删除
        df_clean['pe_valid'] = ~df_clean['pe'].isna() & (df_clean['pe'] > 0) & (df_clean['pe'] <= 1000)
        df_clean['pb_valid'] = ~df_clean['pb'].isna() & (df_clean['pb'] > 0) & (df_clean['pb'] <= 100)

        # 填充缺失值用于计算（用0填充，计算时会忽略）
        pe_filled = df_clean['pe'].where(df_clean['pe_valid'], 0)
        pb_filled = df_clean['pb'].where(df_clean['pb_valid'], 0)

        # 计算温度值
        df_clean['temperature'] = (pe_filled + pb_filled) / 2

        # 标记数据质量
        conditions = [
            (df_clean['pe_valid'] & df_clean['pb_valid']),
            (df_clean['pe_valid'] | df_clean['pb_valid']),
            (~df_clean['pe_valid'] & ~df_clean['pb_valid'])
        ]
        choices = ['双指标有效', '单指标有效', '双指标无效']
        df_clean['data_quality'] = np.select(conditions, choices, default='未知')

        quality_report['cleaned_count'] = len(df_clean)
        quality_report['valid_count'] = len(df_clean[df_clean['data_quality'] == '双指标有效'])

        return df_clean, quality_report

    @staticmethod
    def filter_low_temperature(df, threshold=TEMPERATURE_THRESHOLD):
        """筛选低温股票"""
        if 'temperature' not in df.columns:
            return pd.DataFrame()

        # 只筛选数据质量好的股票
        valid_stocks = df[df['data_quality'] == '双指标有效'].copy()
        low_temp = valid_stocks[valid_stocks['temperature'] < threshold].copy()

        return low_temp

    @staticmethod
    def calculate_percentile(current_value, historical_values):
        """计算当前值在历史序列中的分位数"""
        if len(historical_values) == 0:
            return None

        try:
            # 使用numpy计算分位数
            historical_series = pd.Series(historical_values)
            historical_series = historical_series[historical_series > 0].dropna()

            if len(historical_series) == 0:
                return None

            # 计算百分位
            sorted_values = np.sort(historical_series)
            percentile = np.searchsorted(sorted_values, current_value) / len(sorted_values)

            return float(percentile)
        except Exception as e:
            print(f"计算分位数失败: {e}")
            return None