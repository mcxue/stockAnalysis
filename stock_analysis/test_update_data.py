from src.database import Database
from src.mock_data_generator import MockDataGenerator

if __name__ == "__main__":
    # 初始化数据库
    db = Database()
    
    # 初始化模拟数据生成器
    generator = MockDataGenerator()
    
    # 测试获取最后更新日期
    symbol = 'AAPL'
    last_update_date = db.get_last_update_date(symbol)
    print(f"{symbol} 的最后更新日期: {last_update_date}")
    
    # 生成2024年的模拟数据
    start_date = '2024-01-01'
    end_date = '2024-06-30'
    
    # 生成模拟数据
    stock_data = generator.generate_stock_data(symbol, start_date, end_date)
    
    # 更新数据到数据库
    if stock_data is not None:
        print(f"\n更新 {symbol} 的数据到数据库...")
        success = db.update_stock_data(symbol, stock_data)
        if success:
            print(f"{symbol} 数据更新成功")
        else:
            print(f"{symbol} 数据更新失败")
    
    # 再次获取最后更新日期，验证更新是否成功
    last_update_date = db.get_last_update_date(symbol)
    print(f"\n{symbol} 的最后更新日期: {last_update_date}")
    
    # 关闭数据库连接
    db.close()