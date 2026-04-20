# 请在这里完成你的数据清洗程序。
# 你需要：
# 1. 读取 data/ 目录中的原始数据文件
# 2. 删除重复记录
# 3. 删除 Customer ID 为空的记录
# 4. 删除 Quantity <= 0 的记录
# 5. 删除 Price <= 0 的记录
# 6. 把 InvoiceDate 转成日期时间格式
# 7. 导出清洗后的结果到 output/ 目录
# 8. 输出基础清洗统计信息
"""
数据清洗程序
清洗在线零售数据，删除无效记录并导出清洗后的结果
"""

import pandas as pd
import json
from pathlib import Path
from datetime import datetime


def clean_retail_data(input_file, output_dir):
    """
    清洗零售数据
    
    参数:
    - input_file: 原始数据文件路径
    - output_dir: 输出目录路径
    
    返回:
    - 清洗后的DataFrame
    """
    print(f"开始读取数据文件: {input_file}")
    
    # 1. 读取原始数据文件
    try:
        df = pd.read_csv(input_file, encoding='latin1', low_memory=False)
    except Exception as e:
        print(f"读取文件失败: {e}")
        return None
    
    # 处理列名：去除前后空格
    df.columns = df.columns.str.strip()
    
    # 检查必要的列是否存在
    required_columns = ['Customer ID', 'Quantity', 'Price', 'InvoiceDate']
    for col in required_columns:
        if col not in df.columns:
            print(f"错误: 缺少必要的列 '{col}'")
            print(f"现有列: {list(df.columns)}")
            return None
    
    # 记录原始数据统计信息
    original_count = len(df)
    stats = {
        "清洗时间": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "原始记录数": original_count,
        "操作记录": []
    }
    
    # 2. 删除重复记录
    before_dedup = len(df)
    df = df.drop_duplicates()
    after_dedup = len(df)
    stats["操作记录"].append({
        "操作": "删除重复记录",
        "删除记录数": before_dedup - after_dedup,
        "剩余记录数": after_dedup
    })
    print(f"  删除重复记录: {before_dedup - after_dedup} 条")
    
    # 3. 删除 Customer ID 为空的记录
    before_customer = len(df)
    df = df.dropna(subset=['Customer ID'])
    after_customer = len(df)
    stats["操作记录"].append({
        "操作": "删除Customer ID为空的记录",
        "删除记录数": before_customer - after_customer,
        "剩余记录数": after_customer
    })
    print(f"  删除Customer ID为空的记录: {before_customer - after_customer} 条")
    
    # 4. 删除 Quantity <= 0 的记录
    before_qty = len(df)
    df = df[df['Quantity'] > 0]
    after_qty = len(df)
    stats["操作记录"].append({
        "操作": "删除Quantity <= 0的记录",
        "删除记录数": before_qty - after_qty,
        "剩余记录数": after_qty
    })
    print(f"  删除Quantity <= 0的记录: {before_qty - after_qty} 条")
    
    # 5. 删除 Price <= 0 的记录
    before_price = len(df)
    df = df[df['Price'] > 0]
    after_price = len(df)
    stats["操作记录"].append({
        "操作": "删除Price <= 0的记录",
        "删除记录数": before_price - after_price,
        "剩余记录数": after_price
    })
    print(f"  删除Price <= 0的记录: {before_price - after_price} 条")
    
    # 6. 把 InvoiceDate 转成日期时间格式
    before_date = len(df)
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'], errors='coerce')
    df = df.dropna(subset=['InvoiceDate'])
    after_date = len(df)
    if before_date != after_date:
        stats["操作记录"].append({
            "操作": "删除日期格式无效的记录",
            "删除记录数": before_date - after_date,
            "剩余记录数": after_date
        })
        print(f"  删除日期格式无效的记录: {before_date - after_date} 条")
    
    # 添加最终统计
    final_count = len(df)
    stats["最终记录数"] = final_count
    stats["总删除记录数"] = original_count - final_count
    stats["保留率"] = f"{(final_count / original_count * 100):.2f}%" if original_count > 0 else "0%"
    
    print(f"\n清洗完成!")
    print(f"原始记录数: {original_count}")
    print(f"清洗后记录数: {final_count}")
    print(f"删除总记录数: {original_count - final_count}")
    print(f"保留率: {stats['保留率']}")
    
    # 7. 导出清洗后的结果
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 导出为CSV
    output_csv = output_dir / "cleaned_retail.csv"
    df.to_csv(output_csv, index=False, encoding='utf-8')
    print(f"\n清洗后数据已导出到: {output_csv}")
    
    # 导出统计信息为JSON
    output_json = output_dir / "summary.json"
    with open(output_json, 'w', encoding='utf-8') as f:
        json.dump(stats, f, ensure_ascii=False, indent=2)
    print(f"统计信息已导出到: {output_json}")
    
    # 8. 输出基础清洗统计信息到文本文件（修复版）
    output_txt = output_dir / "summary.txt"
    with open(output_txt, 'w', encoding='utf-8') as f:
        f.write("=" * 60 + "\n")
        f.write("数据清洗统计报告\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"清洗时间: {stats['清洗时间']}\n")
        f.write(f"原始数据文件: {input_file.name}\n")
        f.write(f"文件路径: {input_file}\n\n")
        f.write("-" * 60 + "\n")
        f.write("清洗过程统计:\n")
        f.write("-" * 60 + "\n")
        
        for record in stats["操作记录"]:
            f.write(f"\n{record['操作']}:\n")
            f.write(f"  - 删除记录数: {record['删除记录数']:,}\n")
            f.write(f"  - 剩余记录数: {record['剩余记录数']:,}\n")
        
        f.write("\n" + "=" * 60 + "\n")
        f.write("最终统计:\n")
        f.write("=" * 60 + "\n")
        f.write(f"原始记录总数: {stats['原始记录数']:,}\n")
        f.write(f"清洗后记录数: {stats['最终记录数']:,}\n")
        f.write(f"总删除记录数: {stats['总删除记录数']:,}\n")
        f.write(f"数据保留率: {stats['保留率']}\n")
        
        # 添加数据质量检查（修复：确保只统计清洗后的有效数据）
        if final_count > 0:
            f.write("\n" + "-" * 60 + "\n")
            f.write("清洗后数据质量检查:\n")
            f.write("-" * 60 + "\n")
            f.write(f"Customer ID空值数: {df['Customer ID'].isna().sum():,}\n")
            
            # 修复：确认 Quantity 和 Price 的最小值 > 0
            qty_min = df['Quantity'].min()
            price_min = df['Price'].min()
            
            f.write(f"Quantity最小值: {qty_min:,.0f}\n")
            f.write(f"Quantity最大值: {df['Quantity'].max():,.0f}\n")
            f.write(f"Price最小值: {price_min:.4f}\n")
            f.write(f"Price最大值: {df['Price'].max():.2f}\n")
            
            # 添加验证说明
            if qty_min > 0:
                f.write(f"✓ Quantity验证通过（最小值 {qty_min:.0f} > 0）\n")
            else:
                f.write(f"⚠ Quantity警告（存在 ≤ 0 的值）\n")
            
            if price_min > 0:
                f.write(f"✓ Price验证通过（最小值 {price_min:.4f} > 0）\n")
            else:
                f.write(f"⚠ Price警告（存在 ≤ 0 的值）\n")
            
            f.write(f"日期范围: {df['InvoiceDate'].min()} 至 {df['InvoiceDate'].max()}\n")
    
    print(f"文本报告已导出到: {output_txt}")
    
    return df


def main():
    """主函数"""
    possible_paths = [
        Path("scripts/data"),
        Path("data"),
        Path(".")
    ]
    
    csv_files = []
    data_dir = None
    
    print("正在查找CSV数据文件...")
    for path in possible_paths:
        if path.exists():
            files = list(path.glob("*.csv"))
            if files:
                csv_files = files
                data_dir = path
                print(f"在 {path}/ 找到 {len(files)} 个CSV文件")
                break
    
    if not csv_files:
        print("\n错误: 未找到CSV文件")
        print("请确保将数据文件放在以下任一目录：")
        print("  - scripts/data/")
        print("  - data/")
        print("  - 当前目录")
        return
    
    output_dir = Path("output")
    
    if len(csv_files) > 1:
        print(f"\n找到多个CSV文件:")
        for i, file in enumerate(csv_files, 1):
            print(f"  {i}. {file.name}")
        print(f"\n将使用第一个文件: {csv_files[0].name}")
    
    input_file = csv_files[0]
    print(f"\n开始处理: {input_file.name}")
    print("-" * 60)
    
    try:
        cleaned_df = clean_retail_data(input_file, output_dir)
        
        if cleaned_df is not None and len(cleaned_df) > 0:
            print("\n" + "=" * 60)
            print("清洗后数据预览（前5行）:")
            print("=" * 60)
            pd.set_option('display.max_columns', None)
            pd.set_option('display.width', None)
            print(cleaned_df.head())
            
            print("\n数据信息:")
            print(cleaned_df.info())
            
            # 添加验证输出
            print("\n" + "=" * 60)
            print("数据质量验证:")
            print("=" * 60)
            print(f"Quantity最小值: {cleaned_df['Quantity'].min():.0f}")
            print(f"Price最小值: {cleaned_df['Price'].min():.4f}")
            
            if cleaned_df['Quantity'].min() > 0:
                print("✓ Quantity验证通过（全部 > 0）")
            else:
                print("✗ Quantity验证失败（存在 ≤ 0 的值）")
            
            if cleaned_df['Price'].min() > 0:
                print("✓ Price验证通过（全部 > 0）")
            else:
                print("✗ Price验证失败（存在 ≤ 0 的值）")
            
            print("\n✅ 数据清洗完成！")
        else:
            print("\n❌ 数据清洗失败或结果为空")
        
    except Exception as e:
        print(f"\n❌ 处理数据时出错: {e}")
        import traceback
        traceback.print_exc()
        return


if __name__ == "__main__":
    main()