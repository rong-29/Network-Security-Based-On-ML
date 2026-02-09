# 🧪 学习版网络安全检测项目

这个仓库已精简为适合初学者的学习项目，保留最小可运行闭环：

1. 读取示例 URL 数据。
2. 提取基础特征（长度、是否含 IP、是否 HTTPS、点号数量）。
3. 训练一个简单的逻辑回归分类器并输出准确率。

## ✅ 适合人群

- 想理解「特征 → 模型 → 预测」完整流程的初学者。
- 需要一个轻量级机器学习示例的课程/实验项目。

## 📂 项目结构

```
Network-Security-Based-On-ML/
├── app.py
├── requirements.txt
├── data/
│   └── sample_urls.csv
└── networksecurity/
    ├── __init__.py
    ├── models/
    │   └── ml/
    │       └── simple_classifier.py
    └── utils/
        └── simple_feature_extractor.py
```

## 🚀 快速开始

```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python app.py
```

运行后会输出模型训练信息和准确率。
