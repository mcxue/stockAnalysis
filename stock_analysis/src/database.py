import sqlite3
import os

class Database:
    def __init__(self, db_path="data/stock_data.db"):
        # 确保数据目录存在
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        self.db_path = db_path
        self.conn = None
        self.cursor = None
        self.connect()
        self.create_tables()
    
    def connect(self):
        """连接到SQLite数据库"""
        try:
            self.conn = sqlite3.connect(self.db_path)
            self.cursor = self.conn.cursor()
            print(f"成功连接到数据库: {self.db_path}")
        except sqlite3.Error as e:
            print(f"数据库连接错误: {e}")
    
    def create_tables(self):
        """创建数据库表"""
        # 创建股票基本信息表
        create_stocks_table = """
        CREATE TABLE IF NOT EXISTS stocks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            symbol TEXT UNIQUE NOT NULL,
            name TEXT,
            market TEXT,
            sector TEXT,
            industry TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        
        # 创建股票历史数据表
        create_stock_prices_table = """
        CREATE TABLE IF NOT EXISTS stock_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            stock_id INTEGER,
            date TEXT NOT NULL,
            open REAL,
            high REAL,
            low REAL,
            close REAL,
            adj_close REAL,
            volume INTEGER,
            FOREIGN KEY (stock_id) REFERENCES stocks (id),
            UNIQUE(stock_id, date)
        );
        """
        
        try:
            self.cursor.execute(create_stocks_table)
            self.cursor.execute(create_stock_prices_table)
            self.conn.commit()
            print("成功创建数据库表")
        except sqlite3.Error as e:
            print(f"创建表错误: {e}")
            self.conn.rollback()
    
    def close(self):
        """关闭数据库连接"""
        if self.conn:
            self.conn.close()
            print("数据库连接已关闭")
    
    def get_stock_id(self, symbol):
        """
        获取股票ID，如果不存在则插入
        
        Args:
            symbol: 股票代码
            
        Returns:
            int: 股票ID
        """
        try:
            # 尝试查询股票ID
            self.cursor.execute("SELECT id FROM stocks WHERE symbol = ?", (symbol,))
            result = self.cursor.fetchone()
            
            if result:
                return result[0]
            else:
                # 插入新股票
                self.cursor.execute(
                    "INSERT INTO stocks (symbol, name) VALUES (?, ?)",
                    (symbol, symbol)  # 暂时使用股票代码作为名称
                )
                self.conn.commit()
                return self.cursor.lastrowid
        except sqlite3.Error as e:
            print(f"获取股票ID时出错: {e}")
            self.conn.rollback()
            return None
    
    def store_stock_data(self, symbol, stock_data):
        """
        存储股票历史数据到数据库
        
        Args:
            symbol: 股票代码
            stock_data: 包含股票历史数据的DataFrame
            
        Returns:
            bool: 存储是否成功
        """
        try:
            # 获取股票ID
            stock_id = self.get_stock_id(symbol)
            if stock_id is None:
                return False
            
            # 批量插入数据
            inserted = 0
            skipped = 0
            
            for _, row in stock_data.iterrows():
                try:
                    # 插入数据，使用ON CONFLICT避免重复
                    self.cursor.execute(
                        """
                        INSERT INTO stock_prices 
                        (stock_id, date, open, high, low, close, adj_close, volume)
                        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                        ON CONFLICT(stock_id, date) DO NOTHING
                        """,
                        (
                            stock_id,
                            row['date'].strftime('%Y-%m-%d'),
                            row['open'],
                            row['high'],
                            row['low'],
                            row['close'],
                            row['adj_close'],
                            row['volume']
                        )
                    )
                    inserted += 1
                except sqlite3.IntegrityError:
                    skipped += 1
                except Exception as e:
                    print(f"插入数据时出错: {e}")
                    skipped += 1
            
            self.conn.commit()
            print(f"成功存储 {inserted} 条记录，跳过 {skipped} 条重复记录")
            return True
            
        except Exception as e:
            print(f"存储数据时出错: {e}")
            self.conn.rollback()
            return False
    
    def get_last_update_date(self, symbol):
        """
        获取股票的最后更新日期
        
        Args:
            symbol: 股票代码
            
        Returns:
            str: 最后更新日期，格式为'YYYY-MM-DD'
        """
        try:
            # 获取股票ID
            stock_id = self.get_stock_id(symbol)
            if stock_id is None:
                return None
            
            # 查询最后更新日期
            self.cursor.execute(
                "SELECT MAX(date) FROM stock_prices WHERE stock_id = ?",
                (stock_id,)
            )
            result = self.cursor.fetchone()
            
            if result and result[0]:
                return result[0]
            else:
                return None
                
        except Exception as e:
            print(f"获取最后更新日期时出错: {e}")
            return None
    
    def update_stock_data(self, symbol, stock_data):
        """
        更新股票历史数据
        
        Args:
            symbol: 股票代码
            stock_data: 包含股票历史数据的DataFrame
            
        Returns:
            bool: 更新是否成功
        """
        # 调用store_stock_data方法，利用ON CONFLICT避免重复
        # 这样就只会插入新数据，不会覆盖已有数据
        return self.store_stock_data(symbol, stock_data)
    
    def query_stock_data(self, symbol, start_date=None, end_date=None):
        """
        查询股票历史数据
        
        Args:
            symbol: 股票代码
            start_date: 开始日期，格式为'YYYY-MM-DD'
            end_date: 结束日期，格式为'YYYY-MM-DD'
            
        Returns:
            DataFrame: 包含查询结果的DataFrame
        """
        try:
            # 获取股票ID
            stock_id = self.get_stock_id(symbol)
            if stock_id is None:
                return None
            
            # 构建查询语句
            query = """
            SELECT date, open, high, low, close, adj_close, volume 
            FROM stock_prices 
            WHERE stock_id = ?
            """
            params = [stock_id]
            
            # 添加日期过滤条件
            if start_date:
                query += " AND date >= ?"
                params.append(start_date)
            if end_date:
                query += " AND date <= ?"
                params.append(end_date)
            
            # 添加排序
            query += " ORDER BY date"
            
            # 执行查询
            self.cursor.execute(query, params)
            results = self.cursor.fetchall()
            
            if not results:
                print(f"未找到 {symbol} 的数据")
                return None
            
            # 转换为DataFrame
            import pandas as pd
            columns = ['date', 'open', 'high', 'low', 'close', 'adj_close', 'volume']
            df = pd.DataFrame(results, columns=columns)
            
            # 转换日期列
            df['date'] = pd.to_datetime(df['date'])
            
            print(f"查询到 {symbol} 的 {len(df)} 条记录")
            return df
            
        except Exception as e:
            print(f"查询数据时出错: {e}")
            return None
    
    def export_stock_data(self, symbol, start_date=None, end_date=None, output_format='csv', output_path=None):
        """
        导出股票历史数据
        
        Args:
            symbol: 股票代码
            start_date: 开始日期，格式为'YYYY-MM-DD'
            end_date: 结束日期，格式为'YYYY-MM-DD'
            output_format: 输出格式，支持'csv'和'excel'
            output_path: 输出文件路径
            
        Returns:
            bool: 导出是否成功
        """
        try:
            # 查询数据
            df = self.query_stock_data(symbol, start_date, end_date)
            if df is None:
                return False
            
            # 生成输出路径
            if not output_path:
                import os
                output_dir = 'data/exports'
                os.makedirs(output_dir, exist_ok=True)
                output_path = os.path.join(output_dir, f"{symbol}_{start_date or 'all'}_{end_date or 'all'}.{output_format}")
            
            # 导出数据
            if output_format == 'csv':
                df.to_csv(output_path, index=False)
            elif output_format == 'excel':
                # 确保文件扩展名为.xlsx
                if not output_path.endswith('.xlsx'):
                    output_path = output_path.rsplit('.', 1)[0] + '.xlsx'
                df.to_excel(output_path, index=False)
            else:
                print(f"不支持的输出格式: {output_format}")
                return False
            
            print(f"成功导出 {symbol} 的数据到 {output_path}")
            return True
            
        except Exception as e:
            print(f"导出数据时出错: {e}")
            return False

if __name__ == "__main__":
    db = Database()
    db.close()