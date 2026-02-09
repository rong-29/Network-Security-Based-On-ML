"""学习版入口：从示例数据训练一个简单分类器。"""

from __future__ import annotations

import pathlib

import pandas as pd

from networksecurity.models.ml.simple_classifier import train_classifier
from networksecurity.utils.simple_feature_extractor import extract_features

DATA_PATH = pathlib.Path("data/sample_urls.csv")


def main() -> None:
    if not DATA_PATH.exists():
        raise FileNotFoundError("示例数据不存在，请确认 data/sample_urls.csv 是否在项目中。")

    data = pd.read_csv(DATA_PATH)
    if "url" not in data.columns or "label" not in data.columns:
        raise ValueError("示例数据必须包含 url 和 label 两列。")

    features = extract_features(data["url"])
    result = train_classifier(features, data["label"])

    print("学习版模型训练完成")
    print(f"样本数: {len(data)}")
    print(f"特征数: {features.shape[1]}")
    print(f"验证集准确率: {result.accuracy:.2%}")


if __name__ == "__main__":
    main()
