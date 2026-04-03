import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
import time
import random

class DataDownloader:
    def __init__(self):
        pass
    
    def download_stock_data(self, symbol, start_date=None, end_date=None, max_retries=3):
        """
        下载股票历史数据
        
        Args:
            symbol: 股票代码
            start_date: 开始日期，格式为'YYYY-MM-DD'
            end_date: 结束日期，格式为'YYYY-MM-DD'
            max_retries: 最大重试次数
            
        Returns:
            DataFrame: 包含股票历史数据的DataFrame
        """
        # 如果没有指定日期，默认下载最近一年的数据
        if not start_date:
            end_date = end_date or datetime.now().strftime('%Y-%m-%d')
            start_date = (datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d')
        
        for attempt in range(max_retries):
            try:
                print(f"正在下载 {symbol} 从 {start_date} 到 {end_date} 的数据... (尝试 {attempt + 1}/{max_retries})")
                
                # 添加随机延迟，避免API限制
                time.sleep(random.uniform(1, 3))
                
                # 使用yfinance下载数据
                stock_data = yf.download(symbol, start=start_date, end=end_date)
                
                if stock_data.empty:
                    print(f"未找到 {symbol} 的数据")
                    return None
                
                # 重置索引，将日期列作为普通列
                stock_data.reset_index(inplace=True)
                
                # 重命名列名以符合数据库结构
                stock_data.rename(columns={
                    'Date': 'date',
                    'Open': 'open',
                    'High': 'high',
                    'Low': 'low',
                    'Close': 'close',
                    'Adj Close': 'adj_close',
                    'Volume': 'volume'
                }, inplace=True)
                
                print(f"成功下载 {symbol} 的数据，共 {len(stock_data)} 条记录")
                return stock_data
                
            except Exception as e:
                print(f"下载数据时出错: {e}")
                if attempt < max_retries - 1:
                    print(f"等待 {attempt + 1} 秒后重试...")
                    time.sleep(attempt + 1)
                else:
                    print(f"已达到最大重试次数，下载失败")
                    return None
    
    def download_multiple_stocks(self, symbols, start_date=None, end_date=None):
        """
        下载多个股票的历史数据
        
        Args:
            symbols: 股票代码列表
            start_date: 开始日期，格式为'YYYY-MM-DD'
            end_date: 结束日期，格式为'YYYY-MM-DD'
            
        Returns:
            dict: 包含每个股票数据的字典
        """
        results = {}
        
        for symbol in symbols:
            data = self.download_stock_data(symbol, start_date, end_date)
            if data is not None:
                results[symbol] = data
            # 在下载下一个股票前添加延迟
            time.sleep(random.uniform(2, 4))
        
        return results

if __name__ == "__main__":
    downloader = DataDownloader()
    # 测试下载单个股票数据
    data = downloader.download_stock_data('AAPL', '2023-01-01', '2023-12-31')
    if data is not None:
        print(data.head())
    
    # 测试下载多个股票数据
    # symbols = ['AAPL', 'MSFT', 'GOOGL']
    # results = downloader.download_multiple_stocks(symbols, '2023-01-01', '2023-01-31')
    # for symbol, data in results.items():
    #     print(f"\n{symbol} 数据预览:")
    #     print(data.head())