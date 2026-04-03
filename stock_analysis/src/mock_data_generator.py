import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class MockDataGenerator:
    def __init__(self):
        pass
    
    def generate_stock_data(self, symbol, start_date, end_date):
        """
        生成模拟的股票历史数据
        
        Args:
            symbol: 股票代码
            start_date: 开始日期，格式为'YYYY-MM-DD'
            end_date: 结束日期，格式为'YYYY-MM-DD'
            
        Returns:
            DataFrame: 包含模拟股票历史数据的DataFrame
        """
        # 生成日期范围
        date_range = pd.date_range(start=start_date, end=end_date, freq='B')
        
        # 生成随机价格数据
        np.random.seed(42)  # 设置随机种子，保证结果可重复
        base_price = np.random.uniform(100, 200)
        
        # 生成价格序列，添加一些随机波动
        price_changes = np.random.normal(0, 2, len(date_range))
        close_prices = base_price + np.cumsum(price_changes)
        
        # 生成其他价格数据
        open_prices = close_prices * np.random.uniform(0.99, 1.01, len(date_range))
        high_prices = np.maximum(open_prices, close_prices) * np.random.uniform(1.0, 1.02, len(date_range))
        low_prices = np.minimum(open_prices, close_prices) * np.random.uniform(0.98, 1.0, len(date_range))
        
        # 生成交易量
        volumes = np.random.randint(1000000, 10000000, len(date_range))
        
        # 创建DataFrame
        data = pd.DataFrame({
            'date': date_range,
            'open': open_prices,
            'high': high_prices,
            'low': low_prices,
            'close': close_prices,
            'adj_close': close_prices * np.random.uniform(0.98, 1.02, len(date_range)),
            'volume': volumes
        })
        
        print(f"生成了 {symbol} 从 {start_date} 到 {end_date} 的模拟数据，共 {len(data)} 条记录")
        return data
    
    def generate_multiple_stocks(self, symbols, start_date, end_date):
        """
        生成多个股票的模拟历史数据
        
        Args:
            symbols: 股票代码列表
            start_date: 开始日期，格式为'YYYY-MM-DD'
            end_date: 结束日期，格式为'YYYY-MM-DD'
            
        Returns:
            dict: 包含每个股票模拟数据的字典
        """
        results = {}
        
        for symbol in symbols:
            data = self.generate_stock_data(symbol, start_date, end_date)
            results[symbol] = data
        
        return results

if __name__ == "__main__":
    generator = MockDataGenerator()
    # 测试生成单个股票数据
    data = generator.generate_stock_data('AAPL', '2023-01-01', '2023-12-31')
    print(data.head())
    
    # 测试生成多个股票数据
    # symbols = ['AAPL', 'MSFT', 'GOOGL']
    # results = generator.generate_multiple_stocks(symbols, '2023-01-01', '2023-01-31')
    # for symbol, data in results.items():
    #     print(f"\n{symbol} 数据预览:")
    #     print(data.head())