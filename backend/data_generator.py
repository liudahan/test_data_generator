#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
测试数据生成器模块
使用大模型API生成符合模板的测试数据
"""

import json
import random
import os
from datetime import datetime, timedelta
from typing import Any, Dict, List

# 模拟大模型API调用
# 在实际应用中，这里会调用真实的大模型API

class DataGenerator:
    """
    测试数据生成器类
    """
    
    def __init__(self, api_key: str = None, api_base: str = None):
        """
        初始化数据生成器
        
        Args:
            api_key (str): 大模型API密钥
            api_base (str): 大模型API基础URL
        """
        self.api_key = api_key or os.getenv('LLM_API_KEY')
        self.api_base = api_base or os.getenv('LLM_API_BASE')
        self.use_real_llm = bool(self.api_key and self.api_base)
    
    def generate(self, template: Dict[str, Any], count: int) -> List[Dict[str, Any]]:
        """
        根据模板生成指定数量的测试数据
        
        Args:
            template (Dict[str, Any]): 数据模板
            count (int): 生成数据的数量
        
        Returns:
            List[Dict[str, Any]]: 生成的测试数据列表
        """
        data = []
        for _ in range(count):
            record = {}
            for field in template['fields']:
                field_name = field['name']
                field_type = field['type']
                record[field_name] = self._generate_field_value(field_name, field_type)
            data.append(record)
        return data
    
    def _generate_field_value(self, field_name: str, field_type: str) -> Any:
        """
        根据字段名和类型生成字段值
        
        Args:
            field_name (str): 字段名
            field_type (str): 字段类型
        
        Returns:
            Any: 生成的字段值
        """
        # 如果配置了真实的大模型API，则调用API生成数据
        if self.use_real_llm:
            return self._generate_with_llm(field_name, field_type)
        
        # 否则使用原有的模拟数据生成逻辑
        if field_type == 'string':
            if field_name == 'name':
                names = ['张三', '李四', '王五', '赵六', '钱七', '孙八', '周九', '吴十']
                return random.choice(names)
            elif field_name == 'email':
                domains = ['example.com', 'test.com', 'demo.org']
                username = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=5))
                domain = random.choice(domains)
                return f"{username}@{domain}"
            else:
                return ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=10))
        elif field_type == 'integer':
            if field_name == 'age':
                return random.randint(18, 80)
            elif field_name == 'id':
                return random.randint(1, 10000)
            else:
                return random.randint(1, 100)
        elif field_type == 'date':
            start_date = datetime(2020, 1, 1)
            random_days = random.randint(0, 365*3)  # 3年内的随机日期
            return (start_date + timedelta(days=random_days)).strftime('%Y-%m-%d')
        elif field_type == 'float':
            return round(random.uniform(0, 1000), 2)
        elif field_type == 'boolean':
            return random.choice([True, False])
        else:
            return None
    
    def _generate_with_llm(self, field_name: str, field_type: str) -> Any:
        """
        使用大模型API生成字段值
        
        Args:
            field_name (str): 字段名
            field_type (str): 字段类型
        
        Returns:
            Any: 由大模型生成的字段值
        """
        # 这里是调用大模型API的示例代码
        # 在实际应用中，需要根据具体的大模型API文档来实现
        
        # 构造提示词
        prompt = f"请生成一个符合以下要求的{field_type}类型的值，字段名为'{field_name}'。只返回值本身，不要包含其他内容。"
        
        # 调用大模型API的代码示例（需要根据实际API调整）
        # import requests
        # headers = {
        #     'Authorization': f'Bearer {self.api_key}',
        #     'Content-Type': 'application/json'
        # }
        # data = {
        #     'model': 'gpt-3.5-turbo',
        #     'messages': [{'role': 'user', 'content': prompt}]
        # }
        # response = requests.post(f'{self.api_base}/chat/completions', headers=headers, json=data)
        # if response.status_code == 200:
        #     result = response.json()
        #     return result['choices'][0]['message']['content'].strip()
        
        # 当前返回模拟值
        return self._generate_mock_value(field_name, field_type)
    
    def _generate_mock_value(self, field_name: str, field_type: str) -> Any:
        """
        生成模拟值（用于API调用失败或未配置API的情况）
        
        Args:
            field_name (str): 字段名
            field_type (str): 字段类型
        
        Returns:
            Any: 生成的模拟值
        """
        if field_type == 'string':
            if field_name == 'name':
                names = ['张三', '李四', '王五', '赵六', '钱七', '孙八', '周九', '吴十']
                return random.choice(names)
            elif field_name == 'email':
                domains = ['example.com', 'test.com', 'demo.org']
                username = ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=5))
                domain = random.choice(domains)
                return f"{username}@{domain}"
            else:
                return ''.join(random.choices('abcdefghijklmnopqrstuvwxyz', k=10))
        elif field_type == 'integer':
            if field_name == 'age':
                return random.randint(18, 80)
            elif field_name == 'id':
                return random.randint(1, 10000)
            else:
                return random.randint(1, 100)
        elif field_type == 'date':
            start_date = datetime(2020, 1, 1)
            random_days = random.randint(0, 365*3)  # 3年内的随机日期
            return (start_date + timedelta(days=random_days)).strftime('%Y-%m-%d')
        elif field_type == 'float':
            return round(random.uniform(0, 1000), 2)
        elif field_type == 'boolean':
            return random.choice([True, False])
        else:
            return None