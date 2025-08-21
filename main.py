#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试数据生成工具主入口
"""

import json
import os
import argparse
from typing import Dict, List

from backend.data_generator import DataGenerator
from utils.data_validator import validate_data


def load_template(template_path: str) -> Dict:
    """
    加载数据模板
    
    Args:
        template_path (str): 模板文件路径
    
    Returns:
        Dict: 模板数据
    """
    with open(template_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def save_data(data: List[Dict], format: str, output_path: str):
    """
    保存生成的数据到指定格式的文件
    
    Args:
        data (List[Dict]): 生成的数据
        format (str): 保存格式 (json, csv)
        output_path (str): 输出文件路径
    """
    if format.lower() == 'json':
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    elif format.lower() == 'csv':
        import csv
        if data:
            with open(output_path, 'w', newline='', encoding='utf-8') as f:
                writer = csv.DictWriter(f, fieldnames=data[0].keys())
                writer.writeheader()
                writer.writerows(data)
    elif format.lower() == 'excel':
        import pandas as pd
        df = pd.DataFrame(data)
        df.to_excel(output_path, index=False)
    else:
        raise ValueError(f"不支持的格式: {format}")


def main():
    """
    主函数
    """
    # 解析命令行参数
    parser = argparse.ArgumentParser(description='测试数据生成工具')
    parser.add_argument('--template', default='templates/user_info_template.json', help='模板文件路径')
    parser.add_argument('--format', default='json', choices=['json', 'csv', 'excel'], help='输出格式')
    parser.add_argument('--output', default='reports/generated_data.json', help='输出文件路径')
    parser.add_argument('--count', type=int, default=10, help='生成数据条数')
    parser.add_argument('--api-key', help='大模型API密钥')
    parser.add_argument('--api-base', help='大模型API基础URL')
    
    args = parser.parse_args()
    
    # 配置参数
    template_path = args.template
    output_format = args.format
    output_path = args.output
    num_records = args.count
    api_key = args.api_key
    api_base = args.api_base
    
    # 加载模板
    template = load_template(template_path)
    print(f"已加载模板: {template['template_name']}")
    
    # 生成数据
    generator = DataGenerator(api_key=api_key, api_base=api_base)
    generated_data = generator.generate(template, num_records)
    print(f"已生成 {len(generated_data)} 条记录")
    
    # 验证数据
    validation_result = validate_data(template, generated_data)
    if validation_result['is_valid']:
        print("数据验证通过")
    else:
        print("数据验证失败:")
        for error in validation_result['errors']:
            print(f"  - {error}")
    
    # 保存数据
    save_data(generated_data, output_format, output_path)
    print(f"数据已保存到 {output_path}")


if __name__ == "__main__":
    main()