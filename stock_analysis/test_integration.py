from src.database import Database
from src.mock_data_generator import MockDataGenerator
import time

if __name__ == "__main__":
    print("=== 股票数据分析系统综合测试 ===")
    
    # 1. 测试数据库连接和初始化
    print("\n1. 测试数据库连接和初始化...")
    start_time = time.time()
    db = Database()
    db_init_time = time.time() - start_time
    print(f"数据库初始化完成，耗时: {db_init_time:.2f} 秒")
    
    # 2. 测试数据存储
    print("\n2. 测试数据存储...")
    generator = MockDataGenerator()
    symbols = ['AAPL', 'MSFT', 'GOOGL']
    start_date = '2023-01-01'
    end_date = '2023-12-31'
    
    total_store_time = 0
    for symbol in symbols:
        # 生成模拟数据
        stock_data = generator.generate_stock_data(symbol, start_date, end_date)
        
        # 存储数据到数据库
        if stock_data is not None:
            start_time = time.time()
            success = db.store_stock_data(symbol, stock_data)
            store_time = time.time() - start_time
            total_store_time += store_time
            if success:
                print(f"{symbol} 数据存储成功，耗时: {store_time:.2f} 秒")
            else:
                print(f"{symbol} 数据存储失败")
    
    print(f"总存储时间: {total_store_time:.2f} 秒")
    
    # 3. 测试数据更新
    print("\n3. 测试数据更新...")
    update_start_date = '2024-01-01'
    update_end_date = '2024-06-30'
    
    total_update_time = 0
    for symbol in symbols:
        # 生成2024年的模拟数据
        stock_data = generator.generate_stock_data(symbol, update_start_date, update_end_date)
        
        # 更新数据到数据库
        if stock_data is not None:
            start_time = time.time()
            success = db.update_stock_data(symbol, stock_data)
            update_time = time.time() - start_time
            total_update_time += update_time
            if success:
                print(f"{symbol} 数据更新成功，耗时: {update_time:.2f} 秒")
            else:
                print(f"{symbol} 数据更新失败")
    
    print(f"总更新时间: {total_update_time:.2f} 秒")
    
    # 4. 测试数据查询
    print("\n4. 测试数据查询...")
    
    total_query_time = 0
    for symbol in symbols:
        # 查询全部数据
        start_time = time.time()
        df = db.query_stock_data(symbol)
        query_time = time.time() - start_time
        total_query_time += query_time
        if df is not None:
            print(f"{symbol} 数据查询成功，{len(df)} 条记录，耗时: {query_time:.2f} 秒")
        else:
            print(f"{symbol} 数据查询失败")
    
    print(f"总查询时间: {total_query_time:.2f} 秒")
    
    # 5. 测试数据导出
    print("\n5. 测试数据导出...")
    
    total_export_time = 0
    for symbol in symbols:
        # 导出为CSV格式
        start_time = time.time()
        success = db.export_stock_data(symbol, '2023-01-01', '2023-12-31', 'csv')
        export_time = time.time() - start_time
        total_export_time += export_time
        if success:
            print(f"{symbol} CSV导出成功，耗时: {export_time:.2f} 秒")
        else:
            print(f"{symbol} CSV导出失败")
    
    print(f"总导出时间: {total_export_time:.2f} 秒")
    
    # 6. 测试性能
    print("\n6. 测试性能...")
    print(f"系统总耗时: {db_init_time + total_store_time + total_update_time + total_query_time + total_export_time:.2f} 秒")
    print("性能测试完成")
    
    # 关闭数据库连接
    db.close()
    print("\n=== 测试完成 ===")