# 测试数据自动生成工具

## 项目目标
使用大模型自动生成多样化的测试数据

## 项目功能

- 构建测试数据模板（用户信息、订单数据、文本内容等）
- 使用大模型API生成符合模板的测试数据
- 实现数据质量检测（格式、范围、有效性等）
- 支持数据导出为不同格式（CSV、JSON等）
- 构建数据版本管理功能

## 项目结构

```
test_data_generator/
├── backend/           # 后端逻辑
│   ├── __init__.py
│   └── data_generator.py  # 数据生成器
├── templates/         # 数据模板
│   └── user_info_template.json  # 用户信息模板示例
├── utils/             # 工具模块
│   ├── __init__.py
│   └── data_validator.py      # 数据验证工具
├── reports/           # 生成的报告和数据
├── main.py            # 主入口文件
└── README.md          # 项目说明文件
```

## 使用方法

1. 安装依赖：
   ```
   pip install -r requirements.txt
   ```

2. （可选）配置大模型API：
   如果要使用真实的大模型API生成数据，需要设置环境变量：
   ```
   export LLM_API_KEY=your_api_key
   export LLM_API_BASE=your_api_base_url
   ```
   或者在运行程序时通过参数传递API密钥和基础URL。

3. 运行程序：
   ```
   python main.py
   ```

4. 查看生成的数据：
   生成的数据将保存在 `reports/` 目录下。

## 自定义模板

可以通过修改 `templates/` 目录下的模板文件来自定义生成的数据结构。

### 使用不同的模板

可以使用 `--template` 参数指定不同的模板文件：

```bash
# 使用订单数据模板
python main.py --template templates/order_template.json --output reports/order_data.json
```

## 扩展功能

- 添加更多数据模板（如订单数据、产品信息等）
- 实现数据版本管理功能
- 添加Web界面以方便用户操作
- 添加更多数据验证规则