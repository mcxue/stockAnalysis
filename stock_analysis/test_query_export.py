from src.database import Database

if __name__ == "__main__":
    # 初始化数据库
    db = Database()
    
    # 测试查询功能
    symbol = 'AAPL'
    print(f"\n测试查询 {symbol} 的数据...")
    
    # 查询全部数据
    df_all = db.query_stock_data(symbol)
    if df_all is not None:
        print(f"全部数据: {len(df_all)} 条记录")
        print(df_all.head())
    
    # 查询特定时间范围的数据
    print(f"\n测试查询 {symbol} 2023年的数据...")
    df_2023 = db.query_stock_data(symbol, '2023-01-01', '2023-12-31')
    if df_2023 is not None:
        print(f"2023年数据: {len(df_2023)} 条记录")
        print(df_2023.head())
    
    # 测试导出功能
    print(f"\n测试导出 {symbol} 的数据...")
    
    # 导出为CSV格式
    success_csv = db.export_stock_data(symbol, '2023-01-01', '2023-12-31', 'csv')
    if success_csv:
        print("CSV格式导出成功")
    
    # 导出为Excel格式
    success_excel = db.export_stock_data(symbol, '2023-01-01', '2023-12-31', 'excel')
    if success_excel:
        print("Excel格式导出成功")
    
    # 关闭数据库连接
    db.close()