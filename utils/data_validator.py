#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
数据验证工具模块
提供用于验证生成测试数据质量的函数
"""

import json
from datetime import datetime
from typing import Any, Dict, List


def validate_data(template: Dict[str, Any], data: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    根据模板验证生成的数据
    
    Args:
        template (Dict[str, Any]): 数据模板
        data (List[Dict[str, Any]]): 生成的数据列表
    
    Returns:
        Dict[str, Any]: 验证结果，包括是否通过验证和错误信息
    """
    errors = []
    
    # 验证每个数据项
    for i, item in enumerate(data):
        for field in template['fields']:
            field_name = field['name']
            field_type = field['type']
            
            # 检查字段是否存在
            if field_name not in item:
                errors.append(f"数据项 {i+1} 缺少字段 '{field_name}'")
                continue
            
            # 检查字段类型
            value = item[field_name]
            if not _validate_type(value, field_type):
                errors.append(f"数据项 {i+1} 字段 '{field_name}' 类型不匹配，期望 {field_type}，实际 {type(value).__name__}")
    
    return {
        'is_valid': len(errors) == 0,
        'errors': errors
    }


def _validate_type(value: Any, expected_type: str) -> bool:
    """
    验证值的类型是否符合预期
    
    Args:
        value (Any): 要验证的值
        expected_type (str): 期望的类型
    
    Returns:
        bool: 是否符合预期类型
    """
    type_mapping = {
        'string': str,
        'integer': int,
        'float': float,
        'boolean': bool,
        'date': str  # 简化处理，实际应用中可能需要更严格的日期验证
    }
    
    if expected_type in type_mapping:
        expected_python_type = type_mapping[expected_type]
        return isinstance(value, expected_python_type)
    
    return False


def validate_json_format(json_string: str) -> bool:
    """
    验证字符串是否为有效的JSON格式
    
    Args:
        json_string (str): 要验证的JSON字符串
    
    Returns:
        bool: 是否为有效的JSON格式
    """
    try:
        json.loads(json_string)
        return True
    except json.JSONDecodeError:
        return False