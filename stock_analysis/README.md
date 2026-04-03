# 股票数据分析系统

## 系统概述

股票数据分析系统是一个专业的股票数据管理工具，用于下载、存储、更新、查询和导出股票历史数据。系统使用Python语言开发，SQLite作为数据库，支持从Yahoo Finance获取数据，并提供模拟数据生成功能用于测试。

## 系统功能

- **数据下载**: 从Yahoo Finance下载股票历史数据
- **数据存储**: 将股票数据存储到SQLite数据库中
- **数据更新**: 定期更新股票数据，保持数据的时效性
- **数据查询**: 查询指定时间范围内的股票数据
- **数据导出**: 导出数据为CSV或Excel格式
- **模拟数据**: 生成模拟股票数据用于测试

## 系统架构

```
stock_analysis/
├── src/                # 源代码目录
│   ├── database.py     # 数据库操作模块
│   ├── data_downloader.py  # 数据下载模块
│   └── mock_data_generator.py  # 模拟数据生成模块
├── data/               # 数据目录
│   ├── stock_data.db   # SQLite数据库文件
│   └── exports/        # 导出数据目录
├── tests/              # 测试目录
├── docs/               # 文档目录
├── requirements.txt    # 依赖库文件
├── test_store_data.py  # 存储数据测试脚本
├── test_update_data.py # 更新数据测试脚本
├── test_query_export.py # 查询导出测试脚本
└── test_integration.py # 综合测试脚本
```

## 安装说明

### 1. 克隆仓库

```bash
git clone <repository-url>
cd stock_analysis
```

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 安装额外依赖（用于Excel导出）

```bash
pip install openpyxl
```

## 使用方法

### 1. 初始化数据库

```python
from src.database import Database

# 初始化数据库
db = Database()
```

### 2. 下载股票数据

```python
from src.data_downloader import DataDownloader

# 初始化数据下载器
downloader = DataDownloader()

# 下载股票数据
stock_data = downloader.download_stock_data('AAPL', '2023-01-01', '2023-12-31')
```

### 3. 存储数据到数据库

```python
# 存储数据到数据库
db.store_stock_data('AAPL', stock_data)
```

### 4. 更新股票数据

```python
# 下载新数据
new_data = downloader.download_stock_data('AAPL', '2024-01-01', '2024-06-30')

# 更新数据到数据库
db.update_stock_data('AAPL', new_data)
```

### 5. 查询股票数据

```python
# 查询全部数据
df_all = db.query_stock_data('AAPL')

# 查询特定时间范围的数据
df_2023 = db.query_stock_data('AAPL', '2023-01-01', '2023-12-31')
```

### 6. 导出股票数据

```python
# 导出为CSV格式
db.export_stock_data('AAPL', '2023-01-01', '2023-12-31', 'csv')

# 导出为Excel格式
db.export_stock_data('AAPL', '2023-01-01', '2023-12-31', 'excel')
```

### 7. 使用模拟数据

```python
from src.mock_data_generator import MockDataGenerator

# 初始化模拟数据生成器
generator = MockDataGenerator()

# 生成模拟数据
mock_data = generator.generate_stock_data('AAPL', '2023-01-01', '2023-12-31')

# 存储模拟数据
db.store_stock_data('AAPL', mock_data)
```

## 数据库结构

### stocks表
- `id`: 股票ID (主键)
- `symbol`: 股票代码 (唯一)
- `name`: 股票名称
- `market`: 市场
- `sector`: 行业
- `industry`: 产业
- `created_at`: 创建时间

### stock_prices表
- `id`: 价格ID (主键)
- `stock_id`: 股票ID (外键)
- `date`: 日期
- `open`: 开盘价
- `high`: 最高价
- `low`: 最低价
- `close`: 收盘价
- `adj_close`: 调整后收盘价
- `volume`: 交易量

## 性能优化

- 使用批量插入减少数据库操作次数
- 使用参数化查询避免SQL注入
- 使用ON CONFLICT避免重复数据
- 添加索引提高查询速度

## 注意事项

- Yahoo Finance API有访问限制，建议添加适当的延迟和重试机制
- 首次下载大量数据可能需要较长时间
- 数据库文件会随着数据量的增加而增大，建议定期备份

## 示例脚本

系统提供了以下测试脚本：

- `test_store_data.py`: 测试数据存储功能
- `test_update_data.py`: 测试数据更新功能
- `test_query_export.py`: 测试数据查询和导出功能
- `test_integration.py`: 综合测试所有功能

## 后续扩展

- 支持更多数据源
- 添加数据可视化功能
- 实现实时数据推送
- 增加技术指标计算
- 支持多市场股票数据

## 许可证

MIT License

## 联系方式

如有问题或建议，请联系项目维护者。