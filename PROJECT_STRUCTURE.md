# 学习版项目结构说明

```
Network-Security-Based-On-ML/
├── app.py                        # 学习版入口
├── requirements.txt              # 依赖
├── data/
│   └── sample_urls.csv           # 示例数据
└── networksecurity/
    ├── __init__.py
    ├── models/
    │   └── ml/
    │       └── simple_classifier.py   # 简单分类器
    └── utils/
        └── simple_feature_extractor.py # 基础特征提取
```

## 说明

- 只保留最小可运行闭环，方便初学者理解流程。
- 如需扩展，可在 `networksecurity/models/` 中增加更多模型。
