# data_exporter.py
import pandas as pd
import os
from datetime import datetime
from config import TRADE_DATE


class DataExporter:
    @staticmethod
    def export_to_excel(dataframes_dict, filename=None):
        """将多个DataFrame导出到Excel的不同工作表"""
        if filename is None:
            filename = f"股票温度分析_{TRADE_DATE}.xlsx"

        print(f"导出数据到 {filename}...")

        with pd.ExcelWriter(filename, engine='openpyxl') as writer:
            for sheet_name, df in dataframes_dict.items():
                if not df.empty:
                    df.to_excel(writer, sheet_name=sheet_name, index=False)

                    # 自动调整列宽
                    worksheet = writer.sheets[sheet_name]
                    for column in worksheet.columns:
                        max_length = 0
                        column_letter = column[0].column_letter

                        for cell in column:
                            try:
                                if len(str(cell.value)) > max_length:
                                    max_length = len(str(cell.value))
                            except:
                                pass

                        adjusted_width = min(max_length + 2, 50)
                        worksheet.column_dimensions[column_letter].width = adjusted_width

        print(f"数据已成功导出到 {filename}")
        return filename

    @staticmethod
    def create_summary_report(results_df, quality_report):
        """创建汇总报告的数据集"""
        if results_df.empty:
            print("没有可导出的结果")
            return {}

        # 创建汇总统计
        summary_stats = {
            '统计项目': ['分析日期', '总股票数量', '低温股票数量', '平均温度值',
                         '最低温度值', '最高温度值', '平均历史分位数'],
            '数值': [
                TRADE_DATE,
                quality_report.get('original_count', 0),
                len(results_df),
                round(results_df['温度值'].mean(), 2) if not results_df.empty else 0,
                round(results_df['温度值'].min(), 2) if not results_df.empty else 0,
                round(results_df['温度值'].max(), 2) if not results_df.empty else 0,
                round(results_df['历史分位数'].mean(), 4) if not results_df.empty else 0
            ]
        }

        df_summary = pd.DataFrame(summary_stats)

        # 按估值水平分组统计
        if '估值水平' in results_df.columns:
            valuation_stats = results_df['估值水平'].value_counts().reset_index()
            valuation_stats.columns = ['估值水平', '股票数量']
            valuation_stats['占比'] = (valuation_stats['股票数量'] / len(results_df) * 100).round(2)
        else:
            valuation_stats = pd.DataFrame(columns=['估值水平', '股票数量', '占比'])

        # 按行业分组统计
        if '行业' in results_df.columns:
            industry_stats = results_df.groupby('行业').agg({
                '股票代码': 'count',
                '温度值': 'mean',
                '历史分位数': 'mean'
            }).round(4).reset_index()
            industry_stats.columns = ['行业', '股票数量', '平均温度', '平均分位数']
            industry_stats = industry_stats.sort_values('股票数量', ascending=False)
        else:
            industry_stats = pd.DataFrame(columns=['行业', '股票数量', '平均温度', '平均分位数'])

        return {
            '分析结果': results_df,
            '汇总统计': df_summary,
            '估值分布': valuation_stats,
            '行业分布': industry_stats
        }


def export_summary_report(results_df, quality_report, output_dir='.'):
    """导出汇总报告的包装函数"""
    exporter = DataExporter()
    export_data = exporter.create_summary_report(results_df, quality_report)

    if not export_data:
        return None

    filename = os.path.join(output_dir, f"股票温度分析报告_{TRADE_DATE}.xlsx")
    return exporter.export_to_excel(export_data, filename)