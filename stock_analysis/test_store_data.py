from src.database import Database
from src.mock_data_generator import MockDataGenerator

if __name__ == "__main__":
    # 初始化数据库
    db = Database()
    
    # 初始化模拟数据生成器
    generator = MockDataGenerator()
    
    # 生成模拟数据
    symbols = ['AAPL', 'MSFT', 'GOOGL']
    start_date = '2023-01-01'
    end_date = '2023-12-31'
    
    for symbol in symbols:
        # 生成模拟数据
        stock_data = generator.generate_stock_data(symbol, start_date, end_date)
        
        # 存储数据到数据库
        if stock_data is not None:
            print(f"\n存储 {symbol} 的数据到数据库...")
            success = db.store_stock_data(symbol, stock_data)
            if success:
                print(f"{symbol} 数据存储成功")
            else:
                print(f"{symbol} 数据存储失败")
    
    # 关闭数据库连接
    db.close()