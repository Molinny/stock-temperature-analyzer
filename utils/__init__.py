# utils/__init__.py
"""
工具函数模块
"""

def validate_date(date_str):
    """验证日期格式是否为YYYY-MM-DD"""
    from datetime import datetime
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False

__all__ = ["validate_date"]