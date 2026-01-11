# 📈 股票估值温度分析系统

[![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)

一个基于Tushare的股票估值分析工具，通过计算PE/PB综合温度值，筛选低估股票并分析其历史估值分位数。

## ✨ 项目亮点

- **综合估值指标**：创新性地将PE和PB结合为"温度值"指标
- **历史分位数分析**：计算当前估值在10年历史中的位置
- **完整数据管道**：从数据采集、清洗、分析到报告输出的全流程
- **专业输出**：自动生成包含多工作表的Excel分析报告

## 📊 核心指标说明

### 温度值 (Temperature)
温度值 = (PE + PB) / 2
- **PE (市盈率)**：股价/每股收益，反映盈利估值
- **PB (市净率)**：股价/每股净资产，反映资产估值
- **温度值<5**：筛选双低估值的股票

### 历史分位数 (Historical Percentile)
计算当前温度值在过去10年所有交易日中的位置：
- **<10%**：极度低估（历史底部10%区间）
- **10%-30%**：低估
- **30%-70%**：合理估值
- **>70%**：高估

## 🚀 快速开始

### 1. 环境准备
```bash
# 克隆项目
git clone https://github.com/你的用户名/stock-temperature-analyzer.git
cd stock-temperature-analyzer

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置Tushare Token
```
访问 Tushare Pro 注册账号

获取你的API Token

复制配置文件：
cp config.example.py config.py
编辑 config.py，填入你的Token：

TUSHARE_TOKEN = "你的Token"
```
### 3. 运行分析
```
bash
#基本运行（使用默认配置）
python main.py

#自定义参数运行
python main.py --date 2024-12-31 --threshold 6.0 --years 5

#参数说明：
 --date      分析日期，默认最新交易日
 --threshold 温度阈值，默认5.0
 --years     历史分析年数，默认10
 --no-excel  不导出Excel文件
 --output    输出目录，默认./output
```
### 📁 项目结构
```
text
stock-temperature-analyzer/
├── core/               # 核心模块
│   ├── data_fetcher.py    # 数据获取
│   ├── data_processor.py  # 数据清洗
│   ├── analyzer.py        # 分析逻辑
│   └── exporter.py        # 数据导出
├── config.py           # 配置文件（需自行创建）
├── config.example.py   # 配置文件示例
├── main.py            # 程序入口
├── requirements.txt    # 依赖包
└── README.md          # 说明文档
```
### 📊 输出示例
```
Excel报告包含：
详细分析结果：所有低温股票列表
汇总统计：关键指标汇总
估值分布：各估值水平股票数量
行业分布：各行业股票统计
```
### 控制台输出
```
==================================================
股票估值温度分析系统
分析日期: 2024-12-31
==================================================

1. 获取基础数据...
  获取到 4873 只股票的基础信息
  获取到 4873 条当日估值数据

2. 数据清洗...
  原始数据: 4873 条
  有效数据: 4721 条
  数据有效率: 96.9%

3. 温度分析...
  发现 42 只温度低于5.0的股票
  分析完成，共发现 38 只符合条件的股票

4. 导出结果...
  数据已成功导出到 股票温度分析报告_2024-12-31.xlsx
  ```

### 🛠️ 技术栈
```
数据获取：Tushare Pro - 金融数据接口

数据处理：Pandas, NumPy - 数据清洗与分析

数据导出：OpenPyXL - Excel文件操作

开发语言：Python 3.7+
```
### 🔧 自定义分析
```
修改筛选条件
编辑 config.py：

# 调整温度阈值
TEMPERATURE_THRESHOLD = 6.0  # 放宽筛选条件

# 调整历史分析周期
HISTORICAL_YEARS = 5         # 分析最近5年数据

```
### 添加新的分析维度
```
在 core/analyzer.py 中添加新的分析函数：

def analyze_by_industry(self, results_df):
    """按行业进行深入分析"""
    industry_analysis = results_df.groupby('行业').agg({
        '股票代码': 'count',
        '温度值': ['mean', 'min', 'max'],
        '历史分位数': 'mean'
    }).round(3)
    return industry_analysis
```
### 📈 应用场景
```
价值投资研究:
寻找被市场低估的股票
判断个股历史估值位置
构建低估股票投资组合

数据治理实践:
完整的数据处理管道示例
数据质量监控与清洗
自动化报告生成

量化分析学习:
金融指标计算与应用
历史数据分析方法
Python金融数据分析实战
```
### 🤝 贡献指南
```
欢迎提交Issue和Pull Request！

Fork 本仓库

创建功能分支 (git checkout -b feature/AmazingFeature)

提交更改 (git commit -m 'Add some AmazingFeature')

推送到分支 (git push origin feature/AmazingFeature)

开启一个Pull Request
```

### 📄 许可证
本项目基于 MIT 许可证 - 查看 LICENSE 文件了解详情

### ⚠️ 免责声明
```
本项目仅供学习和研究使用，不构成投资建议。股市有风险，投资需谨慎。
```

### 🙏 致谢
```
感谢 Tushare 提供优质的金融数据接口

感谢所有开源项目的贡献者
```
如果你觉得这个项目有帮助，请给个⭐️ Star 支持！