"""简化版 URL 特征提取器。"""

from __future__ import annotations

from dataclasses import dataclass

import pandas as pd


@dataclass(frozen=True)
class UrlFeatures:
    length: int
    has_ip: int
    has_https: int
    dot_count: int


def _has_ip(url: str) -> int:
    return int(any(part.isdigit() and 0 <= int(part) <= 255 for part in url.split(".")))


def _has_https(url: str) -> int:
    return int(url.lower().startswith("https://"))


def extract_features(urls: pd.Series) -> pd.DataFrame:
    """从 URL 序列中提取基础特征。"""
    features = []
    for url in urls.fillna(""):
        features.append(
            UrlFeatures(
                length=len(url),
                has_ip=_has_ip(url),
                has_https=_has_https(url),
                dot_count=url.count("."),
            )
        )
    return pd.DataFrame([feature.__dict__ for feature in features])
