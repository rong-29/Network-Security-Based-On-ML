"""学习版分类器示例。"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split


@dataclass
class TrainingResult:
    model: LogisticRegression
    accuracy: float


def train_classifier(features: pd.DataFrame, labels: pd.Series) -> TrainingResult:
    """训练一个简单的逻辑回归分类器并返回精度。"""
    x_train, x_test, y_train, y_test = train_test_split(
        features, labels, test_size=0.25, random_state=42, stratify=labels
    )
    model = LogisticRegression(max_iter=200)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    accuracy = accuracy_score(y_test, predictions)
    return TrainingResult(model=model, accuracy=accuracy)
