# 电商零售数据清洗项目

## 项目简介

使用 Python 和 pandas 对 UCI Online Retail II 数据集进行数据清洗，输出高质量清洗数据及统计报告。

## 完成内容

- 读取 CSV 数据文件（支持 latin1 编码）
- 删除完全重复的记录
- 过滤 Customer ID 为空的记录
- 筛选 Quantity > 0 且 Price > 0 的有效交易
- 标准化 InvoiceDate 日期格式
- 导出清洗后的 CSV 文件
- 生成 JSON 和 TXT 格式的统计报告
- 添加多路径自动查找和异常处理

## 数据清洗结果

| 指标 | 数量 |
|------|------|
| 原始数据 | 525,461 条 |
| 清洗后保留 | 402,000 条 |
| 删除记录 | 123,461 条 |
| 保留率 | 76.50% |

## 运行方式

### 1. 创建虚拟环境

```bash
python -m venv .venv
激活虚拟环境：

Windows: .venv\Scripts\activate

Linux/Mac: source .venv/bin/activate

2. 安装依赖
bash
pip install -r requirements.txt
3. 准备数据文件
将 online_retail_II.csv 放入 scripts/data/ 目录

4. 运行程序
bash
python main.py
输出文件
程序运行后会在 output/ 目录生成：

文件	说明
cleaned_online_retail.csv	清洗后的数据
cleaning_report.json	JSON 格式统计报告
cleaning_report.txt	TXT 格式统计报告
项目结构
text
.
├── main.py              # 主程序
├── requirements.txt     # 依赖包
├── scripts/
│   └── data/           # 原始数据目录
├── output/             # 输出目录
└── README.md           # 项目说明
实现思路
使用 latin1 编码读取 CSV，避免乱码

先去重后过滤，提高处理效率

删除 Customer ID 为空、Quantity ≤ 0、Price ≤ 0 的无效数据

统一 InvoiceDate 为 datetime 格式

导出清洗结果并生成统计报告