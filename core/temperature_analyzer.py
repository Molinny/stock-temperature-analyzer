# temperature_analyzer.py
import pandas as pd
from datetime import datetime, timedelta
from core.data_processor import DataProcessor


class TemperatureAnalyzer:
    def __init__(self, data_fetcher):
        self.fetcher = data_fetcher

    def analyze_stocks(self, df_daily, df_basic, historical_years=10):
        """分析低温股票的历史分位数"""
        results = []

        # 筛选低温股票
        df_clean, _ = DataProcessor.clean_valuation_data(df_daily)
        low_temp_stocks = DataProcessor.filter_low_temperature(df_clean)

        print(f"发现{len(low_temp_stocks)}只温度低于阈值的股票")

        # 合并基础信息
        if not df_basic.empty and not low_temp_stocks.empty:
            low_temp_stocks = pd.merge(
                low_temp_stocks,
                df_basic[['ts_code', 'name', 'industry', 'market']],
                on='ts_code',
                how='left'
            )

        # 对每只低温股票进行历史分析
        for idx, row in low_temp_stocks.iterrows():
            print(f"分析 {row['ts_code']} {row.get('name', '')}...")

            # 获取历史数据
            end_date = row['trade_date']
            start_date = self._calculate_start_date(end_date, historical_years)

            hist_data = self.fetcher.get_historical_data(
                row['ts_code'],
                start_date,
                end_date
            )

            if hist_data.empty:
                continue

            # 计算历史温度值
            hist_data['hist_temp'] = (
                                             hist_data['pe_ttm'].fillna(0) +
                                             hist_data['pb'].fillna(0)
                                     ) / 2

            # 计算当前温度的历史分位数
            current_temp = row['temperature']
            hist_temps = hist_data['hist_temp'].tolist()

            percentile = DataProcessor.calculate_percentile(current_temp, hist_temps)

            if percentile is not None:
                # 确定估值水平
                valuation_level = self._get_valuation_level(percentile)

                result = {
                    '股票代码': row['ts_code'],
                    '股票名称': row.get('name', ''),
                    '行业': row.get('industry', ''),
                    '市场': row.get('market', ''),
                    '当前PE': round(row['pe'], 2) if pd.notna(row['pe']) else None,
                    '当前PB': round(row['pb'], 2) if pd.notna(row['pb']) else None,
                    '温度值': round(row['temperature'], 2),
                    '历史分位数': round(percentile, 4),
                    '估值水平': valuation_level,
                    '数据质量': row['data_quality'],
                    '总市值(亿)': round(row['total_mv'] / 1e8, 2) if 'total_mv' in row and pd.notna(
                        row['total_mv']) else None,
                    '分析日期': row['trade_date']
                }
                results.append(result)

            # 避免请求频率过高
            import time
            time.sleep(0.1)

        return pd.DataFrame(results)

    def _calculate_start_date(self, end_date, years):
        """计算起始日期"""
        try:
            end_dt = datetime.strptime(end_date, '%Y%m%d')
            start_dt = end_dt - timedelta(days=years * 365)
            return start_dt.strftime('%Y%m%d')
        except:
            # 如果日期格式不对，返回10年前的日期
            return '20140101'

    def _get_valuation_level(self, percentile):
        """根据分位数确定估值水平"""
        if percentile < 0.1:
            return "极度低估"
        elif percentile < 0.2:
            return "显著低估"
        elif percentile < 0.3:
            return "低估"
        elif percentile < 0.7:
            return "合理"
        elif percentile < 0.8:
            return "高估"
        elif percentile < 0.9:
            return "显著高估"
        else:
            return "极度高估"