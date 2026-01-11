def analyze_by_industry(self, results_df):
    """按行业进行深入分析"""
    industry_analysis = results_df.groupby('行业').agg({
        '股票代码': 'count',
        '温度值': ['mean', 'min', 'max'],
        '历史分位数': 'mean'
    }).round(3)
    return industry_analysis