# main.py
from config import TRADE_DATE, HISTORICAL_YEARS
from core.data_fetcher import DataFetcher
from core.data_processor import DataProcessor
from temperature_analyzer import TemperatureAnalyzer
from core.data_exporter import export_summary_report


import argparse

def parse_arguments():
    parser = argparse.ArgumentParser(description='股票温度分析系统')
    parser.add_argument('--date', help='分析日期 (格式: YYYY-MM-DD)')
    parser.add_argument('--threshold', type=float, default=5.0, help='温度阈值')
    parser.add_argument('--years', type=int, default=10, help='历史分析年数')
    parser.add_argument('--no-excel', action='store_true', help='不导出Excel')
    parser.add_argument('--output', default='./output', help='输出目录')
    return parser.parse_args()

if __name__ == "__main__":
    args = parse_arguments()




def main():
    print("=" * 50)
    print("股票估值温度分析系统")
    print(f"分析日期: {TRADE_DATE}")
    print("=" * 50)

    # 初始化
    fetcher = DataFetcher()

    try:
        # 1. 获取基础数据
        print("\n1. 获取基础数据...")
        df_basic = fetcher.get_stock_basic_info()
        df_daily = fetcher.get_daily_valuation(TRADE_DATE)

        print(f"  获取到 {len(df_basic)} 只股票的基础信息")
        print(f"  获取到 {len(df_daily)} 条当日估值数据")

        # 2. 数据清洗
        print("\n2. 数据清洗...")
        df_clean, quality_report = DataProcessor.clean_valuation_data(df_daily)

        print(f"  原始数据: {quality_report['original_count']} 条")
        print(f"  有效数据: {quality_report['valid_count']} 条")
        print(f"  数据有效率: {quality_report['valid_count'] / quality_report['original_count']:.1%}")

        # 3. 温度分析
        print("\n3. 温度分析...")
        analyzer = TemperatureAnalyzer(fetcher)
        results = analyzer.analyze_stocks(df_daily, df_basic, HISTORICAL_YEARS)

        if results.empty:
            print("  未发现符合条件的股票")
            return

        print(f"  分析完成，共发现 {len(results)} 只符合条件的股票")

        # 4. 导出结果
        print("\n4. 导出结果...")

        # 使用函数而非类方法
        excel_file = export_summary_report(results, quality_report)

        if excel_file:
            # 5. 显示关键结果
            print("\n" + "=" * 50)
            print("关键分析结果:")
            print("=" * 50)

            # 显示最被低估的10只股票
            if not results.empty:
                top_10 = results.sort_values('历史分位数').head(10)
                print("\n最被低估的10只股票:")
                print("-" * 100)
                for idx, row in top_10.iterrows():
                    print(f"{row['股票代码']:12} {row['股票名称']:10} "
                          f"温度:{row['温度值']:5.2f} "
                          f"分位:{row['历史分位数']:6.2%} "
                          f"估值:{row['估值水平']:8} "
                          f"行业:{row.get('行业', '')}")

            # 显示估值分布
            if '估值水平' in results.columns:
                print("\n估值水平分布:")
                print("-" * 40)
                dist = results['估值水平'].value_counts()
                for level, count in dist.items():
                    print(f"{level:10}: {count:3} 只 ({count / len(results):.1%})")

            print(f"\n详细结果已保存到: {excel_file}")
        else:
            print("导出失败，没有生成文件")

    except Exception as e:
        print(f"程序执行出错: {e}")
        import traceback
        traceback.print_exc()

    finally:
        fetcher.close()
        print("\n程序执行完成!")


if __name__ == "__main__":
    main()